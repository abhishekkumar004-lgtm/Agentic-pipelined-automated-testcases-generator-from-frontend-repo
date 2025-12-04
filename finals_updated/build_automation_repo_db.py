#!/usr/bin/env python3
"""
Build Vector DB for Data Automation Testing Repository

Focused on:
- Test files (src/testcase/ec_dashboard/**/*.py)
- Page object files (src/pages/ec_dashboard/**/*.py)
- Login patterns (conftest.py)
- Common functions and utilities

This creates a specialized DB to understand existing test structure.
"""

import os
import sys
import argparse
from pathlib import Path
from typing import List, Dict, Any
import chromadb
from chromadb.config import Settings
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


class AutomationRepoVectorDB:
    """Build vector DB from data automation testing repository"""

    def __init__(self, repo_path: str, db_path: str = "./automation_repo_vector_db"):
        self.repo_path = Path(repo_path)
        self.db_path = db_path

        if not self.repo_path.exists():
            raise ValueError(f"Repository path does not exist: {repo_path}")

        self.client = chromadb.PersistentClient(
            path=db_path,
            settings=Settings(anonymized_telemetry=False)
        )

        self.test_files_collection = self.client.get_or_create_collection("test_files")
        self.page_objects_collection = self.client.get_or_create_collection("page_objects")
        self.common_patterns_collection = self.client.get_or_create_collection("common_patterns")

    def extract_test_methods(self, file_path: Path, content: str) -> List[Dict[str, Any]]:
        """Extract test methods from test file"""
        methods = []
        lines = content.split('\n')

        current_method = None
        current_code = []

        for i, line in enumerate(lines, 1):
            if line.strip().startswith('def test_'):
                if current_method:
                    methods.append({
                        'name': current_method,
                        'code': '\n'.join(current_code),
                        'line_start': i - len(current_code)
                    })

                current_method = line.strip().split('(')[0].replace('def ', '')
                current_code = [line]
            elif current_method and line and not line[0].isspace() and not line.strip().startswith('@'):
                methods.append({
                    'name': current_method,
                    'code': '\n'.join(current_code),
                    'line_start': i - len(current_code)
                })
                current_method = None
                current_code = []
            elif current_method:
                current_code.append(line)

        if current_method:
            methods.append({
                'name': current_method,
                'code': '\n'.join(current_code),
                'line_start': len(lines) - len(current_code)
            })

        return methods

    def extract_page_methods(self, file_path: Path, content: str) -> List[Dict[str, Any]]:
        """Extract page object methods"""
        methods = []
        lines = content.split('\n')

        current_method = None
        current_code = []

        for i, line in enumerate(lines, 1):
            if line.strip().startswith('def ') and not line.strip().startswith('def __'):
                if current_method:
                    methods.append({
                        'name': current_method,
                        'code': '\n'.join(current_code),
                        'line_start': i - len(current_code)
                    })

                current_method = line.strip().split('(')[0].replace('def ', '')
                current_code = [line]
            elif current_method and line and not line[0].isspace() and line.strip() and not line.strip().startswith('class'):
                methods.append({
                    'name': current_method,
                    'code': '\n'.join(current_code),
                    'line_start': i - len(current_code)
                })
                current_method = None
                current_code = []
            elif current_method:
                current_code.append(line)

        if current_method:
            methods.append({
                'name': current_method,
                'code': '\n'.join(current_code),
                'line_start': len(lines) - len(current_code)
            })

        return methods

    def index_test_files(self):
        """Index all test files from ec_dashboard testcases"""
        test_dir = self.repo_path / "src" / "testcase" / "ec_dashboard"

        if not test_dir.exists():
            logger.warning(f"Test directory not found: {test_dir}")
            return

        logger.info(f"Indexing test files from: {test_dir}")

        test_files = list(test_dir.rglob("test_*.py"))
        logger.info(f"Found {len(test_files)} test files")

        for test_file in test_files:
            try:
                with open(test_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                module_name = test_file.parent.name if test_file.parent.name != 'ec_dashboard' else test_file.stem
                methods = self.extract_test_methods(test_file, content)

                for method in methods:
                    doc_id = f"{test_file.stem}_{method['name']}"

                    self.test_files_collection.add(
                        ids=[doc_id],
                        documents=[method['code']],
                        metadatas=[{
                            'file_path': str(test_file.relative_to(self.repo_path)),
                            'module': module_name,
                            'test_method': method['name'],
                            'line_start': method['line_start'],
                            'type': 'test_method'
                        }]
                    )

                logger.info(f"✅ Indexed {len(methods)} methods from {test_file.name}")

            except Exception as e:
                logger.error(f"Failed to index {test_file}: {e}")

    def index_page_objects(self):
        """Index page object files"""
        pages_dir = self.repo_path / "src" / "pages" / "ec_dashboard"

        if not pages_dir.exists():
            logger.warning(f"Pages directory not found: {pages_dir}")
            return

        logger.info(f"Indexing page objects from: {pages_dir}")

        page_files = list(pages_dir.rglob("*.py"))
        page_files = [f for f in page_files if f.name != '__init__.py' and '__pycache__' not in str(f)]

        logger.info(f"Found {len(page_files)} page object files")

        for page_file in page_files:
            try:
                with open(page_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                module_name = page_file.parent.name if page_file.parent.name != 'ec_dashboard' else page_file.stem
                methods = self.extract_page_methods(page_file, content)

                for method in methods:
                    doc_id = f"{page_file.stem}_{method['name']}"

                    self.page_objects_collection.add(
                        ids=[doc_id],
                        documents=[method['code']],
                        metadatas=[{
                            'file_path': str(page_file.relative_to(self.repo_path)),
                            'module': module_name,
                            'page_class': page_file.stem,
                            'method_name': method['name'],
                            'line_start': method['line_start'],
                            'type': 'page_method'
                        }]
                    )

                logger.info(f"✅ Indexed {len(methods)} methods from {page_file.name}")

            except Exception as e:
                logger.error(f"Failed to index {page_file}: {e}")

    def index_common_patterns(self):
        """Index conftest.py and common patterns"""
        conftest_path = self.repo_path / "src" / "testcase" / "conftest.py"

        if conftest_path.exists():
            logger.info("Indexing conftest.py for login and setup patterns...")

            try:
                with open(conftest_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                self.common_patterns_collection.add(
                    ids=['conftest_full'],
                    documents=[content],
                    metadatas=[{
                        'file_path': str(conftest_path.relative_to(self.repo_path)),
                        'type': 'conftest',
                        'contains': 'login_setup_fixtures'
                    }]
                )

                logger.info("✅ Indexed conftest.py")

            except Exception as e:
                logger.error(f"Failed to index conftest: {e}")

    def build(self):
        """Build the complete vector DB"""
        logger.info("="*80)
        logger.info("Building Automation Repo Vector DB")
        logger.info("="*80)
        logger.info(f"Repository: {self.repo_path}")
        logger.info(f"Database: {self.db_path}")
        logger.info("")

        self.index_test_files()
        print()
        self.index_page_objects()
        print()
        self.index_common_patterns()

        logger.info("")
        logger.info("="*80)
        logger.info("✅ Vector DB Build Complete")
        logger.info("="*80)
        logger.info(f"Test files: {self.test_files_collection.count()} methods")
        logger.info(f"Page objects: {self.page_objects_collection.count()} methods")
        logger.info(f"Common patterns: {self.common_patterns_collection.count()} entries")
        logger.info("="*80)


def main():
    parser = argparse.ArgumentParser(description='Build Vector DB for Data Automation Repo')
    parser.add_argument('--repo-path', required=True, help='Path to data automation testing repo')
    parser.add_argument('--db-path', default='./automation_repo_vector_db', help='Vector DB output path')

    args = parser.parse_args()

    builder = AutomationRepoVectorDB(
        repo_path=args.repo_path,
        db_path=args.db_path
    )

    builder.build()


if __name__ == '__main__':
    main()
