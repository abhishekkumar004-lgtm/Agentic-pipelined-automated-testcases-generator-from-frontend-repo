"""
Agent 3: Prompt Elaborator
Converts human-readable test descriptions into detailed test scenarios
"""

from typing import Dict, Any, List
from .base_agent import BaseAgent
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from text_to_sql import SimpleLLMQuery


class PromptElaborator(BaseAgent):
    """
    Converts casual test descriptions into elaborated test scenarios
    Uses LLM to understand intent and create detailed test flows
    """

    def setup(self):
        """Initialize prompt elaborator"""
        self.temperature = self.config.get('llm', {}).get('temperature', 0)

        # Get application context
        app_config = self.config.get('application', {})
        self.dashboard_url = app_config.get('dashboard_url', 'https://dashboard.hyperswitch.io')
        self.app_name = app_config.get('name', 'Hyperswitch Control Center')
        self.app_description = app_config.get('description', 'Payment analytics and merchant observability dashboard')

        # Initialize SimpleLLMQuery from text_to_sql.py
        try:
            self.llm_client = SimpleLLMQuery(temperature=self.temperature)
            self.log_progress("Initialized Claude on Vertex AI")
        except Exception as e:
            self.log_progress(f"Failed to initialize LLM: {e}", "error")
            self.llm_client = None

    def _execute_impl(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Elaborate human prompt into detailed test scenario

        Args:
            input_data: Dict with 'prompt' and 'module' keys

        Returns:
            Dict containing elaborated test scenario
        """
        human_prompt = input_data.get('prompt', '')
        module_name = input_data.get('module', 'Unknown')

        self.log_progress(f"Elaborating test scenario for module: {module_name}")

        if not human_prompt:
            self.log_progress("No prompt provided", "error")
            return {}

        # Real-time output: Starting elaboration
        print(f"\n💭 Elaborating Test Scenario:", flush=True)
        print(f"  Module: {module_name}", flush=True)
        print(f"  Prompt: \"{human_prompt}\"", flush=True)
        print(f"  Calling LLM to generate detailed test flow...", flush=True)

        # Create elaboration prompt for LLM
        system_prompt = self._get_system_prompt()
        user_prompt = self._create_elaboration_prompt(human_prompt, module_name)

        # Get elaborated scenario from LLM
        elaborated_scenario = self._call_llm(system_prompt, user_prompt)

        # Parse test flow
        test_flow = self._parse_test_flow(elaborated_scenario)

        # Real-time output: Display elaborated steps
        print(f"\n  ✓ Elaborated into {len(test_flow)} steps:", flush=True)
        print("  " + "─" * 60, flush=True)
        for idx, step in enumerate(test_flow[:10], 1):
            print(f"  {idx}. {step.get('description', 'N/A')}", flush=True)
        if len(test_flow) > 10:
            print(f"  ... and {len(test_flow) - 10} more steps", flush=True)
        print("  " + "─" * 60, flush=True)

        result = {
            "module": module_name,
            "original_prompt": human_prompt,
            "elaborated_scenario": elaborated_scenario,
            "test_flow": test_flow
        }

        self.log_progress(f"Elaboration complete: {len(result['test_flow'])} steps identified")

        return result

    def _get_system_prompt(self) -> str:
        """
        Get system prompt for elaboration

        Returns:
            System prompt string
        """
        return f"""You are an expert test automation engineer working on the {self.app_name}.
Application URL: {self.dashboard_url}
Application Description: {self.app_description}

IMPORTANT: You are testing a REAL application. Only create test steps for features that actually exist in the application.
To verify what's possible, you can:
1. Check the dashboard at {self.dashboard_url}
2. Only suggest actions that are realistic for a {self.app_description}
3. Base your test scenarios on actual UI patterns (navigation, forms, buttons, filters, etc.)

Your task is to convert casual test descriptions into detailed, structured test scenarios.

For each test description:
1. Identify preconditions (realistic authentication, data setup, etc.)
2. Break down into clear, sequential steps (based on what the UI actually supports)
3. Specify what should be verified at each step
4. Include realistic navigation steps
5. Add practical data requirements
6. Note expected outcomes

Format the output as a structured test scenario with:
- Test Scenario Name
- Preconditions
- Test Flow (numbered steps)
- Expected Results
- Postconditions

Be specific but concise. Think like a QA engineer writing test cases for a real production application.
DO NOT hallucinate features that don't exist. Keep steps grounded in reality."""

    def _create_elaboration_prompt(self, human_prompt: str, module_name: str) -> str:
        """
        Create user prompt for LLM

        Args:
            human_prompt: Human-readable test description
            module_name: Module name being tested

        Returns:
            Formatted prompt string
        """
        return f"""Application: {self.app_name}
Dashboard URL: {self.dashboard_url}
Module: {module_name}

Test Description: {human_prompt}

IMPORTANT GUIDELINES:
1. You can explore the dashboard at {self.dashboard_url} to understand what features exist
2. Only create test steps for features and UI elements that actually exist in the application
3. Use realistic navigation paths based on standard dashboard patterns
4. Don't invent features or assume complex workflows without evidence
5. Keep test steps practical and implementable

Please elaborate this into a detailed test scenario with clear steps, preconditions,
and expected outcomes. Make it specific enough for a test automation engineer to implement,
but ensure all steps are based on real, existing functionality."""

    def _call_llm(self, system_prompt: str, user_prompt: str) -> str:
        """
        Call LLM to get elaborated scenario

        Args:
            system_prompt: System instructions
            user_prompt: User request

        Returns:
            LLM response
        """
        if not self.llm_client:
            # Fallback to basic elaboration
            return self._basic_elaboration(user_prompt)

        try:
            # Combine system and user prompts
            full_prompt = f"{system_prompt}\n\n{user_prompt}"

            # Use SimpleLLMQuery
            response = self.llm_client.query(full_prompt)
            return response

        except Exception as e:
            self.log_progress(f"LLM call failed: {e}", "error")
            return self._basic_elaboration(user_prompt)

    def _basic_elaboration(self, prompt: str) -> str:
        """
        Basic elaboration without LLM (fallback)

        Args:
            prompt: Human prompt

        Returns:
            Basic elaborated scenario
        """
        # Simple keyword-based elaboration
        steps = []
        keywords = {
            'login': 'Navigate to login page and authenticate',
            'create': 'Click create button and fill form',
            'click': 'Click the specified element',
            'check': 'Verify the expected condition',
            'filter': 'Apply filter to the list',
            'edit': 'Modify the existing item',
            'delete': 'Remove the item',
            'refresh': 'Reload the page'
        }

        words = prompt.lower().split()
        for word in words:
            if word in keywords:
                steps.append(keywords[word])

        scenario = f"""Test Scenario: Generated from prompt

Preconditions:
- User is logged out
- Required test data is available

Test Flow:
"""
        for i, step in enumerate(steps, 1):
            scenario += f"{i}. {step}\n"

        scenario += "\nExpected Results:\n- All steps complete successfully"

        return scenario

    def _parse_test_flow(self, elaborated_scenario: str) -> List[Dict[str, str]]:
        """
        Parse elaborated scenario into structured test flow

        Args:
            elaborated_scenario: Elaborated scenario text

        Returns:
            List of test steps
        """
        steps = []
        lines = elaborated_scenario.split('\n')

        in_test_flow = False
        step_number = 1

        for line in lines:
            line = line.strip()

            if 'test flow' in line.lower():
                in_test_flow = True
                continue

            if in_test_flow and line:
                # Check if line starts with number
                if line[0].isdigit():
                    # Remove number and period
                    step_text = line.split('.', 1)[-1].strip()
                    steps.append({
                        "step_number": step_number,
                        "description": step_text
                    })
                    step_number += 1
                elif line.startswith('-'):
                    # Bullet point
                    step_text = line[1:].strip()
                    steps.append({
                        "step_number": step_number,
                        "description": step_text
                    })
                    step_number += 1
                elif 'expected' in line.lower() or 'postcondition' in line.lower():
                    # End of test flow
                    break

        return steps
