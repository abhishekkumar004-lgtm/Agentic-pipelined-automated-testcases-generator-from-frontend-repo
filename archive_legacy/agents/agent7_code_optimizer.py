"""
Agent 7: Code Optimizer
Optimizes generated code using existing framework functions
Tightly coupled with frontend selectors and automation patterns
"""

import re
from typing import Dict, Any, List
from .base_agent import BaseAgent
from .selector_mapper import SelectorMapper
from storage import VectorStore


class CodeOptimizer(BaseAgent):
    """
    Optimizes generated Python code by:
    - Using actual frontend selectors
    - Mapping to real automation framework patterns
    - Replacing custom code with framework common functions
    - Adding proper imports
    - Organizing code according to framework patterns
    - Adding locator constants
    """

    def setup(self):
        """Initialize code optimizer"""
        self.automation_catalog = None
        self.frontend_catalog = None
        self.selector_mapper = None

        # Load catalogs for tight coupling
        try:
            vector_store = VectorStore(self.config)
            self.frontend_catalog = vector_store.get_frontend_catalog()
            if not self.frontend_catalog:
                self.log_progress("Frontend catalog not available", "warning")
        except Exception as e:
            self.log_progress(f"Could not load frontend catalog: {e}", "warning")

    def _execute_impl(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Optimize generated functions

        Args:
            input_data: Dict with functions, automation_catalog, and optional feedback

        Returns:
            Dict with optimized code
        """
        functions = input_data.get('functions', [])
        module = input_data.get('module', '')
        self.automation_catalog = input_data.get('automation_catalog', {})
        feedback = input_data.get('feedback', None)

        # Initialize selector mapper with both catalogs for tight coupling
        if self.frontend_catalog and self.automation_catalog:
            self.selector_mapper = SelectorMapper(self.frontend_catalog, self.automation_catalog)
            self.log_progress(f"Tight coupling enabled: Frontend & Automation catalogs loaded")
        else:
            self.log_progress(f"Tight coupling disabled: Using generic patterns", "warning")

        if feedback:
            self.log_progress(f"Re-optimizing code with feedback for module: {module}")
            self._process_feedback(feedback)
        else:
            self.log_progress(f"Optimizing code for module: {module}")

        # Extract all unique selectors
        locators = self._extract_locators(functions)

        # Optimize each function
        print("\n📄  Optimizing & Generating Page Object:", flush=True)
        optimized_functions = []
        for idx, func in enumerate(functions, 1):
            func_name = func.get('function_name', 'unknown')
            print(f"  [{idx}] Optimizing: {func_name}", flush=True)

            optimized_code = self._optimize_function(func)
            optimized_functions.append({
                **func,
                "optimized_code": optimized_code
            })

        # Generate complete page object class
        print(f"\n  ✓ Generating complete page object class...", flush=True)
        page_object_code = self._generate_page_object(module, optimized_functions, locators)

        # Print page object preview in real-time
        lines = page_object_code.split('\n')
        print("  " + "─" * 60, flush=True)
        for line in lines[:25]:
            print(f"  {line}", flush=True)
        if len(lines) > 25:
            print(f"  ... and {len(lines) - 25} more lines", flush=True)
        print("  " + "─" * 60, flush=True)

        result = {
            "module": module,
            "functions": optimized_functions,
            "page_object_code": page_object_code,
            "locators": locators,
            "imports": self._generate_imports()
        }

        self.log_progress(f"✓ Optimization complete: {len(optimized_functions)} functions optimized")

        return result

    def _extract_locators(self, functions: List[Dict[str, Any]]) -> Dict[str, str]:
        """
        Extract all unique XPath locators from functions

        Args:
            functions: List of function dictionaries

        Returns:
            Dict of locator constants
        """
        locators = {}

        for func in functions:
            code = func.get('code', '')

            # Find all XPath strings
            xpath_pattern = r'"(//[^"]+)"'
            xpaths = re.findall(xpath_pattern, code)

            for xpath in xpaths:
                # Generate constant name from xpath
                const_name = self._generate_locator_name(xpath)
                locators[const_name] = xpath

        return locators

    def _generate_locator_name(self, xpath: str) -> str:
        """
        Generate constant name from XPath

        Args:
            xpath: XPath string

        Returns:
            Constant name
        """
        # Extract meaningful parts
        if 'button' in xpath.lower():
            if 'Create' in xpath:
                return 'CREATE_BUTTON'
            elif 'Submit' in xpath or 'submit' in xpath:
                return 'SUBMIT_BUTTON'
            elif 'Delete' in xpath:
                return 'DELETE_BUTTON'
            elif 'Edit' in xpath:
                return 'EDIT_BUTTON'
            else:
                return 'BUTTON'

        elif 'input' in xpath.lower():
            if 'username' in xpath.lower():
                return 'USERNAME_INPUT'
            elif 'password' in xpath.lower():
                return 'PASSWORD_INPUT'
            elif 'email' in xpath.lower():
                return 'EMAIL_INPUT'
            elif 'filter' in xpath.lower() or 'search' in xpath.lower():
                return 'FILTER_INPUT'
            else:
                return 'INPUT_FIELD'

        elif '@href' in xpath:
            if 'users' in xpath.lower():
                return 'USERS_MENU'
            else:
                return 'MENU_LINK'

        elif 'modal' in xpath.lower():
            return 'MODAL'

        elif 'table' in xpath.lower():
            return 'TABLE'

        else:
            return 'ELEMENT'

    def _optimize_function(self, func: Dict[str, Any]) -> str:
        """
        Optimize a single function using framework functions

        Args:
            func: Function dictionary

        Returns:
            Optimized function code
        """
        code = func.get('code', '')

        # Replace method calls with common function calls
        replacements = self._get_method_replacements()

        for old_pattern, new_pattern in replacements.items():
            code = re.sub(old_pattern, new_pattern, code)

        # Replace XPath strings with constants
        code = self._replace_with_constants(code)

        return code

    def _get_method_replacements(self) -> Dict[str, str]:
        """
        Get method replacement patterns

        Returns:
            Dict of regex patterns to replacements
        """
        replacements = {}

        # Check if common functions exist in catalog
        common_functions = self.automation_catalog.get('common_functions', {})

        if 'click' in common_functions or 'click_element' in common_functions:
            # Replace self.click_element with common function
            replacements[r'self\.click_element'] = 'click'

        if 'input_text' in common_functions:
            replacements[r'self\.input_text'] = 'input_text'

        if 'assert_element_present' in common_functions:
            replacements[r'self\.assert_element_present'] = 'assert_element_present'

        if 'wait_for_element' in common_functions:
            replacements[r'self\.wait_for_element'] = 'wait_for_element'

        # Keep self reference for methods not in common
        if not replacements:
            # No common functions found, keep as methods
            pass

        return replacements

    def _replace_with_constants(self, code: str) -> str:
        """
        Replace XPath strings with constant references

        Args:
            code: Function code

        Returns:
            Code with constants
        """
        # Find all XPath strings
        xpath_pattern = r'"(//[^"]+)"'

        def replace_xpath(match):
            xpath = match.group(1)
            const_name = self._generate_locator_name(xpath)
            return f'self.{const_name}'

        code = re.sub(xpath_pattern, replace_xpath, code)

        return code

    def _generate_page_object(
        self,
        module: str,
        functions: List[Dict[str, Any]],
        locators: Dict[str, str]
    ) -> str:
        """
        Generate complete page object class

        Args:
            module: Module name
            functions: List of optimized functions
            locators: Dictionary of locators

        Returns:
            Complete page object code
        """
        class_name = f"{self._to_pascal_case(module)}Page"

        # Imports
        imports = self._generate_imports()

        # Check for feedback to use correct class structure
        use_framework_pattern = self.selector_mapper is not None
        if hasattr(self, 'feedback') and self.feedback:
            page_issues = self.feedback.get('page_object_issues', [])
            if any('CLASS_001' in str(issue) for issue in page_issues):
                use_framework_pattern = True

        # Class definition - with or without BasePage inheritance
        if use_framework_pattern:
            class_def = f"\n\nclass {class_name}():"
            class_doc = f'    """Page object for {module} module"""\n'
            class_doc += f'    logger = LogGen.loggen()\n'

            # Add required methods
            init_method = f'''
    def __init__(self, driver, wait):
        """Initialize page object"""
        self.driver = driver
        self.wait = wait
        self.common_function()

    def common_function(self):
        """Initialize common variables"""
        global find, clk, scroll, wait, attr, inp, btn, waitUntilNot
        cf = CommonFunction(self.driver, self.wait)
        find = cf.find_element
        clk = cf.click_argument
        scroll = cf.scroll
        wait = cf.web_driver_wait
        waitUntilNot = cf.wait_until_not_loading
        attr = cf.get_attribute
        inp = Input(self.driver, self.wait)
        btn = DataButtonFor(self.driver, self.wait)
'''
        else:
            class_def = f"\n\nclass {class_name}(BasePage):"
            class_doc = f'    """Page object for {module} module"""'
            init_method = ""

        # Locators (only if not using framework pattern)
        if not use_framework_pattern:
            locators_section = "\n    # Locators\n"
            for const_name, xpath in locators.items():
                locators_section += f'    {const_name} = "{xpath}"\n'
        else:
            locators_section = ""

        # Methods
        methods_section = "\n"
        for func in functions:
            optimized_code = func.get('optimized_code', func.get('code', ''))
            # Ensure proper indentation and inside class
            if optimized_code and not optimized_code.startswith('    def '):
                # Fix functions outside class - add indentation
                lines = optimized_code.split('\n')
                indented_lines = []
                for line in lines:
                    if line.startswith('def '):
                        # Add proper indentation
                        indented_lines.append('    ' + line)
                    elif line:
                        indented_lines.append('    ' + line)
                    else:
                        indented_lines.append(line)
                optimized_code = '\n'.join(indented_lines)

            methods_section += "\n" + optimized_code + "\n"

        # Combine all parts
        page_object = f"""{imports}

{class_def}
{class_doc}
{init_method}
{locators_section}
{methods_section}
"""

        return page_object

    def _generate_imports(self) -> str:
        """
        Generate import statements using framework pattern

        Returns:
            Import statements as string
        """
        imports = []

        # Check for feedback - use framework import if required
        if hasattr(self, 'feedback') and self.feedback:
            page_issues = self.feedback.get('page_object_issues', [])
            if any('IMPORT_001' in str(issue) for issue in page_issues):
                # Use framework pattern import
                return "from src.source.imports import *"

        # Default to framework import for tight coupling
        if self.selector_mapper:
            return "from src.source.imports import *"

        # Fallback to old pattern
        imports.append("from pages.base_page import BasePage")

        # Common function imports if they exist
        common_functions = self.automation_catalog.get('common_functions', {})

        if common_functions:
            # Group imports by module
            import_groups = {}

            for func_name, func_info in common_functions.items():
                module_path = func_info.get('module', '')
                if module_path:
                    if module_path not in import_groups:
                        import_groups[module_path] = []
                    import_groups[module_path].append(func_name)

            # Generate import statements
            for module_path, func_names in import_groups.items():
                if func_names:
                    imports.append(f"from {module_path} import {', '.join(func_names)}")

        # XPath builders
        xpath_builders = self.automation_catalog.get('xpath_builders', {})
        if xpath_builders:
            xpath_funcs = list(xpath_builders.keys())[:5]  # Limit to common ones
            if xpath_funcs:
                imports.append("from common.xpath import " + ", ".join(xpath_funcs))

        # Standard imports
        imports.append("import time")

        return '\n'.join(imports)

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
        Process validation feedback to improve code optimization

        Args:
            feedback: Validation feedback from Agent 9
        """
        page_issues = feedback.get('page_object_issues', [])

        if page_issues:
            self.log_progress(f"Addressing {len(page_issues)} optimization issues from feedback:")
            for issue in page_issues[:3]:  # Log first 3 issues
                self.log_progress(f"  - {issue.get('rule_id')}: {issue.get('message')}")

        # Store feedback for reference during optimization
        self.feedback = feedback
