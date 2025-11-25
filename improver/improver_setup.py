from llm.anthropic_llm_client import AnthropicLLMClient
from internal.file_system_reader import FileSystemReader

from improver.modular_improver_framework import ModularImproverFramework
from improver.improver_core import CoreImproverState
from improver.modules.file_loader import FileLoaderModule
from improver.modules.requirements_comparator import RequirementsComparatorModule
from improver.modules.k8s_openapi_detector import K8sOpenApiDetectorModule
from improver.modules.requirements_generator import RequirementsGeneratorModule
from services.messages import MessageApiClient


def setup_improver_framework(state: CoreImproverState, api_key: str = None, send_message: bool = False) -> ModularImproverFramework:
    """
    Setup the Improver framework with all necessary modules
    
    Args:
        state: Initial state for the improver
        api_key: Anthropic API key
        send_message: Whether to send messages via API
        
    Returns:
        Configured ModularImproverFramework instance
    """
    # Setup real LLM client
    llm_client = AnthropicLLMClient(api_key=api_key)

    # Setup real file reader
    file_reader = FileSystemReader()

    # Setup message API client
    if send_message:
        message_api_client = MessageApiClient()
    else:
        message_api_client = None

    # Create framework
    framework = ModularImproverFramework()

    # Modules registration
    ## Definition
    file_loader_module = FileLoaderModule(
        file_reader=file_reader, 
        message_handler=message_api_client, 
        send_message=send_message
    )
    
    requirements_comparator_module = RequirementsComparatorModule(
        llm_client=llm_client, 
        message_handler=message_api_client, 
        send_message=send_message
    )
    
    k8s_openapi_detector_module = K8sOpenApiDetectorModule(
        llm_client=llm_client,
        file_reader=file_reader,
        message_handler=message_api_client, 
        send_message=send_message
    )
    
    requirements_generator_module = RequirementsGeneratorModule(
        llm_client=llm_client, 
        message_handler=message_api_client, 
        send_message=send_message
    )

    ## Registration
    framework.register_module(file_loader_module)
    framework.register_module(requirements_comparator_module)
    framework.register_module(k8s_openapi_detector_module)
    framework.register_module(requirements_generator_module)

    return framework
