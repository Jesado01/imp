import os
from pathlib import Path
from typing import Dict, List, Set
from datetime import datetime

# Assuming these imports from your modules
from constants.fixed_prompts import SYSTEM_EXTENSION_PROMPT, INSTRUCTION_EXTENSION_PROMPT
from internal.json_extract import extract_json_from_response
from internal.file_system_reader import FileSystemReader
from internal.scan_directory import DirectoryScanner
from llm.anthropic_llm_client import AnthropicLLMClient


class DirectoryToMarkdown:
    """
    Creates a comprehensive markdown document from directory contents using LLM-based text detection.
    """

    def __init__(self, input_directory: str, llm_client: AnthropicLLMClient, encoding: str = 'utf-8'):
        """
        Initialize with directory path and required LLM client.

        Args:
            input_directory: Path to the directory to scan
            llm_client: AnthropicLLMClient for text extension detection (mandatory)
            encoding: Text encoding to use when reading files
        """
        self.root_path = Path(input_directory).resolve()
        self.llm_client = llm_client
        self.encoding = encoding

        # Initialize tools
        self.directory_scanner = DirectoryScanner(input_directory)
        self.file_reader = FileSystemReader(base_path=self.root_path)

        # Metadata tracking
        self.total_documents = 0
        self.processed_files = 0
        self.error_files = 0
        self.total_characters = 0
        self.file_types = {}
        self.processing_errors = []

        # Content storage
        self.file_contents = {}
        self.readable_extensions = set()

    def _collect_all_extensions(self, structure: Dict) -> Set[str]:
        """
        Recursively collect all file extensions from the directory structure.

        Args:
            structure: Directory structure dict from DirectoryScanner

        Returns:
            Set of all unique file extensions found
        """
        extensions = set()

        def collect_from_node(node: Dict):
            if node['type'] == 'file':
                extension = Path(node['name']).suffix.lower()
                if extension:
                    extensions.add(extension)
                else:
                    # Handle special extensionless files
                    filename = node['name'].lower()
                    if filename in {'readme', 'license', 'changelog', 'makefile', 'dockerfile'}:
                        extensions.add(f'__{filename}__')
            elif node['type'] == 'directory' and 'children' in node:
                for child in node['children']:
                    collect_from_node(child)

        # Start collection
        if 'children' in structure:
            for child in structure['children']:
                collect_from_node(child)

        return extensions

    def _query_llm_for_readable_extensions(self, extensions: Set[str]) -> Set[str]:
        """
        Use LLM to determine which extensions are text-readable.

        Args:
            extensions: Set of file extensions to analyze

        Returns:
            Set of extensions that are text-readable
        """
        if not extensions:
            return set()

        # Prepare extensions list for LLM
        extensions_list = []
        for ext in sorted(extensions):
            if ext.startswith('__') and ext.endswith('__'):
                filename = ext.strip('_')
                extensions_list.append(f"files named '{filename}' (no extension)")
            else:
                extensions_list.append(ext)

        # Query LLM
        system_prompt = SYSTEM_EXTENSION_PROMPT
        user_prompt = INSTRUCTION_EXTENSION_PROMPT.format(extensions_list=', '.join(extensions_list))

        try:
            response, _ = self.llm_client.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.1
            )

            response_clean = response.strip()
            result = extract_json_from_response(response_clean)
            print(result)
            # Extract readable extensions from LLM response
            readable_exts = result.get('readable_extensions', result.get('readable_extension', []))
            print(readable_exts)
            # Convert back to original format
            readable_set = set()
            for ext in readable_exts:
                if ext.startswith("files named '") and ext.endswith("' (no extension)"):
                    filename = ext.split("'")[1]
                    readable_set.add(f'__{filename}__')
                else:
                    readable_set.add(ext)

            return readable_set

        except Exception as e:
            self.processing_errors.append(f"Error querying LLM for extensions: {str(e)}")
            return set()

    def _is_readable_file(self, file_path: str, filename: str) -> bool:
        """
        Check if a file should be read based on LLM-determined extensions.

        Args:
            file_path: Full file path
            filename: Just the filename

        Returns:
            True if file should be processed
        """
        extension = Path(filename).suffix.lower()

        if extension:
            return extension in self.readable_extensions
        else:
            # Check extensionless files
            special_key = f'__{filename.lower()}__'
            return special_key in self.readable_extensions

    def _process_all_files(self, structure: Dict) -> None:
        """
        Process all files in the directory structure.

        Args:
            structure: Directory structure from DirectoryScanner
        """

        def process_node(node: Dict):
            if node['type'] == 'file':
                self.total_documents += 1

                # Track file types
                extension = Path(node['name']).suffix.lower() or 'no_extension'
                self.file_types[extension] = self.file_types.get(extension, 0) + 1

                # Check if file should be read
                if self._is_readable_file(node['path'], node['name']):
                    try:
                        # Use FileSystemReader with relative path
                        content = self.file_reader.read_file(node['path'])

                        # Store content with normalized path
                        normalized_path = node['path'].replace('\\', '/')
                        self.file_contents[normalized_path] = content
                        self.total_characters += len(content)
                        self.processed_files += 1

                    except Exception as e:
                        self.processing_errors.append(f"Error reading {node['path']}: {str(e)}")
                        self.error_files += 1

            elif node['type'] == 'directory' and 'children' in node:
                for child in node['children']:
                    process_node(child)

        # Process all nodes
        if 'children' in structure:
            for child in structure['children']:
                process_node(child)

    def generate_markdown(self,
                          include_metadata: bool = True,
                          include_tree: bool = True,
                          include_file_contents: bool = True,
                          max_file_size_chars: int = 50000) -> str:
        """
        Generate the complete markdown document.

        Args:
            include_metadata: Include metadata section
            include_tree: Include directory tree
            include_file_contents: Include file contents
            max_file_size_chars: Maximum characters per file to include

        Returns:
            Complete markdown string
        """
        # Get directory structure
        structure = self.directory_scanner.scan_to_dict()

        # Collect and analyze extensions with LLM
        all_extensions = self._collect_all_extensions(structure)
        self.readable_extensions = self._query_llm_for_readable_extensions(all_extensions)

        # Process all files
        self._process_all_files(structure)

        # Build markdown
        lines = []

        # Header
        lines.extend([
            f"# Directory Content: {self.root_path.name}",
            "",
            f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            ""
        ])

        # Metadata section
        if include_metadata:
            lines.extend(self._generate_metadata_section())
            lines.extend(self._generate_llm_detection_section())

        # Directory tree
        if include_tree:
            lines.extend(self._generate_tree_section())

        # File contents
        if include_file_contents:
            lines.extend(self._generate_content_section(max_file_size_chars))

        # Errors
        if self.processing_errors:
            lines.extend(self._generate_errors_section())

        return "\n".join(lines)

    def _generate_metadata_section(self) -> List[str]:
        """Generate metadata section."""
        skipped_files = self.total_documents - self.processed_files - self.error_files

        lines = [
            "## 📊 Metadata",
            "",
            f"- **Total Documents**: {self.total_documents}",
            f"- **Processed Text Files**: {self.processed_files}",
            f"- **Skipped Files**: {skipped_files}",
            f"- **Error Files**: {self.error_files}",
            f"- **Total Characters**: {self.total_characters:,}",
            f"- **Encoding Used**: {self.encoding}",
            ""
        ]

        # File types breakdown
        if self.file_types:
            lines.append("### File Types Breakdown")
            lines.append("")
            for ext, count in sorted(self.file_types.items(), key=lambda x: x[1], reverse=True):
                ext_display = ext if ext != 'no_extension' else '(no extension)'
                lines.append(f"- **{ext_display}**: {count} files")
            lines.append("")

        return lines

    def _generate_llm_detection_section(self) -> List[str]:
        """Generate LLM detection results section."""
        lines = [
            "### 🤖 LLM Text Detection Results",
            "",
            "File extensions analyzed by LLM for text readability:",
            ""
        ]

        if self.readable_extensions:
            lines.append("**Text-readable extensions found:**")
            readable_display = []
            for ext in sorted(self.readable_extensions):
                if ext.startswith('__') and ext.endswith('__'):
                    filename = ext.strip('_')
                    readable_display.append(f"'{filename}' (no extension)")
                else:
                    readable_display.append(ext)

            for ext in readable_display:
                lines.append(f"- {ext}")
            lines.append("")
        else:
            lines.append("**No text-readable extensions identified by LLM**")
            lines.append("")

        return lines

    def _generate_tree_section(self) -> List[str]:
        """Generate directory tree section."""
        return [
            "## 📁 Directory Structure",
            "",
            "```",
            self.directory_scanner.to_tree_string(show_files=True, show_size=True),
            "```",
            ""
        ]

    def _generate_content_section(self, max_file_size_chars: int) -> List[str]:
        """Generate file contents section."""
        lines = [
            "## 📄 File Contents",
            ""
        ]

        if not self.file_contents:
            lines.extend([
                "No text files found or processed.",
                ""
            ])
            return lines

        # Sort files by path
        for file_path in sorted(self.file_contents.keys()):
            content = self.file_contents[file_path]

            lines.append("File starts here")
            lines.append(f"### 📝 `{file_path}`")
            lines.append("")

            file_size = len(content)
            lines.append(f"**Size**: {file_size:,} characters")

            # Get language for syntax highlighting
            extension = Path(file_path).suffix.lower()
            language = self._get_language_for_extension(extension)

            # Add content (truncated if necessary)
            if file_size > max_file_size_chars:
                truncated_content = content[:max_file_size_chars]
                lines.extend([
                    f"**Note**: File truncated to {max_file_size_chars:,} characters",
                    "",
                    f"```{language}",
                    truncated_content,
                    "```",
                    "",
                    "---",
                    ""
                ])
            else:
                lines.extend([
                    "",
                    f"```{language}",
                    content,
                    "```",
                    "",
                    "---",
                    ""
                ])

            lines.append("File ends here")

        return lines

    def _generate_errors_section(self) -> List[str]:
        """Generate errors section."""
        lines = [
            "## ⚠️ Processing Errors",
            "",
            "The following errors occurred during processing:",
            ""
        ]

        for error in self.processing_errors:
            lines.append(f"- {error}")

        lines.append("")
        return lines

    def _get_language_for_extension(self, extension: str) -> str:
        """Map file extension to language for syntax highlighting."""
        language_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.html': 'html',
            '.css': 'css',
            '.json': 'json',
            '.xml': 'xml',
            '.yaml': 'yaml',
            '.yml': 'yaml',
            '.md': 'markdown',
            '.sql': 'sql',
            '.sh': 'bash',
            '.java': 'java',
            '.c': 'c',
            '.cpp': 'cpp',
            '.cs': 'csharp',
            '.go': 'go',
            '.rs': 'rust',
            '.php': 'php',
            '.rb': 'ruby',
            '.wsdl': 'xml',
            '.xsd': 'xml',
            '.esql': 'sql',
            '.msgflow': 'xml',
            '.subflow': 'xml',
            '.loadrule': 'xml'
        }

        return language_map.get(extension, 'text')

    def save_markdown(self, output_path: str, **kwargs) -> None:
        """Save markdown to file."""
        markdown_content = self.generate_markdown(**kwargs)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

    def get_metadata(self) -> Dict:
        """Get metadata as dictionary."""
        skipped_files = self.total_documents - self.processed_files - self.error_files

        return {
            'total_documents': self.total_documents,
            'processed_files': self.processed_files,
            'skipped_files': skipped_files,
            'error_files': self.error_files,
            'total_characters': self.total_characters,
            'encoding': self.encoding,
            'file_types': self.file_types.copy(),
            'readable_extensions': list(self.readable_extensions),
            'processing_errors': self.processing_errors.copy(),
            'root_path': str(self.root_path)
        }