"""
Agent 1: Frontend Navigation Tree Builder
Scans ReScript frontend repository and creates hierarchical navigation structure
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Any
from .base_agent import BaseAgent
from .dom_graph_builder import DOMGraphBuilder
from .xpath_strategy_builder import XPathStrategyBuilder


class FrontendScanner(BaseAgent):
    """
    Scans frontend repository to create:
    - High-level navigation tree
    - Module-specific navigation trees
    - Component paths mapping
    - XPath/selector catalog per module
    """

    def setup(self):
        """Initialize frontend scanner"""
        self.frontend_path = self.config.get('repositories', {}).get('frontend', {}).get('path')
        self.selector_patterns = {
            'data-testid': '//[[@data-testid="{}"]]',
            'data-test': '//[[@data-test="{}"]]',
            'class': '//[[@class="{}"]]',
            'id': '//[[@id="{}"]]',
            'text': '//{}[text()="{}"]',
            'contains': '//{}[contains(text(), "{}")]'
        }
        # Initialize DOM graph builder
        self.graph_builder = DOMGraphBuilder()

    def _execute_impl(self, input_data: Any = None) -> Dict[str, Any]:
        """
        Scan frontend repository and create navigation tree

        Args:
            input_data: Optional specific modules to scan

        Returns:
            Dict containing navigation tree and selector catalog
        """
        self.log_progress("Starting frontend repository scan")

        if not self.frontend_path or not os.path.exists(self.frontend_path):
            self.log_progress(f"Frontend path not found: {self.frontend_path}", "error")
            return {}

        navigation_tree = {
            "modules": {},
            "metadata": {
                "repo_path": self.frontend_path,
                "scanned_at": self._get_timestamp(),
                "total_modules": 0,
                "total_components": 0
            }
        }

        # Scan the repository
        modules = self._scan_modules()

        for module_name, module_data in modules.items():
            navigation_tree["modules"][module_name] = {
                "navigation_path": module_data.get("path", []),
                "components": self._scan_components(module_data),
                "routes": module_data.get("routes", [])
            }

        navigation_tree["metadata"]["total_modules"] = len(navigation_tree["modules"])
        navigation_tree["metadata"]["total_components"] = sum(
            len(m["components"]) for m in navigation_tree["modules"].values()
        )

        self.log_progress(
            f"Scan complete: {navigation_tree['metadata']['total_modules']} modules, "
            f"{navigation_tree['metadata']['total_components']} components"
        )

        return navigation_tree

    def _scan_modules(self) -> Dict[str, Any]:
        """
        Scan for modules in the frontend repository

        Returns:
            Dictionary of modules with their metadata
        """
        modules = {}

        # Look for common ReScript module patterns
        src_path = Path(self.frontend_path) / "src"

        if not src_path.exists():
            self.log_progress("src directory not found, scanning root", "warning")
            src_path = Path(self.frontend_path)

        # Find .res files (ReScript files)
        for res_file in src_path.rglob("*.res"):
            module_info = self._parse_rescript_file(res_file)
            if module_info:
                module_name = module_info.get("name")
                modules[module_name] = module_info

        return modules

    def _scan_components(self, module_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Scan components within a module

        Args:
            module_data: Module metadata

        Returns:
            Dictionary of components with selectors and DOM graph
        """
        components = {}

        file_path = module_data.get("file_path")
        if not file_path:
            return components

        # Parse file for components and selectors
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

                # Build DOM graph from content
                dom_graph = self.graph_builder.build_graph(content, file_path)

                # Extract selectors with graph-based strategies
                components = self._extract_selectors_with_graph(content, dom_graph)

                # Store graph structure for later use
                components['_dom_graph'] = dom_graph

        except Exception as e:
            self.log_progress(f"Error reading {file_path}: {e}", "error")

        return components

    def _parse_rescript_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Parse a ReScript file to extract module information

        Args:
            file_path: Path to ReScript file

        Returns:
            Module information dictionary
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            module_name = file_path.stem

            return {
                "name": module_name,
                "file_path": str(file_path),
                "path": self._extract_navigation_path(content),
                "routes": self._extract_routes(content)
            }
        except Exception as e:
            self.log_progress(f"Error parsing {file_path}: {e}", "error")
            return None

    def _extract_navigation_path(self, content: str) -> List[str]:
        """Extract navigation path from ReScript content"""
        # TODO: Implement ReScript-specific navigation path extraction
        # This is a placeholder - actual implementation depends on your frontend structure
        return []

    def _extract_routes(self, content: str) -> List[str]:
        """Extract routes from ReScript content"""
        # TODO: Implement ReScript-specific route extraction
        routes = []
        # Look for route definitions, URLs, etc.
        return routes

    def _extract_selectors(self, content: str) -> Dict[str, Any]:
        """
        Extract selectors from file content (legacy method)

        Args:
            content: File content

        Returns:
            Dictionary of components with their selectors
        """
        selectors = {}

        # Common patterns to look for
        # data-testid, data-test, className, id, etc.
        import re

        # Extract data-testid
        testid_pattern = r'data-testid="([^"]+)"'
        testids = re.findall(testid_pattern, content)

        for testid in testids:
            selector_name = testid.replace('-', '_')
            selectors[selector_name] = {
                "type": "data-testid",
                "value": testid,
                "xpath": f'//[@data-testid="{testid}"]'
            }

        # Extract data-test
        datatest_pattern = r'data-test="([^"]+)"'
        datatests = re.findall(datatest_pattern, content)

        for datatest in datatests:
            selector_name = datatest.replace('-', '_')
            selectors[selector_name] = {
                "type": "data-test",
                "value": datatest,
                "xpath": f'//[@data-test="{datatest}"]'
            }

        # Extract id attributes
        id_pattern = r'id="([^"]+)"'
        ids = re.findall(id_pattern, content)

        for id_val in ids:
            selector_name = id_val.replace('-', '_')
            selectors[selector_name] = {
                "type": "id",
                "value": id_val,
                "xpath": f'//[@id="{id_val}"]'
            }

        return selectors

    def _extract_selectors_with_graph(self, content: str, dom_graph: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract selectors with graph-based XPath strategies

        Args:
            content: File content
            dom_graph: DOM graph structure

        Returns:
            Dictionary of components with their selectors and fallback strategies
        """
        selectors = {}

        # Initialize strategy builder with graph
        if not dom_graph.get('nodes'):
            # Fallback to legacy method if graph building failed
            return self._extract_selectors(content)

        # Rebuild graph builder from saved graph
        graph_builder = DOMGraphBuilder()
        graph_builder.nodes = {
            node_id: self._dict_to_node(node_data)
            for node_id, node_data in dom_graph['nodes'].items()
        }

        strategy_builder = XPathStrategyBuilder(graph_builder)

        # Find all nodes with identifiable attributes
        for node_id, node_data in dom_graph['nodes'].items():
            attributes = node_data.get('attributes', {})

            # Generate selector name from data-testid, data-test, or id
            selector_name = None
            primary_attr = None
            primary_value = None

            if 'data-testid' in attributes:
                primary_attr = 'data-testid'
                primary_value = attributes['data-testid']
                selector_name = primary_value.replace('-', '_')
            elif 'data-test' in attributes:
                primary_attr = 'data-test'
                primary_value = attributes['data-test']
                selector_name = primary_value.replace('-', '_')
            elif 'id' in attributes:
                primary_attr = 'id'
                primary_value = attributes['id']
                selector_name = primary_value.replace('-', '_')

            # If we have a selector, generate strategies
            if selector_name:
                strategies = strategy_builder.generate_strategies(node_id, max_strategies=5)

                selectors[selector_name] = {
                    "type": primary_attr,
                    "value": primary_value,
                    "tag": node_data.get('tag', ''),
                    "xpath": f'//*[@{primary_attr}="{primary_value}"]',
                    "xpath_strategies": [s.to_dict() for s in strategies],
                    "node_id": node_id,
                    "parent_id": node_data.get('parent_id'),
                    "depth": node_data.get('depth', 0)
                }

        # Also add nodes without data attributes but with IDs or other identifiers
        for node_id, node_data in dom_graph['nodes'].items():
            attributes = node_data.get('attributes', {})
            tag = node_data.get('tag', '')

            # For buttons, inputs, etc., generate strategies even without data attributes
            if tag.lower() in ['button', 'input', 'select', 'textarea', 'a']:
                # Create a selector name from tag + position
                selector_name = f"{tag.lower()}_{node_id}"

                # Only add if not already present
                if selector_name not in selectors:
                    strategies = strategy_builder.generate_strategies(node_id, max_strategies=5)

                    if strategies:
                        selectors[selector_name] = {
                            "type": "element",
                            "value": "",
                            "tag": tag,
                            "xpath": strategies[0].xpath,
                            "xpath_strategies": [s.to_dict() for s in strategies],
                            "node_id": node_id,
                            "parent_id": node_data.get('parent_id'),
                            "depth": node_data.get('depth', 0),
                            "attributes": attributes
                        }

        return selectors

    def _dict_to_node(self, node_data: Dict[str, Any]):
        """Convert dictionary to DOMNode object"""
        from .dom_graph_builder import DOMNode

        return DOMNode(
            id=node_data['id'],
            tag=node_data['tag'],
            attributes=node_data.get('attributes', {}),
            text_content=node_data.get('text_content', ''),
            parent_id=node_data.get('parent_id'),
            children_ids=node_data.get('children_ids', []),
            sibling_index=node_data.get('sibling_index', 0),
            depth=node_data.get('depth', 0),
            line_number=node_data.get('line_number', 0)
        )

    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
