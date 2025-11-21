"""
Agent 9: Code Validator & Feedback Provider
Validates generated code against automation framework patterns and provides feedback
"""

import re
import ast
from typing import Dict, Any, List, Tuple
from .base_agent import BaseAgent


class CodeValidator(BaseAgent):
    """
    Validates generated code against the automation framework:
    - Checks class structure
    - Validates method naming
    - Verifies component usage
    - Ensures proper imports
    - Provides detailed feedback for corrections
    """

    def setup(self):
        """Initialize code validator"""
        self.validation_rules = self._load_validation_rules()
        self.framework_patterns = self._load_framework_patterns()

    def _execute_impl(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate generated code

        Args:
            input_data: Dict with 'page_object_code' and 'test_file_code'

        Returns:
            Dict with validation results and feedback
        """
        page_code = input_data.get('page_object_code', '')
        test_code = input_data.get('test_file_code', '')
        module = input_data.get('module', '')

        self.log_progress(f"Validating code for module: {module}")

        # Validate page object
        page_validation = self._validate_page_object(page_code)

        # Validate test file
        test_validation = self._validate_test_file(test_code)

        # Calculate scores
        page_score = self._calculate_score(page_validation)
        test_score = self._calculate_score(test_validation)
        overall_score = (page_score + test_score) // 2

        total_issues = len(page_validation['errors']) + len(test_validation['errors'])
        total_warnings = len(page_validation['warnings']) + len(test_validation['warnings'])

        is_valid = overall_score >= 85  # Use threshold from config

        # Combine errors and warnings into issues format
        page_issues = [{'rule_id': e['rule'], 'message': e['message'], 'fix': e.get('fix', '')}
                      for e in page_validation['errors'] + page_validation['warnings']]
        test_issues = [{'rule_id': e['rule'], 'message': e['message'], 'fix': e.get('fix', '')}
                      for e in test_validation['errors'] + test_validation['warnings']]

        result = {
            "module": module,
            "is_valid": is_valid,
            "overall_score": overall_score,
            "page_object_score": page_score,
            "test_file_score": test_score,
            "page_object_issues": page_issues,
            "test_file_issues": test_issues,
            "page_object_validation": page_validation,
            "test_file_validation": test_validation,
            "total_errors": total_issues,
            "total_warnings": total_warnings,
            "needs_regeneration": not is_valid,
            "page_object_feedback": self._generate_page_feedback(page_validation),
            "test_file_feedback": self._generate_test_feedback(test_validation)
        }

        if is_valid:
            self.log_progress(f"✓ Code validation passed ({total_warnings} warnings)")
        else:
            self.log_progress(f"✗ Code validation failed: {total_issues} errors, {total_warnings} warnings", "warning")

        return result

    def _validate_page_object(self, code: str) -> Dict[str, Any]:
        """
        Validate page object code

        Args:
            code: Page object code

        Returns:
            Validation results
        """
        errors = []
        warnings = []
        suggestions = []

        # Rule 1: Must import from src.source.imports
        if 'from src.source.imports import *' not in code:
            errors.append({
                "rule": "IMPORT_001",
                "message": "Missing required import: 'from src.source.imports import *'",
                "line": 1,
                "fix": "Add 'from src.source.imports import *' at the top of the file"
            })

        # Rule 2: Class must not inherit from BasePage
        if re.search(r'class\s+\w+\(BasePage\)', code):
            errors.append({
                "rule": "CLASS_001",
                "message": "Class should not inherit from BasePage",
                "fix": "Change class definition to: class ModuleName():"
            })

        # Rule 3: Must have __init__ method
        if 'def __init__(self, driver, wait):' not in code:
            errors.append({
                "rule": "CLASS_002",
                "message": "Missing required __init__(self, driver, wait) method",
                "fix": "Add __init__ method that accepts driver and wait parameters"
            })

        # Rule 4: Must have common_function method
        if 'def common_function(self):' not in code:
            errors.append({
                "rule": "CLASS_003",
                "message": "Missing required common_function() method",
                "fix": "Add common_function() method to initialize common variables"
            })

        # Rule 5: Must have logger
        if 'logger = LogGen.loggen()' not in code:
            errors.append({
                "rule": "CLASS_004",
                "message": "Missing logger initialization",
                "fix": "Add 'logger = LogGen.loggen()' as class variable"
            })

        # Rule 6: Functions must be inside class
        if re.search(r'^def\s+\w+\(', code, re.MULTILINE):
            # Check if there are functions outside class
            lines = code.split('\n')
            in_class = False
            for i, line in enumerate(lines):
                if re.match(r'^class\s+\w+', line):
                    in_class = True
                elif line and not line[0].isspace() and line[0] != '#':
                    if re.match(r'^def\s+\w+\(', line):
                        errors.append({
                            "rule": "FUNC_001",
                            "message": f"Function defined outside class at line {i+1}",
                            "line": i+1,
                            "fix": "Move function inside the class and indent properly"
                        })

        # Rule 7: Method names should start with func_
        method_pattern = r'def\s+(\w+)\(self'
        methods = re.findall(method_pattern, code)
        for method in methods:
            if method not in ['__init__', 'common_function'] and not method.startswith('func_'):
                warnings.append({
                    "rule": "FUNC_002",
                    "message": f"Method '{method}' should start with 'func_' prefix",
                    "fix": f"Rename to 'func_{method}'"
                })

        # Rule 8: Should use component methods
        if 'self.click_element' in code or 'self.input_text' in code:
            errors.append({
                "rule": "COMP_001",
                "message": "Using wrong methods. Should use component methods like btn.func_data_button_for()",
                "fix": "Replace self.click_element with btn.func_data_button_for() and self.input_text with inp.func_data_input_name()"
            })

        # Rule 9: Should not have hardcoded locators as class variables
        if re.search(r'^\s+[A-Z_]+\s*=\s*["\']', code, re.MULTILINE):
            warnings.append({
                "rule": "LOCATOR_001",
                "message": "Found hardcoded locators. Should use XPath builder functions instead",
                "fix": "Use XPath builders like data_button_for(), data_input_name() from src.source.xpath_builder"
            })

        # Rule 10: Check for proper global variables in common_function
        if 'global find, clk' in code:
            # Good!
            pass
        elif 'def common_function' in code:
            warnings.append({
                "rule": "GLOBAL_001",
                "message": "common_function should declare global variables",
                "fix": "Add 'global find, clk, scroll, wait, attr, inp, btn' in common_function"
            })

        return {
            "errors": errors,
            "warnings": warnings,
            "suggestions": suggestions
        }

    def _validate_test_file(self, code: str) -> Dict[str, Any]:
        """
        Validate test file code

        Args:
            code: Test file code

        Returns:
            Validation results
        """
        errors = []
        warnings = []
        suggestions = []

        # Rule 1: Must have @pytest.mark.usefixtures("setup")
        if '@pytest.mark.usefixtures("setup")' not in code:
            errors.append({
                "rule": "TEST_001",
                "message": "Missing @pytest.mark.usefixtures(\"setup\") decorator on test class",
                "fix": "Add @pytest.mark.usefixtures(\"setup\") before class definition"
            })

        # Rule 2: Must import LogGen
        if 'from src.configfiles.customLogger import LogGen' not in code:
            errors.append({
                "rule": "TEST_002",
                "message": "Missing LogGen import",
                "fix": "Add 'from src.configfiles.customLogger import LogGen'"
            })

        # Rule 3: Must have logger
        if 'logger = LogGen.loggen()' not in code:
            errors.append({
                "rule": "TEST_003",
                "message": "Missing logger initialization in test class",
                "fix": "Add 'logger = LogGen.loggen()' as class variable"
            })

        # Rule 4: Should not have @pytest.fixture
        if '@pytest.fixture' in code:
            errors.append({
                "rule": "TEST_004",
                "message": "Should not define fixtures. Use @pytest.mark.usefixtures instead",
                "fix": "Remove @pytest.fixture and use @pytest.mark.usefixtures(\"setup\")"
            })

        # Rule 5: Test methods should use self.driver and self.wait
        if 'def test_' in code:
            if 'self.driver' not in code or 'self.wait' not in code:
                warnings.append({
                    "rule": "TEST_005",
                    "message": "Test methods should access self.driver and self.wait from fixture",
                    "fix": "Page objects should be instantiated with self.driver and self.wait"
                })

        # Rule 6: Should use global pageObj pattern
        if 'def test_' in code and 'global pageObj' not in code:
            warnings.append({
                "rule": "TEST_006",
                "message": "Should use 'global pageObj' pattern for page object instantiation",
                "fix": "Add 'global pageObj' before creating page object instance"
            })

        # Rule 7: Should have logger.info statements
        test_methods = re.findall(r'def (test_\w+)', code)
        if test_methods and 'self.logger.info' not in code:
            suggestions.append({
                "rule": "TEST_007",
                "message": "Consider adding logger.info statements for test coverage documentation",
                "fix": "Add self.logger.info('**** Test Coverage: ... ****') in test methods"
            })

        # Rule 8: Should use @pytest.mark.dependency() and @pytest.mark.high_priority
        if 'def test_' in code:
            if '@pytest.mark.dependency()' not in code:
                warnings.append({
                    "rule": "TEST_008",
                    "message": "Test methods should have @pytest.mark.dependency() decorator",
                    "fix": "Add @pytest.mark.dependency() before test methods"
                })
            if '@pytest.mark.high_priority' not in code:
                suggestions.append({
                    "rule": "TEST_009",
                    "message": "Consider adding @pytest.mark.high_priority for important tests",
                    "fix": "Add @pytest.mark.high_priority before test methods"
                })

        return {
            "errors": errors,
            "warnings": warnings,
            "suggestions": suggestions
        }

    def _calculate_score(self, validation: Dict[str, Any]) -> int:
        """
        Calculate validation score (0-100)

        Args:
            validation: Validation dict with errors and warnings

        Returns:
            Score from 0-100
        """
        errors = validation.get('errors', [])
        warnings = validation.get('warnings', [])
        error_penalty = len(errors) * 10
        warning_penalty = len(warnings) * 5
        score = max(0, 100 - error_penalty - warning_penalty)
        return score

    def _generate_feedback(self, page_val: Dict, test_val: Dict) -> str:
        """
        Generate comprehensive feedback for regeneration

        Args:
            page_val: Page object validation results
            test_val: Test file validation results

        Returns:
            Feedback text for LLM to use in regeneration
        """
        feedback_parts = []

        feedback_parts.append("# Code Validation Feedback\n")

        # Page Object Feedback
        if page_val['errors']:
            feedback_parts.append("## Page Object - Critical Issues:\n")
            for error in page_val['errors']:
                feedback_parts.append(f"- **{error['rule']}**: {error['message']}")
                feedback_parts.append(f"  FIX: {error['fix']}\n")

        if page_val['warnings']:
            feedback_parts.append("\n## Page Object - Warnings:\n")
            for warning in page_val['warnings']:
                feedback_parts.append(f"- {warning['message']}")
                feedback_parts.append(f"  Suggestion: {warning['fix']}\n")

        # Test File Feedback
        if test_val['errors']:
            feedback_parts.append("\n## Test File - Critical Issues:\n")
            for error in test_val['errors']:
                feedback_parts.append(f"- **{error['rule']}**: {error['message']}")
                feedback_parts.append(f"  FIX: {error['fix']}\n")

        if test_val['warnings']:
            feedback_parts.append("\n## Test File - Warnings:\n")
            for warning in test_val['warnings']:
                feedback_parts.append(f"- {warning['message']}")
                feedback_parts.append(f"  Suggestion: {warning['fix']}\n")

        # Scores
        feedback_parts.append(f"\n## Validation Scores:")
        feedback_parts.append(f"- Page Object: {self._calculate_score(page_val)}/100")
        feedback_parts.append(f"- Test File: {self._calculate_score(test_val)}/100")

        return '\n'.join(feedback_parts)

    def _generate_page_feedback(self, page_val: Dict[str, Any]) -> str:
        """
        Generate page object specific feedback

        Args:
            page_val: Page validation results

        Returns:
            Feedback text for page object
        """
        feedback_parts = []

        if page_val['errors']:
            feedback_parts.append("Page Object Critical Issues:")
            for error in page_val['errors']:
                feedback_parts.append(f"  - {error['rule']}: {error['message']}")
                feedback_parts.append(f"    FIX: {error['fix']}")

        if page_val['warnings']:
            feedback_parts.append("\nPage Object Warnings:")
            for warning in page_val['warnings']:
                feedback_parts.append(f"  - {warning['message']}")

        return '\n'.join(feedback_parts) if feedback_parts else "No page object issues found"

    def _generate_test_feedback(self, test_val: Dict[str, Any]) -> str:
        """
        Generate test file specific feedback

        Args:
            test_val: Test validation results

        Returns:
            Feedback text for test file
        """
        feedback_parts = []

        if test_val['errors']:
            feedback_parts.append("Test File Critical Issues:")
            for error in test_val['errors']:
                feedback_parts.append(f"  - {error['rule']}: {error['message']}")
                feedback_parts.append(f"    FIX: {error['fix']}")

        if test_val['warnings']:
            feedback_parts.append("\nTest File Warnings:")
            for warning in test_val['warnings']:
                feedback_parts.append(f"  - {warning['message']}")

        return '\n'.join(feedback_parts) if feedback_parts else "No test file issues found"

    def _load_validation_rules(self) -> Dict[str, Any]:
        """Load validation rules"""
        return {
            "required_imports": [
                "from src.source.imports import *"
            ],
            "required_methods": [
                "__init__",
                "common_function"
            ],
            "method_prefix": "func_",
            "forbidden_patterns": [
                r'self\.click_element',
                r'self\.input_text',
                r'class\s+\w+\(BasePage\)'
            ]
        }

    def _load_framework_patterns(self) -> Dict[str, str]:
        """Load framework patterns"""
        return {
            "page_object_template": """from src.source.imports import *

class {ClassName}():
    logger = LogGen.loggen()

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
        self.common_function()

    def common_function(self):
        global find, clk, scroll, wait, attr, inp, btn
        cf = CommonFunction(self.driver, self.wait)
        find = cf.find_element
        clk = cf.click_argument
        scroll = cf.scroll
        wait = cf.web_driver_wait
        attr = cf.get_attribute
        inp = Input(self.driver, self.wait)
        btn = DataButtonFor(self.driver, self.wait)
""",
            "test_template": """import pytest
from src.configfiles.customLogger import LogGen
from src.pages.{dashboard}.{module}_page import {ClassName}

@pytest.mark.usefixtures("setup")
class Test{ClassName}():
    logger = LogGen.loggen()

    @pytest.mark.dependency()
    @pytest.mark.high_priority
    def test_{operation}(self):
        self.logger.info("**** Test Coverage: ... ****")
        global pageObj
        pageObj = {ClassName}(self.driver, self.wait)
        pageObj.func_{operation}()
"""
        }
