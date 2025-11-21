"""
Improved JSON Parser for Agent 3
Handles malformed JSON responses from Claude
"""

import json
import re
from typing import Dict, Any, List


def repair_json(json_str: str) -> str:
    """
    Attempt to repair common JSON syntax errors

    Args:
        json_str: Potentially malformed JSON string

    Returns:
        Repaired JSON string
    """
    # Remove trailing commas before closing braces/brackets
    json_str = re.sub(r',(\s*[}\]])', r'\1', json_str)

    # Fix missing commas between objects in arrays
    json_str = re.sub(r'}\s*{', r'},{', json_str)

    # Fix unescaped quotes in strings (basic attempt)
    # This is tricky and may not catch all cases

    return json_str


def parse_enhanced_response_improved(response_text: str, original_testcases: List[Dict]) -> Dict[str, Any]:
    """
    Improved parser with JSON repair

    Args:
        response_text: Raw AI response
        original_testcases: Original testcases (fallback)

    Returns:
        Enhanced testcases data
    """
    # Try multiple parsing strategies

    # Strategy 1: Direct JSON parse
    try:
        enhanced_data = json.loads(response_text)
        if 'testcases' in enhanced_data:
            return {
                'testcases': enhanced_data['testcases'],
                'improvements_made': enhanced_data.get('improvements_made', []),
                'feedback': enhanced_data.get('feedback', '')
            }
    except json.JSONDecodeError:
        pass

    # Strategy 2: Extract JSON block with repair
    try:
        json_match = re.search(r'\{[\s\S]*\}', response_text)
        if json_match:
            json_str = json_match.group(0)

            # Attempt repair
            repaired_json = repair_json(json_str)
            enhanced_data = json.loads(repaired_json)

            if 'testcases' in enhanced_data:
                # Ensure all testcases have required fields
                for tc in enhanced_data['testcases']:
                    tc.setdefault('enhanced', True)
                    tc.setdefault('repository_context', {})

                return {
                    'testcases': enhanced_data['testcases'],
                    'improvements_made': enhanced_data.get('improvements_made', []),
                    'feedback': enhanced_data.get('feedback', '')
                }
    except json.JSONDecodeError as e:
        print(f"JSON repair failed: {e}")

    # Strategy 3: Extract testcases array only
    try:
        testcases_match = re.search(r'"testcases":\s*(\[[\s\S]*?\])\s*[,}]', response_text)
        if testcases_match:
            testcases_str = testcases_match.group(1)
            repaired = repair_json(testcases_str)
            testcases = json.loads(repaired)

            return {
                'testcases': testcases,
                'improvements_made': [],
                'feedback': 'Partial parse - testcases only'
            }
    except json.JSONDecodeError:
        pass

    # Strategy 4: Fallback - return original testcases
    print("All parsing strategies failed, returning original testcases")
    return {
        'testcases': [
            {**tc, 'enhanced': False} for tc in original_testcases
        ],
        'improvements_made': [],
        'feedback': f'Parsing failed: Could not extract valid JSON from response'
    }


# Example usage
if __name__ == "__main__":
    # Test with malformed JSON
    malformed = '''
    {
      "testcases": [
        {
          "id": "TC001",
          "name": "Test 1",
        },
        {
          "id": "TC002"
          "name": "Test 2"
        }
      ],
      "improvements": ["fix1", "fix2",]
    }
    '''

    result = parse_enhanced_response_improved(malformed, [])
    print(json.dumps(result, indent=2))
