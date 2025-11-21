"""
Agent 2: Testcase Divider
Takes elaborated scenario and divides it into multiple test cases in flow
"""

from typing import Dict, Any, List
import json
import re
from ..core.base_agent import BaseAgent
from ..core.llm_client import LLMClient


class TestcaseDivider(BaseAgent):
    """
    Agent 2: Divides elaborated scenarios into multiple test cases
    """

    def __init__(self, config):
        super().__init__(config, "Agent2_TestcaseDivider")
        self.llm = LLMClient(config)

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Divide elaborated scenario into test cases

        Args:
            input_data: {
                'module': str,
                'original_summary': str,
                'elaborated_scenario': str
            }

        Returns:
            {
                'module': str,
                'testcases': List[{
                    'testcase_id': str,
                    'testcase_name': str,
                    'description': str,
                    'priority': str,
                    'test_flow': str
                }]
            }
        """
        module = input_data.get('module', '')
        elaborated_scenario = input_data.get('elaborated_scenario', '')

        self.logger.info(f"🚀 Starting testcase division for module: {module}")
        print(f"\n{'='*80}")
        print(f"AGENT 2: TESTCASE DIVIDER")
        print(f"{'='*80}")
        print(f"📋 Module: {module}")
        print(f"\n⚙️  Dividing into test cases...", flush=True)

        # Build prompt
        prompt = self._build_prompt(module, elaborated_scenario)

        # Call AI
        try:
            response_text = self.llm.create_message(
                messages=[{"role": "user", "content": prompt}],
                system=self._get_system_prompt()
            ).strip()

            # Parse the response to extract testcases
            testcases = self._parse_testcases(response_text, module)

            # Display output
            print(f"\n✅ Division Complete! Created {len(testcases)} test cases")
            print(f"\n{'─'*80}")
            print("TEST CASES:")
            print(f"{'─'*80}")
            for i, tc in enumerate(testcases, 1):
                print(f"\n{i}. {tc['testcase_name']} (ID: {tc['testcase_id']})")
                print(f"   Priority: {tc['priority']}")
                print(f"   Description: {tc['description'][:100]}...")
            print(f"{'─'*80}\n", flush=True)

            result = {
                'module': module,
                'testcases': testcases,
                'raw_response': response_text
            }

            # Save output
            self.save_output(result, f"agent2_testcases_{module.lower()}.json")

            self.logger.info(f"✅ Created {len(testcases)} test cases")
            return result

        except Exception as e:
            self.logger.error(f"❌ Testcase division failed: {e}")
            print(f"\n❌ Error: {e}\n", flush=True)
            raise

    def _get_system_prompt(self) -> str:
        """Get system prompt for the AI"""
        return f"""You are an expert QA test case designer working on the {self.config.APP_NAME}.

Application URL: {self.config.APP_DASHBOARD_URL}
Application Description: {self.config.APP_DESCRIPTION}
Frontend Repository: {self.config.FRONTEND_REPO_PATH}

IMPORTANT: You are designing test cases for a REAL application with an actual codebase.
- The frontend is a ReScript application located at: {self.config.FRONTEND_REPO_PATH}
- Reference the dashboard at {self.config.APP_DASHBOARD_URL} to understand realistic workflows
- Base test cases on actual UI patterns and capabilities
- Don't hallucinate features or complex workflows without evidence

Your job is to divide elaborated test scenarios into individual, well-defined test cases that follow a logical flow.

Each test case should:
1. Have a clear, specific objective (based on real features)
2. Be independent yet follow a logical sequence
3. Include all necessary steps in order (that are actually possible)
4. Specify what to verify (real validations)
5. Have appropriate priority (High/Medium/Low)

Output your test cases in this JSON format:
[
  {{
    "testcase_id": "TC001",
    "testcase_name": "Clear, descriptive name",
    "description": "What this test case validates",
    "priority": "High/Medium/Low",
    "test_flow": "Detailed step-by-step test flow description"
  }}
]

Make sure to:
- Number test cases sequentially (TC001, TC002, etc.)
- Create a logical flow (e.g., login before creating, create before editing)
- Keep each test case focused on a specific scenario
- Include both positive and negative test cases where applicable
- Keep all test cases grounded in reality and actually executable"""

    def _build_prompt(self, module: str, elaborated_scenario: str) -> str:
        """
        Build the prompt for testcase division

        Args:
            module: Module name
            elaborated_scenario: Elaborated scenario

        Returns:
            Formatted prompt
        """
        return f"""Application: {self.config.APP_NAME}
Dashboard URL: {self.config.APP_DASHBOARD_URL}
Frontend Repository: {self.config.FRONTEND_REPO_PATH}
Module: {module}

Elaborated Test Scenario:
{elaborated_scenario}

IMPORTANT GUIDELINES:
1. The frontend code is a ReScript application at: {self.config.FRONTEND_REPO_PATH}
2. Reference {self.config.APP_DASHBOARD_URL} to ensure test cases are realistic
3. Only create test cases for features that actually exist in the application
4. Base test flows on actual UI capabilities (forms, buttons, navigation, etc.)
5. Don't hallucinate complex workflows or features

Please divide this elaborated scenario into individual test cases. Each test case should:
- Test a specific functionality or flow (that actually exists)
- Follow a logical sequence (e.g., setup before action, create before edit)
- Be clearly defined with steps and validations (that are realistic)

Return the test cases as a JSON array following the specified format."""

    def _parse_testcases(self, response_text: str, module: str) -> List[Dict[str, Any]]:
        """
        Parse testcases from AI response

        Args:
            response_text: Raw AI response
            module: Module name

        Returns:
            List of parsed testcases
        """
        try:
            # Try to extract JSON from the response
            # Look for JSON array in the response
            json_match = re.search(r'\[[\s\S]*\]', response_text)
            if json_match:
                json_str = json_match.group(0)
                testcases = json.loads(json_str)

                # Validate and normalize
                normalized = []
                for i, tc in enumerate(testcases, 1):
                    normalized.append({
                        'testcase_id': tc.get('testcase_id', f'TC{i:03d}'),
                        'testcase_name': tc.get('testcase_name', f'Test Case {i}'),
                        'description': tc.get('description', ''),
                        'priority': tc.get('priority', 'Medium'),
                        'test_flow': tc.get('test_flow', '')
                    })

                return normalized
            else:
                # Fallback: try to parse as direct JSON
                testcases = json.loads(response_text)
                return testcases

        except json.JSONDecodeError as e:
            self.logger.warning(f"Failed to parse JSON, attempting manual parsing: {e}")

            # Fallback: create a single test case from the response
            return [{
                'testcase_id': 'TC001',
                'testcase_name': f'{module} - Test Flow',
                'description': 'Auto-generated test case',
                'priority': 'High',
                'test_flow': response_text
            }]
