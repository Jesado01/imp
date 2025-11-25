import os
import json
from pathlib import Path
from typing import Dict, List, Union


class DirectoryScanner:
    """
    A utility class to scan directory structures and represent them
    in both JSON format and visual tree format.
    """

    def __init__(self, root_path: str):
        """Initialize with the root path to scan."""
        self.root_path = Path(root_path).resolve()
        self.structure = {}

    def scan_to_dict(self) -> Dict:
        """
        Scan directory structure and return as nested dictionary.

        Returns:
            Dict: Nested dictionary representing the directory structure
        """

        def build_tree(path: Path) -> Dict:
            """Recursively build directory tree structure."""
            tree = {
                "name": path.name,
                "type": "directory" if path.is_dir() else "file",
                "path": str(path.relative_to(self.root_path)).replace("\\", "/")
            }

            if path.is_dir():
                tree["children"] = []
                try:
                    # Get all items in directory, sorted for consistent output
                    items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))

                    for item in items:
                        if item.name.startswith('.'):  # Skip hidden files/folders
                            continue
                        tree["children"].append(build_tree(item))

                except PermissionError:
                    tree["error"] = "Permission denied"
                    tree["children"] = []
            else:
                # Add file size if it's a file
                try:
                    tree["size"] = path.stat().st_size
                except (OSError, PermissionError):
                    tree["size"] = None

            return tree

        if not self.root_path.exists():
            raise FileNotFoundError(f"Path does not exist: {self.root_path}")

        self.structure = build_tree(self.root_path)
        return self.structure

    def to_json(self, indent: int = 2) -> str:
        """
        Convert the directory structure to JSON string.

        Args:
            indent: Number of spaces for JSON indentation

        Returns:
            str: JSON representation of the directory structure
        """
        if not self.structure:
            self.scan_to_dict()

        return json.dumps(self.structure, indent=indent, ensure_ascii=False)

    def to_tree_string(self, show_files: bool = True, show_size: bool = False) -> str:
        """
        Convert directory structure to visual tree string.

        Args:
            show_files: Whether to include files in the output
            show_size: Whether to show file sizes

        Returns:
            str: Visual tree representation
        """
        if not self.structure:
            self.scan_to_dict()

        def format_tree(node: Dict, prefix: str = "", is_last: bool = True) -> List[str]:
            """Recursively format tree structure with proper indentation."""
            lines = []

            # Skip files if show_files is False
            if not show_files and node["type"] == "file":
                return lines

            # Create the current line
            connector = "└── " if is_last else "├── "
            name = node["name"]

            # Add file size if requested and available
            if show_size and node["type"] == "file" and node.get("size") is not None:
                size_str = format_file_size(node["size"])
                name += f" ({size_str})"

            lines.append(f"{prefix}{connector}{name}")

            # Process children if it's a directory
            if node["type"] == "directory" and "children" in node:
                children = node["children"]
                if not show_files:
                    children = [child for child in children if child["type"] == "directory"]

                for i, child in enumerate(children):
                    is_child_last = (i == len(children) - 1)
                    child_prefix = prefix + ("    " if is_last else "│   ")
                    lines.extend(format_tree(child, child_prefix, is_child_last))

            return lines

        def format_file_size(size_bytes: int) -> str:
            """Format file size in human-readable format."""
            if size_bytes == 0:
                return "0B"

            size_names = ["B", "KB", "MB", "GB"]
            i = 0
            while size_bytes >= 1024 and i < len(size_names) - 1:
                size_bytes /= 1024.0
                i += 1

            return f"{size_bytes:.1f}{size_names[i]}"

        tree_lines = [f"{self.structure['name']}/"]
        if "children" in self.structure:
            children = self.structure["children"]
            if not show_files:
                children = [child for child in children if child["type"] == "directory"]

            for i, child in enumerate(children):
                is_last = (i == len(children) - 1)
                tree_lines.extend(format_tree(child, "", is_last))

        return "\n".join(tree_lines)


# Convenience function for quick usage
def scan_directory(path: str, output_format: str = "tree", **kwargs) -> Union[str, Dict]:
    """
    Convenience function to quickly scan a directory.

    Args:
        path: Directory path to scan
        output_format: "tree", "json", or "dict"
        **kwargs: Additional arguments for tree output (show_files, show_size)

    Returns:
        Directory structure in the requested format
    """
    scanner = DirectoryScanner(path)
    scanner.scan_to_dict()

    if output_format == "dict":
        return scanner.structure
    elif output_format == "json":
        return scanner.to_json()
    elif output_format == "tree":
        return scanner.to_tree_string(**kwargs)
    else:
        raise ValueError("output_format must be 'tree', 'json', or 'dict'")