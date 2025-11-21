"""
Agent 8: Test File Generator
Creates test files that properly call page object functions
"""

import re
from typing import Dict, Any, List
from .base_agent import BaseAgent


class TestFileGenerator(BaseAgent):
    """
    Generates test files with:
    - Proper test class structure
    - Fixture setup
    - Test methods calling page objects
    - Dependency handling
    """

    def setup(self):
        """Initialize test file generator"""
        self.framework = self.config.get('repositories', {}).get('automation', {}).get('framework', 'pytest')

    def _execute_impl(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate test file

        Args:
            input_data: Dict with test cases, page object info, and optional feedback

        Returns:
            Dict with generated test file code
        """
        module = input_data.get('module', '')
        test_cases = input_data.get('test_cases', [])
        page_object_code = input_data.get('page_object_code', '')
        feedback = input_data.get('feedback', None)

        # Store module name for use in other methods
        self.module = module

        if feedback:
            self.log_progress(f"Regenerating test file with feedback for module: {module}")
            self._process_feedback(feedback)
        else:
            self.log_progress(f"Generating test file for module: {module}")

        # Real-time output: Starting test file generation
        print(f"\n🧪 Generating Test File:", flush=True)
        print(f"  Module: {module}", flush=True)
        print(f"  Test cases: {len(test_cases)}", flush=True)

        # Generate test file
        test_file_code = self._generate_test_file(module, test_cases)

        # Real-time output: Display test file preview
        lines = test_file_code.split('\n')
        print(f"\n  ✓ Generated test file with {len(test_cases)} test methods", flush=True)
        print("  " + "─" * 60, flush=True)
        print("  Preview:", flush=True)
        for line in lines[:30]:
            print(f"  {line}", flush=True)
        if len(lines) > 30:
            print(f"  ... and {len(lines) - 30} more lines", flush=True)
        print("  " + "─" * 60, flush=True)

        result = {
            "module": module,
            "test_file_code": test_file_code,
            "test_file_name": f"test_{self._to_snake_case(module)}.py",
            "page_object_file_name": f"{self._to_snake_case(module)}_page.py",
            "page_object_code": page_object_code,
            "total_tests": len(test_cases)
        }

        self.log_progress(f"Generated test file with {len(test_cases)} test methods")

        return result

    def _generate_test_file(self, module: str, test_cases: List[Dict[str, Any]]) -> str:
        """
        Generate complete test file

        Args:
            module: Module name
            test_cases: List of test cases

        Returns:
            Complete test file code
        """
        class_name = f"Test{self._to_pascal_case(module)}"
        page_class_name = f"{self._to_pascal_case(module)}Page"

        # Check for feedback to use framework pattern
        use_framework_pattern = False
        if hasattr(self, 'feedback') and self.feedback:
            test_issues = self.feedback.get('test_file_issues', [])
            if any('TEST_001' in str(issue) or 'TEST_002' in str(issue) for issue in test_issues):
                use_framework_pattern = True

        # Imports
        imports = self._generate_test_imports(module, page_class_name, use_framework_pattern)

        # Class definition with decorator if using framework pattern
        if use_framework_pattern:
            class_def = f"@pytest.mark.usefixtures(\"setup\")\nclass {class_name}():"
            class_doc = f'    """Test suite for {module} module"""\n'
            class_doc += '    logger = LogGen.loggen()'
            fixture = ""  # No fixture needed with usefixtures
        else:
            class_def = f"\n\nclass {class_name}:"
            class_doc = f'    """Test suite for {module} module"""'
            fixture = self._generate_fixture(page_class_name)

        # Test methods
        test_methods = ""
        for i, tc in enumerate(test_cases, 1):
            test_method = self._generate_test_method(tc, use_framework_pattern, i)
            test_methods += "\n" + test_method + "\n"

        # Combine
        test_file = f"""{imports}

{class_def}
{class_doc}

{fixture}
{test_methods}
"""

        return test_file

    def _generate_test_imports(self, module: str, page_class_name: str, use_framework_pattern: bool = False) -> str:
        """
        Generate import statements for test file

        Args:
            module: Module name
            page_class_name: Page object class name
            use_framework_pattern: Whether to use framework pattern

        Returns:
            Import statements
        """
        imports = []

        if self.framework == 'pytest':
            imports.append("import pytest")

        # Add LogGen import for framework pattern
        if use_framework_pattern:
            imports.append("from src.configfiles.customLogger import LogGen")

        # Page object import
        module_snake = self._to_snake_case(module)
        if use_framework_pattern:
            # Use actual framework path
            imports.append(f"from src.pages.dashboard.{module_snake}_page import {page_class_name}")
        else:
            imports.append(f"from pages.{module_snake}_page import {page_class_name}")

        # Other common imports (only if not using framework pattern)
        if not use_framework_pattern:
            imports.append("from pages.auth_page import AuthPage")
            imports.append("from common.test_data import get_test_credentials")

        return '\n'.join(imports)

    def _generate_fixture(self, page_class_name: str) -> str:
        """
        Generate pytest fixture or setup method

        Args:
            page_class_name: Page object class name

        Returns:
            Fixture code
        """
        if self.framework == 'pytest':
            fixture = f"""    @pytest.fixture(autouse=True)
    def setup(self, driver):
        \"\"\"Setup for each test\"\"\"
        self.driver = driver
        self.auth_page = AuthPage(driver)
        self.page = {page_class_name}(driver)
"""
        else:
            fixture = f"""    def setUp(self):
        \"\"\"Setup for each test\"\"\"
        self.auth_page = AuthPage(self.driver)
        self.page = {page_class_name}(self.driver)
"""

        return fixture

    def _generate_test_method(self, test_case: Dict[str, Any], use_framework_pattern: bool = False, test_number: int = 1) -> str:
        """
        Generate single test method

        Args:
            test_case: Test case dictionary
            use_framework_pattern: Whether to use framework pattern
            test_number: Test number for unique IDs

        Returns:
            Test method code
        """
        tc_id = test_case.get('id', 'TC000')
        name = test_case.get('name', 'test_function')
        dependencies = test_case.get('dependencies', [])
        calls = test_case.get('calls', [])
        description = test_case.get('description', '')

        # Generate decorators for framework pattern
        decorators = []
        if use_framework_pattern:
            decorators.append("    @pytest.mark.dependency()")
            decorators.append("    @pytest.mark.high_priority")

        # Generate method signature
        method_def = f"    def {name}(self):"

        # Generate docstring
        docstring = f'        """{tc_id}: {self._generate_test_description(name)}"""'

        # Generate method body
        body = []

        # Add logger statement for framework pattern
        if use_framework_pattern:
            test_coverage = self._generate_test_coverage_description(test_case)
            body.append(f'        self.logger.info("**** Test Coverage : {test_coverage} ****")')
            body.append("")

        # Add global variable declarations for framework pattern
        if use_framework_pattern:
            body.append("        global pageObj")
            body.append("")

        # Page object initialization for framework pattern
        if use_framework_pattern and not calls:
            page_class = f"{self._to_pascal_case(self.module)}Page"
            body.append(f"        pageObj = {page_class}(self.driver, self.wait)")
            body.append("")

        # Handle dependencies
        if dependencies:
            body.append("        # Prerequisites")
            for dep_id in dependencies:
                dep_name = self._find_test_name_by_id(test_case, dep_id)
                if dep_name and 'login' in dep_name:
                    body.append("        self.test_user_login()")

        # Handle calls (for complete flow tests)
        if calls:
            body.append("        # Execute complete flow")
            for call_id in calls:
                call_name = self._find_test_name_by_id(test_case, call_id)
                if call_name:
                    body.append(f"        self.{call_name}()")
        else:
            # Regular test - call page object methods
            body.append(self._generate_test_body(test_case, use_framework_pattern))

        # Combine decorators and method
        decorators_str = '\n'.join(decorators) if decorators else ""
        if decorators_str:
            method_code = f"""{decorators_str}
{method_def}
{docstring}
{chr(10).join(body)}
"""
        else:
            method_code = f"""{method_def}
{docstring}
{chr(10).join(body)}
"""

        return method_code

    def _generate_test_body(self, test_case: Dict[str, Any], use_framework_pattern: bool = False) -> str:
        """
        Generate test method body

        Args:
            test_case: Test case dictionary
            use_framework_pattern: Whether to use framework pattern

        Returns:
            Test body code
        """
        name = test_case.get('name', '')
        body_lines = []

        # For framework pattern, call page object methods directly
        if use_framework_pattern:
            # Call the page object function (with func_ prefix)
            func_name = name.replace('test_', 'func_')
            body_lines.append(f"        pageObj.{func_name}()")
        else:
            # Determine what page methods to call based on test name
            if 'login' in name:
                body_lines.append("        credentials = get_test_credentials()")
                body_lines.append("        self.auth_page.login(credentials['username'], credentials['password'])")
                body_lines.append("        self.auth_page.verify_login_successful()")

            elif 'create' in name:
                body_lines.append("        data = self.page.create()")
                body_lines.append("        self.created_data = data")

            elif 'edit' in name or 'update' in name:
                body_lines.append("        if not hasattr(self, 'created_data'):")
                body_lines.append("            self.test_create()")
                body_lines.append("        updated = self.page.edit(self.created_data)")
                body_lines.append("        self.page.verify_updated(updated)")

            elif 'delete' in name:
                body_lines.append("        if not hasattr(self, 'created_data'):")
                body_lines.append("            self.test_create()")
                body_lines.append("        self.page.delete(self.created_data)")
                body_lines.append("        self.page.refresh_page()")
                body_lines.append("        self.page.verify_deleted(self.created_data)")

            elif 'filter' in name or 'search' in name:
                body_lines.append("        if not hasattr(self, 'created_data'):")
                body_lines.append("            self.test_create()")
                body_lines.append("        self.page.filter(self.created_data)")
                body_lines.append("        self.page.verify_filter_results(self.created_data)")

            else:
                # Generic test
                body_lines.append(f"        # Call page object method for {name}")
                body_lines.append(f"        self.page.{name}()")

        return '\n'.join(body_lines)

    def _generate_test_coverage_description(self, test_case: Dict[str, Any]) -> str:
        """
        Generate detailed test coverage description for logger

        Args:
            test_case: Test case dictionary

        Returns:
            Test coverage description
        """
        description = test_case.get('description', '')
        name = test_case.get('name', '')

        if description:
            return description

        # Generate from test name
        readable_name = name.replace('test_', '').replace('func_', '').replace('_', ' ').title()
        return f"Validate {readable_name}"

    def _generate_test_description(self, test_name: str) -> str:
        """
        Generate test description from test name

        Args:
            test_name: Test method name

        Returns:
            Human-readable description
        """
        # Remove test_ prefix and convert to title case
        description = test_name.replace('test_', '').replace('_', ' ').title()
        return f"Verify {description}"

    def _find_test_name_by_id(self, test_case: Dict[str, Any], test_id: str) -> str:
        """
        Find test name by ID (placeholder - needs full context)

        Args:
            test_case: Current test case
            test_id: ID to find

        Returns:
            Test name or None
        """
        # This is a simplified version - in real implementation,
        # would look up from full test cases list
        if 'login' in test_id.lower():
            return 'test_user_login'
        elif 'create' in test_id.lower():
            return 'test_create'
        return None

    def _to_snake_case(self, text: str) -> str:
        """
        Convert text to snake_case

        Args:
            text: Input text

        Returns:
            snake_case string
        """
        # Insert underscore before capitals
        text = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text)
        text = re.sub('([a-z0-9])([A-Z])', r'\1_\2', text)
        return text.lower()

    def _to_pascal_case(self, text: str) -> str:
        """
        Convert text to PascalCase

        Args:
            text: Input text

        Returns:
            PascalCase string
        """
        words = re.split(r'[_\s-]+', text)
        return ''.join(word.capitalize() for word in words)

    def _process_feedback(self, feedback: Dict[str, Any]):
        """
        Process validation feedback to improve test file generation

        Args:
            feedback: Validation feedback from Agent 9
        """
        test_issues = feedback.get('test_file_issues', [])

        if test_issues:
            self.log_progress(f"Addressing {len(test_issues)} test file issues from feedback:")
            for issue in test_issues[:3]:  # Log first 3 issues
                self.log_progress(f"  - {issue.get('rule_id')}: {issue.get('message')}")

        # Store feedback for reference during generation
        self.feedback = feedback
