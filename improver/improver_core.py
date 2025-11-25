from typing import List, Dict, TypedDict, Any, Optional

class CoreImproverState(TypedDict):
    """Core state for the Improver framework"""
    # Input files
    file1_location: str  # Project summarization
    file2_location: str  # Requirements summarization
    file3_location: Optional[str]  # User extra requirements (optional)
    
    # Project metadata
    project_name: str
    
    # File contents
    file1_content: str  # Project summary
    file2_content: str  # Requirements
    file3_content: str  # Extra requirements (may be generated)
    
    # Analysis results
    module_results: Dict[str, Any]
    requirements_comparison: Dict[str, Any]  # fulfilled vs missing
    k8s_present: bool
    openapi_present: bool
    
    # Generated outputs
    missing_requirements: List[Dict[str, Any]]
    updated_requirements: str  # Final requirements document
    
    # Control flow
    errors: List[str]
    current_module: str
    analysis_complete: bool
    id: Optional[str]
    message: Dict[str, Any]
