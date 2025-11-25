# modules/file_loader.py

from typing import List, Tuple
from langgraph.graph import StateGraph
from improver.improver_core import CoreImproverState
from improver.modules.improver_module import ImproverModule


class FileLoaderModule(ImproverModule):
    """
    Module to load the three input files (File1, File2, File3)
    """

    def __init__(self, file_reader=None, message_handler=None, send_message=False):
        self.file_reader = file_reader
        self.message_handler = message_handler
        self.send_message = send_message
        self._module_name = "file_loader"
        self._dependencies = []

    @property
    def module_name(self) -> str:
        return self._module_name

    @property
    def dependencies(self) -> List[str]:
        return self._dependencies

    def add_nodes_to_graph(self, graph: StateGraph) -> Tuple[str, str]:
        """Adds this module's node to the main graph."""
        node_name = f"{self.module_name}_node"
        graph.add_node(node_name, self.load_files)
        return (node_name, node_name)

    def load_files(self, state: CoreImproverState) -> CoreImproverState:
        """
        Loads the three input files into state
        """
        print(f"[{self.module_name}] Loading input files...")
        state["current_module"] = self.module_name

        try:
            # Load File1 (Project summarization)
            with open(state["file1_location"], 'r', encoding='utf-8') as f:
                state["file1_content"] = f.read()
            print(f"[{self.module_name}] Loaded File1: {state['file1_location']}")

            # Load File2 (Requirements)
            with open(state["file2_location"], 'r', encoding='utf-8') as f:
                state["file2_content"] = f.read()
            print(f"[{self.module_name}] Loaded File2: {state['file2_location']}")

            # Load File3 (Optional - User extra requirements)
            if state.get("file3_location"):
                with open(state["file3_location"], 'r', encoding='utf-8') as f:
                    state["file3_content"] = f.read()
                print(f"[{self.module_name}] Loaded File3: {state['file3_location']}")
            else:
                state["file3_content"] = ""
                print(f"[{self.module_name}] File3 not provided, will be generated if needed")

        except FileNotFoundError as e:
            state["errors"].append(f"FileLoader: File not found - {e}")
        except Exception as e:
            state["errors"].append(f"FileLoader: Failed to load files - {e}")

        return state
