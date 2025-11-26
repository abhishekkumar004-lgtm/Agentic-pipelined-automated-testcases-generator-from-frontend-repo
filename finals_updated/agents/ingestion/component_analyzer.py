#!/usr/bin/env python3
"""
Component Analyzer Agent
Analyzes ReScript/React components and extracts metadata
"""

import re
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Set, Tuple
from datetime import datetime
import ast

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class ComponentAnalyzerAgent(LayeredAgent):
    """
    Component Analyzer Agent - Ingestion Layer

    Capabilities:
    - Parse ReScript/React component files
    - Extract component metadata (props, state, imports)
    - Analyze component structure and patterns
    - Generate component relationship graph data
    - Extract DOM structure patterns
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Component Analyzer Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.INGESTION,
            dependencies=["repository_scanner"],
            max_concurrent_tasks=2,
            timeout_seconds=180
        )

        capabilities = [
            AgentCapability(
                name="analyze_components",
                description="Analyze component files and extract metadata",
                input_schema={
                    "type": "object",
                    "properties": {
                        "scan_result": {"type": "object"},
                        "repository_path": {"type": "string"}
                    },
                    "required": ["scan_result", "repository_path"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "analysis_id": {"type": "string"},
                        "components_analyzed": {"type": "array"},
                        "analysis_summary": {"type": "object"},
                        "import_graph": {"type": "object"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="component_analyzer",
            agent_name="Component Analyzer",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}

        # ReScript and React patterns
        self.rescript_patterns = {
            'component_export': re.compile(r'export\s+default\s+(\w+)', re.MULTILINE),
            'component_def': re.compile(r'let\s+(\w+)\s*=\s*\([^)]*\)\s*=>', re.MULTILINE),
            'react_component': re.compile(r'@react\.component\s+let\s+(\w+)', re.MULTILINE),
            'props_type': re.compile(r'type\s+(\w+)\s*=\s*{[^}]+}', re.MULTILINE),
            'import_statement': re.compile(r'import\s+(?:{[^}]+}|[^{}\s]+)\s+from\s+["\']([^"\']+)["\']', re.MULTILINE),
            'open_statement': re.compile(r'open\s+(\w+(?:\.\w+)*)', re.MULTILINE),
            'jsx_element': re.compile(r'<(\w+)(?:\s[^>]*)?>(?:.*?</\1>|[^<]*)', re.DOTALL)
        }

        self.react_patterns = {
            'component_export': re.compile(r'export\s+(?:default\s+)?(?:function|const)\s+(\w+)', re.MULTILINE),
            'functional_component': re.compile(r'(?:function|const)\s+(\w+)\s*(?:=\s*)?\([^)]*\)(?:\s*:\s*[^{]+)?\s*=>', re.MULTILINE),
            'hooks': re.compile(r'use[A-Z]\w*\s*\(', re.MULTILINE),
            'props_interface': re.compile(r'interface\s+(\w+)\s*{[^}]+}', re.MULTILINE),
            'import_statement': re.compile(r'import\s+(?:{[^}]+}|[^{}\s]+)\s+from\s+["\']([^"\']+)["\']', re.MULTILINE)
        }

        logger.info("🧩 Component Analyzer Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "analyze_components":
                    return self._handle_analysis_request(message)

        except Exception as e:
            logger.error(f"❌ Component Analyzer error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_analysis_request(self, message: AgentMessage) -> AgentMessage:
        """Handle component analysis request"""
        content = message.content
        payload = content.get("payload", {})

        scan_result = payload.get("scan_result")
        repository_path = payload.get("repository_path")

        if not scan_result or not repository_path:
            return self._create_error_response(message, "scan_result and repository_path are required")

        logger.info(f"🔍 Analyzing components from scan: {scan_result.get('scan_id')}")

        try:
            analysis_result = self._analyze_components(scan_result, repository_path)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to DOM Extractor
            return AgentMessage(
                id=f"analysis_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="dom_extractor",
                message_type=MessageType.REQUEST,
                content={
                    "action": "extract_dom_elements",
                    "payload": {
                        "analysis_result": analysis_result,
                        "repository_path": repository_path
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Analysis failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _analyze_components(self, scan_result: Dict[str, Any], repository_path: str) -> Dict[str, Any]:
        """Analyze components from scan results"""

        analysis_id = f"analysis_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        files_to_analyze = scan_result.get("files_found", [])
        components_analyzed = []
        import_relationships = []
        total_components = 0

        logger.info(f"📊 Analyzing {len(files_to_analyze)} files")

        for file_info in files_to_analyze:
            if file_info.get("is_component", False):
                try:
                    component_data = self._analyze_component_file(file_info, repository_path)
                    if component_data:
                        components_analyzed.append(component_data)
                        total_components += 1

                        # Extract import relationships
                        for import_info in component_data.get("imports", []):
                            import_relationships.append({
                                "from_component": component_data.get("component_name"),
                                "from_file": component_data.get("file_path"),
                                "import_path": import_info.get("module"),
                                "import_type": import_info.get("type", "unknown"),
                                "import_items": import_info.get("items", [])
                            })

                except Exception as e:
                    logger.warning(f"⚠️ Could not analyze component {file_info.get('file_path')}: {e}")

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        # Build import graph
        import_graph = self._build_import_graph(import_relationships)

        analysis_result = {
            "analysis_id": analysis_id,
            "scan_id": scan_result.get("scan_id"),
            "repository_path": repository_path,
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "components_analyzed": components_analyzed,
            "analysis_summary": {
                "total_files_scanned": len(files_to_analyze),
                "components_found": total_components,
                "import_relationships": len(import_relationships),
                "component_types": self._get_component_type_summary(components_analyzed),
                "complexity_distribution": self._get_complexity_summary(components_analyzed),
                "language_distribution": self._get_language_summary(components_analyzed)
            },
            "import_graph": import_graph
        }

        logger.info(f"✅ Analysis completed: {total_components} components in {analysis_duration:.2f}s")
        return analysis_result

    def _analyze_component_file(self, file_info: Dict[str, Any], repository_path: str) -> Optional[Dict[str, Any]]:
        """Analyze a single component file"""

        file_path = Path(repository_path) / file_info["file_path"]

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            logger.warning(f"Could not read file {file_path}: {e}")
            return None

        language = file_info.get("language", "unknown")

        # Choose patterns based on language
        if language.startswith("rescript"):
            patterns = self.rescript_patterns
        else:
            patterns = self.react_patterns

        component_data = {
            "file_path": file_info["file_path"],
            "absolute_path": str(file_path),
            "file_name": file_info["file_name"],
            "language": language,
            "content_hash": file_info["content_hash"],
            "analysis_timestamp": datetime.now().isoformat(),
            "component_name": None,
            "component_type": "unknown",
            "props": {},
            "imports": [],
            "exports": [],
            "jsx_elements": [],
            "hooks_used": [],
            "dom_structure": {},
            "complexity_metrics": {}
        }

        # Extract component name
        component_name = self._extract_component_name(content, patterns)
        if component_name:
            component_data["component_name"] = component_name
            component_data["component_type"] = self._determine_component_type(content, language)

        # Extract imports
        component_data["imports"] = self._extract_imports(content, patterns)

        # Extract exports
        component_data["exports"] = self._extract_exports(content, patterns)

        # Extract JSX elements
        component_data["jsx_elements"] = self._extract_jsx_elements(content)

        # Extract React hooks (if applicable)
        if not language.startswith("rescript"):
            component_data["hooks_used"] = self._extract_hooks(content)

        # Extract props structure
        component_data["props"] = self._extract_props_structure(content, patterns, language)

        # Analyze DOM structure patterns
        component_data["dom_structure"] = self._analyze_dom_structure(content)

        # Calculate complexity metrics
        component_data["complexity_metrics"] = self._calculate_complexity_metrics(content, component_data)

        return component_data

    def _extract_component_name(self, content: str, patterns: Dict) -> Optional[str]:
        """Extract component name from content"""

        # Try React component decorator (ReScript)
        if 'react_component' in patterns:
            match = patterns['react_component'].search(content)
            if match:
                return match.group(1)

        # Try export default
        match = patterns['component_export'].search(content)
        if match:
            return match.group(1)

        # Try component definition
        if 'component_def' in patterns:
            match = patterns['component_def'].search(content)
            if match:
                return match.group(1)

        # Try functional component
        if 'functional_component' in patterns:
            match = patterns['functional_component'].search(content)
            if match:
                return match.group(1)

        return None

    def _determine_component_type(self, content: str, language: str) -> str:
        """Determine type of component"""

        if language.startswith("rescript"):
            if "@react.component" in content:
                return "rescript_functional"
            elif "React.component" in content:
                return "rescript_class"
            else:
                return "rescript_module"
        else:
            if "class " in content and "extends" in content:
                return "react_class"
            elif any(hook in content for hook in ["useState", "useEffect", "useContext"]):
                return "react_functional_hooks"
            elif "function " in content or "=>" in content:
                return "react_functional"
            else:
                return "react_module"

    def _extract_imports(self, content: str, patterns: Dict) -> List[Dict[str, Any]]:
        """Extract import statements"""
        imports = []

        # Standard imports
        import_matches = patterns['import_statement'].findall(content)
        for module_path in import_matches:
            import_info = {
                "module": module_path,
                "type": "es6_import",
                "items": self._extract_import_items(content, module_path)
            }
            imports.append(import_info)

        # ReScript open statements
        if 'open_statement' in patterns:
            open_matches = patterns['open_statement'].findall(content)
            for module_name in open_matches:
                imports.append({
                    "module": module_name,
                    "type": "rescript_open",
                    "items": ["*"]
                })

        return imports

    def _extract_import_items(self, content: str, module_path: str) -> List[str]:
        """Extract specific items imported from a module"""
        # Look for import statement with this module
        import_pattern = rf'import\s+{{([^}}]+)}}\s+from\s+["\\']{re.escape(module_path)}["\\'']'
        match = re.search(import_pattern, content)

        if match:
            items_str = match.group(1)
            items = [item.strip() for item in items_str.split(',')]
            return [item for item in items if item]

        # Check for default import
        default_pattern = rf'import\s+(\w+)\s+from\s+["\\']{re.escape(module_path)}["\\'']'
        match = re.search(default_pattern, content)

        if match:
            return [match.group(1)]

        return []

    def _extract_exports(self, content: str, patterns: Dict) -> List[Dict[str, Any]]:
        """Extract export statements"""
        exports = []

        # Find all export statements
        export_patterns = [
            r'export\s+default\s+(\w+)',
            r'export\s+(?:const|let|function)\s+(\w+)',
            r'export\s+{\s*([^}]+)\s*}'
        ]

        for pattern in export_patterns:
            matches = re.finditer(pattern, content, re.MULTILINE)
            for match in matches:
                if '{' in match.group(0):
                    # Named exports
                    items = [item.strip() for item in match.group(1).split(',')]
                    exports.extend([{"name": item, "type": "named"} for item in items if item])
                else:
                    # Default or single export
                    export_type = "default" if "default" in match.group(0) else "named"
                    exports.append({"name": match.group(1), "type": export_type})

        return exports

    def _extract_jsx_elements(self, content: str) -> List[Dict[str, Any]]:
        """Extract JSX elements from content"""
        jsx_elements = []

        # Find JSX tags
        jsx_pattern = r'<(\w+)(?:\s[^>]*)?(?:/>|>[^<]*</\1>)'
        matches = re.finditer(jsx_pattern, content, re.DOTALL)

        for match in matches:
            tag_name = match.group(1)
            full_match = match.group(0)

            # Extract attributes
            attr_pattern = r'(\w+)(?:=(?:{[^}]*}|"[^"]*"|\'[^\']*\'))?'
            attrs = re.findall(attr_pattern, full_match)

            jsx_elements.append({
                "tag": tag_name,
                "attributes": attrs,
                "self_closing": full_match.endswith('/>'),
                "is_custom_component": tag_name[0].isupper()
            })

        return jsx_elements

    def _extract_hooks(self, content: str) -> List[str]:
        """Extract React hooks usage"""
        hook_pattern = r'(use[A-Z]\w*)\s*\('
        hooks = re.findall(hook_pattern, content)
        return list(set(hooks))  # Remove duplicates

    def _extract_props_structure(self, content: str, patterns: Dict, language: str) -> Dict[str, Any]:
        """Extract props structure and types"""
        props = {}

        if language.startswith("rescript"):
            # Look for type definitions
            type_matches = patterns['props_type'].findall(content)
            for type_def in type_matches:
                props[type_def] = "rescript_type"

        else:
            # Look for TypeScript interfaces
            if 'props_interface' in patterns:
                interface_matches = patterns['props_interface'].findall(content)
                for interface_name in interface_matches:
                    props[interface_name] = "typescript_interface"

            # Look for function parameters (simplified)
            func_pattern = r'function\s+\w+\s*\(\s*{\s*([^}]+)\s*}\s*\)'
            matches = re.findall(func_pattern, content)
            for match in matches:
                prop_names = [prop.strip() for prop in match.split(',')]
                for prop in prop_names:
                    if prop:
                        props[prop] = "destructured_param"

        return props

    def _analyze_dom_structure(self, content: str) -> Dict[str, Any]:
        """Analyze DOM structure patterns in component"""

        # Find return statements with JSX
        return_pattern = r'return\s*\([^;]+?\);?'
        return_matches = re.findall(return_pattern, content, re.DOTALL)

        dom_elements = []
        nesting_levels = []

        for return_block in return_matches:
            # Count nesting levels
            max_nesting = return_block.count('<') - return_block.count('</')
            nesting_levels.append(max_nesting)

            # Extract unique DOM elements
            element_pattern = r'<(\w+)'
            elements = re.findall(element_pattern, return_block)
            dom_elements.extend(elements)

        # Categorize elements
        html_elements = [el for el in dom_elements if el[0].islower()]
        custom_components = [el for el in dom_elements if el[0].isupper()]

        return {
            "max_nesting_depth": max(nesting_levels) if nesting_levels else 0,
            "total_elements": len(dom_elements),
            "html_elements": list(set(html_elements)),
            "custom_components": list(set(custom_components)),
            "complexity_score": len(set(dom_elements)) + (max(nesting_levels) if nesting_levels else 0)
        }

    def _calculate_complexity_metrics(self, content: str, component_data: Dict) -> Dict[str, Any]:
        """Calculate various complexity metrics"""

        lines = content.splitlines()
        non_empty_lines = [line for line in lines if line.strip()]

        return {
            "lines_of_code": len(lines),
            "effective_lines": len(non_empty_lines),
            "jsx_elements_count": len(component_data.get("jsx_elements", [])),
            "imports_count": len(component_data.get("imports", [])),
            "exports_count": len(component_data.get("exports", [])),
            "hooks_count": len(component_data.get("hooks_used", [])),
            "dom_complexity": component_data.get("dom_structure", {}).get("complexity_score", 0),
            "overall_complexity": self._calculate_overall_complexity(component_data)
        }

    def _calculate_overall_complexity(self, component_data: Dict) -> str:
        """Calculate overall complexity rating"""

        metrics = component_data.get("complexity_metrics", {})

        complexity_score = 0
        complexity_score += min(metrics.get("effective_lines", 0) // 10, 10)  # Max 10 points for lines
        complexity_score += min(metrics.get("jsx_elements_count", 0), 5)       # Max 5 points for JSX
        complexity_score += min(metrics.get("imports_count", 0), 3)            # Max 3 points for imports
        complexity_score += min(metrics.get("dom_complexity", 0), 7)           # Max 7 points for DOM

        if complexity_score <= 5:
            return "low"
        elif complexity_score <= 12:
            return "medium"
        elif complexity_score <= 20:
            return "high"
        else:
            return "very_high"

    def _build_import_graph(self, import_relationships: List[Dict]) -> Dict[str, Any]:
        """Build import dependency graph"""

        nodes = set()
        edges = []

        for rel in import_relationships:
            from_comp = rel["from_component"]
            import_path = rel["import_path"]

            if from_comp:
                nodes.add(from_comp)

            # Try to resolve import to component name
            if import_path.startswith('./') or import_path.startswith('../'):
                # Local import
                edges.append({
                    "from": from_comp,
                    "to": import_path,
                    "type": "local_import",
                    "items": rel["import_items"]
                })
            else:
                # External import
                edges.append({
                    "from": from_comp,
                    "to": import_path,
                    "type": "external_import",
                    "items": rel["import_items"]
                })

        return {
            "nodes": list(nodes),
            "edges": edges,
            "node_count": len(nodes),
            "edge_count": len(edges),
            "external_dependencies": len([e for e in edges if e["type"] == "external_import"]),
            "internal_dependencies": len([e for e in edges if e["type"] == "local_import"])
        }

    def _get_component_type_summary(self, components: List[Dict]) -> Dict[str, int]:
        """Get summary of component types"""
        type_counts = {}

        for comp in components:
            comp_type = comp.get("component_type", "unknown")
            type_counts[comp_type] = type_counts.get(comp_type, 0) + 1

        return type_counts

    def _get_complexity_summary(self, components: List[Dict]) -> Dict[str, int]:
        """Get complexity distribution summary"""
        complexity_counts = {"low": 0, "medium": 0, "high": 0, "very_high": 0}

        for comp in components:
            complexity = comp.get("complexity_metrics", {}).get("overall_complexity", "unknown")
            if complexity in complexity_counts:
                complexity_counts[complexity] += 1

        return complexity_counts

    def _get_language_summary(self, components: List[Dict]) -> Dict[str, int]:
        """Get language distribution summary"""
        lang_counts = {}

        for comp in components:
            language = comp.get("language", "unknown")
            lang_counts[language] = lang_counts.get(language, 0) + 1

        return lang_counts

    def _notify_completion(self, correlation_id: Optional[str], success: bool) -> None:
        """Notify orchestrator of task completion"""
        self.send_message(
            receiver_id="orchestrator",
            message_type=MessageType.NOTIFICATION,
            content={
                "event": "task_completed",
                "task_id": correlation_id,
                "success": success
            },
            correlation_id=correlation_id
        )

    def _create_error_response(self, original_message: AgentMessage, error_msg: str) -> AgentMessage:
        """Create error response message"""
        return AgentMessage(
            id=f"error_{int(datetime.now().timestamp())}",
            sender_id=self.agent_id,
            receiver_id=original_message.sender_id,
            message_type=MessageType.ERROR,
            content={
                "error": error_msg,
                "original_message_id": original_message.id
            },
            timestamp=datetime.now().isoformat(),
            correlation_id=original_message.correlation_id
        )