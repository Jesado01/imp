# modules/requirements_generator.py

from typing import List, Tuple
from langgraph.graph import StateGraph
from improver.improver_core import CoreImproverState
from improver.modules.improver_module import ImproverModule


class RequirementsGeneratorModule(ImproverModule):
    """
    Module to generate the final requirements document
    Combines missing requirements with File3 analysis
    """

    def __init__(self, llm_client, message_handler=None, send_message=False):
        self.llm_client = llm_client
        self.message_handler = message_handler
        self.send_message = send_message
        self._module_name = "requirements_generator"
        self._dependencies = ["requirements_comparator", "k8s_openapi_detector"]
        self._llm_config = {
            "max_tokens": 32000,
        }

    @property
    def module_name(self) -> str:
        return self._module_name

    @property
    def dependencies(self) -> List[str]:
        return self._dependencies

    def add_nodes_to_graph(self, graph: StateGraph) -> Tuple[str, str]:
        """Adds this module's nodes to the main graph."""
        generation_node = f"{self.module_name}_generation_node"
        validation_node = f"{self.module_name}_validation_node"

        graph.add_node(generation_node, self.generate_requirements)
        graph.add_node(validation_node, self.validate_requirements)

        # Add edge within this module
        graph.add_edge(generation_node, validation_node)

        return (generation_node, validation_node)

    def generate_requirements(self, state: CoreImproverState) -> CoreImproverState:
        """
        Generates the final requirements document
        """
        print(f"[{self.module_name}] Generating final requirements document...")
        state["current_module"] = self.module_name

        from improver.prompts.improver_prompts import REQUIREMENTS_GENERATION_SYSTEM_PROMPT, REQUIREMENTS_GENERATION_USER_PROMPT

        # Prepare the comparison results
        comparison = state.get("requirements_comparison", {})
        missing_reqs = comparison.get("missing_requirements", [])
        
        system_prompt = REQUIREMENTS_GENERATION_SYSTEM_PROMPT
        user_prompt = REQUIREMENTS_GENERATION_USER_PROMPT.format(
            original_requirements=state["file2_content"],
            missing_requirements="\n".join([f"- {req}" for req in missing_reqs]),
            extra_requirements=state.get("file3_content", "No additional requirements provided"),
            k8s_present=state.get("k8s_present", False),
            openapi_present=state.get("openapi_present", False)
        )

        try:
            final_requirements, usage_info = self.llm_client.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                **self._llm_config
            )

            state["updated_requirements"] = final_requirements
            print(f"[{self.module_name}] Generated final requirements document")

        except Exception as e:
            state["errors"].append(f"RequirementsGenerator: Failed to generate - {e}")
            state["updated_requirements"] = ""

        return state

    def validate_requirements(self, state: CoreImproverState) -> CoreImproverState:
        """
        Validates the generated requirements document
        """
        print(f"[{self.module_name}] Validating requirements document...")
        
        doc = state.get("updated_requirements", "")
        errors = []

        # Basic validation checks
        if not doc:
            errors.append("Validation Error: Requirements document is empty")
        
        if len(doc) < 100:
            errors.append("Validation Error: Requirements document is too short")

        # Check for required sections (based on File2 structure)
        required_keywords = ["requirement", "must", "should"]
        if not any(keyword in doc.lower() for keyword in required_keywords):
            errors.append("Validation Error: Document doesn't appear to contain requirements")

        if errors:
            state["errors"].extend(errors)
            print(f"[{self.module_name}] Validation failed with {len(errors)} errors")
        else:
            print(f"[{self.module_name}] Validation successful")

        state["analysis_complete"] = True
        return state
