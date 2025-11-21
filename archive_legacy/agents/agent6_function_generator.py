"""
Agent 6: Python Function Generator
Generates Python page object functions from detailed test steps
"""

import sys
import time
from typing import Dict, Any, List
from .base_agent import BaseAgent
from .selector_mapper import SelectorMapper
from storage import VectorStore
import re


class FunctionGenerator(BaseAgent):
    """
    Generates Python functions from detailed test steps
    Creates page object methods with proper structure
    """

    def setup(self):
        """Initialize function generator with selector mapper and xpath strategies"""
        # Load catalogs for tight coupling
        try:
            vector_store = VectorStore(self.config)
            self.vector_store = vector_store  # Store for later use
            self.frontend_catalog = vector_store.get_frontend_catalog()
            self.automation_catalog = vector_store.get_automation_catalog()

            # NEW: Load XPath strategies
            self.xpath_strategies = vector_store.get_xpath_strategies()

            # Add XPath strategies to automation catalog
            if self.xpath_strategies:
                self.automation_catalog['xpath_strategies'] = self.xpath_strategies

            if self.frontend_catalog and self.automation_catalog:
                self.selector_mapper = SelectorMapper(
                    self.frontend_catalog,
                    self.automation_catalog
                )
                self.log_progress(f"Selector mapper initialized with {len(self.xpath_strategies)} xpath strategies")
            else:
                self.selector_mapper = None
                self.log_progress("Catalogs not available, using generic code generation", "warning")
        except Exception as e:
            self.log_progress(f"Could not initialize selector mapper: {e}", "warning")
            self.selector_mapper = None
            self.xpath_strategies = {}

    def _execute_impl(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate Python functions from detailed steps

        Args:
            input_data: Dict with detailed test cases and optional feedback

        Returns:
            Dict with generated Python functions
        """
        test_cases = input_data.get('test_cases', [])
        module = input_data.get('module', '')
        feedback = input_data.get('feedback', None)

        if feedback:
            self.log_progress(f"Regenerating Python functions with feedback for module: {module}")
            self._process_feedback(feedback)
        else:
            self.log_progress(f"Generating Python functions for module: {module}")

        functions = []

        print("\n⚙️  Generating Python Functions:", flush=True)
        for idx, tc in enumerate(test_cases, 1):
            # Skip flow tests that just call others
            if 'calls' in tc:
                continue

            function_name = tc.get('name', 'test_function')
            print(f"\n  [{idx}] Generating: {function_name}", flush=True)
            sys.stdout.flush()  # Force flush
            time.sleep(0.1)  # Small delay to ensure visibility

            print(f"      → Extracting parameters...", flush=True)
            sys.stdout.flush()
            time.sleep(0.05)

            print(f"      → Building function body...", flush=True)
            sys.stdout.flush()
            time.sleep(0.05)

            print(f"      → Generating code with selectors...", flush=True)
            sys.stdout.flush()
            time.sleep(0.05)

            function_code = self._generate_function(tc, module)

            # Print generated code immediately
            print(f"      ✓ Generated {len(function_code.splitlines())} lines", flush=True)
            sys.stdout.flush()
            print("      " + "─" * 60, flush=True)
            for line in function_code.splitlines()[:20]:
                print(f"      {line}", flush=True)
            if len(function_code.splitlines()) > 20:
                print(f"      ... and {len(function_code.splitlines()) - 20} more lines", flush=True)
            print("      " + "─" * 60, flush=True)

            functions.append({
                "test_case_id": tc.get('id'),
                "function_name": function_name,
                "code": function_code,
                "reusable": tc.get('reusable', False)
            })

        result = {
            "module": module,
            "functions": functions,
            "total_functions": len(functions)
        }

        self.log_progress(f"✓ Generated {len(functions)} Python functions total")

        return result

    def _generate_function(self, test_case: Dict[str, Any], module: str) -> str:
        """
        Generate Python function from test case

        Args:
            test_case: Test case with detailed steps
            module: Module name

        Returns:
            Python function code as string
        """
        function_name = test_case.get('name', 'test_function')
        detailed_steps = test_case.get('detailed_steps', [])

        # Store module name for use in step generation
        self.current_module = module

        # Add func_ prefix if not present (framework requirement)
        if not function_name.startswith('func_'):
            # Remove test_ prefix if present
            function_name = function_name.replace('test_', '')
            # Add func_ prefix
            function_name = 'func_' + function_name

        # Extract parameters from steps
        params = self._extract_parameters(detailed_steps)

        # Generate function signature
        signature = self._generate_signature(function_name, params)

        # Generate docstring
        docstring = self._generate_docstring(test_case, params)

        # Generate function body
        body = self._generate_body(detailed_steps, params)

        # Combine into complete function
        function_code = f"""{signature}
    \"\"\"
{docstring}
    \"\"\"
{body}
"""

        return function_code

    def _extract_parameters(self, detailed_steps: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """
        Extract parameters from detailed steps

        Args:
            detailed_steps: List of detailed steps

        Returns:
            List of parameter dictionaries
        """
        params = []

        for step in detailed_steps:
            action = step.get('action')

            if action == 'input':
                value = step.get('value', '')
                description = step.get('description', '').lower()

                # Determine parameter name
                if 'username' in description:
                    params.append({"name": "username", "default": "None", "type": "str"})
                elif 'email' in description:
                    params.append({"name": "email", "default": "None", "type": "str"})
                elif 'password' in description:
                    params.append({"name": "password", "default": "None", "type": "str"})
                elif 'name' in description:
                    params.append({"name": "name", "default": "None", "type": "str"})

        # Remove duplicates
        seen = set()
        unique_params = []
        for param in params:
            if param['name'] not in seen:
                seen.add(param['name'])
                unique_params.append(param)

        return unique_params

    def _generate_signature(self, function_name: str, params: List[Dict[str, str]]) -> str:
        """
        Generate function signature

        Args:
            function_name: Name of function
            params: List of parameters

        Returns:
            Function signature string
        """
        param_strs = ["self"]

        for param in params:
            param_str = f"{param['name']}"
            if param.get('default'):
                param_str += f"={param['default']}"
            param_strs.append(param_str)

        return f"def {function_name}({', '.join(param_strs)}):"

    def _generate_docstring(self, test_case: Dict[str, Any], params: List[Dict[str, str]]) -> str:
        """
        Generate function docstring

        Args:
            test_case: Test case dictionary
            params: List of parameters

        Returns:
            Docstring text
        """
        name = test_case.get('name', 'Function')
        steps = test_case.get('steps', [])

        # Create description
        description = f"Execute {name.replace('test_', '').replace('_', ' ')}"

        docstring = f"    {description}\n"

        if params:
            docstring += "\n    Args:\n"
            for param in params:
                docstring += f"        {param['name']} ({param.get('type', 'str')}): "
                docstring += f"{param['name'].title()} value (auto-generated if None)\n"

        docstring += "\n    Returns:\n"
        docstring += "        dict: Result data from operation\n"

        return docstring

    def _generate_body(self, detailed_steps: List[Dict[str, Any]], params: List[Dict[str, str]]) -> str:
        """
        Generate function body from detailed steps

        Args:
            detailed_steps: List of detailed steps
            params: List of parameters

        Returns:
            Function body code
        """
        body_lines = []

        # Generate test data if needed
        if params:
            body_lines.append("    # Generate test data if not provided")
            body_lines.append("    import time")
            body_lines.append("    timestamp = int(time.time())")
            body_lines.append("")

            for param in params:
                param_name = param['name']
                if param_name == 'username':
                    body_lines.append(f"    {param_name} = {param_name} or f'test_user_{{timestamp}}'")
                elif param_name == 'email':
                    body_lines.append(f"    {param_name} = {param_name} or f'test_{{timestamp}}@example.com'")
                elif param_name == 'password':
                    body_lines.append(f"    {param_name} = {param_name} or 'Test@1234'")
                else:
                    body_lines.append(f"    {param_name} = {param_name} or f'test_{param_name}_{{timestamp}}'")

            body_lines.append("")

        # Generate steps
        for step in detailed_steps:
            step_code = self._generate_step_code(step, params)
            if step_code:
                body_lines.append(f"    # {step.get('description', '')}")
                body_lines.extend([f"    {line}" if line else "" for line in step_code.split('\n')])
                body_lines.append("")

        # Add return statement
        if params:
            return_dict = "{" + ", ".join([f"'{p['name']}': {p['name']}" for p in params]) + "}"
            body_lines.append(f"    return {return_dict}")
        else:
            body_lines.append("    return {}")

        return '\n'.join(body_lines)

    def _generate_step_code(self, step: Dict[str, Any], params: List[Dict[str, str]]) -> str:
        """
        Generate code for a single step

        Args:
            step: Step dictionary
            params: Function parameters

        Returns:
            Python code for step
        """
        # Check if selector mapper is available for framework-compliant code
        if hasattr(self, 'selector_mapper') and self.selector_mapper:
            return self._generate_framework_step_code(step, params)
        else:
            return self._generate_generic_step_code(step, params)

    def _generate_framework_step_code(self, step: Dict[str, Any], params: List[Dict[str, str]]) -> str:
        """
        Generate code using framework components (DataButtonFor, Input, etc.)

        Args:
            step: Step dictionary
            params: Function parameters

        Returns:
            Python code using framework components
        """
        action = step.get('action')
        description = step.get('description', '')
        selector = step.get('selector', '')

        # Map action to component
        component_type, xpath_builder, config = self.selector_mapper.map_action_to_component(
            action, description
        )

        # Extract selector value from description or selector
        selector_value = self._extract_selector_from_description(description)

        code_lines = []

        if action == 'click':
            # Generate button component call with module context for XPath strategies
            component_code = self.selector_mapper.generate_component_method_call(
                'button',
                action,
                selector_value,
                test_data=None,
                module_name=getattr(self, 'current_module', None)
            )
            code_lines.append(component_code)

            # Add wait after click
            assertion = step.get('assertion_after')
            if assertion == 'modal_visible':
                code_lines.append('\nwaitUntilNot()')
            elif assertion == 'modal_closed':
                code_lines.append('\nwaitUntilNot()')
            else:
                code_lines.append('\nwaitUntilNot()')

        elif action == 'input':
            # Find matching parameter for test data
            test_data = None
            for param in params:
                if param['name'] in description.lower():
                    test_data = param['name']
                    break

            if not test_data:
                # Generate realistic test data based on field
                test_data = self.selector_mapper.generate_realistic_test_data(selector_value)

            # Generate input component call with module context for XPath strategies
            component_code = self.selector_mapper.generate_component_method_call(
                'input',
                action,
                selector_value,
                test_data=test_data,
                module_name=getattr(self, 'current_module', None)
            )
            code_lines.append(component_code)

        elif action == 'navigate':
            # Navigation typically involves clicking sidebar or menu items
            if 'sidebar' in description.lower():
                code_lines.append(f"# Navigate to {selector_value} module")
                code_lines.append(f"snb.func_data_sidebar_section(")
                code_lines.append(f"    dataSidebarSectionKeyValue='{selector_value}',")
                code_lines.append(f"    moduleName='{selector_value}',")
                code_lines.append(f"    sidebarHamburgerDataIcon='hyperpg-sidebar-hamburger',")
                code_lines.append(f"    byDefaultSideBarStateTesting=True,")
                code_lines.append(f"    subModuleList=False")
                code_lines.append(f")")
            else:
                code_lines.append(f"self.driver.get('{selector}')")
                code_lines.append("waitUntilNot()")

        elif action == 'assert':
            # Use XPath builder for assertions
            assertion = step.get('assertion_after', 'element_present')

            if 'header' in description.lower() or 'text' in description.lower():
                # NEW: Get XPath strategies and use directly
                strategies = self.selector_mapper._get_xpath_strategies(
                    getattr(self, 'current_module', None),
                    selector_value
                )

                if strategies and len(strategies) > 0:
                    # Use best strategy directly
                    best_strategy = strategies[0]
                    xpath_str = best_strategy.get('xpath', '')
                    score = best_strategy.get('robustness_score', 0)

                    code_lines.append(f"# Using graph-based XPath (Score: {score})")
                    code_lines.append(f"xpath = '{xpath_str}'")
                else:
                    # Fallback: Use direct XPath with data attribute
                    xpath_str = f"//*[@data-header-text='{selector_value}']"
                    code_lines.append(f"# Using data attribute XPath")
                    code_lines.append(f"xpath = '{xpath_str}'")

                code_lines.append("wait(10, xpath)")
                code_lines.append("scroll(xpath)")
                code_lines.append("assert find(xpath).is_displayed()")

            elif 'url' in description.lower():
                code_lines.append(f"assert self.driver.current_url == (os.environ['environUrl'] + '/{selector_value.lower()}')")

            else:
                # NEW: Get XPath strategies and use directly
                strategies = self.selector_mapper._get_xpath_strategies(
                    getattr(self, 'current_module', None),
                    selector_value
                )

                if strategies and len(strategies) > 0:
                    # Use best strategy directly
                    best_strategy = strategies[0]
                    xpath_str = best_strategy.get('xpath', '')
                    score = best_strategy.get('robustness_score', 0)

                    code_lines.append(f"# Using graph-based XPath (Score: {score})")
                    code_lines.append(f"xpath = '{xpath_str}'")
                else:
                    # Fallback to data attribute approach
                    code_lines.append(f"xpath = data_button_for('{selector_value}')")

                code_lines.append("assert find(xpath).is_displayed()")

        elif action == 'wait':
            code_lines.append("waitUntilNot()")

        return '\n'.join(code_lines)

    def _generate_generic_step_code(self, step: Dict[str, Any], params: List[Dict[str, str]]) -> str:
        """
        Generate generic code (fallback when selector mapper not available)

        Args:
            step: Step dictionary
            params: Function parameters

        Returns:
            Python code for step
        """
        action = step.get('action')
        selector = step.get('selector', '')
        description = step.get('description', '')

        code_lines = []

        if action == 'click':
            code_lines.append(f'self.click_element("{selector}")')

            # Add wait if needed
            assertion = step.get('assertion_after')
            if assertion == 'modal_visible':
                code_lines.append('self.wait_for_modal_visible()')
            elif assertion == 'modal_closed':
                code_lines.append('self.wait_for_modal_closed()')

        elif action == 'input':
            value = step.get('value', '')

            # Replace placeholders with variables
            for param in params:
                param_name = param['name']
                if param_name in description.lower():
                    code_lines.append(f'self.input_text("{selector}", {param_name})')
                    break
            else:
                # Use literal value
                if '{{timestamp}}' in value:
                    value = value.replace('{{timestamp}}', '{timestamp}')
                    code_lines.append(f'self.input_text("{selector}", f"{value}")')
                else:
                    code_lines.append(f'self.input_text("{selector}", "{value}")')

        elif action == 'navigate':
            code_lines.append(f'self.navigate_to("{selector}")')

        elif action == 'assert':
            assertion = step.get('assertion_after', 'element_present')

            if assertion == 'element_visible':
                code_lines.append(f'self.assert_element_visible("{selector}")')
            elif assertion == 'element_present':
                code_lines.append(f'self.assert_element_present("{selector}")')
            elif assertion == 'element_not_present':
                code_lines.append(f'self.assert_element_not_present("{selector}")')

        elif action == 'wait':
            code_lines.append(f'self.wait_for_element("{selector}")')

        return '\n'.join(code_lines)

    def _extract_selector_from_description(self, description: str) -> str:
        """
        Extract selector value from step description

        Args:
            description: Step description

        Returns:
            Extracted selector value
        """
        # Look for quoted text first
        match = re.search(r'"([^"]+)"', description)
        if match:
            return match.group(1)

        # Look for common keywords
        keywords = ['login', 'username', 'password', 'submit', 'save', 'cancel',
                   'dashboard', 'users', 'settings', 'profile', 'logout']

        description_lower = description.lower()
        for kw in keywords:
            if kw in description_lower:
                return kw

        # Extract from action-like patterns
        words = description.lower().split()
        if len(words) >= 2:
            # Look for "click X button" -> X
            # or "enter X field" -> X
            for i, word in enumerate(words):
                if word in ['button', 'field', 'input', 'dropdown', 'icon', 'link'] and i > 0:
                    return words[i-1]

        return 'element'

    def _process_feedback(self, feedback: Dict[str, Any]):
        """
        Process validation feedback to improve code generation

        Args:
            feedback: Validation feedback from Agent 9
        """
        page_issues = feedback.get('page_object_issues', [])

        if page_issues:
            self.log_progress(f"Addressing {len(page_issues)} issues from validation feedback:")
            for issue in page_issues[:3]:  # Log first 3 issues
                self.log_progress(f"  - {issue.get('rule_id')}: {issue.get('message')}")

        # Store feedback for reference during generation
        self.feedback = feedback
