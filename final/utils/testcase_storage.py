"""
Testcase Storage and Parser
Handles storage and retrieval of enhanced testcases
"""

import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime


class TestcaseStorage:
    """
    Manages storage and parsing of enhanced testcases
    """

    def __init__(self, output_dir: Path):
        """
        Initialize storage

        Args:
            output_dir: Output directory for testcases
        """
        self.output_dir = Path(output_dir)
        self.testcases_dir = self.output_dir / 'testcases'
        self.testcases_dir.mkdir(parents=True, exist_ok=True)

    def save_testcases(
        self,
        module: str,
        testcases: List[Dict[str, Any]],
        metadata: Optional[Dict[str, Any]] = None
    ) -> Path:
        """
        Save enhanced testcases to file

        Args:
            module: Module name
            testcases: List of enhanced testcases
            metadata: Optional metadata

        Returns:
            Path to saved file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{module.lower()}_testcases_{timestamp}.json"
        filepath = self.testcases_dir / filename

        data = {
            'module': module,
            'timestamp': datetime.now().isoformat(),
            'testcases': testcases,
            'metadata': metadata or {},
            'count': len(testcases)
        }

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print(f"💾 Saved {len(testcases)} testcases to: {filepath}")
        return filepath

    def load_testcases(self, filepath: Path) -> Dict[str, Any]:
        """
        Load testcases from file

        Args:
            filepath: Path to testcases file

        Returns:
            Testcases data
        """
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        return data

    def get_latest_testcases(self, module: str) -> Optional[Dict[str, Any]]:
        """
        Get latest testcases for a module

        Args:
            module: Module name

        Returns:
            Latest testcases data or None
        """
        pattern = f"{module.lower()}_testcases_*.json"
        files = sorted(self.testcases_dir.glob(pattern), reverse=True)

        if not files:
            return None

        return self.load_testcases(files[0])

    def parse_testcases_to_list(self, testcases_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Parse testcases data into a clean list of JSON objects

        Args:
            testcases_data: Raw testcases data

        Returns:
            List of parsed testcase objects with detailed information
        """
        module = testcases_data.get('module', 'Unknown')
        testcases = testcases_data.get('testcases', [])

        parsed_list = []

        for i, tc in enumerate(testcases, 1):
            parsed_tc = {
                # Basic Info
                'index': i,
                'module': module,
                'testcase_id': tc.get('testcase_id', f'TC{i:03d}'),
                'testcase_name': tc.get('testcase_name', f'Test Case {i}'),

                # Test Details
                'description': tc.get('description', ''),
                'priority': tc.get('priority', 'Medium'),
                'test_flow': tc.get('test_flow', ''),

                # Enhancement Info
                'enhanced': tc.get('enhanced', False),

                # Repository Context
                'repository_context': tc.get('repository_context', {
                    'related_components': [],
                    'data_attributes': [],
                    'file_paths': []
                }),

                # Metadata
                'created_at': testcases_data.get('timestamp', datetime.now().isoformat()),

                # Additional fields for future use
                'status': 'pending',  # For tracking execution
                'automation_ready': tc.get('enhanced', False)
            }

            parsed_list.append(parsed_tc)

        return parsed_list

    def display_testcases_summary(self, testcases_list: List[Dict[str, Any]]):
        """
        Display a formatted summary of testcases

        Args:
            testcases_list: List of testcase objects
        """
        if not testcases_list:
            print("No testcases to display")
            return

        module = testcases_list[0].get('module', 'Unknown')

        print(f"\n{'='*80}")
        print(f"TESTCASES SUMMARY - {module}")
        print(f"{'='*80}")
        print(f"Total Testcases: {len(testcases_list)}\n")

        for tc in testcases_list:
            print(f"{'─'*80}")
            print(f"[{tc['index']}] {tc['testcase_id']}: {tc['testcase_name']}")
            print(f"{'─'*80}")
            print(f"  Priority: {tc['priority']}")
            print(f"  Enhanced: {'✅' if tc['enhanced'] else '❌'}")
            print(f"  Description: {tc['description'][:100]}...")

            repo_ctx = tc.get('repository_context', {})
            if repo_ctx.get('related_components'):
                print(f"  Components: {len(repo_ctx.get('related_components', []))}")
            if repo_ctx.get('data_attributes'):
                print(f"  Data Attributes: {', '.join(repo_ctx.get('data_attributes', [])[:3])}")

            print(f"\n  Test Flow Preview:")
            flow_lines = tc['test_flow'].split('\n')[:3]
            for line in flow_lines:
                if line.strip():
                    print(f"    {line.strip()[:70]}...")

            print()

        print(f"{'='*80}\n")

    def export_to_json(
        self,
        testcases_list: List[Dict[str, Any]],
        output_filename: str
    ) -> Path:
        """
        Export testcases list to a JSON file

        Args:
            testcases_list: List of testcase objects
            output_filename: Output filename

        Returns:
            Path to exported file
        """
        filepath = self.testcases_dir / output_filename

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(testcases_list, f, indent=2, ensure_ascii=False)

        print(f"📤 Exported testcases to: {filepath}")
        return filepath

    def get_testcase_by_id(
        self,
        testcases_list: List[Dict[str, Any]],
        testcase_id: str
    ) -> Optional[Dict[str, Any]]:
        """
        Get a specific testcase by ID

        Args:
            testcases_list: List of testcases
            testcase_id: Testcase ID to find

        Returns:
            Testcase object or None
        """
        for tc in testcases_list:
            if tc['testcase_id'] == testcase_id:
                return tc

        return None

    def filter_by_priority(
        self,
        testcases_list: List[Dict[str, Any]],
        priority: str
    ) -> List[Dict[str, Any]]:
        """
        Filter testcases by priority

        Args:
            testcases_list: List of testcases
            priority: Priority level (High/Medium/Low)

        Returns:
            Filtered testcases
        """
        return [tc for tc in testcases_list if tc.get('priority', '').lower() == priority.lower()]

    def get_enhanced_testcases(
        self,
        testcases_list: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Get only enhanced testcases

        Args:
            testcases_list: List of testcases

        Returns:
            Enhanced testcases only
        """
        return [tc for tc in testcases_list if tc.get('enhanced', False)]
