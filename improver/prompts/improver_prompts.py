# prompts/improver_prompts.py

# ============================================================================
# REQUIREMENTS COMPARISON PROMPTS
# ============================================================================

REQUIREMENTS_COMPARISON_SYSTEM_PROMPT = """You are an expert requirements analyst. Your task is to compare a project summary against a requirements document to identify which requirements are fulfilled and which are missing.

You must provide your analysis in strict JSON format with the following structure:

{
  "fulfilled_requirements": [
    {
      "requirement_id": "string",
      "requirement_text": "string",
      "evidence": "string (where in the project this is fulfilled)"
    }
  ],
  "missing_requirements": [
    {
      "requirement_id": "string",
      "requirement_text": "string",
      "reason": "string (why this is missing)"
    }
  ],
  "partially_fulfilled": [
    {
      "requirement_id": "string",
      "requirement_text": "string",
      "what_exists": "string",
      "what_is_missing": "string"
    }
  ]
}

Be thorough and precise in your analysis."""

REQUIREMENTS_COMPARISON_USER_PROMPT = """# Project Summary
{project_summary}

# Requirements Document
{requirements}

Analyze the project summary against the requirements document and provide a detailed comparison in JSON format."""


# ============================================================================
# K8S AND OPENAPI DETECTION PROMPTS
# ============================================================================

K8S_OPENAPI_DETECTION_SYSTEM_PROMPT = """You are an expert at analyzing project documentation to detect the presence of Kubernetes (K8S) and OpenAPI specifications.

You must provide your analysis in strict JSON format:

{
  "k8s_present": boolean,
  "k8s_evidence": "string (what indicates K8S is present, or empty if not present)",
  "openapi_present": boolean,
  "openapi_evidence": "string (what indicates OpenAPI is present, or empty if not present)"
}

Look for:
- K8S indicators: deployment.yaml, service.yaml, configmap, pod, kubernetes, helm, k8s
- OpenAPI indicators: openapi.json, openapi.yaml, swagger, API specification, REST API documentation"""

K8S_OPENAPI_DETECTION_USER_PROMPT = """# Project Summary
{project_summary}

Analyze this project summary and determine if Kubernetes (K8S) and OpenAPI specifications are present. Provide your analysis in JSON format."""


# ============================================================================
# REQUIREMENTS GENERATION PROMPTS
# ============================================================================

REQUIREMENTS_GENERATION_SYSTEM_PROMPT = """You are an expert requirements engineer. Your task is to create a comprehensive, updated requirements document.

You will:
1. Start with the original requirements document as a base
2. Add new requirements for any missing items identified
3. Incorporate additional requirements from extra specifications (if provided)
4. Ensure K8S and OpenAPI requirements are included if they were missing
5. Maintain the same structure and format as the original requirements document

The output should be a complete, well-structured requirements document that:
- Uses the same formatting style as the original
- Clearly marks new requirements with [NEW] prefix
- Groups related requirements together
- Uses clear, testable language
- Follows best practices for requirements documentation"""

REQUIREMENTS_GENERATION_USER_PROMPT = """# Original Requirements Document
{original_requirements}

# Missing Requirements Identified
{missing_requirements}

# Additional Requirements (File3 or Resources)
{extra_requirements}

# Context
- K8S Present in Project: {k8s_present}
- OpenAPI Present in Project: {openapi_present}

Generate a comprehensive, updated requirements document that includes:
1. All original requirements (keep them as-is)
2. New requirements to address the missing items (mark with [NEW])
3. Requirements from the additional specifications
4. If K8S was not present, add K8S deployment requirements
5. If OpenAPI was not present, add OpenAPI specification requirements

Maintain the structure and format of the original requirements document."""
