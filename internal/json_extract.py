import json
from typing import Dict

def extract_json_from_response(response: str) -> Dict:
    if "```json" in response:
        start = response.find("```json") + 7
        end = response.rfind("```")
        if end > start:
            response = response[start:end].strip()
    elif "```" in response:
        start = response.find("```") + 3
        end = response.rfind("```")
        if end > start:
            response = response[start:end].strip()

    return json.loads(response)