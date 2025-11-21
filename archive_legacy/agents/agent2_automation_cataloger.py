"""
Agent 2: Automation Repository Cataloger
Maps existing automation framework capabilities and common functions
"""

import os
import ast
from pathlib import Path
from typing import Dict, List, Any
from .base_agent import BaseAgent
from .xpath_strategy_builder import XPathStrategyBuilder


class AutomationCataloger(BaseAgent):
    """
    Catalogs automation repository to extract:
    - Common functions
    - XPath builder utilities
    - Reusable module functions
    - Framework structure and patterns
    """

    def setup(self):
        """Initialize automation cataloger"""
        self.automation_path = self.config.get('repositories', {}).get('automation', {}).get('path')
        self.framework = self.config.get('repositories', {}).get('automation', {}).get('framework', 'pytest')

    def _execute_impl(self, input_data: Any = None) -> Dict[str, Any]:
        """
        Catalog automation repository

        Args:
            input_data: Optional dict with 'frontend_scan_output' containing DOM graphs

        Returns:
            Dict containing function catalog and framework patterns with xpath strategies
        """
        self.log_progress("Starting automation repository cataloging")

        if not self.automation_path or not os.path.exists(self.automation_path):
            self.log_progress(f"Automation path not found: {self.automation_path}", "error")
            return {}

        catalog = {
            "common_functions": {},
            "xpath_builders": {},
            "page_objects": {},
            "existing_modules": {},
            "framework_patterns": {},
            "xpath_strategies": {},  # NEW: Store graph-based XPath strategies
            "metadata": {
                "repo_path": self.automation_path,
                "framework": self.framework,
                "scanned_at": self._get_timestamp()
            }
        }

        # Scan for common functions
        catalog["common_functions"] = self._scan_common_functions()

        # Scan for XPath builders
        catalog["xpath_builders"] = self._scan_xpath_builders()

        # Scan existing page objects
        catalog["page_objects"] = self._scan_page_objects()

        # Scan existing test modules
        catalog["existing_modules"] = self._scan_existing_modules()

        # Extract framework patterns
        catalog["framework_patterns"] = self._extract_framework_patterns()

        # NEW: Process frontend scan output to build XPath strategy catalog
        if input_data and isinstance(input_data, dict):
            frontend_scan = input_data.get('frontend_scan_output', {})
            if frontend_scan:
                catalog["xpath_strategies"] = self._build_xpath_strategy_catalog(frontend_scan)

        self.log_progress(
            f"Catalog complete: {len(catalog['common_functions'])} common functions, "
            f"{len(catalog['page_objects'])} page objects, "
            f"{len(catalog.get('xpath_strategies', {}))} xpath strategies"
        )

        return catalog

    def _scan_common_functions(self) -> Dict[str, Any]:
        """
        Scan for common utility functions

        Returns:
            Dictionary of common functions with their locations
        """
        common_functions = {}
        common_dirs = ['common', 'utils', 'helpers', 'base']

        for common_dir in common_dirs:
            dir_path = Path(self.automation_path) / common_dir
            if dir_path.exists():
                for py_file in dir_path.rglob("*.py"):
                    functions = self._extract_functions_from_file(py_file)
                    for func_name, func_info in functions.items():
                        common_functions[func_name] = {
                            "file": str(py_file.relative_to(self.automation_path)),
                            "module": self._get_module_path(py_file),
                            "signature": func_info.get("signature"),
                            "docstring": func_info.get("docstring")
                        }

        return common_functions

    def _scan_xpath_builders(self) -> Dict[str, Any]:
        """
        Scan for XPath builder utilities

        Returns:
            Dictionary of XPath builder functions
        """
        xpath_builders = {}
        xpath_files = list(Path(self.automation_path).rglob("*xpath*.py"))
        xpath_files.extend(list(Path(self.automation_path).rglob("*locator*.py")))
        xpath_files.extend(list(Path(self.automation_path).rglob("*selector*.py")))

        for py_file in xpath_files:
            functions = self._extract_functions_from_file(py_file)
            for func_name, func_info in functions.items():
                xpath_builders[func_name] = {
                    "file": str(py_file.relative_to(self.automation_path)),
                    "module": self._get_module_path(py_file),
                    "signature": func_info.get("signature"),
                    "docstring": func_info.get("docstring")
                }

        return xpath_builders

    def _scan_page_objects(self) -> Dict[str, Any]:
        """
        Scan for existing page object files

        Returns:
            Dictionary of page objects with their classes
        """
        page_objects = {}
        pages_dir = Path(self.automation_path) / "pages"

        if pages_dir.exists():
            for py_file in pages_dir.rglob("*.py"):
                if py_file.name == "__init__.py":
                    continue

                classes = self._extract_classes_from_file(py_file)
                for class_name, class_info in classes.items():
                    page_objects[class_name] = {
                        "file": str(py_file.relative_to(self.automation_path)),
                        "module": self._get_module_path(py_file),
                        "methods": class_info.get("methods", []),
                        "docstring": class_info.get("docstring")
                    }

        return page_objects

    def _scan_existing_modules(self) -> Dict[str, Any]:
        """
        Scan existing test modules

        Returns:
            Dictionary of existing test modules
        """
        existing_modules = {}
        tests_dir = Path(self.automation_path) / "tests"

        if tests_dir.exists():
            for py_file in tests_dir.rglob("test_*.py"):
                module_name = py_file.stem.replace("test_", "")
                classes = self._extract_classes_from_file(py_file)

                existing_modules[module_name] = {
                    "file": str(py_file.relative_to(self.automation_path)),
                    "test_classes": list(classes.keys()),
                    "test_count": sum(len(c.get("methods", [])) for c in classes.values())
                }

        return existing_modules

    def _extract_framework_patterns(self) -> Dict[str, Any]:
        """
        Extract framework-specific patterns

        Returns:
            Dictionary of framework patterns
        """
        patterns = {
            "test_file_pattern": "test_*.py",
            "test_class_pattern": "Test*",
            "test_method_pattern": "test_*",
            "fixture_pattern": "@pytest.fixture" if self.framework == "pytest" else "@classmethod",
            "imports": self._extract_common_imports()
        }

        return patterns

    def _extract_functions_from_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Extract function definitions from a Python file

        Args:
            file_path: Path to Python file

        Returns:
            Dictionary of functions with their metadata
        """
        functions = {}

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                tree = ast.parse(f.read())

            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    functions[node.name] = {
                        "signature": self._get_function_signature(node),
                        "docstring": ast.get_docstring(node),
                        "line_number": node.lineno
                    }
        except Exception as e:
            self.log_progress(f"Error parsing {file_path}: {e}", "error")

        return functions

    def _extract_classes_from_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Extract class definitions from a Python file

        Args:
            file_path: Path to Python file

        Returns:
            Dictionary of classes with their metadata
        """
        classes = {}

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                tree = ast.parse(f.read())

            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    methods = []
                    for item in node.body:
                        if isinstance(item, ast.FunctionDef):
                            methods.append({
                                "name": item.name,
                                "signature": self._get_function_signature(item)
                            })

                    classes[node.name] = {
                        "docstring": ast.get_docstring(node),
                        "methods": methods,
                        "line_number": node.lineno
                    }
        except Exception as e:
            self.log_progress(f"Error parsing {file_path}: {e}", "error")

        return classes

    def _get_function_signature(self, node: ast.FunctionDef) -> str:
        """
        Get function signature from AST node

        Args:
            node: AST FunctionDef node

        Returns:
            Function signature as string
        """
        args = []
        for arg in node.args.args:
            args.append(arg.arg)

        return f"{node.name}({', '.join(args)})"

    def _get_module_path(self, file_path: Path) -> str:
        """
        Get Python module import path

        Args:
            file_path: Path to Python file

        Returns:
            Module import path (e.g., 'common.actions')
        """
        rel_path = file_path.relative_to(self.automation_path)
        module_parts = list(rel_path.parts[:-1]) + [rel_path.stem]
        return '.'.join(module_parts)

    def _extract_common_imports(self) -> List[str]:
        """
        Extract commonly used imports across the codebase

        Returns:
            List of common import statements
        """
        # TODO: Implement by analyzing import frequency across files
        return [
            "import pytest",
            "from selenium import webdriver",
            "from selenium.webdriver.common.by import By",
            "from selenium.webdriver.support.ui import WebDriverWait"
        ]

    def _build_xpath_strategy_catalog(self, frontend_scan: Dict[str, Any]) -> Dict[str, Any]:
        """
        Build a catalog of XPath strategies from frontend scan output

        Args:
            frontend_scan: Output from Agent 1 (FrontendScanner)

        Returns:
            Dictionary mapping elements to their XPath strategies
        """
        xpath_catalog = {}

        modules = frontend_scan.get('modules', {})

        for module_name, module_data in modules.items():
            components = module_data.get('components', {})

            # Extract DOM graph
            dom_graph = components.get('_dom_graph')

            if not dom_graph:
                continue

            # Process each component selector
            for selector_name, selector_data in components.items():
                if selector_name == '_dom_graph':
                    continue

                # Get XPath strategies
                strategies = selector_data.get('xpath_strategies', [])

                if strategies:
                    catalog_key = f"{module_name}.{selector_name}"
                    xpath_catalog[catalog_key] = {
                        "module": module_name,
                        "selector_name": selector_name,
                        "element_type": selector_data.get('tag', ''),
                        "primary_xpath": selector_data.get('xpath', ''),
                        "strategies": strategies,
                        "attributes": selector_data.get('attributes', {}),
                        "usage_hint": self._generate_usage_hint(selector_data)
                    }

        return xpath_catalog

    def _generate_usage_hint(self, selector_data: Dict[str, Any]) -> str:
        """
        Generate a usage hint for code generation

        Args:
            selector_data: Selector information

        Returns:
            Usage hint string
        """
        tag = selector_data.get('tag', '')
        selector_type = selector_data.get('type', '')

        hints = {
            'button': 'Use for click actions',
            'input': 'Use for text input actions',
            'select': 'Use for dropdown selection',
            'textarea': 'Use for multi-line text input',
            'a': 'Use for navigation/link clicks'
        }

        hint = hints.get(tag.lower(), 'Generic element')

        if selector_type == 'data-testid':
            hint += ' (data-testid attribute - most robust)'
        elif selector_type == 'id':
            hint += ' (ID attribute - very robust)'
        else:
            hint += ' (fallback strategies available)'

        return hint

    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
