#!/usr/bin/env python3
"""
Comprehensive Automation Repository Migration Script

Extracts and indexes:
1. Test files with module coverage mapping
2. Test functions with detailed steps and assertions
3. Page objects with all methods
4. Page methods with selectors and implementation
5. Common utilities and their usage
6. XPath patterns used across tests
7. Code chunks for reusability
8. Multi-page relationships (interconnected modules)
"""

import sys
import re
import ast
from pathlib import Path
from typing import Dict, List, Set, Tuple
import chromadb
import json
from datetime import datetime
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class AutomationRepoMigration:
    """Comprehensive automation repository migration system"""

    def __init__(self, vector_db_path: str = "./data_updated/automation/chroma_data"):
        """Initialize migration system"""

        self.vector_db_path = vector_db_path
        Path(vector_db_path).parent.mkdir(parents=True, exist_ok=True)

        self.client = chromadb.PersistentClient(path=vector_db_path)

        self.collections = {
            'test_files': self.client.get_or_create_collection("test_files_complete"),
            'test_functions': self.client.get_or_create_collection("test_functions_detailed"),
            'page_objects': self.client.get_or_create_collection("page_objects_complete"),
            'page_methods': self.client.get_or_create_collection("page_methods_detailed"),
            'utilities': self.client.get_or_create_collection("utilities_complete"),
            'selectors_used': self.client.get_or_create_collection("automation_selectors"),
            'xpath_patterns': self.client.get_or_create_collection("xpath_patterns_library"),
            'code_chunks': self.client.get_or_create_collection("code_chunks_reusable"),
            'module_coverage': self.client.get_or_create_collection("module_coverage_map"),
            'page_relationships': self.client.get_or_create_collection("page_object_relationships")
        }

        self.graph = {
            "nodes": {},
            "edges": [],
            "indexes": {
                "by_type": {},
                "by_module": {},
                "by_page": {}
            }
        }

        self.stats = {
            'test_files': 0,
            'test_functions': 0,
            'page_objects': 0,
            'page_methods': 0,
            'utilities': 0,
            'selectors': 0,
            'xpaths': 0,
            'code_chunks': 0,
            'multi_page_tests': 0,
            'relationships': 0,
            'errors': []
        }

    def migrate_automation_repo(self, repo_path: str) -> Dict:
        """Main migration method"""

        repo = Path(repo_path)

        logger.info("=" * 80)
        logger.info("🚀 AUTOMATION REPOSITORY COMPREHENSIVE MIGRATION")
        logger.info("=" * 80)
        logger.info(f"Repository: {repo}")
        logger.info(f"Vector DB: {self.vector_db_path}")
        logger.info("=" * 80)

        test_dir = repo / "src" / "testcase"
        if test_dir.exists():
            logger.info(f"\n📝 Processing test files from: {test_dir}")
            for test_file in test_dir.rglob("test_*.py"):
                try:
                    self._ingest_test_file(test_file)
                except Exception as e:
                    logger.error(f"Error processing {test_file}: {e}")
                    self.stats['errors'].append({'file': str(test_file), 'error': str(e)})

        pages_dir = repo / "src" / "pages"
        if pages_dir.exists():
            logger.info(f"\n📄 Processing page objects from: {pages_dir}")
            for page_file in pages_dir.rglob("*.py"):
                if page_file.stem not in ['__init__', '__pycache__']:
                    try:
                        self._ingest_page_object(page_file)
                    except Exception as e:
                        logger.error(f"Error processing {page_file}: {e}")
                        self.stats['errors'].append({'file': str(page_file), 'error': str(e)})

        utils_dir = repo / "src" / "source"
        if utils_dir.exists():
            logger.info(f"\n🔧 Processing utilities from: {utils_dir}")
            for util_file in utils_dir.rglob("*.py"):
                if util_file.stem not in ['__init__', '__pycache__']:
                    try:
                        self._ingest_utility_file(util_file)
                    except Exception as e:
                        logger.error(f"Error processing {util_file}: {e}")
                        self.stats['errors'].append({'file': str(util_file), 'error': str(e)})

        graph_file = Path(self.vector_db_path) / "automation_graph.json"
        logger.info(f"\n💾 Saving graph to: {graph_file}")
        with open(graph_file, 'w') as f:
            json.dump(self.graph, f, indent=2)

        return self.stats

    def _ingest_test_file(self, file_path: Path):
        """Extract comprehensive test file information"""

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        try:
            tree = ast.parse(content)
        except:
            return

        module_coverage = self._extract_module_coverage(content, file_path)

        imports = self._extract_all_imports(tree, content)

        page_objects_used = imports['page_objects']
        is_multi_page = len(page_objects_used) > 1

        if is_multi_page:
            self.stats['multi_page_tests'] += 1

        file_id = f"testfile_{file_path.stem}_{hash(str(file_path)) % 100000}"

        self.collections['test_files'].add(
            ids=[file_id],
            documents=[f"""
Test File: {file_path.name}
Path: {file_path.parent.name}/{file_path.name}
Module Coverage: {', '.join(module_coverage)}
Page Objects Used: {', '.join(page_objects_used)}
Multi-Page Test: {is_multi_page}
Utilities: {', '.join(imports['utilities'][:5])}

{content[:2000]}
            """],
            metadatas=[{
                'file_name': file_path.name,
                'file_path': str(file_path),
                'module_coverage': json.dumps(module_coverage),
                'page_objects': json.dumps(page_objects_used),
                'is_multi_page': is_multi_page,
                'page_count': len(page_objects_used),
                'utilities': json.dumps(imports['utilities'][:10]),
                'type': 'test_file'
            }]
        )

        for module in module_coverage:
            for page_obj in page_objects_used:
                self._add_relationship(
                    file_id, f"pageobj_{page_obj}",
                    "uses_page_object",
                    {'module': module}
                )

        test_functions = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name.startswith('test_'):
                func_info = self._extract_test_function(node, file_path, content)
                if func_info:
                    test_functions.append(func_info)

        self.stats['test_files'] += 1
        logger.info(f"  ✅ {file_path.name}: {len(test_functions)} functions, {len(page_objects_used)} pages")

    def _extract_test_function(self, node: ast.FunctionDef, file_path: Path,
                               content: str) -> Dict:
        """Extract detailed test function with all context"""

        func_name = node.name
        func_start = node.lineno
        func_end = node.end_lineno
        func_source = '\n'.join(content.split('\n')[func_start-1:func_end])

        docstring = ast.get_docstring(node) or ""

        selectors = re.findall(r'["\']([^\'"]*(?:data-|name=|id=)[^\'"]*)["\']', func_source)

        xpaths = re.findall(r'["\']((//|\(//)[^\'"]+)["\']', func_source)

        page_calls = re.findall(r'(\w+)\.(\w+)\(', func_source)

        page_objects_called = list(set([call[0] for call in page_calls
                                       if 'Page' in call[0] or 'page' in call[0]]))

        assertions = re.findall(r'assert\s+(.+)', func_source)

        wait_patterns = re.findall(r'wait\((\d+),\s*["\']([^"\']+)["\']', func_source)

        func_id = f"testfunc_{file_path.stem}_{func_name}_{hash(func_source[:100]) % 10000}"

        imports = self._extract_all_imports(ast.parse(content), content)

        self.collections['test_functions'].add(
            ids=[func_id],
            documents=[f"""
Test Function: {func_name}
File: {file_path.name}
Description: {docstring}

Steps:
{func_source}

Page Objects Called: {', '.join(page_objects_called)}
Selectors: {len(selectors)}
XPaths: {len(xpaths)}
Assertions: {len(assertions)}
Wait Conditions: {len(wait_patterns)}
            """],
            metadatas=[{
                'function_name': func_name,
                'test_file': file_path.name,
                'file_name': file_path.name,
                'file_path': str(file_path),
                'docstring': docstring,
                'selectors_count': len(selectors),
                'xpaths_count': len(xpaths),
                'assertions_count': len(assertions),
                'page_objects': json.dumps(page_objects_called),
                'imports': json.dumps(imports),
                'wait_patterns': json.dumps(wait_patterns),
                'type': 'test_function'
            }]
        )

        for selector in selectors:
            self._store_selector(selector, func_name, file_path.name)

        for xpath_tuple in xpaths:
            xpath = xpath_tuple[0] if isinstance(xpath_tuple, tuple) else xpath_tuple
            self._store_xpath(xpath, func_name, file_path.name)

        if len(func_source) > 100:
            self._store_code_chunk(func_source, func_name, file_path, 'test_function')

        self.stats['test_functions'] += 1

        return {
            'name': func_name,
            'page_objects': page_objects_called,
            'selectors': len(selectors),
            'xpaths': len(xpaths)
        }

    def _ingest_page_object(self, file_path: Path):
        """Extract page object classes and methods"""

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        try:
            tree = ast.parse(content)
        except:
            return

        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                class_name = node.name

                methods = [m.name for m in node.body if isinstance(m, ast.FunctionDef)]

                class_id = f"pageobj_{class_name}_{hash(str(file_path)) % 10000}"

                self.collections['page_objects'].add(
                    ids=[class_id],
                    documents=[f"""
Page Object: {class_name}
File: {file_path.name}
Path: {file_path.parent.name}/{file_path.name}
Methods: {len(methods)}

{content[:2000]}
                    """],
                    metadatas=[{
                        'class_name': class_name,
                        'file_name': file_path.name,
                        'file_path': str(file_path),
                        'methods': json.dumps(methods),
                        'method_count': len(methods),
                        'type': 'page_object'
                    }]
                )

                for method in node.body:
                    if isinstance(method, ast.FunctionDef):
                        self._extract_page_method(method, class_name, file_path, content)

                self.stats['page_objects'] += 1
                logger.info(f"  ✅ {class_name}: {len(methods)} methods")

    def _extract_page_method(self, node: ast.FunctionDef, class_name: str,
                            file_path: Path, content: str):
        """Extract page method with selectors and implementation"""

        method_name = node.name
        if method_name.startswith('_') and method_name != '__init__':
            return

        method_start = node.lineno
        method_end = node.end_lineno
        method_source = '\n'.join(content.split('\n')[method_start-1:method_end])

        docstring = ast.get_docstring(node) or ""

        selectors = re.findall(r'["\']([^\'"]*(?:data-|name=|id=)[^\'"]*)["\']', method_source)
        xpaths = re.findall(r'["\']((//|\(//)[^\'"]+)["\']', method_source)

        common_functions = re.findall(r'(find|clk|scroll|wait|attr|clr)\(', method_source)

        method_id = f"pagemethod_{class_name}_{method_name}_{hash(method_source[:50]) % 10000}"

        self.collections['page_methods'].add(
            ids=[method_id],
            documents=[f"""
Page Method: {class_name}.{method_name}
Description: {docstring}

Implementation:
{method_source}

Selectors: {', '.join(selectors[:5])}
XPaths: {', '.join([x[0] if isinstance(x, tuple) else x for x in xpaths[:3]])}
Common Functions: {', '.join(set(common_functions))}
            """],
            metadatas=[{
                'method_name': method_name,
                'class_name': class_name,
                'file_name': file_path.name,
                'docstring': docstring,
                'selectors': json.dumps(selectors[:10]),
                'xpaths': json.dumps([x[0] if isinstance(x, tuple) else x for x in xpaths[:10]]),
                'common_functions': json.dumps(list(set(common_functions))),
                'type': 'page_method'
            }]
        )

        for selector in selectors:
            self._store_selector(selector, f"{class_name}.{method_name}", file_path.name)

        for xpath_tuple in xpaths:
            xpath = xpath_tuple[0] if isinstance(xpath_tuple, tuple) else xpath_tuple
            self._store_xpath(xpath, f"{class_name}.{method_name}", file_path.name)

        if len(method_source) > 80:
            self._store_code_chunk(method_source, method_name, file_path, 'page_method',
                                  extra_meta={'class_name': class_name})

        self.stats['page_methods'] += 1

    def _ingest_utility_file(self, file_path: Path):
        """Extract utility functions"""

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        try:
            tree = ast.parse(content)
        except:
            return

        function_count = 0
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                func_name = node.name

                func_start = node.lineno
                func_end = node.end_lineno
                func_source = '\n'.join(content.split('\n')[func_start-1:func_end])

                docstring = ast.get_docstring(node) or ""

                params = [arg.arg for arg in node.args.args]

                util_id = f"util_{file_path.stem}_{func_name}_{hash(func_source[:50]) % 10000}"

                try:
                    self.collections['utilities'].add(
                        ids=[util_id],
                        documents=[f"""
Utility Function: {func_name}
File: {file_path.name}
Parameters: {', '.join(params)}
Description: {docstring}

Implementation:
{func_source}
                        """],
                        metadatas=[{
                            'function_name': func_name,
                            'file_name': file_path.name,
                            'file_path': str(file_path),
                            'parameters': json.dumps(params),
                            'docstring': docstring,
                            'type': 'utility'
                        }]
                    )

                    if len(func_source) > 50:
                        self._store_code_chunk(func_source, func_name, file_path, 'utility')

                    function_count += 1
                    self.stats['utilities'] += 1
                except:
                    pass

        if function_count > 0:
            logger.info(f"  ✅ {file_path.name}: {function_count} utilities")

    def _store_selector(self, selector: str, used_in: str, file_name: str):
        """Store selector in collection"""

        sel_id = f"sel_{hash(selector) % 1000000}"
        try:
            self.collections['selectors_used'].add(
                ids=[sel_id],
                documents=[f"Selector: {selector}\nUsed in: {used_in}\nFile: {file_name}"],
                metadatas=[{
                    'selector': selector,
                    'used_in': used_in,
                    'file_name': file_name,
                    'type': 'selector'
                }]
            )
            self.stats['selectors'] += 1
        except:
            pass

    def _store_xpath(self, xpath: str, used_in: str, file_name: str):
        """Store XPath pattern in collection"""

        xpath_id = f"xpath_{hash(xpath) % 1000000}"
        try:
            self.collections['xpath_patterns'].add(
                ids=[xpath_id],
                documents=[f"XPath: {xpath}\nUsed in: {used_in}\nFile: {file_name}"],
                metadatas=[{
                    'xpath': xpath,
                    'used_in': used_in,
                    'file_name': file_name,
                    'type': 'xpath'
                }]
            )
            self.stats['xpaths'] += 1
        except:
            pass

    def _store_code_chunk(self, code: str, name: str, file_path: Path,
                         chunk_type: str, extra_meta: Dict = None):
        """Store reusable code chunks"""

        chunk_id = f"chunk_{chunk_type}_{name}_{hash(code[:100]) % 10000}"

        metadata = {
            'chunk_type': chunk_type,
            'name': name,
            'file_name': file_path.name,
            'file_path': str(file_path),
            'type': 'code_chunk'
        }

        if extra_meta:
            metadata.update(extra_meta)

        try:
            self.collections['code_chunks'].add(
                ids=[chunk_id],
                documents=[f"""
Code Chunk ({chunk_type}): {name}
File: {file_path.name}

{code}
                """],
                metadatas=[metadata]
            )
            self.stats['code_chunks'] += 1
        except:
            pass

    def _extract_module_coverage(self, content: str, file_path: Path) -> List[str]:
        """Extract which frontend modules this test covers"""

        modules = set()

        file_stem = file_path.stem.replace('test_', '')
        module_from_name = ''.join(word.capitalize() for word in file_stem.split('_'))
        modules.add(module_from_name)

        comment_modules = re.findall(r'#.*[Tt]ests?\s+(\w+)\s+module', content)
        modules.update(comment_modules)

        page_imports = re.findall(r'from\s+src\.pages\.[\w.]*\.(\w+)', content)
        for page_name in page_imports:
            module = ''.join(word.capitalize() for word in page_name.split('_'))
            modules.add(module)

        path_parts = file_path.parts
        if 'testcase' in path_parts:
            idx = path_parts.index('testcase')
            if idx + 1 < len(path_parts):
                module_dir = path_parts[idx + 1]
                module = ''.join(word.capitalize() for word in module_dir.split('_'))
                modules.add(module)

        return list(modules)

    def _extract_all_imports(self, tree: ast.AST, content: str) -> Dict[str, List[str]]:
        """Extract all imports including page objects and utilities"""

        imports = {
            'page_objects': [],
            'utilities': [],
            'fixtures': [],
            'others': []
        }

        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                module = node.module or ''

                if 'pages' in module:
                    for alias in node.names:
                        imports['page_objects'].append(alias.name)
                elif 'source' in module or 'utils' in module or 'functions' in module:
                    for alias in node.names:
                        imports['utilities'].append(alias.name)
                elif 'fixtures' in module or 'conftest' in module:
                    for alias in node.names:
                        imports['fixtures'].append(alias.name)
                else:
                    for alias in node.names:
                        imports['others'].append(alias.name)

        return imports

    def _add_relationship(self, from_id: str, to_id: str, rel_type: str,
                         metadata: Dict = None):
        """Add relationship to graph"""

        edge = {
            "from": from_id,
            "to": to_id,
            "type": rel_type,
            "metadata": metadata or {}
        }

        self.graph['edges'].append(edge)
        self.stats['relationships'] += 1


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description='Migrate automation repository to enhanced vector DB'
    )
    parser.add_argument('--repo', required=True,
                       help='Path to automation repo')
    parser.add_argument('--vector-db-path',
                       default='./data_updated/automation/chroma_data',
                       help='Path to store vector database')

    args = parser.parse_args()

    migration = AutomationRepoMigration(vector_db_path=args.vector_db_path)

    start_time = datetime.now()
    stats = migration.migrate_automation_repo(args.repo)
    duration = (datetime.now() - start_time).total_seconds()

    logger.info("\n" + "=" * 80)
    logger.info("✅ MIGRATION COMPLETE!")
    logger.info("=" * 80)
    logger.info(f"Duration: {duration:.2f} seconds")
    logger.info(f"\n📊 STATISTICS:")
    logger.info(f"  Test files: {stats['test_files']}")
    logger.info(f"  Test functions: {stats['test_functions']}")
    logger.info(f"  Page objects: {stats['page_objects']}")
    logger.info(f"  Page methods: {stats['page_methods']}")
    logger.info(f"  Utilities: {stats['utilities']}")
    logger.info(f"  Selectors: {stats['selectors']}")
    logger.info(f"  XPath patterns: {stats['xpaths']}")
    logger.info(f"  Code chunks: {stats['code_chunks']}")
    logger.info(f"  Multi-page tests: {stats['multi_page_tests']}")
    logger.info(f"  Relationships: {stats['relationships']}")

    if stats['errors']:
        logger.warning(f"\n⚠️  {len(stats['errors'])} errors occurred")
        for error in stats['errors'][:5]:
            logger.warning(f"  {error['file']}: {error['error']}")

    logger.info(f"\n📁 Database: {args.vector_db_path}")
    logger.info(f"📁 Graph: {args.vector_db_path}/automation_graph.json")
    logger.info("=" * 80)
