#!/usr/bin/env python3
"""
ReScript Frontend Repository Analyzer
Analyzes the ReScript Euler Dashboard repository and populates Vector and Graph databases
"""

import os
import sys
import re
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import hashlib

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from databases.db_manager import DatabaseManager
from databases.graph.neo4j_manager import ComponentNode, NavigationEdge
from core.config import Config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ReScriptAnalyzer:
    """
    Analyzes ReScript frontend repository and extracts:
    - Component definitions and imports
    - DOM structure and elements
    - Navigation flows and dependencies
    - Props and state management
    """

    def __init__(self, repo_path: str, db_manager: DatabaseManager):
        self.repo_path = Path(repo_path)
        self.db_manager = db_manager
        self.components = {}
        self.imports_graph = {}
        self.dom_elements = {}
        self.navigation_flows = {}

        if not self.repo_path.exists():
            raise ValueError(f"Repository path does not exist: {repo_path}")

    def analyze_repository(self) -> Dict[str, Any]:
        """
        Main analysis function that processes the entire repository

        Returns:
            Analysis summary
        """
        logger.info(f"🔍 Starting ReScript repository analysis: {self.repo_path}")

        # Step 1: Find all ReScript files
        rescript_files = self._find_rescript_files()
        logger.info(f"Found {len(rescript_files)} ReScript files")

        # Step 2: Analyze each file
        analysis_results = {
            'total_files': len(rescript_files),
            'components_analyzed': 0,
            'dom_elements_found': 0,
            'imports_mapped': 0,
            'navigation_flows': 0,
            'errors': []
        }

        for file_path in rescript_files:
            try:
                self._analyze_rescript_file(file_path)
                analysis_results['components_analyzed'] += 1
            except Exception as e:
                logger.error(f"Error analyzing {file_path}: {e}")
                analysis_results['errors'].append(str(e))

        # Step 3: Build import relationships
        self._build_import_graph()
        analysis_results['imports_mapped'] = len(self.imports_graph)

        # Step 4: Extract navigation flows
        self._extract_navigation_flows()
        analysis_results['navigation_flows'] = len(self.navigation_flows)

        # Step 5: Store in databases
        self._populate_databases()

        logger.info(f"✅ Repository analysis completed: {analysis_results}")
        return analysis_results

    def _find_rescript_files(self) -> List[Path]:
        """Find all .res and .resi files in the repository"""
        rescript_files = []

        # Common ReScript file patterns
        patterns = ['**/*.res', '**/*.resi']

        for pattern in patterns:
            rescript_files.extend(self.repo_path.glob(pattern))

        # Filter out node_modules and other build directories
        excluded_dirs = {'node_modules', 'lib', 'dist', 'build', '.git', '.next'}

        filtered_files = []
        for file_path in rescript_files:
            if not any(excluded in file_path.parts for excluded in excluded_dirs):
                filtered_files.append(file_path)

        return filtered_files

    def _analyze_rescript_file(self, file_path: Path):
        """Analyze a single ReScript file"""
        logger.debug(f"Analyzing file: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Extract component information
        component_info = self._extract_component_info(file_path, content)

        if component_info:
            self.components[component_info['name']] = component_info

        # Extract imports
        imports = self._extract_imports(content)
        self.imports_graph[str(file_path)] = imports

        # Extract DOM elements
        component_name = component_info.get('name', '') if component_info else ''
        dom_elements = self._extract_dom_elements(content, component_name)
        if dom_elements:
            dom_key = component_info.get('name', str(file_path)) if component_info else str(file_path)
            self.dom_elements[dom_key] = dom_elements

    def _extract_component_info(self, file_path: Path, content: str) -> Optional[Dict[str, Any]]:
        """Extract component information from ReScript content"""

        # Look for component definitions
        component_patterns = [
            r'@react\.component\s+let\s+make\s*=',  # @react.component let make =
            r'let\s+make\s*=.*?@react\.component',   # let make = ... @react.component
            r'module\s+(\w+)\s*=.*?@react\.component'  # module Component = ... @react.component
        ]

        component_name = file_path.stem

        # Try to find component definition
        component_match = None
        for pattern in component_patterns:
            match = re.search(pattern, content, re.MULTILINE | re.DOTALL)
            if match:
                component_match = match
                break

        if not component_match:
            return None

        # Extract props
        props = self._extract_props(content)

        # Extract JSX structure
        jsx_structure = self._extract_jsx_structure(content)

        # Determine component type
        component_type = self._determine_component_type(content, jsx_structure)

        return {
            'name': component_name,
            'file_path': str(file_path.relative_to(self.repo_path)),
            'component_type': component_type,
            'props': props,
            'jsx_structure': jsx_structure,
            'content': content,
            'hash': hashlib.md5(content.encode()).hexdigest()
        }

    def _extract_props(self, content: str) -> Dict[str, Any]:
        """Extract component props from ReScript content"""
        props = {}

        # Look for props destructuring patterns
        prop_patterns = [
            r'let\s+make\s*=\s*\(\s*~([^)]+)\)',  # let make = (~prop1, ~prop2)
            r'type\s+props\s*=\s*\{([^}]+)\}',     # type props = { prop1: type1, prop2: type2 }
        ]

        for pattern in prop_patterns:
            matches = re.finditer(pattern, content, re.MULTILINE)
            for match in matches:
                prop_content = match.group(1)

                # Parse individual props
                prop_items = re.findall(r'~?(\w+)(?:\s*:\s*([^,\s]+))?', prop_content)
                for prop_name, prop_type in prop_items:
                    if prop_name and prop_name not in ['children', 'key']:
                        props[prop_name] = prop_type or 'unknown'

        return props

    def _extract_jsx_structure(self, content: str) -> Dict[str, Any]:
        """Extract JSX structure from ReScript content"""

        # Find JSX elements
        jsx_elements = re.findall(r'<(\w+)([^>]*)(?:/>|>.*?</\1>)', content, re.DOTALL)

        structure = {
            'elements': [],
            'has_forms': False,
            'has_buttons': False,
            'has_inputs': False,
            'has_tables': False,
            'has_navigation': False
        }

        for element_name, attributes in jsx_elements:
            element_info = {
                'tag': element_name,
                'attributes': self._parse_jsx_attributes(attributes)
            }
            structure['elements'].append(element_info)

            # Set flags for common UI elements
            if element_name.lower() in ['form']:
                structure['has_forms'] = True
            elif element_name.lower() in ['button', 'btn']:
                structure['has_buttons'] = True
            elif element_name.lower() in ['input', 'textarea', 'select']:
                structure['has_inputs'] = True
            elif element_name.lower() in ['table', 'tbody', 'thead']:
                structure['has_tables'] = True
            elif element_name.lower() in ['nav', 'navbar', 'sidebar']:
                structure['has_navigation'] = True

        return structure

    def _parse_jsx_attributes(self, attributes_str: str) -> Dict[str, str]:
        """Parse JSX attributes from string"""
        attributes = {}

        # Simple attribute parsing
        attr_pattern = r'(\w+)=(?:"([^"]*)"|{([^}]*)})'
        matches = re.finditer(attr_pattern, attributes_str)

        for match in matches:
            attr_name = match.group(1)
            attr_value = match.group(2) or match.group(3) or ''
            attributes[attr_name] = attr_value

        return attributes

    def _determine_component_type(self, content: str, jsx_structure: Dict[str, Any]) -> str:
        """Determine the type of component based on its structure"""

        # Check file name patterns
        content_lower = content.lower()

        if jsx_structure.get('has_forms'):
            return 'form'
        elif jsx_structure.get('has_tables'):
            return 'table'
        elif jsx_structure.get('has_navigation'):
            return 'navigation'
        elif 'page' in content_lower or 'screen' in content_lower:
            return 'page'
        elif 'modal' in content_lower or 'dialog' in content_lower:
            return 'modal'
        elif jsx_structure.get('has_buttons') and jsx_structure.get('has_inputs'):
            return 'form'
        elif len(jsx_structure.get('elements', [])) > 10:
            return 'complex_component'
        else:
            return 'component'

    def _extract_imports(self, content: str) -> List[str]:
        """Extract import statements from ReScript content"""
        imports = []

        # ReScript import patterns
        import_patterns = [
            r'open\s+(\w+)',                    # open Module
            r'module\s+(\w+)\s*=\s*(\w+)',      # module Alias = Module
            r'from\s+"([^"]+)"',                # from "module"
            r'import\s+"([^"]+)"',              # import "module"
        ]

        for pattern in import_patterns:
            matches = re.finditer(pattern, content, re.MULTILINE)
            for match in matches:
                import_name = match.group(1)
                if import_name and import_name not in ['React', 'Belt', 'Js']:
                    imports.append(import_name)

        return imports

    def _extract_dom_elements(self, content: str, component_name: str) -> List[Dict[str, Any]]:
        """Extract DOM elements and their selectors"""
        dom_elements = []

        # Find JSX elements with IDs, classes, or specific attributes
        element_patterns = [
            r'<(\w+)([^>]*(?:id|className|class)=[^>]*)(?:/>|>[^<]*</\1>)',
            r'<button([^>]*)(?:onClick|onSubmit)([^>]*)>([^<]*)</button>',
            r'<input([^>]*type=["\'](.*?)["\'][^>]*)(?:/>|>)',
            r'<form([^>]*)(?:onSubmit)([^>]*)>',
            r'<a([^>]*href=[^>]*)>([^<]*)</a>'
        ]

        element_id = 0
        for pattern in element_patterns:
            matches = re.finditer(pattern, content, re.MULTILINE | re.DOTALL)
            for match in matches:
                element_type = match.group(1) if match.groups() else 'unknown'
                attributes_str = match.group(2) if len(match.groups()) > 1 else ''
                text_content = match.group(3) if len(match.groups()) > 2 else ''

                # Parse attributes
                attributes = self._parse_jsx_attributes(attributes_str)

                # Generate element info
                element_info = {
                    'label': f"{component_name}_{element_type}_{element_id}",
                    'type': element_type,
                    'text_content': text_content.strip(),
                    'attributes': attributes,
                    'selectors': self._generate_selectors(element_type, attributes, text_content),
                    'xpath_candidates': self._generate_xpath_candidates(element_type, attributes, text_content)
                }

                dom_elements.append(element_info)
                element_id += 1

        return dom_elements

    def _generate_selectors(self, element_type: str, attributes: Dict[str, str], text_content: str) -> List[str]:
        """Generate CSS selectors for an element"""
        selectors = []

        # Add element type
        selectors.append(element_type)

        # Add ID selector if present
        if 'id' in attributes:
            selectors.append(f"#{attributes['id']}")

        # Add class selectors
        for class_attr in ['className', 'class']:
            if class_attr in attributes:
                classes = attributes[class_attr].split()
                for cls in classes:
                    selectors.append(f".{cls}")
                if classes:
                    selectors.append(f"{element_type}.{classes[0]}")

        # Add attribute selectors
        for attr, value in attributes.items():
            if attr in ['type', 'name', 'placeholder']:
                selectors.append(f'{element_type}[{attr}="{value}"]')

        return selectors

    def _generate_xpath_candidates(self, element_type: str, attributes: Dict[str, str], text_content: str) -> List[str]:
        """Generate XPath candidates for an element"""
        xpaths = []

        # Basic element selector
        xpaths.append(f"//{element_type}")

        # Text-based selector
        if text_content.strip():
            xpaths.append(f'//{element_type}[text()="{text_content.strip()}"]')
            xpaths.append(f'//{element_type}[contains(text(), "{text_content.strip()[:20]}")]')

        # Attribute-based selectors
        for attr, value in attributes.items():
            if attr in ['id', 'name', 'type', 'placeholder']:
                xpaths.append(f'//{element_type}[@{attr}="{value}"]')

        # Class-based selectors
        for class_attr in ['className', 'class']:
            if class_attr in attributes:
                classes = attributes[class_attr].split()
                for cls in classes:
                    xpaths.append(f'//{element_type}[contains(@class, "{cls}")]')

        return xpaths[:5]  # Limit to top 5 candidates

    def _build_import_graph(self):
        """Build the component import dependency graph"""
        logger.info("📊 Building import dependency graph...")

        for file_path, imports in self.imports_graph.items():
            file_component = Path(file_path).stem

            if file_component in self.components:
                self.components[file_component]['imports'] = imports

    def _extract_navigation_flows(self):
        """Extract navigation flows from components"""
        logger.info("🧭 Extracting navigation flows...")

        for component_name, component_info in self.components.items():
            content = component_info['content']

            # Look for navigation patterns
            nav_patterns = [
                r'navigate\("([^"]+)"\)',           # navigate("/path")
                r'href\s*=\s*"([^"]+)"',           # href="/path"
                r'to\s*=\s*"([^"]+)"',             # to="/path"
                r'Router\.push\("([^"]+)"\)',      # Router.push("/path")
            ]

            navigation_targets = []
            for pattern in nav_patterns:
                matches = re.finditer(pattern, content)
                for match in matches:
                    target = match.group(1)
                    if target and target.startswith('/'):
                        navigation_targets.append(target)

            if navigation_targets:
                self.navigation_flows[component_name] = navigation_targets

    def _populate_databases(self):
        """Populate Vector and Graph databases with extracted data"""
        logger.info("💾 Populating databases...")

        # Store components in both Vector and Graph DBs
        for component_name, component_info in self.components.items():
            try:
                # Prepare DOM elements
                dom_elements = self.dom_elements.get(component_name, [])

                # Store in unified database manager
                self.db_manager.store_complete_component(
                    component_name=component_name,
                    file_path=component_info['file_path'],
                    component_code=component_info['content'],
                    component_type=component_info['component_type'],
                    imports=component_info.get('imports', []),
                    props=component_info['props'],
                    dom_structure=component_info['jsx_structure'],
                    dom_elements=dom_elements,
                    metadata={
                        'hash': component_info['hash'],
                        'analyzed_at': '2024-11-25',
                        'source': 'rescript_analyzer'
                    }
                )

                logger.debug(f"Stored component: {component_name}")

            except Exception as e:
                logger.error(f"Error storing component {component_name}: {e}")

        # Store navigation relationships
        self._store_navigation_relationships()

        logger.info(f"✅ Stored {len(self.components)} components and {len(self.navigation_flows)} navigation flows")

    def _store_navigation_relationships(self):
        """Store navigation relationships in Graph DB"""
        for source_component, targets in self.navigation_flows.items():
            for target_path in targets:
                # Try to map target path to component
                target_component = self._path_to_component(target_path)

                if target_component and target_component in self.components:
                    try:
                        nav_edge = NavigationEdge(
                            from_component=source_component,
                            to_component=target_component,
                            trigger='click',  # Assume click trigger
                            conditions=[],
                            weight=1.0
                        )

                        self.db_manager.graph_db.create_navigation_relationship(nav_edge)
                        logger.debug(f"Created navigation: {source_component} -> {target_component}")

                    except Exception as e:
                        logger.error(f"Error creating navigation relationship: {e}")

    def _path_to_component(self, path: str) -> Optional[str]:
        """Map a URL path to a component name"""
        # Simple heuristic to map paths to components
        path_parts = path.strip('/').split('/')

        if not path_parts or path_parts == ['']:
            return 'HomePage'

        # Convert path segments to component names
        component_name = ''.join(word.capitalize() for word in path_parts)

        # Check if this component exists
        if component_name in self.components:
            return component_name

        # Try variations
        variations = [
            f"{component_name}Page",
            f"{component_name}Component",
            f"{path_parts[0].capitalize()}Page"
        ]

        for variation in variations:
            if variation in self.components:
                return variation

        return None


def main():
    """Main function to run the ReScript analyzer"""
    logger.info("🚀 Starting ReScript Repository Analysis")

    try:
        # Load configuration
        config = Config()

        # Initialize database manager
        db_manager = DatabaseManager({
            "vector_db": {
                "persist_directory": "./data/vector/chroma_data"
            }
        })

        # Get frontend repo path from config
        repo_path = config.FRONTEND_REPO_PATH

        if not repo_path or not os.path.exists(repo_path):
            logger.error(f"Frontend repo path not found: {repo_path}")
            logger.info("Please set FRONTEND_REPO_PATH in your .env file")
            return False

        # Initialize analyzer
        analyzer = ReScriptAnalyzer(repo_path, db_manager)

        # Run analysis
        results = analyzer.analyze_repository()

        # Print summary
        logger.info("📋 Analysis Summary:")
        logger.info(f"  📁 Files processed: {results['total_files']}")
        logger.info(f"  🧩 Components analyzed: {results['components_analyzed']}")
        logger.info(f"  🔗 Import relationships: {results['imports_mapped']}")
        logger.info(f"  🧭 Navigation flows: {results['navigation_flows']}")

        if results['errors']:
            logger.warning(f"  ⚠️  Errors encountered: {len(results['errors'])}")

        # Health check
        health = db_manager.health_check()
        logger.info(f"📊 Database health: {health.get('overall_status', 'unknown')}")

        db_manager.close_all_connections()

        logger.info("🎉 ReScript analysis completed successfully!")
        return True

    except Exception as e:
        logger.error(f"❌ Analysis failed: {e}")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)