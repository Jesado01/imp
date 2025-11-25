import os

from internal.directory_markdown import DirectoryToMarkdown
from llm.anthropic_llm_client import AnthropicLLMClient

def define_project_markdown(project_path, output_path, output_name, config={}):
    llm_client = AnthropicLLMClient(api_key=os.getenv('ANTHROPIC_API_KEY'))
    processor = DirectoryToMarkdown(project_path, llm_client)
    
    if config and isinstance(config, dict):
        processor.generate_markdown(**config)
    else:
        processor.generate_markdown()
    
    processor.save_markdown(output_path+'/'+output_name+'.md')