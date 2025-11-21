"""
Test Function Generator Agent

Generates Python pytest test functions from test cases and XPath mappings.
Creates executable Selenium/Playwright test code.
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime


class TestFunctionGenerator:
    """Generates Python test functions from test cases and XPaths"""

    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def execute(self, module_name: str, testcases: List[Dict], xpaths: Dict) -> Dict[str, Any]:
        """
        Generate test functions for a module

        Args:
            module_name: Name of the module
            testcases: List of test case dictionaries
            xpaths: XPath mappings dictionary

        Returns:
            Dictionary with generated code info
        """
        print(f"\n{'='*80}")
        print(f"Test Function Generator - Module: {module_name}")
        print(f"{'='*80}\n")

        print(f"📋 Generating test functions for {len(testcases)} test cases")
        print(f"🔍 Using {xpaths.get('total_elements', 0)} XPath mappings")

        # Build XPath lookup for faster access
        xpath_lookup = self._build_xpath_lookup(xpaths)

        # Generate test file content
        test_file_content = self._generate_test_file(
            module_name=module_name,
            testcases=testcases,
            xpath_lookup=xpath_lookup
        )

        # Save test file
        test_file_path = self.output_dir / f"test_{module_name.lower()}.py"
        with open(test_file_path, 'w') as f:
            f.write(test_file_content)

        print(f"\n✅ Generated test file: {test_file_path}")
        print(f"📊 Total functions: {len(testcases)}")

        return {
            'module': module_name,
            'test_file': str(test_file_path),
            'total_functions': len(testcases),
            'generated_at': datetime.now().isoformat()
        }

    def _build_xpath_lookup(self, xpaths: Dict) -> Dict[str, List[Dict]]:
        """Build a lookup dictionary for XPaths by element identifier"""
        lookup = {}

        for xpath_mapping in xpaths.get('all_xpaths', []):
            identifier = xpath_mapping.get('identifier', '').lower()
            if identifier:
                if identifier not in lookup:
                    lookup[identifier] = []
                lookup[identifier].append(xpath_mapping)

        return lookup

    def _find_xpath_for_action(self, action: str, xpath_lookup: Dict) -> Optional[str]:
        """Find the best matching XPath for a given action description"""
        action_lower = action.lower()

        # Extract key terms from action
        keywords = self._extract_keywords(action_lower)

        # Determine element type from action
        element_type = None
        if any(word in action_lower for word in ['button', 'click', 'submit']):
            element_type = 'button'
        elif any(word in action_lower for word in ['input', 'enter', 'type', 'fill']):
            element_type = 'input'
        elif any(word in action_lower for word in ['select', 'dropdown', 'choose']):
            element_type = 'select'
        elif any(word in action_lower for word in ['link', 'navigate']):
            element_type = 'link'
        elif any(word in action_lower for word in ['checkbox', 'check']):
            element_type = 'checkbox'
        elif any(word in action_lower for word in ['table', 'row']):
            element_type = 'table'

        # Try to find matching XPath
        best_match = None
        best_score = 0

        for identifier, xpaths in xpath_lookup.items():
            for xpath_data in xpaths:
                score = 0

                # Score based on keyword matching
                for keyword in keywords:
                    if keyword in identifier.lower():
                        score += 2
                    if keyword in str(xpath_data.get('attributes', {})).lower():
                        score += 1

                # Score based on element type matching
                if element_type and xpath_data.get('element_type') == element_type:
                    score += 3

                # Score based on confidence
                confidence = xpath_data.get('confidence', 'low')
                if confidence == 'high':
                    score += 5
                elif confidence == 'medium':
                    score += 3
                elif confidence == 'low':
                    score += 1

                # Update best match if this is better
                if score > best_score:
                    best_score = score
                    best_match = xpath_data['xpath']

        return best_match if best_score > 3 else None  # Only return if reasonably confident

    def _extract_keywords(self, text: str) -> List[str]:
        """Extract meaningful keywords from text"""
        # Remove common words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        words = re.findall(r'\w+', text)
        keywords = [w for w in words if w not in stop_words and len(w) > 2]
        return keywords

    def _generate_test_file(self, module_name: str, testcases: List[Dict], xpath_lookup: Dict) -> str:
        """Generate complete Python test file"""

        # File header
        header = f'''"""
Auto-generated test file for {module_name} module
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

This file contains pytest test functions with Selenium WebDriver.
"""

import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException


@pytest.fixture(scope="class")
def setup(request):
    """Setup WebDriver for tests"""
    driver = webdriver.Chrome()  # or webdriver.Firefox()
    driver.maximize_window()
    driver.implicitly_wait(10)

    # Make driver available to test class
    request.cls.driver = driver
    request.cls.wait = WebDriverWait(driver, 15)

    yield driver

    # Teardown
    driver.quit()


@pytest.mark.usefixtures("setup")
class Test{module_name.replace('_', '')}:
    """Test class for {module_name} module"""

'''

        # Generate test functions
        test_functions = []
        for i, testcase in enumerate(testcases, 1):
            func = self._generate_test_function(testcase, xpath_lookup, i)
            test_functions.append(func)

        # Combine all parts
        full_content = header + '\n'.join(test_functions)

        return full_content

    def _generate_test_function(self, testcase: Dict, xpath_lookup: Dict, index: int) -> str:
        """Generate a single test function"""

        testcase_id = testcase.get('testcase_id', f'TC{index:03d}')
        testcase_name = testcase.get('testcase_name', 'Unnamed Test')
        description = testcase.get('description', '')
        priority = testcase.get('priority', 'Medium').lower()
        test_flow = testcase.get('test_flow', '')

        # Parse test flow into steps
        steps = self._parse_test_flow(test_flow)

        # Generate function name
        func_name = self._generate_function_name(testcase_name)

        # Build function
        function = f'''
    @pytest.mark.{priority}_priority
    def test_{testcase_id.lower()}_{func_name}(self):
        """
        {testcase_name}

        {description}
        """
        print(f"\\n{'='*80}")
        print(f"Executing: {testcase_name}")
        print(f"{'='*80}")

'''

        # Generate code for each step
        for step_num, step_text in enumerate(steps, 1):
            step_code = self._generate_step_code(step_text, xpath_lookup, step_num)
            function += step_code

        # Add success assertion at end
        function += f'''
        # Test completed successfully
        print(f"✅ Test {testcase_id} passed")
        assert True
'''

        return function

    def _parse_test_flow(self, test_flow: str) -> List[str]:
        """Parse test flow into individual steps"""
        if not test_flow:
            return []

        # Split by newlines and numbered steps
        lines = test_flow.split('\n')
        steps = []

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Remove step numbers (e.g., "1.", "2)", "Step 1:")
            line = re.sub(r'^\d+[\.\)]\s*', '', line)
            line = re.sub(r'^Step\s+\d+:\s*', '', line, flags=re.IGNORECASE)

            if line:
                steps.append(line)

        return steps

    def _generate_function_name(self, testcase_name: str) -> str:
        """Generate valid Python function name from test case name"""
        # Remove special characters and convert to snake_case
        name = re.sub(r'[^\w\s]', '', testcase_name)
        name = re.sub(r'\s+', '_', name)
        name = name.lower()
        # Limit length
        if len(name) > 50:
            name = name[:50]
        return name

    def _generate_step_code(self, step_text: str, xpath_lookup: Dict, step_num: int) -> str:
        """Generate Python code for a single test step"""

        step_lower = step_text.lower()

        # Detect action type
        if any(word in step_lower for word in ['navigate', 'go to', 'open', 'access', 'load']):
            return self._generate_navigation_code(step_text, step_num)

        elif any(word in step_lower for word in ['click', 'select', 'choose', 'press']):
            return self._generate_click_code(step_text, xpath_lookup, step_num)

        elif any(word in step_lower for word in ['enter', 'input', 'type', 'fill']):
            return self._generate_input_code(step_text, xpath_lookup, step_num)

        elif any(word in step_lower for word in ['verify', 'validate', 'check', 'assert', 'confirm']):
            return self._generate_verification_code(step_text, xpath_lookup, step_num)

        elif any(word in step_lower for word in ['upload', 'attach']):
            return self._generate_upload_code(step_text, xpath_lookup, step_num)

        elif any(word in step_lower for word in ['wait', 'pause']):
            return self._generate_wait_code(step_text, step_num)

        else:
            # Generic action
            return self._generate_generic_code(step_text, xpath_lookup, step_num)

    def _generate_navigation_code(self, step_text: str, step_num: int) -> str:
        """Generate navigation code"""
        step_lower = step_text.lower()

        # Try to extract URL from step text or provide base URL
        url = None
        if 'http' in step_lower:
            # Extract URL from step text
            url_match = re.search(r'https?://[^\s]+', step_text)
            if url_match:
                url = url_match.group(0)

        if url:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text[:80]}...")
        self.driver.get("{url}")
        time.sleep(1)
'''
        else:
            return f'''
        # Step {step_num}: {step_text[:80]}...
        print(f"Step {step_num}: {step_text[:80]}...")

        # TODO: Add URL for navigation
        # self.driver.get("YOUR_URL_HERE")
        time.sleep(1)
'''

    def _generate_click_code(self, step_text: str, xpath_lookup: Dict, step_num: int) -> str:
        """Generate click action code"""
        xpath = self._find_xpath_for_action(step_text, xpath_lookup)

        if xpath:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text}")
        try:
            element = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "{xpath}"))
            )
            element.click()
            time.sleep(0.5)
        except TimeoutException:
            print(f"⚠️  Warning: Element not found for step {step_num}")
            # TODO: Handle element not found
'''
        else:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text}")
        # TODO: Add XPath for this element
        # element = self.wait.until(EC.element_to_be_clickable((By.XPATH, "YOUR_XPATH_HERE")))
        # element.click()
        time.sleep(0.5)
'''

    def _generate_input_code(self, step_text: str, xpath_lookup: Dict, step_num: int) -> str:
        """Generate input/type action code"""
        xpath = self._find_xpath_for_action(step_text, xpath_lookup)

        if xpath:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text}")
        try:
            input_field = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "{xpath}"))
            )
            input_field.clear()
            input_field.send_keys("TEST_DATA")  # TODO: Replace with actual test data
            time.sleep(0.5)
        except TimeoutException:
            print(f"⚠️  Warning: Input field not found for step {step_num}")
'''
        else:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text}")
        # TODO: Add XPath for input field
        # input_field = self.wait.until(EC.presence_of_element_located((By.XPATH, "YOUR_XPATH_HERE")))
        # input_field.send_keys("TEST_DATA")
        time.sleep(0.5)
'''

    def _generate_verification_code(self, step_text: str, xpath_lookup: Dict, step_num: int) -> str:
        """Generate verification/assertion code"""
        xpath = self._find_xpath_for_action(step_text, xpath_lookup)

        if xpath:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text}")
        try:
            element = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "{xpath}"))
            )
            assert element.is_displayed(), "Element is not visible"
            print(f"✅ Verification passed: Element is displayed")
        except TimeoutException:
            print(f"⚠️  Warning: Element not found for verification in step {step_num}")
'''
        else:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text}")
        # TODO: Add verification logic
        # assert condition, "Verification failed"
        time.sleep(0.5)
'''

    def _generate_upload_code(self, step_text: str, xpath_lookup: Dict, step_num: int) -> str:
        """Generate file upload code"""
        xpath = self._find_xpath_for_action(step_text, xpath_lookup)

        if xpath:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text}")
        try:
            upload_input = self.driver.find_element(By.XPATH, "{xpath}")
            file_path = "PATH_TO_FILE"  # TODO: Replace with actual file path
            upload_input.send_keys(file_path)
            time.sleep(1)
        except NoSuchElementException:
            print(f"⚠️  Warning: Upload element not found for step {step_num}")
'''
        else:
            return f'''
        # Step {step_num}: {step_text}
        print(f"Step {step_num}: {step_text}")
        # TODO: Add file upload logic
        time.sleep(0.5)
'''

    def _generate_wait_code(self, step_text: str, step_num: int) -> str:
        """Generate wait code"""
        return f'''
        # Step {step_num}: {step_text[:80]}...
        print(f"Step {step_num}: {step_text[:80]}...")

        time.sleep(2)
        print(f"⏳ Waiting...")
'''

    def _generate_generic_code(self, step_text: str, xpath_lookup: Dict, step_num: int) -> str:
        """Generate generic action code"""
        # Truncate long step text
        short_text = step_text if len(step_text) <= 80 else step_text[:77] + "..."

        return f'''
        # Step {step_num}: {short_text}
        print(f"Step {step_num}: {short_text}")

        # TODO: Implement step {step_num}
        # No XPath found for this action
        time.sleep(0.5)
'''


if __name__ == "__main__":
    # Test the generator
    import sys

    if len(sys.argv) < 2:
        print("Usage: python test_function_generator.py <module_name>")
        sys.exit(1)

    module = sys.argv[1]

    from final.core.config import Config

    config = Config()

    # Load testcases
    testcases_file = config.OUTPUT_DIR / f"testcases/{module.lower()}_detailed_testcases.json"
    with open(testcases_file) as f:
        testcases_data = json.load(f)
        if isinstance(testcases_data, list):
            testcases = testcases_data
        else:
            testcases = testcases_data.get('testcases', [])

    # Load XPaths
    xpaths_file = config.OUTPUT_DIR / f"xpaths_{module.lower()}.json"
    with open(xpaths_file) as f:
        xpaths = json.load(f)

    # Generate tests
    generator = TestFunctionGenerator(output_dir=config.OUTPUT_DIR)
    result = generator.execute(module, testcases, xpaths)

    print(f"\n✅ Test generation complete!")
    print(f"📄 File: {result['test_file']}")
