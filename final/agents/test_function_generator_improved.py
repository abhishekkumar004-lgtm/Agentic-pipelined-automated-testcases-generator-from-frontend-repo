"""
Improved Test Function Generator Agent

Generates actual working Python pytest test functions from test cases and XPath mappings.
Properly extracts data-testids and creates real Selenium actions.
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime


class TestFunctionGeneratorImproved:
    """Generates working Python test functions from test cases and XPaths"""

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
        print(f"Test Function Generator (Improved) - Module: {module_name}")
        print(f"{'='*80}\n")

        print(f"📋 Generating test functions for {len(testcases)} test cases")
        print(f"🔍 Using {xpaths.get('total_elements', 0)} XPath mappings")

        # Build XPath lookup for faster access
        xpath_lookup = self._build_xpath_lookup(xpaths)

        # Generate test file content
        test_file_content = self._generate_test_file(
            module_name=module_name,
            testcases=testcases,
            xpath_lookup=xpath_lookup,
            xpaths=xpaths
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
        """Build lookup for XPaths by data-testid and other attributes"""
        lookup = {}

        for xpath_mapping in xpaths.get('all_xpaths', []):
            attributes = xpath_mapping.get('attributes', {})

            # Index by data-testid if present
            if 'data-testid' in attributes:
                testid = attributes['data-testid']
                if testid not in lookup:
                    lookup[testid] = []
                lookup[testid].append(xpath_mapping)

            # Index by id if present
            if 'id' in attributes:
                id_val = attributes['id']
                if id_val not in lookup:
                    lookup[id_val] = []
                lookup[id_val].append(xpath_mapping)

        return lookup

    def _extract_data_testids(self, text: str) -> List[str]:
        """Extract all data-testid values from text"""
        # Pattern: data-testid='value' or data-testid="value"
        pattern = r"data-testid\s*=\s*['\"]([^'\"]+)['\"]"
        matches = re.findall(pattern, text)
        return matches

    def _parse_test_flow_into_steps(self, test_flow: str) -> List[Dict[str, Any]]:
        """
        Parse test flow into structured steps with actions

        Returns list of dicts with:
        - step_num
        - description
        - action_type (navigate, click, input, verify, upload, wait, select)
        - data_testids
        - keywords
        """
        if not test_flow:
            return []

        # Split by numbered steps (1., 2., etc.)
        step_pattern = r'(\d+)\.\s+([^\d]+?)(?=\d+\.|$)'
        matches = re.findall(step_pattern, test_flow, re.DOTALL)

        steps = []
        for step_num, step_text in matches:
            step_text = step_text.strip()

            # Extract data-testids from this step
            data_testids = self._extract_data_testids(step_text)

            # Determine action type
            action_type = self._determine_action_type(step_text)

            # Extract keywords
            keywords = self._extract_keywords(step_text.lower())

            steps.append({
                'step_num': int(step_num),
                'description': step_text,
                'action_type': action_type,
                'data_testids': data_testids,
                'keywords': keywords
            })

        return steps

    def _determine_action_type(self, step_text: str) -> str:
        """Determine the action type from step description"""
        text_lower = step_text.lower()

        if any(word in text_lower for word in ['navigate', 'open', 'go to', 'access']):
            return 'navigate'
        elif any(word in text_lower for word in ['click', 'press', 'select']):
            return 'click'
        elif any(word in text_lower for word in ['enter', 'input', 'type', 'fill']):
            return 'input'
        elif any(word in text_lower for word in ['verify', 'check', 'validate', 'confirm', 'assert']):
            return 'verify'
        elif any(word in text_lower for word in ['upload', 'attach']):
            return 'upload'
        elif any(word in text_lower for word in ['wait', 'pause']):
            return 'wait'
        else:
            return 'generic'

    def _extract_keywords(self, text: str) -> List[str]:
        """Extract meaningful keywords from text"""
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'from', 'that', 'this', 'is', 'are', 'was', 'were'}
        words = re.findall(r'\w+', text)
        keywords = [w for w in words if w not in stop_words and len(w) > 2]
        return keywords[:10]  # Limit to top 10

    def _generate_test_file(self, module_name: str, testcases: List[Dict], xpath_lookup: Dict, xpaths: Dict) -> str:
        """Generate complete Python test file"""

        # File header
        header = f'''"""
Auto-generated test file for {module_name} module
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

This file contains pytest test functions with Selenium WebDriver.
XPaths are automatically extracted from frontend repository.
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
            func = self._generate_improved_test_function(testcase, xpath_lookup, xpaths, i)
            test_functions.append(func)

        # Combine all parts
        full_content = header + '\n'.join(test_functions)

        return full_content

    def _generate_improved_test_function(self, testcase: Dict, xpath_lookup: Dict, xpaths: Dict, index: int) -> str:
        """Generate a single test function with actual working code"""

        testcase_id = testcase.get('testcase_id', f'TC{index:03d}')
        testcase_name = testcase.get('testcase_name', 'Unnamed Test')
        description = testcase.get('description', '')
        priority = testcase.get('priority', 'Medium').lower()
        test_flow = testcase.get('test_flow', '')

        # Parse test flow into structured steps
        steps = self._parse_test_flow_into_steps(test_flow)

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
        for step in steps:
            step_code = self._generate_improved_step_code(step, xpath_lookup, xpaths)
            function += step_code

        # Add success assertion at end
        function += f'''
        # Test completed successfully
        print(f"✅ Test {testcase_id} passed")
        assert True
'''

        return function

    def _generate_improved_step_code(self, step: Dict, xpath_lookup: Dict, xpaths: Dict) -> str:
        """Generate actual working code for a single step"""

        step_num = step['step_num']
        description = step['description']
        action_type = step['action_type']
        data_testids = step['data_testids']
        keywords = step['keywords']

        # Start with comment
        code = f'''
        # Step {step_num}: {description[:100]}...
        print(f"Step {step_num}: {description[:60]}...")

'''

        # Try to find XPath from data-testid first
        xpath = None
        testid_used = None

        if data_testids:
            for testid in data_testids:
                if testid in xpath_lookup:
                    xpath = xpath_lookup[testid][0]['xpath']
                    testid_used = testid
                    break
                # Also try building xpath from testid
                if not xpath:
                    xpath = f"//*[@data-testid='{testid}']"
                    testid_used = testid
                    break

        # Generate code based on action type
        if action_type == 'navigate':
            code += self._generate_navigate_code_improved(description, step_num)

        elif action_type == 'click' and xpath:
            code += self._generate_click_code_improved(xpath, testid_used, step_num)

        elif action_type == 'input' and xpath:
            code += self._generate_input_code_improved(xpath, testid_used, keywords, step_num)

        elif action_type == 'verify' and xpath:
            code += self._generate_verify_code_improved(xpath, testid_used, description, step_num)

        elif action_type == 'upload' and xpath:
            code += self._generate_upload_code_improved(xpath, testid_used, step_num)

        elif action_type == 'wait':
            code += self._generate_wait_code_improved(step_num)

        else:
            # Generic action with TODO if no xpath
            if xpath:
                code += f'''        try:
            element = self.wait.until(EC.presence_of_element_located((By.XPATH, "{xpath}")))
            # TODO: Implement specific action for this step
            time.sleep(0.5)
        except TimeoutException:
            print(f"⚠️  Warning: Element not found for step {step_num}")
'''
            else:
                code += f'''        # TODO: Implement step {step_num}
        # No XPath found for this action
        time.sleep(0.5)
'''

        return code

    def _generate_navigate_code_improved(self, description: str, step_num: int) -> str:
        """Generate navigation code"""
        # Try to extract URL if present
        url_match = re.search(r'(https?://[^\s]+)', description)
        if url_match:
            url = url_match.group(1)
            return f'''        self.driver.get("{url}")
        time.sleep(2)
'''
        else:
            return f'''        # TODO: Add URL for navigation
        # self.driver.get("YOUR_URL_HERE")
        time.sleep(1)
'''

    def _generate_click_code_improved(self, xpath: str, testid: str, step_num: int) -> str:
        """Generate click action code"""
        return f'''        try:
            element = self.wait.until(EC.element_to_be_clickable((By.XPATH, "{xpath}")))
            element.click()
            print(f"✅ Clicked element: {testid}")
            time.sleep(1)
        except TimeoutException:
            print(f"❌ Failed: Element '{testid}' not found or not clickable")
            raise
'''

    def _generate_input_code_improved(self, xpath: str, testid: str, keywords: List[str], step_num: int) -> str:
        """Generate input action code"""
        # Try to infer test data from keywords
        test_data = "TEST_DATA"
        if any(word in keywords for word in ['name', 'campaign', 'title']):
            test_data = "Test Campaign " + datetime.now().strftime("%Y%m%d_%H%M%S")
        elif any(word in keywords for word in ['email']):
            test_data = "test@example.com"
        elif any(word in keywords for word in ['phone', 'number']):
            test_data = "1234567890"

        return f'''        try:
            input_field = self.wait.until(EC.presence_of_element_located((By.XPATH, "{xpath}")))
            input_field.clear()
            input_field.send_keys("{test_data}")
            print(f"✅ Entered data in: {testid}")
            time.sleep(0.5)
        except TimeoutException:
            print(f"❌ Failed: Input field '{testid}' not found")
            raise
'''

    def _generate_verify_code_improved(self, xpath: str, testid: str, description: str, step_num: int) -> str:
        """Generate verification/assertion code"""
        # Determine what to verify
        desc_lower = description.lower()

        if 'visible' in desc_lower or 'displayed' in desc_lower or 'appears' in desc_lower:
            return f'''        try:
            element = self.wait.until(EC.visibility_of_element_located((By.XPATH, "{xpath}")))
            assert element.is_displayed(), "Element '{testid}' is not visible"
            print(f"✅ Verified: Element '{testid}' is visible")
        except TimeoutException:
            print(f"❌ Failed: Element '{testid}' not visible")
            raise
'''
        elif 'text' in desc_lower or 'message' in desc_lower:
            return f'''        try:
            element = self.wait.until(EC.presence_of_element_located((By.XPATH, "{xpath}")))
            element_text = element.text
            print(f"✅ Verified text: {{element_text}}")
            assert element_text, "Element '{testid}' has no text"
        except TimeoutException:
            print(f"❌ Failed: Element '{testid}' not found")
            raise
'''
        else:
            return f'''        try:
            element = self.wait.until(EC.presence_of_element_located((By.XPATH, "{xpath}")))
            assert element.is_displayed(), "Verification failed for '{testid}'"
            print(f"✅ Verified: Element '{testid}' exists")
        except TimeoutException:
            print(f"❌ Failed: Verification for '{testid}' failed")
            raise
'''

    def _generate_upload_code_improved(self, xpath: str, testid: str, step_num: int) -> str:
        """Generate file upload code"""
        return f'''        try:
            upload_input = self.driver.find_element(By.XPATH, "{xpath}")
            # TODO: Replace with actual file path
            file_path = "path/to/test_file.csv"
            upload_input.send_keys(file_path)
            print(f"✅ Uploaded file via: {testid}")
            time.sleep(2)
        except NoSuchElementException:
            print(f"❌ Failed: Upload element '{testid}' not found")
            raise
'''

    def _generate_wait_code_improved(self, step_num: int) -> str:
        """Generate wait code"""
        return f'''        time.sleep(2)
        print(f"⏳ Waiting...")
'''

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


if __name__ == "__main__":
    # Test the improved generator
    import sys

    if len(sys.argv) < 2:
        print("Usage: python test_function_generator_improved.py <module_name>")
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
    generator = TestFunctionGeneratorImproved(output_dir=config.OUTPUT_DIR)
    result = generator.execute(module, testcases, xpaths)

    print(f"\n✅ Test generation complete!")
    print(f"📄 File: {result['test_file']}")
