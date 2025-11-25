# modules/requirements_comparator.py

from typing import List, Tuple
from langgraph.graph import StateGraph
from improver.improver_core import CoreImproverState
from improver.modules.improver_module import ImproverModule


class RequirementsComparatorModule(ImproverModule):
    """
    Module to compare File1 (project summary) against File2 (requirements)
    to identify fulfilled and missing requirements
    """

    def __init__(self, llm_client, message_handler=None, send_message=False):
        self.llm_client = llm_client
        self.message_handler = message_handler
        self.send_message = send_message
        self._module_name = "requirements_comparator"
        self._dependencies = ["file_loader"]
        self._llm_config = {
            "max_tokens": 16000,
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
        graph.add_node(node_name, self.compare_requirements)
        return (node_name, node_name)

    def compare_requirements(self, state: CoreImproverState) -> CoreImproverState:
        """
        Uses LLM to compare project summary against requirements
        """
        print(f"[{self.module_name}] Comparing requirements...")
        state["current_module"] = self.module_name

        from improver.prompts.improver_prompts import REQUIREMENTS_COMPARISON_SYSTEM_PROMPT, REQUIREMENTS_COMPARISON_USER_PROMPT

        system_prompt = REQUIREMENTS_COMPARISON_SYSTEM_PROMPT
        user_prompt = REQUIREMENTS_COMPARISON_USER_PROMPT.format(
            project_summary=state["file1_content"],
            requirements=state["file2_content"]
        )

        try:
            response, usage_info = self.llm_client.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                **self._llm_config
            )

            # Parse the LLM response to extract comparison results
            import json
            comparison_data = json.loads(response)
            
            state["requirements_comparison"] = comparison_data
            print(f"[{self.module_name}] Found {len(comparison_data.get('missing_requirements', []))} missing requirements")

        except Exception as e:
            state["errors"].append(f"RequirementsComparator: Failed to compare - {e}")
            state["requirements_comparison"] = {"fulfilled": [], "missing": []}

        return state
