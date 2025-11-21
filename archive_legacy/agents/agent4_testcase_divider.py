"""
Agent 4: Test Case Divider
Splits elaborated scenarios into discrete, reusable test cases
"""

from typing import Dict, Any, List
from .base_agent import BaseAgent


class TestCaseDivider(BaseAgent):
    """
    Divides elaborated test scenarios into:
    - Independent test cases
    - Reusable test components
    - Test case dependencies
    - Execution sequence
    """

    def setup(self):
        """Initialize test case divider"""
        self.llm_provider = self.config.get('llm', {}).get('provider', 'openai')
        self.llm_model = self.config.get('llm', {}).get('model', 'gpt-4-turbo')
        self.temperature = self.config.get('llm', {}).get('temperature', 0.2)

        # Get application context
        app_config = self.config.get('application', {})
        self.dashboard_url = app_config.get('dashboard_url', 'https://dashboard.hyperswitch.io')
        self.app_name = app_config.get('name', 'Hyperswitch Control Center')
        self.app_description = app_config.get('description', 'Payment analytics and merchant observability dashboard')

        self._init_llm_client()

    def _init_llm_client(self):
        """Initialize LLM client"""
        if self.llm_provider == 'openai':
            try:
                import openai
                self.llm_client = openai
            except ImportError:
                self.llm_client = None
        elif self.llm_provider == 'anthropic':
            try:
                import anthropic
                self.llm_client = anthropic.Anthropic()
            except ImportError:
                self.llm_client = None

    def _execute_impl(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Divide elaborated scenario into test cases

        Args:
            input_data: Dict with elaborated scenario from Agent 3

        Returns:
            Dict containing divided test cases
        """
        module = input_data.get('module', 'Unknown')
        elaborated_scenario = input_data.get('elaborated_scenario', '')
        test_flow = input_data.get('test_flow', [])

        self.log_progress(f"Dividing test scenario for module: {module}")
        self.log_progress(f"Application context: {self.app_name} ({self.dashboard_url})")

        # Real-time output: Starting division
        print(f"\n🔄 Dividing Into Test Cases:", flush=True)
        print(f"  Application: {self.app_name}", flush=True)
        print(f"  Dashboard: {self.dashboard_url}", flush=True)
        print(f"  Analyzing {len(test_flow)} steps...", flush=True)

        # Analyze test flow and divide into test cases
        test_cases = self._divide_into_test_cases(test_flow, module)

        print(f"  ✓ Divided into {len(test_cases)} test cases", flush=True)

        # Identify reusability
        test_cases = self._mark_reusable(test_cases)

        # Identify dependencies
        test_cases = self._identify_dependencies(test_cases)

        reusable_count = sum(1 for tc in test_cases if tc.get('reusable', False))

        # Real-time output: Display test cases
        print(f"\n  📋 Test Cases Created:", flush=True)
        print("  " + "─" * 60, flush=True)
        for idx, tc in enumerate(test_cases, 1):
            tc_id = tc.get('id', 'N/A')
            tc_name = tc.get('name', 'N/A')
            tc_reusable = "♻️  Reusable" if tc.get('reusable', False) else "🔄 Flow Test"
            tc_steps = len(tc.get('steps', []))
            tc_deps = len(tc.get('dependencies', []))

            print(f"  {idx}. [{tc_id}] {tc_name}", flush=True)
            print(f"     Type: {tc_reusable} | Steps: {tc_steps} | Dependencies: {tc_deps}", flush=True)
        print("  " + "─" * 60, flush=True)
        print(f"  Summary: {len(test_cases)} total ({reusable_count} reusable)", flush=True)

        result = {
            "test_suite": module,
            "test_cases": test_cases,
            "total_test_cases": len(test_cases),
            "reusable_count": reusable_count
        }

        self.log_progress(
            f"Division complete: {result['total_test_cases']} test cases "
            f"({result['reusable_count']} reusable)"
        )

        return result

    def _divide_into_test_cases(self, test_flow: List[Dict], module: str) -> List[Dict[str, Any]]:
        """
        Divide test flow into discrete test cases

        IMPORTANT: This divider is context-aware and knows about the {self.app_name}.
        Dashboard URL: {self.dashboard_url}
        Only create test cases for features that exist in the actual application.

        Args:
            test_flow: List of test steps
            module: Module name

        Returns:
            List of test cases
        """
        test_cases = []

        # Group steps by logical operations (based on actual dashboard capabilities)
        current_test = None
        current_steps = []

        for step in test_flow:
            description = step.get('description', '').lower()

            # Check for new test case triggers
            if any(keyword in description for keyword in ['login', 'navigate', 'open']):
                if current_test and current_steps:
                    test_cases.append({
                        "id": f"TC{len(test_cases) + 1:03d}",
                        "name": current_test,
                        "steps": current_steps.copy(),
                        "reusable": False,
                        "dependencies": []
                    })
                current_test = self._generate_test_name(description)
                current_steps = [step]

            elif any(keyword in description for keyword in ['create', 'add', 'new']):
                if current_test and 'create' not in current_test:
                    # Save previous test
                    if current_steps:
                        test_cases.append({
                            "id": f"TC{len(test_cases) + 1:03d}",
                            "name": current_test,
                            "steps": current_steps.copy(),
                            "reusable": False,
                            "dependencies": []
                        })
                    current_test = self._generate_test_name(description)
                    current_steps = [step]
                else:
                    current_steps.append(step)

            elif any(keyword in description for keyword in ['edit', 'update', 'modify']):
                if current_test and 'edit' not in current_test:
                    if current_steps:
                        test_cases.append({
                            "id": f"TC{len(test_cases) + 1:03d}",
                            "name": current_test,
                            "steps": current_steps.copy(),
                            "reusable": False,
                            "dependencies": []
                        })
                    current_test = self._generate_test_name(description)
                    current_steps = [step]
                else:
                    current_steps.append(step)

            elif any(keyword in description for keyword in ['delete', 'remove']):
                if current_test and 'delete' not in current_test:
                    if current_steps:
                        test_cases.append({
                            "id": f"TC{len(test_cases) + 1:03d}",
                            "name": current_test,
                            "steps": current_steps.copy(),
                            "reusable": False,
                            "dependencies": []
                        })
                    current_test = self._generate_test_name(description)
                    current_steps = [step]
                else:
                    current_steps.append(step)

            elif any(keyword in description for keyword in ['filter', 'search']):
                if current_test and 'filter' not in current_test and 'search' not in current_test:
                    if current_steps:
                        test_cases.append({
                            "id": f"TC{len(test_cases) + 1:03d}",
                            "name": current_test,
                            "steps": current_steps.copy(),
                            "reusable": False,
                            "dependencies": []
                        })
                    current_test = self._generate_test_name(description)
                    current_steps = [step]
                else:
                    current_steps.append(step)

            else:
                if current_test:
                    current_steps.append(step)
                else:
                    # Generic step
                    current_test = f"test_{module.lower()}_operation"
                    current_steps = [step]

        # Add last test case
        if current_test and current_steps:
            test_cases.append({
                "id": f"TC{len(test_cases) + 1:03d}",
                "name": current_test,
                "steps": current_steps,
                "reusable": False,
                "dependencies": []
            })

        # Add complete flow test case
        if len(test_cases) > 1:
            test_cases.append({
                "id": f"TC{len(test_cases) + 1:03d}",
                "name": f"test_{module.lower()}_complete_flow",
                "steps": [],
                "reusable": False,
                "dependencies": [],
                "calls": [tc["id"] for tc in test_cases]
            })

        return test_cases

    def _generate_test_name(self, description: str) -> str:
        """
        Generate test case name from description

        Args:
            description: Step description

        Returns:
            Test case name
        """
        # Extract key action words
        keywords = ['login', 'create', 'edit', 'delete', 'filter', 'search', 'verify', 'check']

        found_keywords = []
        for keyword in keywords:
            if keyword in description:
                found_keywords.append(keyword)

        if found_keywords:
            return f"test_{'_'.join(found_keywords)}"
        else:
            # Generic name
            words = description.split()[:3]
            return f"test_{'_'.join(words)}"

    def _mark_reusable(self, test_cases: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Mark test cases as reusable or not

        Args:
            test_cases: List of test cases

        Returns:
            Test cases with reusability marked
        """
        reusable_patterns = ['login', 'create', 'edit', 'filter', 'search', 'verify']

        for tc in test_cases:
            name = tc.get('name', '').lower()

            # Login and create are typically reusable
            if any(pattern in name for pattern in reusable_patterns):
                tc['reusable'] = True

            # Complete flow tests are not reusable
            if 'complete_flow' in name or 'calls' in tc:
                tc['reusable'] = False

            # Delete tests are usually not reusable
            if 'delete' in name:
                tc['reusable'] = False

        return test_cases

    def _identify_dependencies(self, test_cases: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Identify dependencies between test cases

        Args:
            test_cases: List of test cases

        Returns:
            Test cases with dependencies identified
        """
        for i, tc in enumerate(test_cases):
            name = tc.get('name', '').lower()

            # Create depends on login
            if 'create' in name:
                login_test = next((t['id'] for t in test_cases if 'login' in t['name'].lower()), None)
                if login_test:
                    tc['dependencies'].append(login_test)

            # Edit depends on create
            if 'edit' in name:
                create_test = next((t['id'] for t in test_cases if 'create' in t['name'].lower()), None)
                if create_test:
                    tc['dependencies'].append(create_test)

            # Delete depends on create
            if 'delete' in name:
                create_test = next((t['id'] for t in test_cases if 'create' in t['name'].lower()), None)
                if create_test:
                    tc['dependencies'].append(create_test)

            # Filter depends on create
            if 'filter' in name or 'search' in name:
                create_test = next((t['id'] for t in test_cases if 'create' in t['name'].lower()), None)
                if create_test:
                    tc['dependencies'].append(create_test)

        return test_cases
