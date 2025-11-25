# modules/k8s_openapi_detector.py

from typing import List, Tuple
from langgraph.graph import StateGraph
from improver.improver_core import CoreImproverState
from improver.modules.improver_module import ImproverModule


class K8sOpenApiDetectorModule(ImproverModule):
    """
    Module to detect if K8S and OpenAPI are present in the project summary
    If not present, loads resource files to use as File3
    """

    def __init__(self, llm_client, file_reader=None, message_handler=None, send_message=False):
        self.llm_client = llm_client
        self.file_reader = file_reader
        self.message_handler = message_handler
        self.send_message = send_message
        self._module_name = "k8s_openapi_detector"
        self._dependencies = ["file_loader"]
        self._llm_config = {
            "max_tokens": 8000,
        }

    @property
    def module_name(self) -> str:
        return self._module_name

    @property
    def dependencies(self) -> List[str]:
        return self._dependencies

    def add_nodes_to_graph(self, graph: StateGraph) -> Tuple[str, str]:
        """Adds this module's node to the main graph."""
        node_name = f"{self.module_name}_node"
        graph.add_node(node_name, self.detect_and_load_resources)
        return (node_name, node_name)

    def detect_and_load_resources(self, state: CoreImproverState) -> CoreImproverState:
        """
        Detects K8S and OpenAPI presence, loads resources if needed
        """
        print(f"[{self.module_name}] Detecting K8S and OpenAPI presence...")
        state["current_module"] = self.module_name

        from improver.prompts.improver_prompts import K8S_OPENAPI_DETECTION_SYSTEM_PROMPT, K8S_OPENAPI_DETECTION_USER_PROMPT

        system_prompt = K8S_OPENAPI_DETECTION_SYSTEM_PROMPT
        user_prompt = K8S_OPENAPI_DETECTION_USER_PROMPT.format(
            project_summary=state["file1_content"]
        )

        try:
            response, usage_info = self.llm_client.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                **self._llm_config
            )

            # Parse the LLM response
            import json
            detection_result = json.loads(response)
            
            state["k8s_present"] = detection_result.get("k8s_present", False)
            state["openapi_present"] = detection_result.get("openapi_present", False)

            print(f"[{self.module_name}] K8S present: {state['k8s_present']}, OpenAPI present: {state['openapi_present']}")

            # If File3 is not provided and either K8S or OpenAPI is missing, load resources
            if not state.get("file3_content"):
                resources_to_load = []
                
                if not state["k8s_present"]:
                    resources_to_load.append("K8S.md")
                    print(f"[{self.module_name}] K8S not detected, will load K8S.md")
                
                if not state["openapi_present"]:
                    resources_to_load.append("OpenApi.md")
                    print(f"[{self.module_name}] OpenAPI not detected, will load OpenApi.md")

                # Load resource files
                if resources_to_load:
                    resource_content = []
                    for resource_file in resources_to_load:
                        try:
                            resource_path = f"resources/{resource_file}"
                            with open(resource_path, 'r', encoding='utf-8') as f:
                                content = f.read()
                                resource_content.append(f"# Resource: {resource_file}\n\n{content}")
                                print(f"[{self.module_name}] Loaded resource: {resource_file}")
                        except FileNotFoundError:
                            state["errors"].append(f"K8sOpenApiDetector: Resource file not found - {resource_file}")
                    
                    state["file3_content"] = "\n\n---\n\n".join(resource_content)

        except Exception as e:
            state["errors"].append(f"K8sOpenApiDetector: Failed to detect - {e}")
            state["k8s_present"] = False
            state["openapi_present"] = False

        return state
