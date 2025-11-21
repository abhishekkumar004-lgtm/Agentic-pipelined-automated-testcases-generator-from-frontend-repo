"""
Agent 5: Detailed Test Step Generator
Converts test cases into detailed implementation steps with selectors
"""

from typing import Dict, Any, List
from .base_agent import BaseAgent


class StepGenerator(BaseAgent):
    """
    Generates detailed test steps with:
    - Specific actions (click, input, assert)
    - XPath selectors from frontend catalog
    - Wait conditions
    - Assertions
    """

    def setup(self):
        """Initialize step generator"""
        self.frontend_catalog = None
        self.action_types = {
            'click': ['click', 'select', 'choose', 'press'],
            'input': ['enter', 'type', 'fill', 'input'],
            'navigate': ['navigate', 'go to', 'open'],
            'assert': ['verify', 'check', 'ensure', 'validate'],
            'wait': ['wait', 'pause']
        }

    def _execute_impl(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate detailed steps for test cases

        Args:
            input_data: Dict with test_cases and frontend_catalog

        Returns:
            Dict with detailed test steps
        """
        test_cases = input_data.get('test_cases', [])
        self.frontend_catalog = input_data.get('frontend_catalog', {})
        module = input_data.get('module', '')

        self.log_progress(f"Generating detailed steps for {len(test_cases)} test cases")

        # Real-time output: Starting step generation
        print(f"\n🔍 Generating Detailed Steps:", flush=True)
        print(f"  Processing {len(test_cases)} test cases...", flush=True)

        detailed_test_cases = []

        for idx, tc in enumerate(test_cases, 1):
            # Skip if it's a flow test that calls other tests
            if 'calls' in tc:
                detailed_test_cases.append(tc)
                continue

            tc_name = tc.get('name', 'N/A')
            print(f"\n  [{idx}] {tc_name}", flush=True)

            detailed_steps = self._generate_detailed_steps(tc, module)

            # Real-time output: Display step preview
            print(f"      ✓ Generated {len(detailed_steps)} detailed steps", flush=True)
            if detailed_steps:
                print(f"      Preview:", flush=True)
                for step_idx, step in enumerate(detailed_steps[:5], 1):
                    action = step.get('action', 'N/A')
                    desc = step.get('description', 'N/A')
                    selector = step.get('selector', '')
                    if len(desc) > 50:
                        desc = desc[:47] + "..."
                    print(f"        {step_idx}. [{action}] {desc}", flush=True)
                if len(detailed_steps) > 5:
                    print(f"        ... and {len(detailed_steps) - 5} more steps", flush=True)

            detailed_tc = tc.copy()
            detailed_tc['detailed_steps'] = detailed_steps
            detailed_test_cases.append(detailed_tc)

        total_steps = sum(len(tc.get('detailed_steps', [])) for tc in detailed_test_cases)

        # Real-time output: Summary
        print(f"\n  " + "─" * 60, flush=True)
        print(f"  ✓ Total detailed steps generated: {total_steps}", flush=True)
        print(f"  " + "─" * 60, flush=True)

        result = {
            "module": module,
            "test_cases": detailed_test_cases,
            "total_steps": total_steps
        }

        self.log_progress(f"Generated {result['total_steps']} detailed steps")

        return result

    def _generate_detailed_steps(self, test_case: Dict[str, Any], module: str) -> List[Dict[str, Any]]:
        """
        Generate detailed steps for a single test case

        Args:
            test_case: Test case dictionary
            module: Module name

        Returns:
            List of detailed steps
        """
        detailed_steps = []
        steps = test_case.get('steps', [])

        for i, step in enumerate(steps, 1):
            description = step.get('description', '')

            # Determine action type
            action = self._determine_action(description)

            # Get selector
            selector = self._get_selector(description, module, action)

            # Create detailed step
            detailed_step = {
                "step": i,
                "action": action,
                "description": description,
                "selector": selector,
                "wait_condition": self._get_wait_condition(action),
                "assertion_after": self._get_assertion(description, action)
            }

            # Add value for input actions
            if action == 'input':
                detailed_step['value'] = self._extract_input_value(description)

            detailed_steps.append(detailed_step)

        return detailed_steps

    def _determine_action(self, description: str) -> str:
        """
        Determine action type from description

        Args:
            description: Step description

        Returns:
            Action type (click, input, navigate, assert, wait)
        """
        description_lower = description.lower()

        for action_type, keywords in self.action_types.items():
            if any(keyword in description_lower for keyword in keywords):
                return action_type

        # Default to click if no match
        return 'click'

    def _get_selector(self, description: str, module: str, action: str) -> str:
        """
        Get XPath selector from frontend catalog

        Args:
            description: Step description
            module: Module name
            action: Action type

        Returns:
            XPath selector string
        """
        # Try to find selector in catalog
        if self.frontend_catalog:
            module_data = self.frontend_catalog.get('modules', {}).get(module, {})
            components = module_data.get('components', {})

            # Search for matching selector
            for component_name, component_data in components.items():
                selectors = component_data.get('selectors', {})

                # Try to match description to selector
                for selector_name, selector_data in selectors.items():
                    if any(word in selector_name.lower() for word in description.lower().split()):
                        return selector_data.get('xpath', '')

        # Fallback: generate selector based on description
        return self._generate_fallback_selector(description, action)

    def _generate_fallback_selector(self, description: str, action: str) -> str:
        """
        Generate fallback XPath selector

        Args:
            description: Step description
            action: Action type

        Returns:
            Generated XPath selector
        """
        description_lower = description.lower()

        # Button patterns
        if 'button' in description_lower:
            if 'create' in description_lower:
                return "//button[contains(text(), 'Create')]"
            elif 'submit' in description_lower:
                return "//button[@type='submit']"
            elif 'delete' in description_lower:
                return "//button[contains(text(), 'Delete')]"
            elif 'edit' in description_lower:
                return "//button[contains(text(), 'Edit')]"
            else:
                return "//button"

        # Input patterns
        if action == 'input':
            if 'username' in description_lower:
                return "//input[@name='username' or @id='username']"
            elif 'password' in description_lower:
                return "//input[@type='password']"
            elif 'email' in description_lower:
                return "//input[@type='email' or @name='email']"
            elif 'filter' in description_lower or 'search' in description_lower:
                return "//input[@placeholder='Filter' or @placeholder='Search']"
            else:
                return "//input"

        # Link patterns
        if 'link' in description_lower or 'menu' in description_lower:
            words = description_lower.split()
            for word in words:
                if len(word) > 3 and word not in ['click', 'navigate', 'open']:
                    return f"//a[contains(text(), '{word.title()}')]"

        # Generic patterns
        if action == 'click':
            return "//*[@role='button' or @type='button']"
        elif action == 'assert':
            return "//*[contains(@class, 'message') or contains(@class, 'alert')]"

        return "//*"

    def _get_wait_condition(self, action: str) -> str:
        """
        Get wait condition for action

        Args:
            action: Action type

        Returns:
            Wait condition string
        """
        wait_conditions = {
            'click': 'element_clickable',
            'input': 'element_visible',
            'navigate': 'page_loaded',
            'assert': 'element_visible',
            'wait': 'custom_wait'
        }

        return wait_conditions.get(action, 'element_visible')

    def _get_assertion(self, description: str, action: str) -> str:
        """
        Get assertion to perform after action

        Args:
            description: Step description
            action: Action type

        Returns:
            Assertion type or None
        """
        description_lower = description.lower()

        if action == 'assert':
            if 'visible' in description_lower or 'appears' in description_lower:
                return 'element_visible'
            elif 'not' in description_lower:
                return 'element_not_present'
            else:
                return 'element_present'

        # Assertions after other actions
        if 'modal' in description_lower:
            if action == 'click':
                return 'modal_visible'
        elif 'submit' in description_lower:
            return 'modal_closed'

        return None

    def _extract_input_value(self, description: str) -> str:
        """
        Extract input value from description

        Args:
            description: Step description

        Returns:
            Input value or placeholder
        """
        # Look for quoted values
        import re
        quoted = re.findall(r'"([^"]*)"', description)
        if quoted:
            return quoted[0]

        # Use placeholders for common fields
        description_lower = description.lower()

        if 'username' in description_lower:
            return 'test_user_{{timestamp}}'
        elif 'email' in description_lower:
            return 'test_{{timestamp}}@example.com'
        elif 'password' in description_lower:
            return 'Test@1234'
        elif 'name' in description_lower:
            return 'Test Name {{timestamp}}'
        else:
            return 'test_value'
