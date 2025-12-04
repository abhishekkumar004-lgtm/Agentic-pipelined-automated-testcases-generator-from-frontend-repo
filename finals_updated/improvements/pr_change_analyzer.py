#!/usr/bin/env python3
"""
PR Change Analyzer

Analyzes BitBucket PR changes to understand:
1. What files were changed (frontend code)
2. What UI elements were added/removed/modified
3. What modules are affected
4. What test scenarios need to be generated/updated
"""

import os
import re
import requests
import logging
from typing import Dict, List, Any, Optional
from pathlib import Path
import json

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


class PRChangeAnalyzer:
    """Analyze PR changes from BitBucket"""

    def __init__(
        self,
        bitbucket_username: Optional[str] = None,
        bitbucket_token: Optional[str] = None,
        workspace: Optional[str] = None,
        repo_slug: Optional[str] = None
    ):
        self.username = bitbucket_username or os.getenv('BITBUCKET_USERNAME')
        self.token = bitbucket_token or os.getenv('BITBUCKET_TOKEN')
        self.workspace = workspace or os.getenv('BITBUCKET_WORKSPACE')
        self.repo_slug = repo_slug or os.getenv('BITBUCKET_REPO_SLUG')

        # Use Juspay's internal BitBucket (like changelog_generator.py)
        self.base_url = os.getenv('BITBUCKET_BASE_URL', 'https://bitbucket.juspay.net')
        self.project = os.getenv('BITBUCKET_PROJECT', 'JBIZ')

        # Create session with Bearer token auth (like changelog_generator.py)
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        })

    def get_pr_changes(self, pr_id: int) -> List[Dict[str, Any]]:
        """Fetch PR file changes from BitBucket API (more reliable than diff parsing)"""
        logger.info(f"📥 Fetching PR #{pr_id} file changes from BitBucket...")

        if not self.token:
            raise ValueError("BITBUCKET_TOKEN not configured")

        repo = self.repo_slug or 'rescript-euler-dashboard'
        url = f"{self.base_url}/rest/api/1.0/projects/{self.project}/repos/{repo}/pull-requests/{pr_id}/changes"

        all_changes = []
        start = 0
        limit = 100

        while True:
            response = self.session.get(url, params={'start': start, 'limit': limit})

            if response.status_code != 200:
                raise Exception(f"Failed to fetch PR changes: {response.status_code} {response.text}")

            data = response.json()
            changes = data.get('values', [])
            all_changes.extend(changes)

            if data.get('isLastPage', True):
                break

            start = data.get('nextPageStart', start + limit)

        logger.info(f"✅ Fetched {len(all_changes)} file changes")
        return all_changes

    def get_pr_diff(self, pr_id: int) -> str:
        """Fetch PR diff from BitBucket API"""
        logger.info(f"📥 Fetching PR #{pr_id} diff from BitBucket...")

        if not self.token:
            raise ValueError("BITBUCKET_TOKEN not configured")

        # Use internal BitBucket API format (like changelog_generator.py)
        repo = self.repo_slug or 'rescript-euler-dashboard'
        url = f"{self.base_url}/rest/api/1.0/projects/{self.project}/repos/{repo}/pull-requests/{pr_id}/diff"

        response = self.session.get(url, headers={'Accept': 'text/plain'})

        if response.status_code != 200:
            raise Exception(f"Failed to fetch PR diff: {response.status_code} {response.text}")

        logger.info(f"✅ Fetched diff ({len(response.text)} bytes)")
        return response.text

    def get_pr_details(self, pr_id: int) -> Dict[str, Any]:
        """Get PR metadata (title, description, author)"""
        logger.info(f"📥 Fetching PR #{pr_id} details...")

        # Use internal BitBucket API format
        repo = self.repo_slug or 'rescript-euler-dashboard'
        url = f"{self.base_url}/rest/api/1.0/projects/{self.project}/repos/{repo}/pull-requests/{pr_id}"

        response = self.session.get(url)

        if response.status_code != 200:
            raise Exception(f"Failed to fetch PR details: {response.status_code}")

        data = response.json()

        return {
            'id': pr_id,
            'title': data.get('title', ''),
            'description': data.get('description', ''),
            'author': data.get('author', {}).get('user', {}).get('displayName', ''),
            'source_branch': data.get('fromRef', {}).get('displayId', ''),
            'destination_branch': data.get('toRef', {}).get('displayId', ''),
            'state': data.get('state', '')
        }

    def analyze_pr_changes(self, pr_diff: str) -> Dict[str, Any]:
        """
        Deep analysis of PR changes

        Returns comprehensive change analysis:
        - Files changed (with categories)
        - UI elements added/removed/modified
        - Components affected
        - API changes
        - Module mapping
        """
        logger.info("🔍 Analyzing PR changes in detail...")

        analysis = {
            'summary': {
                'total_files': 0,
                'frontend_files': 0,
                'test_files': 0,
                'total_additions': 0,
                'total_deletions': 0
            },
            'files_changed': [],
            'ui_changes': {
                'elements_added': [],
                'elements_removed': [],
                'elements_modified': []
            },
            'components': {
                'added': [],
                'modified': [],
                'removed': []
            },
            'modules_affected': [],
            'test_scenarios_needed': []
        }

        lines = pr_diff.split('\n')
        current_file = None
        current_file_data = None

        for i, line in enumerate(lines):
            if line.startswith('diff --git'):
                if current_file_data:
                    analysis['files_changed'].append(current_file_data)

                # Handle both standard (a/file b/file) and BitBucket Server (src:// dst://) formats
                file_match = re.search(r'(?:dst://|b/)(.+?)(?:\s|$)', line)
                if not file_match:
                    # Fallback: try to extract from src:// format
                    file_match = re.search(r'(?:src://|a/)(.+?)(?:\s|dst://|$)', line)

                if file_match:
                    current_file = file_match.group(1)
                    current_file_data = {
                        'path': current_file,
                        'type': self._categorize_file(current_file),
                        'additions': 0,
                        'deletions': 0,
                        'ui_elements': [],
                        'components': []
                    }
                    analysis['summary']['total_files'] += 1

            elif line.startswith('+++') or line.startswith('---'):
                continue

            elif current_file_data:
                if line.startswith('+') and not line.startswith('+++'):
                    current_file_data['additions'] += 1
                    analysis['summary']['total_additions'] += 1
                    self._analyze_added_line(line[1:], current_file_data, analysis)

                elif line.startswith('-') and not line.startswith('---'):
                    current_file_data['deletions'] += 1
                    analysis['summary']['total_deletions'] += 1
                    self._analyze_removed_line(line[1:], current_file_data, analysis)

        if current_file_data:
            analysis['files_changed'].append(current_file_data)

        analysis['summary']['frontend_files'] = sum(
            1 for f in analysis['files_changed'] if f['type'] in ['jsx', 'tsx', 'component']
        )
        analysis['summary']['test_files'] = sum(
            1 for f in analysis['files_changed'] if f['type'] == 'test'
        )

        analysis['modules_affected'] = self._extract_affected_modules(analysis['files_changed'])

        analysis['test_scenarios_needed'] = self._generate_test_scenarios(analysis)

        logger.info(f"✅ Analysis complete:")
        logger.info(f"   Files: {analysis['summary']['total_files']} ({analysis['summary']['frontend_files']} frontend)")
        logger.info(f"   UI elements added: {len(analysis['ui_changes']['elements_added'])}")
        logger.info(f"   UI elements removed: {len(analysis['ui_changes']['elements_removed'])}")
        logger.info(f"   Components added: {len(analysis['components']['added'])}")
        logger.info(f"   Modules affected: {', '.join(analysis['modules_affected'])}")
        logger.info(f"   Test scenarios needed: {len(analysis['test_scenarios_needed'])}")

        return analysis

    def _categorize_file(self, file_path: str) -> str:
        """Categorize file type"""
        # Frontend files
        if file_path.endswith(('.jsx', '.tsx')):
            return 'jsx' if 'component' in file_path.lower() else 'tsx'
        elif file_path.endswith(('.res', '.resi')):  # ReScript/ReasonML
            return 'rescript'
        elif file_path.endswith(('.js', '.ts', '.vue')):
            return 'js'
        # Test files
        elif file_path.endswith(('.test.js', '.test.ts', '.test.jsx', '.test.tsx', '.spec.js', '.spec.ts')):
            return 'test'
        # Backend files
        elif file_path.endswith('.py'):
            return 'python'
        else:
            return 'other'

    def _analyze_added_line(self, line: str, file_data: Dict, analysis: Dict):
        """Analyze an added line for UI elements and components"""
        stripped = line.strip()

        testid_match = re.search(r'data-testid=["\']([^"\']+)["\']', stripped)
        if testid_match:
            element = testid_match.group(1)
            file_data['ui_elements'].append({'element': element, 'action': 'added'})
            analysis['ui_changes']['elements_added'].append({
                'element': element,
                'file': file_data['path']
            })

        component_patterns = [
            r'(?:const|let|var)\s+(\w+)\s*=\s*\(',
            r'function\s+(\w+)',
            r'class\s+(\w+)',
            r'<(\w+[A-Z]\w*)[\s>]'
        ]

        for pattern in component_patterns:
            match = re.search(pattern, stripped)
            if match:
                component = match.group(1)
                if component and component[0].isupper():
                    file_data['components'].append({'component': component, 'action': 'added'})
                    analysis['components']['added'].append({
                        'name': component,
                        'file': file_data['path']
                    })
                    break

    def _analyze_removed_line(self, line: str, file_data: Dict, analysis: Dict):
        """Analyze a removed line for UI elements"""
        stripped = line.strip()

        testid_match = re.search(r'data-testid=["\']([^"\']+)["\']', stripped)
        if testid_match:
            element = testid_match.group(1)
            file_data['ui_elements'].append({'element': element, 'action': 'removed'})
            analysis['ui_changes']['elements_removed'].append({
                'element': element,
                'file': file_data['path']
            })

    def _extract_affected_modules(self, files: List[Dict]) -> List[str]:
        """Extract module names from file paths"""
        modules = set()

        module_patterns = {
            'payment_links': [r'payment.?link', r'PaymentLink'],
            'payment_forms': [r'payment.?form', r'PaymentForm'],
            'offers': [r'offer', r'Offer'],
            'analytics': [r'analytic', r'Analytics'],
            'users': [r'user', r'User'],
            'settings': [r'setting', r'Settings'],
            'mandate': [r'mandate', r'Mandate'],
            'refunds': [r'refund', r'Refund'],
            'batch_operations': [r'batch', r'Batch'],
            'merchant_observability': [r'merchantObservability', r'merchant.observability', r'MerchantObservability'],
            'pulse': [r'pulse', r'Pulse'],
            'deals': [r'deals', r'Deals', r'lead'],
            'marketplace': [r'marketplace', r'marketPlace', r'MarketPlace'],
        }

        for file_data in files:
            path = file_data['path'].lower()

            for module, patterns in module_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, path, re.IGNORECASE):
                        modules.add(module)
                        break

        # If no modules found, try to extract from path structure
        if not modules:
            for file_data in files:
                path = file_data['path']
                # Extract from path like "app/euler/src/screens/merchantObservability/..."
                parts = path.split('/')
                for part in parts:
                    if part and part not in ['src', 'app', 'screens', 'components', 'utilities', 'utils', 'common', 'euler', 'packages']:
                        # Convert camelCase to snake_case
                        module_name = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', part).lower()
                        if len(module_name) > 3:
                            modules.add(module_name)
                            break

        return sorted(list(modules))

    def _generate_test_scenarios(self, analysis: Dict) -> List[Dict[str, Any]]:
        """
        Generate INDEPENDENT test scenarios based on changes

        Logic:
        - Each UI element change = separate test scenario
        - Each component change = separate test scenario
        - No flow dependency - each test is independent
        - Can be 2-3 tests for small PRs or 15+ for large PRs
        """
        scenarios = []

        # INDEPENDENT TEST: Each new UI element gets its own test
        for elem in analysis['ui_changes']['elements_added']:
            element_name = elem['element']

            # Determine test type based on element name
            if 'button' in element_name.lower() or 'btn' in element_name.lower():
                test_type = 'button_click_test'
                description = f"Verify clicking '{element_name}' button performs expected action"
            elif 'input' in element_name.lower() or 'field' in element_name.lower():
                test_type = 'input_field_test'
                description = f"Verify '{element_name}' field accepts valid input and validates correctly"
            elif 'dropdown' in element_name.lower() or 'select' in element_name.lower():
                test_type = 'dropdown_test'
                description = f"Verify '{element_name}' dropdown shows options and allows selection"
            elif 'modal' in element_name.lower() or 'popup' in element_name.lower():
                test_type = 'modal_test'
                description = f"Verify '{element_name}' modal opens, displays correctly, and closes"
            elif 'table' in element_name.lower() or 'grid' in element_name.lower():
                test_type = 'table_test'
                description = f"Verify '{element_name}' table loads data and supports interactions"
            else:
                test_type = 'element_visibility_test'
                description = f"Verify '{element_name}' is visible and accessible"

            scenarios.append({
                'type': test_type,
                'testCaseId': f"TC_{element_name.upper().replace('-', '_')}",
                'testType': 'functional',
                'priority': 'high',
                'description': description,
                'element': element_name,
                'file': elem['file'],
                'preconditions': ['User is logged in', 'Navigate to module'],
                'stepsToReproduce': self._generate_steps_for_element(element_name, test_type),
                'expectedResult': self._generate_expected_result(element_name, test_type),
                'dataRequirements': [],
                'selectors': []
            })

        # INDEPENDENT TEST: Removed elements
        for elem in analysis['ui_changes']['elements_removed']:
            scenarios.append({
                'type': 'removal_regression_test',
                'testCaseId': f"TC_VERIFY_NO_{elem['element'].upper().replace('-', '_')}",
                'testType': 'regression',
                'priority': 'medium',
                'description': f"Verify flow works correctly after removing '{elem['element']}'",
                'element': elem['element'],
                'file': elem['file'],
                'preconditions': ['User is logged in', 'Navigate to module'],
                'stepsToReproduce': [
                    f"Navigate to page where '{elem['element']}' was located",
                    f"Verify element '{elem['element']}' is not present",
                    "Verify alternative flow works as expected"
                ],
                'expectedResult': f"Module functions correctly without '{elem['element']}'",
                'dataRequirements': [],
                'selectors': []
            })

        # INDEPENDENT TEST: New components
        for comp in analysis['components']['added']:
            scenarios.append({
                'type': 'component_integration_test',
                'testCaseId': f"TC_{comp['name'].upper()}_INTEGRATION",
                'testType': 'integration',
                'priority': 'high',
                'description': f"Verify new component '{comp['name']}' integrates correctly",
                'component': comp['name'],
                'file': comp['file'],
                'preconditions': ['User is logged in', 'Navigate to module'],
                'stepsToReproduce': [
                    f"Navigate to page containing '{comp['name']}' component",
                    f"Verify '{comp['name']}' renders correctly",
                    f"Interact with '{comp['name']}' features",
                    "Verify component state updates correctly"
                ],
                'expectedResult': f"'{comp['name']}' component works as expected",
                'dataRequirements': [],
                'selectors': []
            })

        return scenarios

    def _generate_steps_for_element(self, element_name: str, test_type: str) -> List[str]:
        """Generate test steps based on element type"""
        base_steps = [
            "Navigate to the module page"
        ]

        if test_type == 'button_click_test':
            return base_steps + [
                f"Locate the '{element_name}' button",
                f"Verify button is enabled and clickable",
                f"Click the '{element_name}' button",
                f"Verify expected action occurs (modal opens/form submits/navigation)"
            ]
        elif test_type == 'input_field_test':
            return base_steps + [
                f"Locate the '{element_name}' input field",
                f"Verify field is enabled and accepts input",
                f"Enter valid data into '{element_name}'",
                f"Verify data is accepted",
                f"Enter invalid data (if applicable)",
                f"Verify validation message appears"
            ]
        elif test_type == 'dropdown_test':
            return base_steps + [
                f"Locate the '{element_name}' dropdown",
                f"Click to open dropdown",
                f"Verify dropdown options are displayed",
                f"Select an option",
                f"Verify selection is saved"
            ]
        elif test_type == 'modal_test':
            return base_steps + [
                f"Trigger action to open '{element_name}' modal",
                f"Verify modal opens and displays content",
                f"Interact with modal elements",
                f"Close modal",
                f"Verify modal closes correctly"
            ]
        elif test_type == 'table_test':
            return base_steps + [
                f"Locate the '{element_name}' table",
                f"Verify table loads with data",
                f"Verify table columns are correct",
                f"Test sorting/filtering (if applicable)",
                f"Test pagination (if applicable)"
            ]
        else:
            return base_steps + [
                f"Locate the '{element_name}' element",
                f"Verify element is visible",
                f"Verify element displays correct content"
            ]

    def _generate_expected_result(self, element_name: str, test_type: str) -> str:
        """Generate expected result based on test type"""
        if test_type == 'button_click_test':
            return f"'{element_name}' button click triggers expected action successfully"
        elif test_type == 'input_field_test':
            return f"'{element_name}' field accepts valid input and validates correctly"
        elif test_type == 'dropdown_test':
            return f"'{element_name}' dropdown displays options and allows selection"
        elif test_type == 'modal_test':
            return f"'{element_name}' modal opens, functions, and closes properly"
        elif test_type == 'table_test':
            return f"'{element_name}' table displays data correctly with all interactions working"
        else:
            return f"'{element_name}' element is visible and accessible"

    def _analyze_code_changes_from_diff(self, pr_diff: str, files_changed: List[Dict]) -> List[Dict[str, Any]]:
        """
        Deep analysis of code changes from diff
        Extracts new fields, types, enums, and functional changes
        """
        code_changes = []
        lines = pr_diff.split('\n')
        current_file = None

        for i, line in enumerate(lines):
            if line.startswith('diff --git'):
                file_match = re.search(r'(?:dst://|b/)(.+?)(?:\s|$)', line)
                if file_match:
                    current_file = file_match.group(1)

            elif line.startswith('+') and not line.startswith('+++') and current_file:
                content = line[1:].strip()

                # Detect new type definitions (ReScript/TypeScript)
                if re.match(r'type\s+(\w+)\s*=', content):
                    type_match = re.search(r'type\s+(\w+)\s*=', content)
                    code_changes.append({
                        'type': 'new_type',
                        'name': type_match.group(1),
                        'file': current_file,
                        'line': content
                    })

                # Detect enum values
                elif re.match(r'\|\s+([A-Z_]+)', content):
                    enum_match = re.search(r'\|\s+([A-Z_]+)', content)
                    code_changes.append({
                        'type': 'enum_value',
                        'value': enum_match.group(1),
                        'file': current_file,
                        'line': content
                    })

                # Detect new fields in records/objects
                elif re.search(r'(\w+):\s*option<', content) or re.search(r'(\w+):\s*array<', content):
                    field_match = re.search(r'(\w+):\s*(?:option<|array<)(.+?)>', content)
                    if field_match:
                        code_changes.append({
                            'type': 'new_field',
                            'name': field_match.group(1),
                            'field_type': field_match.group(2),
                            'file': current_file,
                            'line': content
                        })

                # Detect UI rendering changes
                elif 'render' in content.lower() or '<' in content and '>' in content:
                    code_changes.append({
                        'type': 'ui_rendering',
                        'file': current_file,
                        'line': content[:100]
                    })

                # Detect function additions
                elif re.match(r'let\s+(\w+)\s*=', content) or re.match(r'const\s+(\w+)\s*=', content):
                    func_match = re.search(r'(?:let|const)\s+(\w+)\s*=', content)
                    if func_match:
                        code_changes.append({
                            'type': 'new_function',
                            'name': func_match.group(1),
                            'file': current_file,
                            'line': content[:100]
                        })

        return code_changes

    def _generate_test_scenarios_from_deep_analysis(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Generate comprehensive test scenarios from deep analysis
        Uses both UI changes and code changes
        """
        scenarios = []

        # First, add scenarios from UI element changes (existing logic)
        scenarios.extend(self._generate_test_scenarios(analysis))

        # Then, analyze code changes for additional scenarios
        code_changes = analysis.get('code_changes', [])

        # Group code changes by type
        new_types = [c for c in code_changes if c['type'] == 'new_type']
        new_fields = [c for c in code_changes if c['type'] == 'new_field']
        enum_values = [c for c in code_changes if c['type'] == 'enum_value']

        # Generate scenarios for new fields (like agreementExecutionStage)
        field_groups = {}
        for field in new_fields:
            field_name = field['name']
            if field_name not in field_groups:
                field_groups[field_name] = []
            field_groups[field_name].append(field)

        for field_name, occurrences in field_groups.items():
            if len(occurrences) >= 2:  # Field added in multiple places = important feature
                # Find related enums
                related_enums = []
                for change in code_changes:
                    if change['type'] == 'new_type' and field_name.lower() in change.get('name', '').lower():
                        # Find enum values for this type
                        related_enums = [e['value'] for e in enum_values]
                        break

                # Generate comprehensive test scenarios for this field
                files_affected = list(set([o['file'] for o in occurrences]))

                # Scenario 1: Display test
                scenarios.append({
                    'type': 'field_display_test',
                    'testCaseId': f"TC_{field_name.upper()}_DISPLAY",
                    'testType': 'functional',
                    'priority': 'high',
                    'description': f"Verify {field_name} field displays correctly in all views",
                    'field_name': field_name,
                    'files_affected': files_affected,
                    'preconditions': ['User is logged in', 'Navigate to relevant module'],
                    'stepsToReproduce': [
                        f"Navigate to view containing {field_name}",
                        f"Verify {field_name} field is visible",
                        f"Verify {field_name} shows correct value"
                    ],
                    'expectedResult': f"{field_name} field displays correctly with proper formatting",
                    'enum_values': related_enums if related_enums else None
                })

                # Scenario 2: Edit test (if multiple files suggest edit capability)
                if any('editor' in f.lower() or 'edit' in f.lower() or 'form' in f.lower() for f in files_affected):
                    test_steps = [
                        f"Open edit form for the entity",
                        f"Locate {field_name} field/dropdown",
                        f"Update {field_name} value",
                        "Save changes",
                        f"Verify {field_name} updated successfully"
                    ]

                    if related_enums:
                        test_steps.insert(2, f"Test all possible values: {', '.join(related_enums)}")

                    scenarios.append({
                        'type': 'field_edit_test',
                        'testCaseId': f"TC_{field_name.upper()}_EDIT",
                        'testType': 'functional',
                        'priority': 'high',
                        'description': f"Verify {field_name} can be edited and saved",
                        'field_name': field_name,
                        'files_affected': files_affected,
                        'preconditions': ['User is logged in with edit permissions'],
                        'stepsToReproduce': test_steps,
                        'expectedResult': f"{field_name} can be updated and persists correctly",
                        'enum_values': related_enums if related_enums else None
                    })

                # Scenario 3: Filter test (if in table/list view)
                if any('table' in f.lower() or 'list' in f.lower() or 'page' in f.lower() for f in files_affected):
                    scenarios.append({
                        'type': 'field_filter_test',
                        'testCaseId': f"TC_{field_name.upper()}_FILTER",
                        'testType': 'functional',
                        'priority': 'high',
                        'description': f"Verify filtering by {field_name} works correctly",
                        'field_name': field_name,
                        'files_affected': files_affected,
                        'preconditions': ['User is logged in', 'Multiple records with different {field_name} values exist'],
                        'stepsToReproduce': [
                            "Navigate to table/list view",
                            f"Open filter panel",
                            f"Select {field_name} filter",
                            f"Choose specific value(s)",
                            "Apply filter",
                            "Verify results match filter criteria"
                        ],
                        'expectedResult': f"Filter by {field_name} returns only matching records",
                        'enum_values': related_enums if related_enums else None
                    })

                # Scenario 4: All values test (if enum values exist)
                if related_enums and len(related_enums) > 1:
                    scenarios.append({
                        'type': 'field_values_test',
                        'testCaseId': f"TC_{field_name.upper()}_ALL_VALUES",
                        'testType': 'functional',
                        'priority': 'medium',
                        'description': f"Verify all {field_name} values work correctly",
                        'field_name': field_name,
                        'files_affected': files_affected,
                        'enum_values': related_enums,
                        'preconditions': ['User is logged in with edit permissions'],
                        'stepsToReproduce': [
                            f"Test each {field_name} value: {', '.join(related_enums)}",
                            "For each value:",
                            f"  - Set {field_name} to the value",
                            "  - Verify it saves correctly",
                            "  - Verify it displays with correct label",
                            "  - Verify any value-specific behavior"
                        ],
                        'expectedResult': f"All {len(related_enums)} {field_name} values work correctly",
                    })

        return scenarios

    def generate_user_flow_from_pr(
        self,
        pr_id: int,
        llm_client: Any = None
    ) -> str:
        """
        Generate user flow description from PR changes using LLM

        Uses PR title, description, and changes to create flow description
        """
        logger.info(f"🤖 Generating user flow from PR #{pr_id}...")

        pr_details = self.get_pr_details(pr_id)
        pr_diff = self.get_pr_diff(pr_id)
        analysis = self.analyze_pr_changes(pr_diff)

        prompt = f"""
Based on this PR, generate a clear user flow description for test generation.

PR Title: {pr_details['title']}
PR Description: {pr_details['description']}

Changes Summary:
- Files changed: {analysis['summary']['total_files']}
- UI elements added: {len(analysis['ui_changes']['elements_added'])}
- Components added: {len(analysis['components']['added'])}
- Modules affected: {', '.join(analysis['modules_affected'])}

UI Elements Added:
{json.dumps([e['element'] for e in analysis['ui_changes']['elements_added'][:10]], indent=2)}

Components Added:
{json.dumps([c['name'] for c in analysis['components']['added'][:10]], indent=2)}

Generate a concise user flow description (2-5 sentences) that describes:
1. What the user is trying to accomplish
2. The steps they need to take
3. What they should see/verify

Return ONLY the user flow description, nothing else.
"""

        if llm_client:
            user_flow = llm_client.query(
                prompt,
                system="You are a QA expert. Generate clear user flow descriptions for E2E test generation."
            )
            logger.info(f"✅ Generated user flow: {user_flow[:100]}...")
            return user_flow.strip()
        else:
            return f"Test {pr_details['title']} - {pr_details['description']}"

    def analyze_pr_changes_from_api(self, pr_changes: List[Dict[str, Any]], pr_id: int = None) -> Dict[str, Any]:
        """Analyze PR changes from BitBucket changes API (more reliable) with deep diff analysis"""
        logger.info(f"🔍 Analyzing {len(pr_changes)} file changes...")

        analysis = {
            'summary': {
                'total_files': len(pr_changes),
                'frontend_files': 0,
                'test_files': 0,
                'total_additions': 0,
                'total_deletions': 0
            },
            'files_changed': [],
            'ui_changes': {
                'elements_added': [],
                'elements_removed': [],
                'elements_modified': []
            },
            'components': {
                'added': [],
                'modified': [],
                'removed': []
            },
            'modules_affected': [],
            'test_scenarios_needed': [],
            'code_changes': []
        }

        for change in pr_changes:
            if change.get('type') == 'DELETE':
                continue

            path_obj = change.get('path', {})
            file_path = path_obj.get('toString', '')

            if not file_path:
                continue

            file_type = self._categorize_file(file_path)
            file_data = {
                'path': file_path,
                'type': file_type,
                'change_type': change.get('type', 'MODIFY'),
                'additions': 0,
                'deletions': 0,
                'ui_elements': [],
                'components': []
            }

            analysis['files_changed'].append(file_data)

            if file_type in ['jsx', 'tsx', 'rescript', 'js']:
                analysis['summary']['frontend_files'] += 1

                file_name = path_obj.get('name', '')
                if file_name and file_name[0].isupper() and change.get('type') == 'ADD':
                    component_name = file_name.split('.')[0]
                    analysis['components']['added'].append({
                        'name': component_name,
                        'file': file_path
                    })

            if file_type == 'test':
                analysis['summary']['test_files'] += 1

        if pr_id:
            logger.info("🔍 Performing deep diff analysis for code changes...")
            pr_diff = self.get_pr_diff(pr_id)
            deep_analysis = self._analyze_code_changes_from_diff(pr_diff, analysis['files_changed'])
            analysis['code_changes'] = deep_analysis

        analysis['modules_affected'] = self._extract_affected_modules(analysis['files_changed'])
        analysis['test_scenarios_needed'] = self._generate_test_scenarios_from_deep_analysis(analysis)

        logger.info(f"✅ Analysis complete:")
        logger.info(f"   Files: {analysis['summary']['total_files']} ({analysis['summary']['frontend_files']} frontend)")
        logger.info(f"   Components added: {len(analysis['components']['added'])}")
        logger.info(f"   Code changes: {len(analysis['code_changes'])}")
        logger.info(f"   Modules affected: {', '.join(analysis['modules_affected'])}")
        logger.info(f"   Test scenarios needed: {len(analysis['test_scenarios_needed'])}")

        return analysis

    def analyze_pr_for_pipeline(self, pr_id: int) -> Dict[str, Any]:
        """
        Complete PR analysis for pipeline integration

        Returns all information needed for test generation
        """
        logger.info("="*80)
        logger.info(f"🔍 ANALYZING PR #{pr_id} FOR TEST GENERATION")
        logger.info("="*80)

        pr_details = self.get_pr_details(pr_id)
        pr_changes = self.get_pr_changes(pr_id)
        analysis = self.analyze_pr_changes_from_api(pr_changes, pr_id=pr_id)

        result = {
            'pr_id': pr_id,
            'pr_details': pr_details,
            'change_analysis': analysis,
            'modules_to_test': analysis['modules_affected'],
            'test_scenarios': analysis['test_scenarios_needed'],
            'user_flow_hint': f"{pr_details['title']} - {pr_details['description']}",
            'code_changes': analysis.get('code_changes', [])
        }

        logger.info("="*80)
        logger.info("✅ PR ANALYSIS COMPLETE")
        logger.info("="*80)
        logger.info(f"PR: #{pr_id} - {pr_details['title']}")
        logger.info(f"Modules: {', '.join(result['modules_to_test']) if result['modules_to_test'] else 'general'}")
        logger.info(f"Code changes detected: {len(result['code_changes'])}")
        logger.info(f"Test scenarios: {len(result['test_scenarios'])}")

        # Print detailed test scenarios
        if result['test_scenarios']:
            logger.info("\n📋 Generated Test Scenarios:")
            for i, scenario in enumerate(result['test_scenarios'][:10], 1):
                logger.info(f"   {i}. [{scenario.get('priority', 'medium')}] {scenario.get('description', 'N/A')}")
            if len(result['test_scenarios']) > 10:
                logger.info(f"   ... and {len(result['test_scenarios']) - 10} more")

        logger.info("="*80)

        return result


# Standalone test
if __name__ == '__main__':
    analyzer = PRChangeAnalyzer()

    # Test with sample diff
    sample_diff = """
diff --git a/src/PaymentLinks/CreatePaymentLink.jsx b/src/PaymentLinks/CreatePaymentLink.jsx
index abc123..def456 100644
--- a/src/PaymentLinks/CreatePaymentLink.jsx
+++ b/src/PaymentLinks/CreatePaymentLink.jsx
@@ -10,6 +10,8 @@ export const CreatePaymentLink = () => {
   return (
     <div>
       <Input data-testid="amount-input" />
+      <Input data-testid="description-input" />
+      <Button data-testid="save-button">Save</Button>
     </div>
   );
 };
"""

    analysis = analyzer.analyze_pr_changes(sample_diff)
    print(json.dumps(analysis, indent=2))
