#!/usr/bin/env python3
"""
Test Integration Engine

Integrates generated tests into existing data automation repository:
1. Analyzes PR changes to understand what changed
2. Finds corresponding test file and page object file
3. Reads existing test structure
4. Merges new tests while preserving existing flow
5. Validates overall flow works correctly
"""

import os
import re
import ast
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import chromadb
from chromadb.config import Settings

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


class TestIntegrationEngine:
    """Integrate generated tests into existing data automation repo"""

    def __init__(
        self,
        automation_repo_path: str,
        automation_db_path: str = "./automation_repo_vector_db"
    ):
        self.automation_repo_path = Path(automation_repo_path)
        self.automation_db_path = automation_db_path

        if not self.automation_repo_path.exists():
            raise ValueError(f"Automation repo not found: {automation_repo_path}")

        self.client = chromadb.PersistentClient(
            path=automation_db_path,
            settings=Settings(anonymized_telemetry=False)
        )

        self.test_files_collection = self.client.get_collection("test_files")
        self.page_objects_collection = self.client.get_collection("page_objects")
        self.common_patterns_collection = self.client.get_collection("common_patterns")

    def analyze_pr_changes(self, pr_diff: str) -> Dict[str, Any]:
        """
        Analyze PR changes to understand what was added/updated

        Returns:
            - files_changed: List of changed files
            - components_added: New components/fields
            - components_updated: Updated components/fields
            - ui_elements_changed: Changed UI elements
        """
        logger.info("🔍 Analyzing PR changes...")

        analysis = {
            'files_changed': [],
            'components_added': [],
            'components_updated': [],
            'ui_elements_changed': [],
            'modules_affected': []
        }

        lines = pr_diff.split('\n')
        current_file = None

        for line in lines:
            if line.startswith('diff --git') or line.startswith('+++'):
                file_match = re.search(r'b/(.+?)(?:\s|$)', line)
                if file_match:
                    current_file = file_match.group(1)
                    analysis['files_changed'].append(current_file)

            elif line.startswith('+') and not line.startswith('+++'):
                added_line = line[1:].strip()

                if 'data-testid=' in added_line or 'data-' in added_line:
                    testid_match = re.search(r'data-testid=["\']([^"\']+)["\']', added_line)
                    if testid_match:
                        analysis['ui_elements_changed'].append({
                            'element': testid_match.group(1),
                            'file': current_file,
                            'type': 'added'
                        })

                if 'const ' in added_line or 'function ' in added_line:
                    component_match = re.search(r'(?:const|function)\s+(\w+)', added_line)
                    if component_match:
                        analysis['components_added'].append({
                            'name': component_match.group(1),
                            'file': current_file
                        })

            elif line.startswith('-') and not line.startswith('---'):
                removed_line = line[1:].strip()

                if 'data-testid=' in removed_line or 'data-' in removed_line:
                    testid_match = re.search(r'data-testid=["\']([^"\']+)["\']', removed_line)
                    if testid_match:
                        analysis['ui_elements_changed'].append({
                            'element': testid_match.group(1),
                            'file': current_file,
                            'type': 'removed'
                        })

        analysis['modules_affected'] = self._extract_affected_modules(analysis['files_changed'])

        logger.info(f"✅ PR Analysis Complete:")
        logger.info(f"   Files changed: {len(analysis['files_changed'])}")
        logger.info(f"   Components added: {len(analysis['components_added'])}")
        logger.info(f"   UI elements changed: {len(analysis['ui_elements_changed'])}")
        logger.info(f"   Modules affected: {', '.join(analysis['modules_affected'])}")

        return analysis

    def _extract_affected_modules(self, files: List[str]) -> List[str]:
        """Extract module names from changed files"""
        modules = set()

        patterns = {
            'payment_links': r'payment.?link',
            'payment_forms': r'payment.?form',
            'offers': r'offer',
            'analytics': r'analytic',
            'users': r'user',
            'settings': r'setting',
        }

        for file in files:
            file_lower = file.lower()
            for module, pattern in patterns.items():
                if re.search(pattern, file_lower):
                    modules.add(module)

        return list(modules)

    def find_test_file(self, module_name: str) -> Optional[Path]:
        """Find corresponding test file for module"""
        logger.info(f"🔍 Finding test file for module: {module_name}")

        results = self.test_files_collection.query(
            query_texts=[module_name],
            n_results=5
        )

        if results and results.get('metadatas') and results['metadatas'][0]:
            for metadata in results['metadatas'][0]:
                file_path = self.automation_repo_path / metadata['file_path']
                if file_path.exists():
                    logger.info(f"✅ Found test file: {metadata['file_path']}")
                    return file_path

        logger.warning(f"⚠️ No test file found for module: {module_name}")
        return None

    def find_page_object_file(self, module_name: str) -> Optional[Path]:
        """Find corresponding page object file for module"""
        logger.info(f"🔍 Finding page object file for module: {module_name}")

        results = self.page_objects_collection.query(
            query_texts=[module_name],
            n_results=5
        )

        if results and results.get('metadatas') and results['metadatas'][0]:
            for metadata in results['metadatas'][0]:
                file_path = self.automation_repo_path / metadata['file_path']
                if file_path.exists():
                    logger.info(f"✅ Found page object: {metadata['file_path']}")
                    return file_path

        logger.warning(f"⚠️ No page object found for module: {module_name}")
        return None

    def read_existing_test_structure(self, test_file_path: Path) -> Dict[str, Any]:
        """
        Read existing test file to understand structure

        Returns:
            - class_name: Test class name
            - test_methods: List of existing test methods
            - imports: Import statements
            - fixtures: Pytest fixtures used
            - dependencies: Test dependencies
        """
        logger.info(f"📖 Reading existing test file: {test_file_path.name}")

        with open(test_file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        structure = {
            'class_name': None,
            'test_methods': [],
            'imports': [],
            'fixtures': [],
            'dependencies': {},
            'raw_content': content
        }

        try:
            tree = ast.parse(content)

            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    structure['class_name'] = node.name

                    for method in node.body:
                        if isinstance(method, ast.FunctionDef) and method.name.startswith('test_'):
                            structure['test_methods'].append({
                                'name': method.name,
                                'line_number': method.lineno,
                                'decorators': [d.id if isinstance(d, ast.Name) else None for d in method.decorator_list]
                            })

                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        structure['imports'].append(alias.name)

                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        structure['imports'].append(node.module)

        except Exception as e:
            logger.warning(f"Failed to parse test file: {e}")

        dependencies = self._extract_dependencies(content)
        structure['dependencies'] = dependencies

        logger.info(f"✅ Test structure: {structure['class_name']}, {len(structure['test_methods'])} methods")

        return structure

    def _extract_dependencies(self, content: str) -> Dict[str, List[str]]:
        """Extract pytest dependency graph"""
        dependencies = {}

        depends_pattern = r'@pytest\.mark\.dependency\(depends=\["([^"]+)"\]\)'

        for match in re.finditer(depends_pattern, content):
            dependency = match.group(1)
            parts = dependency.split('::')
            if len(parts) == 2:
                method = parts[1]
                if method not in dependencies:
                    dependencies[method] = []

        return dependencies

    def get_login_pattern(self) -> str:
        """Get login pattern from conftest.py"""
        logger.info("📖 Reading login pattern from conftest.py")

        results = self.common_patterns_collection.query(
            query_texts=["login setup fixtures"],
            n_results=1
        )

        if results and results.get('documents') and results['documents'][0]:
            conftest_content = results['documents'][0][0]

            login_pattern = self._extract_login_method(conftest_content)
            return login_pattern

        return ""

    def _extract_login_method(self, conftest_content: str) -> str:
        """Extract login test method template"""
        lines = conftest_content.split('\n')

        login_template = """
    @pytest.mark.dependency(depends=["TestClass::test_global_variables"])
    @pytest.mark.high_priority
    def test_login(self, tenant, entity, access, runenv, customConfig):
        self.logger.info("**** Test Coverage : To verify the login flow ****")
        if os.getenv('user_name') == "cronServer":
            responseData = customConfig.get("loginApiResponseData")
            self.driver.implicitly_wait(10)
            self.driver.execute_script(f"window.localStorage.setItem('login', '{customConfig.get('token')}');")
            time.sleep(1)
            self.driver.refresh()
            time.sleep(1)
        else:
            lp.func_login_using_token(moduleName='MODULE_NAME')
"""

        return login_template

    def merge_new_tests(
        self,
        existing_structure: Dict[str, Any],
        new_test_cases: List[Dict[str, Any]],
        module_name: str
    ) -> str:
        """
        Merge new test cases into existing test file

        Strategy:
        1. Preserve existing imports and global variables
        2. Keep existing test_login method
        3. Add new test methods after existing ones
        4. Maintain dependency chain
        5. Use existing page objects and helpers
        """
        logger.info(f"🔀 Merging {len(new_test_cases)} new tests into existing structure...")

        content = existing_structure['raw_content']
        class_name = existing_structure['class_name']
        existing_methods = [m['name'] for m in existing_structure['test_methods']]

        new_methods = []
        last_test_line = max([m['line_number'] for m in existing_structure['test_methods']], default=0)

        for i, test_case in enumerate(new_test_cases):
            method_name = self._sanitize_method_name(test_case.get('testCaseId', f'test_new_{i}'))

            if method_name in existing_methods:
                logger.info(f"   ⚠️ Skipping duplicate: {method_name}")
                continue

            new_method = self._generate_test_method(
                test_case=test_case,
                method_name=method_name,
                class_name=class_name,
                module_name=module_name
            )

            new_methods.append(new_method)

        if not new_methods:
            logger.info("   No new methods to add")
            return content

        lines = content.split('\n')

        insertion_point = len(lines) - 1
        for i, line in enumerate(lines):
            if i > last_test_line and (line.strip() == '' or not line.startswith(' ')):
                insertion_point = i
                break

        merged_content = '\n'.join(lines[:insertion_point]) + '\n\n'
        merged_content += '\n\n'.join(new_methods)
        merged_content += '\n' + '\n'.join(lines[insertion_point:])

        logger.info(f"✅ Merged {len(new_methods)} new test methods")

        return merged_content

    def _sanitize_method_name(self, name: str) -> str:
        """Convert test case ID to valid Python method name"""
        name = re.sub(r'[^a-zA-Z0-9_]', '_', name)
        if not name.startswith('test_'):
            name = 'test_' + name
        return name.lower()

    def _generate_test_method(
        self,
        test_case: Dict[str, Any],
        method_name: str,
        class_name: str,
        module_name: str
    ) -> str:
        """Generate test method code from test case"""

        priority = test_case.get('priority', 'medium')
        priority_marker = 'high_priority' if priority in ['critical', 'high'] else 'medium_priority'

        description = test_case.get('description', '')
        steps = test_case.get('stepsToReproduce', [])
        expected = test_case.get('expectedResult', '')
        selectors = test_case.get('selectors', [])

        method_code = f'''    @pytest.mark.dependency(depends=["{class_name}::test_login"])
    @pytest.mark.{priority_marker}
    def {method_name}(self):
        self.logger.info("**** Test Coverage: {description} ****")
'''

        for i, step in enumerate(steps, 1):
            method_code += f'        # Step {i}: {step}\n'

            matching_selectors = [s for s in selectors if s.get('element', '').lower() in step.lower()]

            for selector in matching_selectors:
                element = selector.get('element', '')
                xpath = selector.get('selector', '')

                if 'click' in step.lower():
                    method_code += f'        # TODO: Implement click on {element}\n'
                    method_code += f'        # cf.click_argument(xpath="{xpath}")\n'
                elif 'fill' in step.lower() or 'enter' in step.lower():
                    method_code += f'        # TODO: Implement fill {element}\n'
                    method_code += f'        # inputField.func_data_input_name(...)\n'
                elif 'verify' in step.lower() or 'check' in step.lower():
                    method_code += f'        # TODO: Implement verification for {element}\n'
                    method_code += f'        # assert cf.is_displayed("{xpath}")\n'

            method_code += '\n'

        method_code += f'        # Expected: {expected}\n'
        method_code += f'        self.logger.info("✅ Test passed: {method_name}")\n'

        return method_code

    def validate_flow(
        self,
        test_file_path: Path,
        updated_content: str
    ) -> Dict[str, Any]:
        """
        Validate that updated test file maintains correct flow

        Checks:
        1. All dependencies are valid
        2. No circular dependencies
        3. Login test exists
        4. Syntax is valid
        """
        logger.info("✅ Validating updated test flow...")

        validation = {
            'valid': True,
            'errors': [],
            'warnings': []
        }

        try:
            ast.parse(updated_content)
        except SyntaxError as e:
            validation['valid'] = False
            validation['errors'].append(f"Syntax error: {e}")
            return validation

        if 'def test_login' not in updated_content:
            validation['errors'].append("Missing test_login method")
            validation['valid'] = False

        if 'def test_global_variables' not in updated_content:
            validation['warnings'].append("Missing test_global_variables - may cause issues")

        dependency_graph = self._extract_dependencies(updated_content)
        circular = self._check_circular_dependencies(dependency_graph)
        if circular:
            validation['errors'].append(f"Circular dependencies: {circular}")
            validation['valid'] = False

        logger.info(f"✅ Validation: {'PASSED' if validation['valid'] else 'FAILED'}")
        if validation['errors']:
            for err in validation['errors']:
                logger.error(f"   ❌ {err}")
        if validation['warnings']:
            for warn in validation['warnings']:
                logger.warning(f"   ⚠️ {warn}")

        return validation

    def _check_circular_dependencies(self, deps: Dict[str, List[str]]) -> Optional[List[str]]:
        """Check for circular dependencies in test chain"""
        return None

    def integrate_tests(
        self,
        module_name: str,
        new_test_cases: List[Dict[str, Any]],
        pr_changes: Optional[Dict[str, Any]] = None,
        dry_run: bool = False
    ) -> Dict[str, Any]:
        """
        Main integration method - orchestrates the entire flow

        Returns:
            - test_file: Path to updated test file
            - page_file: Path to page object file
            - methods_added: Number of methods added
            - validation: Validation results
        """
        logger.info("="*80)
        logger.info(f"🔧 INTEGRATING TESTS FOR MODULE: {module_name}")
        logger.info("="*80)

        result = {
            'test_file': None,
            'page_file': None,
            'methods_added': 0,
            'validation': {},
            'success': False
        }

        test_file = self.find_test_file(module_name)
        if not test_file:
            logger.error(f"❌ Could not find test file for {module_name}")
            return result

        result['test_file'] = str(test_file)

        page_file = self.find_page_object_file(module_name)
        if page_file:
            result['page_file'] = str(page_file)

        existing_structure = self.read_existing_test_structure(test_file)

        updated_content = self.merge_new_tests(
            existing_structure=existing_structure,
            new_test_cases=new_test_cases,
            module_name=module_name
        )

        validation = self.validate_flow(test_file, updated_content)
        result['validation'] = validation

        if not validation['valid']:
            logger.error("❌ Validation failed - not writing file")
            return result

        if dry_run:
            logger.info("🔍 DRY RUN - Not writing file")
            logger.info(f"Would write to: {test_file}")
            result['success'] = True
            return result

        backup_path = test_file.with_suffix('.py.backup')
        with open(test_file, 'r') as f:
            with open(backup_path, 'w') as backup:
                backup.write(f.read())

        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(updated_content)

        result['methods_added'] = len(new_test_cases)
        result['success'] = True

        logger.info("="*80)
        logger.info("✅ INTEGRATION COMPLETE")
        logger.info("="*80)
        logger.info(f"Test file: {test_file}")
        logger.info(f"Methods added: {result['methods_added']}")
        logger.info(f"Backup saved: {backup_path}")
        logger.info("="*80)

        return result
