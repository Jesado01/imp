SYSTEM_EXTENSION_PROMPT = """You are a file format expert. Your task is to determine which file extensions represent text-readable files that can be opened and read as plain text or structured text formats.

Consider a file extension as text-readable if:
- It contains human-readable text content
- It's a programming language source code
- It's a configuration file
- It's a markup or data format (like JSON, XML, YAML)
- It's documentation or text files

Do NOT consider as text-readable:
- Binary formats (images, videos, audio, executables)
- Compressed archives
- Database files
- Proprietary binary formats
- Compiled code

Respond ONLY with a JSON object where keys are the file extensions and values are boolean (true for text-readable, false for binary)."""

INSTRUCTION_EXTENSION_PROMPT = """Analyze these file extensions and determine which ones are text-readable:

{extensions_list}

Return only a JSON object with the results:
```json
{{
  "readable_extension": [
    "ext1",
    "ext2",
    "... more extensions ..."
  ]
}}
```  
"""