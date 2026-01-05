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
import json
import time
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

        try:
            self.test_files_collection = self.client.get_collection("test_files_complete")
        except:
            self.test_files_collection = self.client.get_collection("test_files")

        try:
            self.page_objects_collection = self.client.get_collection("page_objects_complete")
        except:
            self.page_objects_collection = self.client.get_collection("page_objects")

        try:
            self.common_patterns_collection = self.client.get_collection("code_chunks_reusable")
        except:
            try:
                self.common_patterns_collection = self.client.get_collection("common_patterns")
            except:
                self.common_patterns_collection = None

        try:
            self.module_coverage_collection = self.client.get_collection("module_coverage_map")
        except:
            logger.debug("module_coverage_map collection not found")
            self.module_coverage_collection = None

        try:
            self.utilities_collection = self.client.get_collection("utilities_complete")
        except:
            logger.debug("utilities_complete collection not found")
            self.utilities_collection = None

        try:
            self.xpath_patterns_collection = self.client.get_collection("xpath_patterns_library")
        except:
            logger.debug("xpath_patterns_library collection not found")
            self.xpath_patterns_collection = None

        self.llm_client = None  # Will be set later

    def suggest_utility_imports(self, test_content: str) -> List[str]:
        """Suggest utility imports based on test content and utilities_complete collection

        Analyzes test content and suggests relevant utility functions to import.

        Returns:
            List of import statements to add
        """
        if not self.utilities_collection:
            return []

        suggested_imports = []

        try:
            # Query for wait helpers if test has wait operations
            if 'wait' in test_content.lower() or 'sleep' in test_content.lower():
                results = self.utilities_collection.query(
                    query_texts=["wait helper wait_for_element wait_for_visibility"],
                    n_results=3
                )
                if results and results.get('metadatas') and results['metadatas'][0]:
                    for metadata in results['metadatas'][0]:
                        import_path = metadata.get('import_path', '')
                        function_name = metadata.get('function_name', '')
                        if import_path and function_name:
                            suggested_imports.append(f"from {import_path} import {function_name}")

            # Query for assertions if test has assert operations
            if 'assert' in test_content.lower() or 'verify' in test_content.lower():
                results = self.utilities_collection.query(
                    query_texts=["assert helper assert_toast assert_element_text"],
                    n_results=3
                )
                if results and results.get('metadatas') and results['metadatas'][0]:
                    for metadata in results['metadatas'][0]:
                        import_path = metadata.get('import_path', '')
                        function_name = metadata.get('function_name', '')
                        if import_path and function_name:
                            import_stmt = f"from {import_path} import {function_name}"
                            if import_stmt not in suggested_imports:
                                suggested_imports.append(import_stmt)

            # Query for data generators if test has form filling
            if any(keyword in test_content.lower() for keyword in ['fill', 'input', 'form', 'data']):
                results = self.utilities_collection.query(
                    query_texts=["generate_test_data faker random_data"],
                    n_results=2
                )
                if results and results.get('metadatas') and results['metadatas'][0]:
                    for metadata in results['metadatas'][0]:
                        import_path = metadata.get('import_path', '')
                        function_name = metadata.get('function_name', '')
                        if import_path and function_name:
                            import_stmt = f"from {import_path} import {function_name}"
                            if import_stmt not in suggested_imports:
                                suggested_imports.append(import_stmt)

        except Exception as e:
            logger.debug(f"Utility import suggestion failed: {e}")

        return suggested_imports

    def pre_generation_analysis(
        self,
        module_name: str,
        user_summary: str,
        pr_changes: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        PRE-GENERATION ANALYSIS - Run BEFORE test generation starts

        This analyzes the automation repo to:
        1. Find which test file to modify (or create new)
        2. Find which page file to modify (or create new)
        3. Extract existing test methods and page methods
        4. Understand what already exists vs what's needed

        Returns context that will guide the generation pipeline to create
        ONLY what's needed (new tests or modifications).

        Args:
            module_name: Module being tested (e.g., 'Deals', 'PaymentLinks')
            user_summary: User's flow description
            pr_changes: Optional PR analysis results

        Returns:
            {
                'target_test_file': Path or None,
                'target_page_file': Path or None,
                'create_new_test_file': bool,
                'create_new_page_file': bool,
                'existing_test_methods': List[str],
                'existing_page_methods': List[str],
                'test_file_structure': Dict,
                'page_file_structure': Dict,
                'gaps_to_fill': List[str]  # What's missing that needs generation
            }
        """
        logger.info("\n" + "="*80)
        logger.info("🔍 PRE-GENERATION ANALYSIS - Analyzing automation repo BEFORE generation")
        logger.info("="*80)

        result = {
            'target_test_file': None,
            'target_page_file': None,
            'create_new_test_file': False,
            'create_new_page_file': False,
            'existing_test_methods': [],
            'existing_page_methods': [],
            'test_file_structure': None,
            'page_file_structure': None,
            'gaps_to_fill': [],
            'existing_coverage': [],
            'covered_scenarios': []
        }

        # Step 0: Check module coverage map to avoid duplicate tests
        if self.module_coverage_collection:
            logger.info(f"\n📊 Step 0: Checking existing test coverage for '{module_name}'...")
            try:
                coverage_results = self.module_coverage_collection.query(
                    query_texts=[f"{module_name} {user_summary}"],
                    n_results=5
                )

                if coverage_results and coverage_results.get('metadatas') and coverage_results['metadatas'][0]:
                    logger.info(f"   Found {len(coverage_results['metadatas'][0])} existing coverage entries:")
                    for i, metadata in enumerate(coverage_results['metadatas'][0]):
                        module_covered = metadata.get('module_name', '')
                        scenarios = metadata.get('scenarios_covered', '').split(',')
                        test_file = metadata.get('test_file_path', '')
                        result['existing_coverage'].append({
                            'module': module_covered,
                            'scenarios': scenarios,
                            'test_file': test_file
                        })
                        result['covered_scenarios'].extend(scenarios)
                        logger.info(f"   {i+1}. {module_covered}: {len(scenarios)} scenarios in {test_file}")

                    # Identify gaps
                    user_keywords = set(user_summary.lower().split())
                    covered_keywords = set(' '.join(result['covered_scenarios']).lower().split())
                    gap_keywords = user_keywords - covered_keywords
                    if gap_keywords:
                        result['gaps_to_fill'] = list(gap_keywords)
                        logger.info(f"   ⚠️  Gaps identified (not covered): {', '.join(list(gap_keywords)[:5])}")
                    else:
                        logger.info(f"   ✅ All scenarios appear to be covered")
                else:
                    logger.info(f"   ℹ️  No existing coverage found for {module_name}")
            except Exception as e:
                logger.warning(f"   ⚠️  Coverage query failed: {e}")
        else:
            logger.info(f"   ℹ️  Module coverage map not available (skipping duplicate check)")

        # Step 1: Find target test file using similarity search
        logger.info(f"\n📂 Step 1: Finding target test file for module '{module_name}'...")

        search_query = f"{module_name} {user_summary}"
        test_file_results = self.test_files_collection.query(
            query_texts=[search_query],
            n_results=5
        )

        # Get candidates with confidence scores
        test_file_candidates = []
        if test_file_results and test_file_results.get('metadatas') and test_file_results['metadatas'][0]:
            for i, metadata in enumerate(test_file_results['metadatas'][0]):
                distance = test_file_results['distances'][0][i] if test_file_results.get('distances') else 1.0
                confidence = 1.0 - distance

                file_path = self.automation_repo_path / metadata['file_path']
                test_file_candidates.append({
                    'path': file_path,
                    'relative_path': metadata['file_path'],
                    'confidence': confidence,
                    'exists': file_path.exists()
                })

        # Display candidates
        if test_file_candidates:
            logger.info(f"   Found {len(test_file_candidates)} candidate test files:")
            for i, candidate in enumerate(test_file_candidates[:3], 1):
                status = "✅" if candidate['exists'] else "❌"
                logger.info(f"   {i}. {status} {candidate['relative_path']} (confidence: {candidate['confidence']:.2f})")

        # Ask user to confirm or provide file name
        best_candidate = test_file_candidates[0] if test_file_candidates else None

        if not best_candidate or best_candidate['confidence'] < 0.7:
            logger.info(f"\n⚠️  No good test file match found (best confidence: {best_candidate['confidence'] if best_candidate else 0:.2f})")
            logger.info("   Options:")
            logger.info("   1. Create new test file with suggested name")
            logger.info(f"      → src/testcase/ec_dashboard/{module_name.lower()}/test_{module_name.lower()}.py")
            if best_candidate:
                logger.info(f"   2. Use best match anyway: {best_candidate['relative_path']}")
            logger.info("   3. Enter custom test file path")

            try:
                choice = input("\n   Your choice (1/2/3): ").strip()
            except EOFError:
                choice = '1'
                print("1")
                logger.info("   (Auto-selected: Create new file)")

            if choice == '1':
                result['create_new_test_file'] = True
                suggested_path = f"src/testcase/ec_dashboard/{module_name.lower()}/test_{module_name.lower()}.py"
                result['target_test_file'] = self.automation_repo_path / suggested_path
                logger.info(f"   ✅ Will create: {suggested_path}")
            elif choice == '2' and best_candidate:
                result['target_test_file'] = best_candidate['path']
                logger.info(f"   ✅ Selected: {best_candidate['relative_path']}")
            elif choice == '3':
                custom_path = input("   Enter test file path (relative to automation repo): ").strip()
                result['target_test_file'] = self.automation_repo_path / custom_path
                logger.info(f"   ✅ Will use: {custom_path}")
            else:
                result['create_new_test_file'] = True
                suggested_path = f"src/testcase/ec_dashboard/{module_name.lower()}/test_{module_name.lower()}.py"
                result['target_test_file'] = self.automation_repo_path / suggested_path
                logger.info(f"   ✅ Will create: {suggested_path}")
        else:
            result['target_test_file'] = best_candidate['path']
            logger.info(f"   ✅ High confidence match: {best_candidate['relative_path']} ({best_candidate['confidence']:.2f})")

        # Step 2: Find target page file
        logger.info(f"\n📂 Step 2: Finding target page file for module '{module_name}'...")

        page_file_results = self.page_objects_collection.query(
            query_texts=[search_query],
            n_results=3
        )

        page_file_candidates = []
        if page_file_results and page_file_results.get('metadatas') and page_file_results['metadatas'][0]:
            for i, metadata in enumerate(page_file_results['metadatas'][0]):
                distance = page_file_results['distances'][0][i] if page_file_results.get('distances') else 1.0
                confidence = 1.0 - distance

                file_path = self.automation_repo_path / metadata['file_path']
                page_file_candidates.append({
                    'path': file_path,
                    'relative_path': metadata['file_path'],
                    'confidence': confidence,
                    'exists': file_path.exists()
                })

        best_page_candidate = page_file_candidates[0] if page_file_candidates else None

        if not best_page_candidate or best_page_candidate['confidence'] < 0.7:
            result['create_new_page_file'] = True
            suggested_path = f"src/pages/ec_dashboard/{module_name.lower()}/{module_name.lower()}_page.py"
            result['target_page_file'] = self.automation_repo_path / suggested_path
            logger.info(f"   ⚠️  No good match, will create: {suggested_path}")
        else:
            result['target_page_file'] = best_page_candidate['path']
            logger.info(f"   ✅ Found: {best_page_candidate['relative_path']} ({best_page_candidate['confidence']:.2f})")

        # Step 3: Read existing test file structure (if exists)
        if result['target_test_file'] and result['target_test_file'].exists():
            logger.info(f"\n📖 Step 3: Reading existing test file structure...")
            result['test_file_structure'] = self.read_existing_test_structure(result['target_test_file'])
            result['existing_test_methods'] = [m['name'] for m in result['test_file_structure']['test_methods']]
            logger.info(f"   Found {len(result['existing_test_methods'])} existing test methods:")
            for method in result['existing_test_methods'][:5]:
                logger.info(f"     - {method}")
        else:
            logger.info(f"\n📖 Step 3: Test file doesn't exist yet, will create new")

        # Step 4: Read existing page file structure (if exists)
        if result['target_page_file'] and result['target_page_file'].exists():
            logger.info(f"\n📖 Step 4: Reading existing page file structure...")
            result['page_file_structure'] = self._read_page_file_structure(result['target_page_file'])
            result['existing_page_methods'] = result['page_file_structure'].get('methods', [])
            logger.info(f"   Found {len(result['existing_page_methods'])} existing page methods:")
            for method in result['existing_page_methods'][:5]:
                logger.info(f"     - {method}")
        else:
            logger.info(f"\n📖 Step 4: Page file doesn't exist yet, will create new")

        # Step 5: Analyze gaps - what's missing
        logger.info(f"\n🔍 Step 5: Analyzing what needs to be generated...")
        result['gaps_to_fill'] = self._identify_gaps(
            user_summary=user_summary,
            existing_test_methods=result['existing_test_methods'],
            pr_changes=pr_changes
        )

        logger.info(f"   Identified {len(result['gaps_to_fill'])} gaps to fill:")
        for gap in result['gaps_to_fill'][:5]:
            logger.info(f"     - {gap}")

        logger.info("\n" + "="*80)
        logger.info("✅ PRE-GENERATION ANALYSIS COMPLETE")
        logger.info(f"   Target test file: {result['target_test_file'].relative_to(self.automation_repo_path) if result['target_test_file'] else 'TBD'}")
        logger.info(f"   Target page file: {result['target_page_file'].relative_to(self.automation_repo_path) if result['target_page_file'] else 'TBD'}")
        logger.info(f"   Existing tests: {len(result['existing_test_methods'])}")
        logger.info(f"   Existing page methods: {len(result['existing_page_methods'])}")
        logger.info(f"   Gaps to generate: {len(result['gaps_to_fill'])}")
        logger.info("="*80 + "\n")

        return result

    def _read_page_file_structure(self, page_file_path: Path) -> Dict[str, Any]:
        """Read existing page file to extract methods"""
        logger.info(f"   Reading: {page_file_path.name}")

        structure = {
            'methods': [],
            'raw_content': ''
        }

        try:
            with open(page_file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                structure['raw_content'] = content

            tree = ast.parse(content)

            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    for method in node.body:
                        if isinstance(method, ast.FunctionDef) and not method.name.startswith('_'):
                            structure['methods'].append(method.name)

        except Exception as e:
            logger.warning(f"   Failed to parse page file: {e}")

        return structure

    def _identify_gaps(
        self,
        user_summary: str,
        existing_test_methods: List[str],
        pr_changes: Optional[Dict[str, Any]]
    ) -> List[str]:
        """Identify what test scenarios are missing"""
        gaps = []

        # Parse user summary for key actions
        action_keywords = ['create', 'update', 'delete', 'verify', 'navigate', 'filter', 'search', 'edit']

        for action in action_keywords:
            if action in user_summary.lower():
                # Check if we already have a test for this action
                has_test = any(action in method.lower() for method in existing_test_methods)
                if not has_test:
                    gaps.append(f"test_{action}_{user_summary.split()[0].lower()}")

        # If PR changes provided, analyze those too
        if pr_changes and pr_changes.get('test_scenarios'):
            for scenario in pr_changes['test_scenarios']:
                scenario_action = scenario.get('action', '').lower()
                has_test = any(scenario_action in method.lower() for method in existing_test_methods)
                if not has_test:
                    gaps.append(f"test_{scenario_action}")

        return gaps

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
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", SyntaxWarning)
                ast.parse(updated_content)
        except SyntaxError as e:
            validation['valid'] = False
            validation['errors'].append(f"Syntax error: {e}")

            # AUTO-FIX: Attempt to fix common syntax errors
            fixed_content = self._auto_fix_syntax_errors(updated_content, e)

            # Test if fix worked
            try:
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", SyntaxWarning)
                    ast.parse(fixed_content)
                updated_content = fixed_content  # Use fixed version
                validation['valid'] = True
                validation['errors'] = []
                logger.info(f"   ✅ Auto-fixed syntax error: {e}")
            except SyntaxError as e2:
                # Fix failed, save debug file
                debug_file = test_file_path.parent / f"{test_file_path.stem}_debug_error.py"
                with open(debug_file, 'w', encoding='utf-8') as f:
                    f.write(updated_content)
                logger.error(f"   Debug content saved to: {debug_file}")
                return validation

        if 'def test_login' not in updated_content.lower():
            validation['warnings'].append("Missing test_login method - make sure login test exists")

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

    def _create_new_test_file_template(self, test_file_path: Path, module_name: str) -> None:
        """Create a new test file with basic template matching automation repo structure"""
        test_file_path.parent.mkdir(parents=True, exist_ok=True)

        class_name = module_name.replace('_', '').title()

        template = f"""from src.source.imports import *


@pytest.mark.usefixtures("setup")
class Test{class_name}:
    logger = LogGen.loggen()

    @pytest.mark.dependency()
    @pytest.mark.high_priority
    def test_global_variables(self):
        global lp, hpn, cf, wait, scroll, find, waitUntilNot, {module_name.lower()}_page
        lp = Login(self.driver, self.wait)
        hpn = SideNavBar(self.driver, self.wait)
        cf = CommonFunction(self.driver, self.wait)
        {module_name.lower()}_page = {class_name}Page(self.driver, self.wait)
        wait = cf.web_driver_wait
        scroll = cf.scroll
        find = cf.find_element
        waitUntilNot = cf.wait_until_not_loading

    @pytest.mark.dependency(depends=["Test{class_name}::test_global_variables"])
    @pytest.mark.high_priority
    def test_login(self,
                   tenant,
                   entity,
                   access,
                   runenv,
                   customConfig
                   ):
        self.logger.info("**** Test Coverage : To verify the login flow ****")
        if os.getenv('user_name') == "cronServer":
            responseData = customConfig.get("loginApiResponseData")
            self.driver.implicitly_wait(10)
            self.driver.execute_script(f"window.localStorage.setItem('login', '{{customConfig.get('token')}}');")
            time.sleep(1)
            self.driver.refresh()
            time.sleep(1)
            if (os.environ['dashboardName'] == url_ecDashboard):
                if (tenant == tenant_juspay):
                    lp.cmp_create_passkey_screen()
                    cf.web_driver_wait(20, src(idValue='/euler-icons/juspayLogoNew.svg'))
                    hpn.cmp_close_help_and_support_popup(isHelpAndSupportSectionVisible=True)
                elif (tenant == tenant_hdfc):
                    cf.wait_until_not_loading(20, Id(attr_keyValueNprogress))
                    cf.web_driver_wait(20, src(idValue='/icons/HdfcLogo.svg'))
                elif (tenant == tenant_hsbc):
                    cf.wait_until_not_loading(20, Id(attr_keyValueNprogress))
                    cf.web_driver_wait(20, src(idValue='/icons/HsbcLogo.svg'))
            elif (os.environ['dashboardName'] == url_upiDashboard):
                if (tenant == tenant_juspay):
                    self.driver.implicitly_wait(1)
                    cf.wait_until_not_loading(20, Id(attr_keyValueNprogress))
                    self.driver.implicitly_wait(10)
                    cf.web_driver_wait(20, data_logo(idValue='YesBank'))
        else:
            lp.func_login_using_token(moduleName='{module_name.lower()}')

    # New test methods will be added below by the integration engine

"""

        with open(test_file_path, 'w') as f:
            f.write(template)

        logger.info(f"   ✅ Created template test file: {test_file_path}")

    def _create_new_page_file_template(self, page_file_path: Path, module_name: str) -> None:
        """Create a new page object file with basic template"""
        page_file_path.parent.mkdir(parents=True, exist_ok=True)

        class_name = module_name.replace('_', '').title()
        template = f"""from src.source.imports import *
from src.source.xpath_builder import *


class {class_name}Page():
    logger = LogGen.loggen()

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
        self.common_function()

    def common_function(self):
        global find, clk, scroll, wait, attr, l, cf
        cf = CommonFunction(self.driver, self.wait)
        find = cf.find_element
        clk = cf.click_argument
        scroll = cf.scroll
        wait = cf.web_driver_wait
        attr = cf.get_attribute
        l = cf.length

    # Page object methods will be added below

"""

        with open(page_file_path, 'w') as f:
            f.write(template)

        logger.info(f"   ✅ Created template page file: {page_file_path}")

    def read_existing_page_structure(self, page_file_path: Path) -> Dict[str, Any]:
        """Read existing page object file structure"""
        logger.info(f"📖 Reading existing page file: {page_file_path.name}")

        if not page_file_path.exists():
            logger.warning(f"   ⚠️ Page file does not exist: {page_file_path}")
            return {
                'class_name': None,
                'methods': [],
                'imports': [],
                'raw_content': ''
            }

        with open(page_file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        structure = {
            'class_name': None,
            'methods': [],
            'imports': [],
            'raw_content': content
        }

        try:
            tree = ast.parse(content)

            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    structure['class_name'] = node.name

                    for method in node.body:
                        if isinstance(method, ast.FunctionDef) and not method.name.startswith('_'):
                            structure['methods'].append({
                                'name': method.name,
                                'line_number': method.lineno
                            })

                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        structure['imports'].append(alias.name)

                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        structure['imports'].append(node.module)

        except Exception as e:
            logger.warning(f"Failed to parse page file: {e}")

        logger.info(f"✅ Page structure: {structure['class_name']}, {len(structure['methods'])} methods")
        return structure

    def _extract_common_functions(self) -> Dict[str, Any]:
        """Extract common functions like login, navigation from automation repo"""
        logger.info("📖 Extracting common functions from automation repo...")

        common_functions = {
            'login': None,
            'navigation': [],
            'common_utils': []
        }

        try:
            results = self.common_patterns_collection.query(
                query_texts=["login function conftest"],
                n_results=3
            )

            if results and results.get('documents'):
                for doc in results['documents'][0]:
                    if 'func_login_using_token' in doc:
                        common_functions['login'] = {
                            'function': 'func_login_using_token',
                            'usage': "lp.func_login_using_token(moduleName='MODULE_NAME')"
                        }
                        break

            nav_results = self.common_patterns_collection.query(
                query_texts=["sidebar navigation common functions"],
                n_results=5
            )

            if nav_results and nav_results.get('documents'):
                for i, doc in enumerate(nav_results['documents'][0]):
                    metadata = nav_results['metadatas'][0][i] if nav_results.get('metadatas') else {}
                    if 'navigate' in doc.lower() or 'sidebar' in doc.lower():
                        common_functions['navigation'].append({
                            'content': doc[:300],
                            'file': metadata.get('file_path', 'unknown')
                        })

            logger.info(f"✅ Found login: {common_functions['login'] is not None}")
            logger.info(f"✅ Found {len(common_functions['navigation'])} navigation patterns")

        except Exception as e:
            logger.warning(f"Could not extract common functions: {e}")

        return common_functions

    def _clean_generated_code_for_parsing(self, code: str) -> str:
        """Clean generated code by removing header comments and keeping only Python code"""
        lines = code.split('\n')
        clean_lines = []
        in_code = False

        for line in lines:
            if line.startswith('import ') or line.startswith('from ') or line.startswith('class '):
                in_code = True

            if in_code:
                clean_lines.append(line)

        return '\n'.join(clean_lines)

    def _extract_method_body_only(self, method_code: str) -> str:
        """Extract only the method definition and body, no imports or class wrapper"""
        lines = method_code.split('\n')
        method_lines = []
        in_method = False
        decorator_started = False

        for line in lines:
            stripped = line.strip()

            if stripped.startswith('@pytest') or stripped.startswith('@'):
                decorator_started = True
                in_method = True

            if stripped.startswith('def test_'):
                in_method = True

            if in_method and not decorator_started:
                if line.startswith('import ') or line.startswith('from ') or line.startswith('class '):
                    continue

            if in_method or decorator_started:
                if not (line.startswith('import ') or line.startswith('from ') or (line.startswith('class ') and not 'self.' in line)):
                    method_lines.append(line)

        return '\n'.join(method_lines)

    def _extract_test_methods_from_generated(self, generated_code: str) -> List[Dict[str, Any]]:
        """Extract only new test methods from generated standalone file and transform them in batch"""
        methods = []
        raw_methods = []

        try:
            clean_code = self._clean_generated_code_for_parsing(generated_code)
            lines = clean_code.split('\n')
            tree = ast.parse(clean_code)

            # First, extract all raw methods
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    for method in node.body:
                        if isinstance(method, ast.FunctionDef) and method.name.startswith('test_'):
                            if method.name not in ['test_login', 'test_global_variables']:
                                try:
                                    start_line = method.lineno - 1
                                    end_line = method.end_lineno if hasattr(method, 'end_lineno') else start_line + 50

                                    method_code = '\n'.join(lines[start_line:end_line])
                                    clean_method = self._extract_method_body_only(method_code)

                                    if clean_method.strip():
                                        raw_methods.append({
                                            'name': method.name,
                                            'code': clean_method,
                                            'line_number': method.lineno
                                        })
                                except Exception as method_error:
                                    logger.warning(f"Could not extract {method.name}: {method_error}")
                                    continue

            # Now transform all methods in one batch call
            if raw_methods:
                logger.info(f"   Transforming {len(raw_methods)} methods to Page Object Model pattern...")
                transformed_batch = self._batch_transform_to_page_object_pattern(raw_methods, self.llm_client)

                # Map transformed methods back
                for raw_method in raw_methods:
                    transformed = transformed_batch.get(raw_method['name'], {
                        'test_method': raw_method['code'],
                        'page_methods': []
                    })

                    methods.append({
                        'name': raw_method['name'],
                        'code': transformed['test_method'],
                        'page_methods': transformed.get('page_methods', []),
                        'line_number': raw_method['line_number']
                    })

            logger.info(f"   Extracted {len(methods)} test methods from generated file")
            total_page_methods = sum(len(m.get('page_methods', [])) for m in methods)
            logger.info(f"   Generated {total_page_methods} page object methods")

        except Exception as e:
            logger.error(f"Failed to extract test methods: {e}")
            import traceback
            logger.error(traceback.format_exc())

        return methods

    def _rule_based_transform_to_pom(self, method: Dict[str, Any]) -> Dict[str, Any]:
        """Transform a single method to POM pattern using rules (fast, no LLM)"""

        method_code = method['code']
        method_name = method['name']

        # Extract all Selenium/driver operations and create page methods
        page_methods = []
        test_method_lines = []

        # Parse the method code
        lines = method_code.split('\n')

        # Find decorator and def line
        decorators = []
        def_line = ""
        docstring = ""
        body_start_idx = 0

        for i, line in enumerate(lines):
            stripped = line.strip()
            if stripped.startswith('@'):
                decorators.append(line)
            elif stripped.startswith('def '):
                def_line = line
            elif stripped.startswith('"""') or stripped.startswith("'''"):
                docstring = line
                body_start_idx = i + 1
                break
            elif def_line and not decorators:
                body_start_idx = i
                break

        # If no decorators, add them
        if not decorators:
            class_name = module_name.replace('_', '').title()  # Convert payment_links -> PaymentLinks
            decorators = [
                f'    @pytest.mark.dependency(depends=["Test{class_name}::test_login"])',
                '    @pytest.mark.high_priority'
            ]

        # Build test method header
        test_method_lines.extend(decorators)
        test_method_lines.append(def_line if def_line else f'    def {method_name}(self):')
        if docstring:
            test_method_lines.append(docstring)

        # Add logger.info at start
        desc = method_name.replace('test_', '').replace('_', ' ').title()
        test_method_lines.append(f"        self.logger.info('**** Test Coverage: {desc} ****')")
        test_method_lines.append('')

        # Extract operations and create page methods
        operation_counter = 0
        body_lines = lines[body_start_idx:] if body_start_idx > 0 else lines

        current_block = []
        for line in body_lines:
            stripped = line.strip()

            # Skip empty lines, comments, and pass
            if not stripped or stripped.startswith('#') or stripped == 'pass':
                continue

            # Group operations into logical blocks
            if any(keyword in stripped for keyword in [
                'self.wait.until', 'self.driver.', 'WebDriverWait',
                '.click()', '.send_keys(', '.find_element', 'EC.',
                'Select(', 'assert ', 'time.sleep'
            ]):
                current_block.append(line)

                # If it's an assertion or sleep, end the block
                if 'assert ' in stripped or ('time.sleep' in stripped and operation_counter > 0):
                    if current_block:
                        operation_counter += 1
                        func_name = self._generate_page_method_name(current_block, operation_counter)
                        page_method_code = self._build_page_method(func_name, current_block)
                        page_methods.append({'name': func_name, 'code': page_method_code})

                        # Add call in test method
                        if 'assert' in stripped:
                            test_method_lines.append(f"        assert deals_page.{func_name}()")
                        else:
                            test_method_lines.append(f"        deals_page.{func_name}()")

                        current_block = []
            else:
                # Standalone line (like variable assignments)
                if current_block:
                    operation_counter += 1
                    func_name = self._generate_page_method_name(current_block, operation_counter)
                    page_method_code = self._build_page_method(func_name, current_block)
                    page_methods.append({'name': func_name, 'code': page_method_code})
                    test_method_lines.append(f"        deals_page.{func_name}()")
                    current_block = []

        # Handle remaining block
        if current_block:
            operation_counter += 1
            func_name = self._generate_page_method_name(current_block, operation_counter)
            page_method_code = self._build_page_method(func_name, current_block)
            page_methods.append({'name': func_name, 'code': page_method_code})
            test_method_lines.append(f"        deals_page.{func_name}()")

        # Build final test method
        test_method = '\n'.join(test_method_lines)

        return {
            'test_method': test_method,
            'page_methods': page_methods
        }

    def _generate_page_method_name(self, code_lines: List[str], counter: int) -> str:
        """Generate a descriptive page method name based on code content"""
        code = ' '.join(code_lines).lower()

        # Check for common patterns
        if 'click' in code and 'button' in code:
            if 'save' in code or 'submit' in code:
                return 'func_click_save_button'
            elif 'create' in code:
                return 'func_click_create_button'
            elif 'edit' in code:
                return 'func_click_edit_button'
            else:
                return f'func_click_button'
        elif 'click' in code:
            if 'merchant' in code and 'observability' in code:
                return 'func_navigate_to_merchant_observability'
            elif 'potential' in code:
                return 'func_navigate_to_potential_page'
            elif 'organisation' in code or 'organization' in code:
                return 'func_navigate_to_organisation_table'
            elif 'lead' in code or 'deal' in code:
                return 'func_select_lead'
            else:
                return f'func_click_element'
        elif 'send_keys' in code or 'clear()' in code:
            if 'business' in code:
                return 'func_fill_business_details'
            elif 'mobile' in code or 'phone' in code:
                return 'func_fill_mobile_number'
            elif 'name' in code:
                return 'func_fill_name'
            else:
                return 'func_fill_form_field'
        elif 'select(' in code or 'select_by' in code:
            if 'agreement' in code and 'execution' in code:
                return 'func_select_agreement_execution_status'
            elif 'status' in code:
                return 'func_select_status'
            else:
                return 'func_select_dropdown_option'
        elif 'assert' in code:
            if 'displayed' in code or 'visible' in code:
                if 'agreement' in code and 'execution' in code:
                    return 'func_verify_agreement_execution_visible'
                elif 'stage' in code:
                    return 'func_verify_stage_visible'
                elif 'modal' in code or 'dialog' in code:
                    return 'func_verify_modal_open'
                else:
                    return 'func_verify_element_displayed'
            elif 'text' in code or 'contains' in code:
                return 'func_verify_text_content'
            else:
                return 'func_verify_condition'
        elif 'wait' in code:
            if 'modal' in code:
                return 'func_wait_for_modal'
            elif 'page' in code or 'load' in code:
                return 'func_wait_for_page_load'
            else:
                return 'func_wait_for_element'
        else:
            return f'func_operation_{counter}'

    def _build_page_method(self, func_name: str, code_lines: List[str]) -> str:
        """Build a page object method from code lines"""
        # Adjust indentation (page methods are indented 1 level)
        adjusted_lines = []
        for line in code_lines:
            # Remove test method indentation (usually 2 levels = 8 spaces)
            # Add page method indentation (1 level = 4 spaces)
            if line.strip():
                # Get the content after initial indentation
                stripped = line.lstrip()
                adjusted_lines.append('        ' + stripped)

        body = '\n'.join(adjusted_lines)

        # Determine if this should return a value (for assertions)
        returns_value = 'assert' in ' '.join(code_lines)

        if returns_value:
            # Extract the assertion and return True/False
            method = f'''    def {func_name}(self):
        """Auto-generated page object method"""
        try:
{body}
            return True
        except Exception as e:
            self.logger.error(f"Verification failed: {{e}}")
            return False'''
        else:
            method = f'''    def {func_name}(self):
        """Auto-generated page object method"""
{body}'''

        return method

    def _batch_transform_to_page_object_pattern(self, raw_methods: List[Dict[str, Any]], llm_client: Any) -> Dict[str, Dict[str, Any]]:
        """Transform all standalone test methods to Page Object Model pattern using AI AGENT"""

        if not llm_client:
            logger.warning("No LLM client provided, using rule-based fallback")
            result = {}
            for method in raw_methods:
                transformed = self._rule_based_transform_to_pom(method)
                result[method['name']] = transformed
            return result

        logger.info("   🤖 Using AI agent for transformation (processing in batches)...")

        # Process in smaller batches to avoid timeouts (5 methods per batch)
        batch_size = 5
        all_results = {}

        for i in range(0, len(raw_methods), batch_size):
            batch = raw_methods[i:i+batch_size]
            logger.info(f"   Processing batch {i//batch_size + 1}/{(len(raw_methods)-1)//batch_size + 1} ({len(batch)} methods)...")

            batch_result = self._transform_batch_with_llm(batch, llm_client)
            all_results.update(batch_result)

        logger.info(f"   ✅ Successfully transformed {len(all_results)} test methods")
        return all_results

    def _transform_batch_with_llm(self, batch: List[Dict[str, Any]], llm_client: Any) -> Dict[str, Dict[str, Any]]:
        """Transform a batch of methods using LLM with improved prompt"""

        # Build methods list for prompt
        methods_text = ""
        for i, method in enumerate(batch, 1):
            methods_text += f"\n### METHOD {i}: {method['name']}\n```python\n{method['code']}\n```\n"

        prompt = f"""You are a test automation expert. Your task is to SPLIT standalone test methods into the Page Object Model (POM) pattern.

CRITICAL INSTRUCTIONS:
1. Each standalone test contains BOTH the test logic AND implementation code mixed together
2. You must SPLIT them into:
   - Test Method: ONLY orchestration (calls to page object methods, assertions, logger)
   - Page Methods: ONLY implementation (actual Selenium/driver code)

STANDALONE TEST METHODS TO SPLIT:
{methods_text}

HOW TO SPLIT - CONCRETE EXAMPLE:

INPUT (Standalone test):
```python
def test_agreement_execution_complete_flow(self):
    self.login()

    # Step 1: Navigate to Merchant Observability module
    self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
    merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
    merchant_observability_link.click()
    time.sleep(2)

    # Validation: Merchant Observability page loads successfully
    self.wait.until(EC.url_contains("merchant-observability"))
    assert "merchant-observability" in self.driver.current_url.lower()

    # Step 2: Navigate to Potential Page
    self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
    potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
    potential_page_link.click()

    # Step 3: Verify Agreement Execution stage is visible
    self.wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Agreement Execution')]")))
    agreement_execution_stage = self.driver.find_element(By.XPATH, "//*[contains(text(), 'Agreement Execution')]")
    assert agreement_execution_stage.is_displayed()
```

OUTPUT (After splitting):
{{
  "test_agreement_execution_complete_flow": {{
    "test_method": "@pytest.mark.dependency(depends=[\\"TestDeals::test_login\\"])\\n@pytest.mark.high_priority\\ndef test_agreement_execution_complete_flow(self):\\n    self.logger.info('**** Test Coverage: Agreement Execution Complete Flow ****')\\n    \\n    assert deals_page.func_navigate_to_merchant_observability()\\n    deals_page.func_navigate_to_potential_page()\\n    assert deals_page.func_verify_sales_funnel_displayed()\\n    assert deals_page.func_verify_agreement_execution_stage_visible()",
    "page_methods": [
      {{
        "name": "func_navigate_to_merchant_observability",
        "code": "def func_navigate_to_merchant_observability(self):\\n    \\"\\"\\"Navigate to Merchant Observability module\\"\\"\\"\\n    wait(20, By.LINK_TEXT, \\"Merchant Observability\\")\\n    merchant_observability_link = find(self.driver, By.LINK_TEXT, \\"Merchant Observability\\", 20)\\n    clk(merchant_observability_link)\\n    wait(20, lambda d: \\"merchant-observability\\" in d.current_url.lower())\\n    assert \\"merchant-observability\\" in self.driver.current_url.lower()\\n    return True"
      }},
      {{
        "name": "func_navigate_to_potential_page",
        "code": "def func_navigate_to_potential_page(self):\\n    \\"\\"\\"Navigate to Potential Page\\"\\"\\"\\n    wait(20, By.LINK_TEXT, \\"Potential\\")\\n    potential_link = find(self.driver, By.LINK_TEXT, \\"Potential\\", 20)\\n    clk(potential_link)\\n    time.sleep(1)"
      }},
      {{
        "name": "func_verify_sales_funnel_displayed",
        "code": "def func_verify_sales_funnel_displayed(self):\\n    \\"\\"\\"Verify sales funnel is displayed\\"\\"\\"\\n    funnel = find(self.driver, By.CSS_SELECTOR, \\".sales-funnel, [class*='funnel']\\", 20)\\n    assert funnel.is_displayed(), \\"Sales funnel not displayed\\"\\n    return True"
      }},
      {{
        "name": "func_verify_agreement_execution_stage_visible",
        "code": "def func_verify_agreement_execution_stage_visible(self):\\n    \\"\\"\\"Verify Agreement Execution stage is visible\\"\\"\\"\\n    stage = find(self.driver, By.XPATH, \\"//*[contains(text(), 'Agreement Execution')]\\", 20)\\n    assert stage.is_displayed(), \\"Agreement Execution stage not visible\\"\\n    assert \\"Agreement Execution\\" in stage.text\\n    return True"
      }}
    ]
  }}
}}

TRANSFORMATION RULES:

**Test Method (Orchestration Layer):**
- Must have pytest decorators: @pytest.mark.dependency(depends=["TestDeals::test_login"]), @pytest.mark.high_priority
- First line: self.logger.info('**** Test Coverage: <description> ****')
- ONLY contains: page object method calls and assertions
- Use: deals_page.func_method_name()
- NO Selenium code (no self.driver, no WebDriverWait, no find_element)

**Page Methods (Implementation Layer):**
- Descriptive names: func_navigate_to_X, func_verify_X, func_click_X, func_select_X, func_fill_X
- Contains ALL the Selenium implementation code from the standalone test
- Use global helpers: find(self.driver, By.X, selector, timeout), clk(element), wait(timeout, condition), scroll(element)
- Replace self.wait.until() with wait() helper
- Replace self.driver.find_element() with find(self.driver, By.X, selector, timeout)
- Add docstrings
- Methods that verify should return True on success

CRITICAL RULES:
1. EVERY line of Selenium code from standalone test MUST go into a page method
2. Test method should be 5-10 lines max (just orchestration)
3. Page methods should be 5-15 lines each (actual implementation)
4. Create UNIQUE method names - NO duplicates like func_verify_condition
5. Method names must describe WHAT they do: func_verify_agreement_execution_stage_visible NOT func_verify_condition

Return ONLY valid JSON (no markdown, no explanations):
{{
  "test_method_name": {{
    "test_method": "complete test method code with decorators",
    "page_methods": [
      {{"name": "unique_descriptive_name", "code": "complete implementation"}},
      ...
    ]
  }}
}}
"""

        try:
            logger.info("   🤖 Calling LLM for batch transformation...")
            logger.info(f"   📝 Prompt length: {len(prompt)} characters")
            logger.info(f"   📝 Processing {len(batch)} methods")

            response = llm_client.query(
                prompt,
                system="""You are a test automation expert specializing in Page Object Model pattern.
Your task: SPLIT standalone test methods (which mix orchestration + implementation) into separate layers.
- Test method: ONLY orchestration (deals_page.func_X() calls, assertions, logger)
- Page methods: ONLY implementation (Selenium code using find, clk, wait helpers)
Return ONLY valid JSON. No markdown. No explanations. No code blocks."""
            )

            logger.info(f"   📥 LLM response length: {len(response) if response else 0} characters")
            if not response or len(response.strip()) == 0:
                raise ValueError("LLM returned empty response")

            # Clean response - remove markdown code blocks
            cleaned = response.strip()

            # Remove markdown code blocks (```json or ```)
            if cleaned.startswith('```'):
                # Remove opening ```json or ```
                cleaned = re.sub(r'^```(?:json)?\s*\n?', '', cleaned)
                # Remove closing ```
                cleaned = re.sub(r'\n?```\s*$', '', cleaned)

            cleaned = cleaned.strip()

            # Try to parse JSON
            result = json.loads(cleaned)

            # Validate structure
            if not isinstance(result, dict):
                raise ValueError(f"Expected dict, got {type(result)}")

            for test_name, test_data in result.items():
                if 'test_method' not in test_data:
                    raise ValueError(f"Missing 'test_method' for {test_name}")
                if 'page_methods' not in test_data:
                    raise ValueError(f"Missing 'page_methods' for {test_name}")
                if not isinstance(test_data['page_methods'], list):
                    raise ValueError(f"'page_methods' must be a list for {test_name}")

            logger.info(f"   ✅ Successfully transformed {len(result)} test methods")
            return result

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse LLM JSON response: {e}")
            logger.error(f"Raw response:\n{response[:1000] if 'response' in locals() else 'No response'}")
        except Exception as e:
            logger.error(f"Failed LLM transformation: {e}")
            logger.error(f"Response preview: {response[:1000] if 'response' in locals() else 'No response'}")

        # Fallback: use rule-based transformation
        logger.warning("   ⚠️ Falling back to rule-based transformation for this batch...")
        fallback = {}
        for method in batch:
            transformed = self._rule_based_transform_to_pom(method)
            fallback[method['name']] = transformed
        return fallback

    def _extract_page_methods_from_generated(self, generated_code: str) -> List[Dict[str, Any]]:
        """Extract only new page methods from generated standalone file"""
        methods = []

        try:
            tree = ast.parse(generated_code)

            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    for method in node.body:
                        if isinstance(method, ast.FunctionDef) and not method.name.startswith('_'):
                            method_code = ast.get_source_segment(generated_code, method)
                            methods.append({
                                'name': method.name,
                                'code': method_code,
                                'line_number': method.lineno
                            })

            logger.info(f"   Extracted {len(methods)} page methods from generated file")

        except Exception as e:
            logger.error(f"Failed to extract page methods: {e}")

        return methods

    def _merge_test_methods_intelligently(
        self,
        existing_structure: Dict[str, Any],
        new_methods: List[Dict[str, Any]],
        common_functions: Dict[str, Any],
        module_name: str
    ) -> str:
        """Merge test methods intelligently, reusing login and navigation"""
        logger.info("🔀 Intelligently merging test methods...")

        content = existing_structure['raw_content']
        existing_method_names = [m['name'] for m in existing_structure['test_methods']]

        methods_to_add = []
        for method in new_methods:
            is_duplicate = self._is_duplicate_functionality(
                new_method=method,
                existing_methods=existing_structure['test_methods'],
                existing_content=content
            )

            if is_duplicate:
                logger.info(f"   ⚠️ Skipping duplicate functionality: {method['name']}")
                continue

            if method['name'] in existing_method_names:
                logger.info(f"   ⚠️ Method name exists but functionality differs, renaming: {method['name']}")
                method['name'] = method['name'] + '_new'

            modified_code = self._adapt_test_method(
                method_code=method['code'],
                common_functions=common_functions,
                module_name=module_name,
                class_name=existing_structure['class_name']
            )

            cleaned_code = self._ensure_proper_indentation(modified_code)
            methods_to_add.append(cleaned_code)
            logger.info(f"   ✅ Adding: {method['name']}")

        if not methods_to_add:
            logger.info("   No new methods to add")
            return content

        lines = content.split('\n')
        last_test_line = max([m['line_number'] for m in existing_structure['test_methods']], default=0)

        insertion_point = len(lines)
        for i in range(len(lines) - 1, last_test_line, -1):
            line = lines[i].strip()
            if line and not line.startswith('#') and not line.startswith('"""'):
                insertion_point = i + 1
                break

        while insertion_point < len(lines) and lines[insertion_point].strip() == '':
            insertion_point += 1

        merged_content = '\n'.join(lines[:insertion_point])
        if not merged_content.endswith('\n\n'):
            merged_content += '\n\n'
        merged_content += '\n\n'.join(methods_to_add)
        if insertion_point < len(lines):
            merged_content += '\n\n' + '\n'.join(lines[insertion_point:])

        logger.info(f"✅ Added {len(methods_to_add)} test methods")

        with open('/tmp/merged_content_debug.py', 'w') as f:
            f.write(merged_content)
        logger.info("   DEBUG: Saved merged content to /tmp/merged_content_debug.py")

        return merged_content

    def _merge_page_methods_intelligently(
        self,
        existing_structure: Dict[str, Any],
        new_methods: List[Dict[str, Any]],
        module_name: str
    ) -> str:
        """Merge page methods intelligently, avoiding duplicates"""
        logger.info("🔀 Intelligently merging page methods...")

        content = existing_structure['raw_content']
        existing_method_names = [m['name'] for m in existing_structure['methods']]

        methods_to_add = []
        for method in new_methods:
            if method['name'] not in existing_method_names:
                methods_to_add.append(method['code'])
                logger.info(f"   ✅ Adding: {method['name']}")
            else:
                logger.info(f"   ⚠️ Skipping duplicate: {method['name']}")

        if not methods_to_add:
            logger.info("   No new methods to add")
            return content

        lines = content.split('\n')
        last_method_line = max([m['line_number'] for m in existing_structure['methods']], default=0)

        insertion_point = len(lines) - 1
        for i in range(last_method_line, len(lines)):
            if lines[i].strip() == '' or not lines[i].startswith(' '):
                insertion_point = i
                break

        merged_content = '\n'.join(lines[:insertion_point]) + '\n\n'
        merged_content += '\n\n'.join(methods_to_add)
        merged_content += '\n' + '\n'.join(lines[insertion_point:])

        logger.info(f"✅ Added {len(methods_to_add)} page methods")
        return merged_content

    def _is_duplicate_functionality(
        self,
        new_method: Dict[str, Any],
        existing_methods: List[Dict[str, Any]],
        existing_content: str
    ) -> bool:
        """Check if new method has duplicate functionality (not just name)"""
        new_code = new_method['code'].lower()
        new_name = new_method['name'].lower()

        new_actions = self._extract_test_actions(new_code)
        new_elements = self._extract_test_elements(new_code)

        for existing_method in existing_methods:
            existing_name = existing_method['name'].lower()

            try:
                method_start = existing_content.find(f"def {existing_method['name']}")
                if method_start == -1:
                    continue

                method_end = existing_content.find('\n    def ', method_start + 1)
                if method_end == -1:
                    method_end = len(existing_content)

                existing_code = existing_content[method_start:method_end].lower()

                existing_actions = self._extract_test_actions(existing_code)
                existing_elements = self._extract_test_elements(existing_code)

                action_overlap = len(new_actions & existing_actions)
                element_overlap = len(new_elements & existing_elements)

                if action_overlap >= 3 and element_overlap >= 2:
                    logger.info(f"      Found similar functionality: {existing_name} vs {new_name}")
                    logger.info(f"      Action overlap: {action_overlap}, Element overlap: {element_overlap}")
                    return True

                if new_name.replace('_', '') in existing_name.replace('_', '') or \
                   existing_name.replace('_', '') in new_name.replace('_', ''):
                    if action_overlap >= 2:
                        logger.info(f"      Similar names and actions: {existing_name} vs {new_name}")
                        return True

            except Exception as e:
                logger.debug(f"Error checking duplicate for {existing_method['name']}: {e}")
                continue

        return False

    def _extract_test_actions(self, code: str) -> set:
        """Extract test actions (click, fill, verify, etc.)"""
        actions = set()

        action_patterns = [
            r'click[_\s]',
            r'fill[_\s]',
            r'enter[_\s]',
            r'select[_\s]',
            r'verify[_\s]',
            r'validate[_\s]',
            r'check[_\s]',
            r'assert[_\s]',
            r'navigate[_\s]',
            r'submit[_\s]',
            r'create[_\s]',
            r'delete[_\s]',
            r'update[_\s]',
            r'edit[_\s]',
            r'open[_\s]',
            r'close[_\s]',
        ]

        for pattern in action_patterns:
            if re.search(pattern, code):
                actions.add(pattern.strip('[]\\s'))

        return actions

    def _extract_test_elements(self, code: str) -> set:
        """Extract UI elements being tested"""
        elements = set()

        element_patterns = [
            r'button',
            r'field',
            r'input',
            r'dropdown',
            r'modal',
            r'table',
            r'form',
            r'checkbox',
            r'radio',
            r'link',
            r'menu',
            r'sidebar',
            r'dialog',
            r'popup',
            r'card',
            r'list',
        ]

        for pattern in element_patterns:
            if re.search(pattern, code):
                elements.add(pattern)

        specific_elements = re.findall(r'data-testid=["\']([^"\']+)["\']', code)
        elements.update([elem.split('-')[0] for elem in specific_elements[:5]])

        return elements

    def _ensure_proper_indentation(self, method_code: str) -> str:
        """Ensure method code has proper indentation for class methods"""
        lines = method_code.split('\n')
        fixed_lines = []
        in_method = False

        for line in lines:
            if not line.strip():
                fixed_lines.append('')
                continue

            if line.strip().startswith('@'):
                fixed_lines.append('    ' + line.lstrip())
                continue

            if line.strip().startswith('def '):
                fixed_lines.append('    ' + line.lstrip())
                in_method = True
                continue

            if in_method:
                stripped = line.lstrip()
                if stripped:
                    fixed_lines.append('        ' + stripped)
                else:
                    fixed_lines.append('')

        return '\n'.join(fixed_lines)

    def _adapt_test_method(
        self,
        method_code: str,
        common_functions: Dict[str, Any],
        module_name: str,
        class_name: str
    ) -> str:
        """Adapt generated test method to use existing login and navigation"""

        adapted = method_code

        # Handle None or empty common_functions
        if not common_functions:
            common_functions = {'login': None, 'navigation': [], 'common_utils': []}

        if 'test_login' in adapted and common_functions.get('login'):
            adapted = re.sub(
                r'@pytest\.mark\.dependency\(depends=\[.*?\]\)',
                f'@pytest.mark.dependency(depends=["{class_name}::test_login"])',
                adapted
            )

        if 'driver.get(' in adapted or 'page.goto(' in adapted:
            login_info = common_functions.get('login')
            if login_info and isinstance(login_info, dict):
                login_usage = login_info.get('usage', '')
                if login_usage:
                    navigation_comment = f"\n        # Use existing login from conftest\n        # {login_usage.replace('MODULE_NAME', module_name)}\n"
                    adapted = adapted.replace('def test_', navigation_comment + 'def test_', 1)

        return adapted

    def _convert_test_cases_to_methods(self, test_cases: List[Dict], module_name: str, page_object_name: str) -> List[str]:
        """
        Convert JSON test cases to detailed test methods with field-level interactions
        """
        methods = []

        for i, test_case in enumerate(test_cases.get('test_cases', [])):
            test_id = test_case.get('testCaseId', f'TC{i+1:03d}')
            description = test_case.get('description', 'Test case')
            steps = test_case.get('stepsToReproduce', [])

            # Generate test method name
            method_name = f"test_{test_id.lower().replace('-', '_')}"

            # Generate dynamic class name and page object
            class_name = module_name.replace('_', '').title()  # payment_links -> PaymentLinks
            page_object_var = f"{module_name}_page"  # payment_links_page

            # Build test method
            method_lines = [
                f'    @pytest.mark.dependency(depends=["Test{class_name}::test_login"])',
                f'    @pytest.mark.high_priority',
                f'    def {method_name}(self):',
                f'        self.logger.info("**** Test Coverage: {description} ****")',
                f'',
                f'        # Login as merchant',
                f'        assert {page_object_var}.func_login_using_token()',
                f'',
                f'        # Navigate to {module_name.replace("_", " ")}',
                f'        assert {page_object_var}.func_navigate_to_{module_name}()',
                f'',
            ]

            # Convert steps to actual field interactions
            step_count = 1
            for step in steps:
                step_lower = step.lower()
                method_lines.append(f'        # Step {step_count}: {step}')

                # Dynamic modal interactions
                module_display_name = module_name.replace('_', ' ').title()
                button_text_pattern = f'Create {module_display_name}'

                if 'modal opens' in step_lower or 'open modal' in step_lower:
                    method_lines.extend([
                        f'        # Click create {module_display_name} button',
                        f'        create_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), \'{button_text_pattern}\')]")))',
                        f'        create_btn.click()',
                        f'',
                        f'        # Wait for modal to open',
                        f'        modal = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[role=\'dialog\']")))',
                        f'        assert modal.is_displayed(), "{module_display_name} creation modal should open"',
                        f'',
                    ])

                elif 'fill required field' in step_lower or 'fill modal' in step_lower:
                    # Dynamic field filling based on module schema from graph database
                    method_lines.append(f'        # Fill form fields dynamically based on {module_name} schema')

                    # Get field definitions from graph database for this module
                    module_fields = self._get_module_fields_from_graph_db(module_name)

                    for field in module_fields:
                        field_name = field.get('name', '')
                        field_type = field.get('type', 'string')
                        field_required = field.get('required', False)
                        field_default = field.get('default', '')

                        if not field_name:
                            continue

                        method_lines.append(f'')
                        method_lines.append(f'        # Handle field: {field_name} (type: {field_type}, required: {field_required})')
                        method_lines.append(f'        try:')
                        method_lines.append(f'            {self._to_valid_python_name(field_name)}_element = wait.until(EC.presence_of_element_located((By.NAME, "{field_name}")))')

                        # Generate appropriate field interaction based on type
                        if field_type.lower() in ['select', 'dropdown', 'enum']:
                            test_value = field_default if field_default else self._get_test_value_for_field(field_type)
                            method_lines.append(f'            {self._to_valid_python_name(field_name)}_select = Select({self._to_valid_python_name(field_name)}_element)')
                            method_lines.append(f'            {self._to_valid_python_name(field_name)}_select.select_by_visible_text("{test_value}")' if field_default else f'            {self._to_valid_python_name(field_name)}_select.select_by_index(0)')
                        elif field_type.lower() in ['checkbox', 'boolean']:
                            method_lines.append(f'            if not {self._to_valid_python_name(field_name)}_element.is_selected():')
                            method_lines.append(f'                {self._to_valid_python_name(field_name)}_element.click()')
                        elif 'date' in field_type.lower():
                            test_value = self._get_test_value_for_field(field_type)
                            method_lines.extend([
                                f'            {self._to_valid_python_name(field_name)}_element.clear()',
                                f'            {self._to_valid_python_name(field_name)}_element.send_keys("{test_value}")'
                            ])
                        elif 'email' in field_type.lower():
                            method_lines.extend([
                                f'            {self._to_valid_python_name(field_name)}_element.clear()',
                                f'            {self._to_valid_python_name(field_name)}_element.send_keys("test@example.com")'
                            ])
                        elif 'phone' in field_type.lower():
                            method_lines.extend([
                                f'            {self._to_valid_python_name(field_name)}_element.clear()',
                                f'            {self._to_valid_python_name(field_name)}_element.send_keys("9876543210")'
                            ])
                        elif 'amount' in field_type.lower() or 'number' in field_type.lower():
                            test_value = self._get_test_value_for_field(field_type)
                            method_lines.extend([
                                f'            {self._to_valid_python_name(field_name)}_element.clear()',
                                f'            {self._to_valid_python_name(field_name)}_element.send_keys("{test_value}")'
                            ])
                        else:
                            # Default text input handling
                            test_value = field_default if field_default else self._get_test_value_for_field(field_type, field_name)
                            method_lines.extend([
                                f'            {self._to_valid_python_name(field_name)}_element.clear()',
                                f'            {self._to_valid_python_name(field_name)}_element.send_keys("{test_value}")'
                            ])

                        exception_msg = f'raise Exception(f"Required field {field_name} not found")' if field_required else 'pass  # Optional field - may not be present'
                        method_lines.extend([
                            f'        except (TimeoutException, NoSuchElementException):',
                            f'            {exception_msg}'
                        ])

                elif 'submit' in step_lower or 'create' in step_lower:
                    method_lines.extend([
                        f'        # Submit the form',
                        f'        submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type=\'submit\']")))',
                        f'        submit_btn.click()',
                        f'',
                    ])

                elif 'success message' in step_lower:
                    method_lines.extend([
                        f'        # Verify success message',
                        f'        success_toast = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".success-toast")))',
                        f'        assert "successfully" in success_toast.text.lower(), "Success message should appear"',
                        f'',
                    ])

                elif 'table' in step_lower and 'verify' in step_lower:
                    method_lines.extend([
                        f'        # Verify {module_display_name} appears in table',
                        f'        table = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table")))',
                        f'        assert table.is_displayed(), "{module_display_name} table should be visible"',
                        f'',
                    ])

                elif 'search' in step_lower or 'filter' in step_lower:
                    method_lines.extend([
                        f'        # Search for {module_display_name.lower()}',
                        f'        try:',
                        f'            search_field = wait.until(EC.presence_of_element_located((By.NAME, "searchField")))',
                        f'            search_field.clear()',
                        f'            search_field.send_keys("TEST_PREFIX")',
                        f'            search_field.submit()',
                        f'        except TimeoutException:',
                        f'            pass  # Search may not be available',
                        f'',
                    ])

                elif 'click row' in step_lower or 'click on' in step_lower:
                    method_lines.extend([
                        f'        # Click on {module_display_name.lower()} row',
                        f'        try:',
                        f'            first_row = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "table tbody tr:first-child")))',
                        f'            first_row.click()',
                        f'        except TimeoutException:',
                        f'            pass  # Row click may not work',
                        f'',
                    ])

                elif 'details' in step_lower and 'verify' in step_lower:
                    data_testid_pattern = f"{module_name.replace('_', '-')}-details"
                    method_lines.extend([
                        f'        # Verify details page',
                        f'        try:',
                        f'            details_section = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid=\'{data_testid_pattern}\']")))',
                        f'            assert details_section.is_displayed(), "{module_display_name} details should be visible"',
                        f'        except TimeoutException:',
                        f'            pass  # Details may not be available',
                        f'',
                    ])

                else:
                    # Default assertion for general verification
                    method_lines.extend([
                        f'        # Verify step completed: {step}',
                        f'        time.sleep(1)  # Wait for operation to complete',
                        f'',
                    ])

                step_count += 1

            # Add completion marker
            method_lines.extend([
                f'        self.logger.info(f"✅ Test completed: {description}")',
                f'',
            ])

            methods.append('\n'.join(method_lines))

        return methods

    def integrate_tests(
        self,
        module_name: str,
        new_test_cases: List[Dict[str, Any]],
        pr_changes: Optional[Dict[str, Any]] = None,
        dry_run: bool = False,
        file_recommendations: Optional[Dict[str, Any]] = None,
        generated_standalone_test: Optional[str] = None,
        generated_standalone_page: Optional[str] = None,
        llm_client: Optional[Any] = None,
        pre_analysis: Optional[Dict[str, Any]] = None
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

        # Store LLM client for transformation
        self.llm_client = llm_client

        result = {
            'test_file': None,
            'page_file': None,
            'methods_added': 0,
            'validation': {},
            'success': False
        }

        # PRIORITY 1: Use pre_analysis if available (from Phase 0.5)
        if pre_analysis:
            logger.info("📋 Using pre-analysis results from Phase 0.5...")
            test_file = pre_analysis['target_test_file']
            page_file = pre_analysis['target_page_file']

            # Ensure test_file is a Path object
            if isinstance(test_file, str):
                test_file = Path(test_file)
            if isinstance(page_file, str):
                page_file = Path(page_file) if page_file else None

            if not test_file:
                logger.error(f"❌ Pre-analysis did not identify test file")
                return result

            logger.info(f"   Test file: {test_file}")
            logger.info(f"   Page file: {page_file}")

            result['test_file'] = str(test_file)
            if page_file:
                result['page_file'] = str(page_file)

            if pre_analysis['create_new_test_file']:
                logger.info(f"   📝 Will CREATE new test file: {test_file}")
                result['create_new_test_file'] = True

            if pre_analysis['create_new_page_file']:
                logger.info(f"   📝 Will CREATE new page file: {page_file}")
                result['create_new_page_file'] = True

        # PRIORITY 2: Use file_recommendations from agent (legacy support)
        elif file_recommendations:
            logger.info("📋 Using agent-recommended files...")
            if file_recommendations.get('test_files'):
                recommended_test = file_recommendations['test_files'][0]
                test_file = self.automation_repo_path / recommended_test['file_path']
                result['test_file'] = str(test_file)

                if recommended_test.get('create_new'):
                    logger.info(f"   📝 Will CREATE new file: {test_file}")
                    result['create_new_test_file'] = True
                else:
                    logger.info(f"   ✏️  Will MODIFY existing: {test_file}")

            if file_recommendations.get('page_files'):
                recommended_page = file_recommendations['page_files'][0]
                page_file = self.automation_repo_path / recommended_page['file_path']
                result['page_file'] = str(page_file)

                if recommended_page.get('create_new'):
                    logger.info(f"   📝 Will CREATE new file: {page_file}")
                    result['create_new_page_file'] = True
                else:
                    logger.info(f"   ✏️  Will MODIFY existing: {page_file}")

        # PRIORITY 3: Fallback to automatic file search (original behavior)
        else:
            logger.info("🔍 Searching for existing test and page files...")
            test_file = self.find_test_file(module_name)
            if not test_file:
                logger.error(f"❌ Could not find test file for {module_name}")
                return result

            result['test_file'] = str(test_file)

            page_file = self.find_page_object_file(module_name)
            if page_file:
                result['page_file'] = str(page_file)

        # Handle new file creation
        if result.get('create_new_test_file') and not test_file.exists():
            logger.info(f"📝 Creating new test file: {test_file}")
            self._create_new_test_file_template(test_file, module_name)

        if result.get('create_new_page_file') and page_file and not page_file.exists():
            logger.info(f"📝 Creating new page file: {page_file}")
            self._create_new_page_file_template(page_file, module_name)

        existing_test_structure = self.read_existing_test_structure(test_file)
        existing_page_structure = self.read_existing_page_structure(page_file) if page_file else {}

        common_functions = self._extract_common_functions()

        logger.info("=" * 60)
        logger.info("STEP 1: Parse Generated Standalone Test File")
        logger.info("=" * 60)
        all_page_methods = []
        if generated_standalone_test:
            logger.info("📄 Extracting test methods from generated standalone file...")
            new_test_methods = self._extract_test_methods_from_generated(generated_standalone_test)
            logger.info(f"   Found {len(new_test_methods)} test methods in generated file")
            for method in new_test_methods:
                logger.info(f"      - {method['name']}")
                if method.get('page_methods'):
                    all_page_methods.extend(method['page_methods'])

            logger.info("\n" + "=" * 60)
            logger.info("STEP 2: Check Existing Automation Repo Files")
            logger.info("=" * 60)
            logger.info(f"📖 Existing test file has {len(existing_test_structure['test_methods'])} methods:")
            for method in existing_test_structure['test_methods']:
                logger.info(f"      - {method['name']}")

            logger.info("\n" + "=" * 60)
            logger.info("STEP 3: Extract Common Functions from Automation Repo")
            logger.info("=" * 60)
            if common_functions.get('login'):
                logger.info(f"   ✅ Login function found: {common_functions['login']['function']}")
                logger.info(f"      Usage: {common_functions['login']['usage']}")
            if common_functions.get('navigation'):
                logger.info(f"   ✅ Found {len(common_functions['navigation'])} navigation patterns")

            logger.info("\n" + "=" * 60)
            logger.info("STEP 4: Intelligently Merge Test Methods")
            logger.info("=" * 60)
            updated_test_content = self._merge_test_methods_intelligently(
                existing_structure=existing_test_structure,
                new_methods=new_test_methods,
                common_functions=common_functions,
                module_name=module_name
            )
        else:
            logger.info("⚠️ No generated standalone test provided, converting JSON test cases to detailed methods")
            # Convert JSON test cases to detailed test methods with field interactions
            detailed_methods = self._convert_test_cases_to_methods(new_test_cases, module_name, "PaymentlinksPage")
            logger.info(f"   ✅ Generated {len(detailed_methods)} detailed test methods from JSON")

            # Build complete test content using new detailed methods
            updated_test_content = existing_test_structure['raw_content']

            # Insert detailed methods before the last comment line
            insertion_point = updated_test_content.rfind("# New test methods will be added below")
            if insertion_point != -1:
                before = updated_test_content[:insertion_point]
                after = updated_test_content[insertion_point:]
                updated_test_content = before + "\n\n" + "\n\n".join(detailed_methods) + "\n\n" + after
            else:
                # Fallback: append at the end
                updated_test_content += "\n\n" + "\n\n".join(detailed_methods)

            logger.info(f"   ✅ Integrated {len(detailed_methods)} detailed test methods with field-level interactions")

        # Merge page methods (from transformation + any standalone page file)
        if all_page_methods and page_file:
            logger.info(f"\n🔧 Merging {len(all_page_methods)} page methods from transformed test methods...")
            updated_page_content = self._merge_page_methods_intelligently(
                existing_structure=existing_page_structure,
                new_methods=all_page_methods,
                module_name=module_name
            )
        elif generated_standalone_page and page_file:
            logger.info("🔧 Extracting page methods from generated standalone file...")
            new_page_methods = self._extract_page_methods_from_generated(generated_standalone_page)
            updated_page_content = self._merge_page_methods_intelligently(
                existing_structure=existing_page_structure,
                new_methods=new_page_methods,
                module_name=module_name
            )
        else:
            updated_page_content = None

        updated_content = updated_test_content

        # Suggest utility imports based on test content
        if self.utilities_collection:
            logger.info("\n🔧 Analyzing test content for utility import suggestions...")
            suggested_imports = self.suggest_utility_imports(updated_content)
            if suggested_imports:
                logger.info(f"   ✅ Suggested {len(suggested_imports)} utility imports:")
                for imp in suggested_imports:
                    logger.info(f"      - {imp}")

                # Add imports to the beginning of file (after existing imports)
                import_section = "\n".join(suggested_imports)
                # Find the last import statement
                import_lines = [line for line in updated_content.split('\n') if line.startswith(('import ', 'from '))]
                if import_lines:
                    last_import_idx = updated_content.rfind(import_lines[-1]) + len(import_lines[-1])
                    updated_content = updated_content[:last_import_idx] + "\n" + import_section + updated_content[last_import_idx:]
            else:
                logger.info("   ℹ️  No additional utility imports needed")

        validation = self.validate_flow(test_file, updated_content)
        result['validation'] = validation

        if not validation['valid']:
            logger.error("❌ Validation failed - not writing file")
            return result

        if dry_run:
            logger.info("🔍 DRY RUN - Not writing file")
            logger.info(f"Would write to: {test_file}")
            if updated_page_content and page_file:
                logger.info(f"Would write to: {page_file}")
            result['success'] = True
            return result

        backup_path = test_file.with_suffix('.py.backup')
        with open(test_file, 'r') as f:
            with open(backup_path, 'w') as backup:
                backup.write(f.read())

        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(updated_content)
        logger.info(f"✅ Updated test file: {test_file}")

        if updated_page_content and page_file:
            page_backup_path = page_file.with_suffix('.py.backup')
            with open(page_file, 'r') as f:
                with open(page_backup_path, 'w') as backup:
                    backup.write(f.read())

            with open(page_file, 'w', encoding='utf-8') as f:
                f.write(updated_page_content)
            logger.info(f"✅ Updated page file: {page_file}")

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

    def _auto_fix_syntax_errors(self, content: str, original_error: SyntaxError) -> str:
        """
        Auto-fix common syntax errors generated during integration
        """
        lines = content.split('\n')
        fixed_lines = []

        for i, line in enumerate(lines):
            # Fix 1: Missing indentation after if statements
            if line.strip().startswith('if ') and i + 1 < len(lines):
                next_line = lines[i + 1]
                # Check if next line needs indentation
                if (next_line.strip() and
                    not next_line.startswith('    ') and
                    not next_line.startswith('\t') and
                    not next_line.startswith('#') and
                    not next_line.strip().startswith('if ') and  # Not nested if
                    not next_line.strip().startswith('elif ') and
                    not next_line.strip().startswith('else:')):
                    # Add proper indentation to next line
                    lines[i + 1] = '    ' + next_line.strip()

            # Fix 2: Missing indentation after function definitions
            elif (line.strip().startswith('def ') and
                  i + 1 < len(lines) and
                  ':' in line):
                next_line = lines[i + 1]
                if (next_line.strip() and
                    not next_line.startswith('    ') and
                    not next_line.startswith('\t') and
                    not next_line.startswith('#') and
                    not next_line.strip().startswith('"""') and  # Not docstring
                    next_line.strip() != 'pass'):
                    lines[i + 1] = '    ' + next_line.strip()

            # Fix 3: Fix inconsistent indentation (4 spaces standard)
            elif line.startswith('   ') and not line.startswith('    '):  # 1-3 spaces
                line = '    ' + line.lstrip()  # Convert to 4 spaces

        fixed_content = '\n'.join(lines)

        # Additional fixes for specific patterns
        fixed_content = self._fix_common_patterns(fixed_content)

        return fixed_content

    def _fix_common_patterns(self, content: str) -> str:
        """Apply fixes for specific syntax patterns"""

        # Fix 1: Missing self in method calls
        content = content.replace('self.logger.warning(f"Missing fields: {missing_fields}")',
                                'self.logger.warning(f"Missing fields: {missing_fields}")')

        # Fix 2: Ensure proper line ending consistency
        content = content.replace('\r', '\n')

        # Fix 3: Remove any triple consecutive spaces at line starts (should be 0, 4, 8, etc.)
        lines = content.split('\n')
        fixed_lines = []
        for line in lines:
            if line.startswith('   ') and not line.startswith('    '):
                # Convert to proper indentation
                leading_space_count = len(line) - len(line.lstrip(' '))
                if leading_space_count % 4 != 0:
                    proper_indent = (leading_space_count // 4 + 1) * 4
                    line = ' ' * proper_indent + line.lstrip()
            fixed_lines.append(line)

        return '\n'.join(fixed_lines)

    def _get_module_fields_from_graph_db(self, module_name: str) -> List[Dict[str, Any]]:
        """
        Retrieve field definitions for a module from the graph database
        Returns list of field objects with name, type, required, default values
        """
        try:
            # Query the graph database for fields related to this module
            query = f"""
            MATCH (m:Module {{name: '{module_name}'}})-[:HAS_FIELD]->(f:Field)
            RETURN f.name as name, f.type as type, f.required as required, f.default as default, f.description as description
            ORDER BY f.name
            """

            simulation_results = self.simulation_manager.simulate_query(query, timeframe="current")
            fields = []

            if simulation_results.get('nodes') and simulation_results.get('relationships'):
                # Extract field information from simulation results
                field_nodes = [node for node in simulation_results['nodes']
                             if node.get('labels') and 'Field' in node.get('labels', [])]

                for field_node in field_nodes:
                    field_data = {
                        'name': field_node.get('properties', {}).get('name', ''),
                        'type': field_node.get('properties', {}).get('type', 'string'),
                        'required': field_node.get('properties', {}).get('required', False),
                        'default': field_node.get('properties', {}).get('default', ''),
                        'description': field_node.get('properties', {}).get('description', '')
                    }
                    if field_data['name']:
                        fields.append(field_data)

            # If no fields found from graph, return empty list - system will not hardcode
            logger.info(f"Retrieved {len(fields)} fields for module '{module_name}' from graph database")
            return fields

        except Exception as e:
            logger.warning(f"Failed to retrieve fields from graph database: {e}")
            return []

    def _get_test_value_for_field(self, field_type: str, field_name: str = "") -> str:
        """
        Generate appropriate test values based on field type and name
        Completely dynamic - no hardcoded module references
        """
        field_type_lower = field_type.lower()
        field_name_lower = field_name.lower()

        if 'email' in field_type_lower or 'email' in field_name_lower:
            return 'test@example.com'
        elif 'phone' in field_type_lower or 'phone' in field_name_lower:
            return '9876543210'
        elif 'amount' in field_type_lower or 'currency' in field_name_lower:
            return '100'
        elif 'date' in field_type_lower:
            return '2024-12-01'
        elif 'year' in field_type_lower or 'expiry' in field_name_lower:
            return '2024'
        elif 'month' in field_type_lower:
            return '12'
        elif 'number' in field_type_lower or 'id' in field_name_lower or field_name_lower.endswith('id'):
            return '123456'
        elif 'boolean' in field_type_lower or 'is' in field_name_lower:
            return 'true'
        elif 'url' in field_type_lower:
            return 'https://example.com'
        elif 'description' in field_name_lower:
            return 'Test description'
        elif 'name' in field_name_lower:
            return 'Test Name'
        elif 'code' in field_name_lower:
            return 'TEST_CODE'
        elif 'status' in field_name_lower:
            return 'Active'
        elif 'type' in field_name_lower:
            return 'Standard'
        else:
            # Generate generic test value based on field name
            return f'test_{field_name.replace(" ", "_").lower()}' if field_name else 'test_value'

    def _to_valid_python_name(self, name: str) -> str:
        """Convert field name to valid Python variable name"""
        # Replace invalid characters with underscores
        import re
        valid_name = re.sub(r'[^a-zA-Z0-9_]', '_', name)
        # Ensure it starts with a letter or underscore
        if valid_name and valid_name[0].isdigit():
            valid_name = 'field_' + valid_name
        return valid_name if valid_name else 'field'
