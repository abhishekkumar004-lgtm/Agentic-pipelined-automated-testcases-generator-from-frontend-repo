#!/usr/bin/env python3
"""
PR Change Analyzer
Maps PR changes to existing flows and components in vector DB
"""

import os
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple

from integrations.pr_ingestion import ModuleChanges

logger = logging.getLogger(__name__)


class PRChangeAnalyzer:
    """
    Analyzes PR changes and maps them to vector DB context
    """

    def __init__(
        self,
        vector_system,
        graph_path: Optional[str] = None
    ):
        """
        Initialize PR Change Analyzer

        Args:
            vector_system: ComprehensiveVectorGraphSystem instance
            graph_path: Optional path to code graph (codetraverse format)
        """
        self.vector_system = vector_system
        self.graph_path = graph_path
        self.graph = None

        if graph_path and os.path.exists(graph_path):
            try:
                from codetraverse.path import load_graph
                self.graph = load_graph(graph_path)
                logger.info(f"✅ Loaded code graph from {graph_path}")
            except ImportError:
                logger.warning("⚠️ codetraverse not available, skipping graph loading")
            except Exception as e:
                logger.warning(f"⚠️ Could not load graph: {e}")

    def analyze_module_changes(
        self,
        module_changes: ModuleChanges,
        include_graph_context: bool = True
    ) -> Dict[str, Any]:
        """
        Analyze changes for a single module

        Args:
            module_changes: Module changes data
            include_graph_context: Whether to include graph-based context

        Returns:
            Analysis result with context from vector DB and graph
        """
        module_name = os.path.basename(module_changes.moduleName).split('.')[0]

        logger.info(f"🔍 Analyzing module: {module_name}")

        analysis = {
            "module_name": module_name,
            "file_path": module_changes.moduleName,
            "changes_summary": {
                "added_functions": len(module_changes.addedFunctions),
                "modified_functions": len(module_changes.modifiedFunctions),
                "deleted_functions": len(module_changes.deletedFunctions),
            },
            "function_analyses": [],
            "affected_components": [],
            "affected_flows": [],
            "vector_db_context": {},
            "graph_context": {}
        }

        all_changed_functions = []
        all_changed_functions.extend([(name, code, "ADDED") for name, code in module_changes.addedFunctions])
        all_changed_functions.extend([(name, old_code, "DELETED") for name, old_code in module_changes.deletedFunctions])
        all_changed_functions.extend([(name, old_code, "MODIFIED", new_code, metadata)
                                       for name, old_code, new_code, metadata in module_changes.modifiedFunctions])

        for change_data in all_changed_functions:
            if len(change_data) == 3:
                name, code, change_type = change_data
                metadata = None
                new_code = None
            else:
                name, code, change_type, new_code, metadata = change_data

            function_analysis = self._analyze_function_change(
                function_name=name,
                function_code=code,
                change_type=change_type,
                module_name=module_name,
                new_code=new_code,
                metadata=metadata,
                include_graph_context=include_graph_context
            )

            analysis["function_analyses"].append(function_analysis)

        analysis["affected_components"] = self._extract_affected_components(analysis["function_analyses"])
        analysis["affected_flows"] = self._extract_affected_flows(analysis["function_analyses"])

        logger.info(f"✅ Analysis complete: {len(analysis['function_analyses'])} functions, "
                   f"{len(analysis['affected_components'])} components, "
                   f"{len(analysis['affected_flows'])} flows")

        return analysis

    def _analyze_function_change(
        self,
        function_name: str,
        function_code: str,
        change_type: str,
        module_name: str,
        new_code: Optional[str] = None,
        metadata: Optional[Dict] = None,
        include_graph_context: bool = True
    ) -> Dict[str, Any]:
        """
        Analyze a single function change

        Args:
            function_name: Function name
            function_code: Function code
            change_type: ADDED, MODIFIED, or DELETED
            module_name: Module name
            new_code: New code (for MODIFIED)
            metadata: Change metadata
            include_graph_context: Include graph context

        Returns:
            Function analysis dict
        """
        qualified_name = self._get_qualified_name(function_name, module_name)

        analysis = {
            "function_name": function_name,
            "qualified_name": qualified_name,
            "change_type": change_type,
            "code": function_code,
            "new_code": new_code,
            "metadata": metadata or {},
            "vector_context": {},
            "graph_context": {},
            "related_components": [],
            "related_flows": [],
        }

        analysis["vector_context"] = self._query_vector_db_for_function(qualified_name, function_code, module_name)

        if include_graph_context and self.graph:
            analysis["graph_context"] = self._query_graph_for_function(qualified_name)

        analysis["related_components"] = self._find_related_components(analysis["vector_context"], analysis["graph_context"])
        analysis["related_flows"] = self._find_related_flows(analysis["vector_context"])

        return analysis

    def _get_qualified_name(self, function_name: str, module_name: str) -> str:
        """
        Get qualified function name (module::function)

        Args:
            function_name: Function name
            module_name: Module name

        Returns:
            Qualified name
        """
        if "::" in function_name:
            return function_name

        if function_name == "make":
            return f"{module_name}::{function_name}"

        return f"{module_name}::{function_name}"

    def _query_vector_db_for_function(
        self,
        qualified_name: str,
        function_code: str,
        module_name: str
    ) -> Dict[str, Any]:
        """
        Query vector DB for function context

        Args:
            qualified_name: Qualified function name
            function_code: Function code
            module_name: Module name

        Returns:
            Vector DB context
        """
        context = {
            "components": [],
            "jsx_elements": [],
            "buttons": [],
            "fields": [],
            "modals": []
        }

        try:
            if hasattr(self.vector_system, 'components_collection'):
                results = self.vector_system.components_collection.query(
                    query_texts=[function_code],
                    n_results=5,
                    where={"component_name": {"$contains": module_name}} if module_name else None
                )

                if results and results['documents']:
                    for i, doc in enumerate(results['documents'][0]):
                        metadata = results['metadatas'][0][i] if results.get('metadatas') else {}
                        context["components"].append({
                            "content": doc,
                            "metadata": metadata,
                            "distance": results['distances'][0][i] if results.get('distances') else None
                        })

            if hasattr(self.vector_system, 'jsx_elements_collection'):
                jsx_results = self.vector_system.jsx_elements_collection.query(
                    query_texts=[function_code],
                    n_results=10
                )

                if jsx_results and jsx_results['documents']:
                    for i, doc in enumerate(jsx_results['documents'][0]):
                        metadata = jsx_results['metadatas'][0][i] if jsx_results.get('metadatas') else {}
                        context["jsx_elements"].append({
                            "content": doc,
                            "metadata": metadata
                        })

            if hasattr(self.vector_system, 'buttons_collection'):
                button_results = self.vector_system.buttons_collection.query(
                    query_texts=[function_code],
                    n_results=5
                )

                if button_results and button_results['documents']:
                    for i, doc in enumerate(button_results['documents'][0]):
                        metadata = button_results['metadatas'][0][i] if button_results.get('metadatas') else {}
                        context["buttons"].append({
                            "content": doc,
                            "metadata": metadata
                        })

            logger.info(f"✅ Vector DB context: {len(context['components'])} components, "
                       f"{len(context['jsx_elements'])} JSX elements")

        except Exception as e:
            logger.warning(f"⚠️ Vector DB query failed: {e}")

        return context

    def _query_graph_for_function(self, qualified_name: str) -> Dict[str, Any]:
        """
        Query code graph for function relationships

        Args:
            qualified_name: Qualified function name

        Returns:
            Graph context with parent/child components
        """
        context = {
            "parent_components": [],
            "child_components": [],
            "node_properties": {}
        }

        if not self.graph:
            return context

        try:
            from codetraverse.path import find_path

            paths = find_path(self.graph_path, qualified_name, quiet=True)

            if paths:
                context["parent_components"] = [
                    {
                        "name": par,
                        "code": self.graph.nodes.get(par, {}).get("code", "N/A"),
                        "category": self.graph.nodes.get(par, {}).get("category", "unknown")
                    }
                    for par in paths[0]
                ]

                context["child_components"] = [
                    {
                        "name": child,
                        "code": self.graph.nodes.get(child, {}).get("code", "N/A"),
                        "category": self.graph.nodes.get(child, {}).get("category", "unknown")
                    }
                    for child in paths[2]
                    if "::" in child and self.graph.nodes.get(child, {}).get('category', "") in ['module', 'function']
                ]

            node = self.graph.nodes.get(qualified_name, {})
            context["node_properties"] = {
                "category": node.get("category", "unknown"),
                "code": node.get("code", ""),
                "metadata": node.get("metadata", {})
            }

            logger.info(f"✅ Graph context: {len(context['parent_components'])} parents, "
                       f"{len(context['child_components'])} children")

        except Exception as e:
            logger.warning(f"⚠️ Graph query failed: {e}")

        return context

    def _find_related_components(
        self,
        vector_context: Dict[str, Any],
        graph_context: Dict[str, Any]
    ) -> List[str]:
        """
        Extract related component names from context

        Args:
            vector_context: Vector DB context
            graph_context: Graph context

        Returns:
            List of related component names
        """
        components = set()

        for comp in vector_context.get("components", []):
            comp_name = comp.get("metadata", {}).get("component_name")
            if comp_name:
                components.add(comp_name)

        for parent in graph_context.get("parent_components", []):
            components.add(parent["name"])

        for child in graph_context.get("child_components", []):
            components.add(child["name"])

        return list(components)

    def _find_related_flows(self, vector_context: Dict[str, Any]) -> List[str]:
        """
        Find related user flows from vector context

        Args:
            vector_context: Vector DB context

        Returns:
            List of flow names/descriptions
        """
        flows = set()

        for jsx in vector_context.get("jsx_elements", []):
            flow_hint = jsx.get("metadata", {}).get("flow_context")
            if flow_hint:
                flows.add(flow_hint)

        for button in vector_context.get("buttons", []):
            button_name = button.get("metadata", {}).get("button_name")
            if button_name:
                flows.add(f"User clicks {button_name}")

        return list(flows)

    def _extract_affected_components(self, function_analyses: List[Dict]) -> List[str]:
        """
        Extract all affected components from function analyses

        Args:
            function_analyses: List of function analysis dicts

        Returns:
            Unique list of affected component names
        """
        components = set()

        for analysis in function_analyses:
            components.update(analysis.get("related_components", []))

        return list(components)

    def _extract_affected_flows(self, function_analyses: List[Dict]) -> List[str]:
        """
        Extract all affected flows from function analyses

        Args:
            function_analyses: List of function analysis dicts

        Returns:
            Unique list of affected flow descriptions
        """
        flows = set()

        for analysis in function_analyses:
            flows.update(analysis.get("related_flows", []))

        return list(flows)

    def analyze_all_modules(
        self,
        all_module_changes: List[ModuleChanges],
        include_graph_context: bool = True
    ) -> Dict[str, Any]:
        """
        Analyze all module changes from a PR

        Args:
            all_module_changes: List of all module changes
            include_graph_context: Include graph context

        Returns:
            Complete PR analysis
        """
        pr_analysis = {
            "total_modules": len(all_module_changes),
            "module_analyses": [],
            "summary": {
                "total_functions_changed": 0,
                "total_components_affected": set(),
                "total_flows_affected": set(),
            }
        }

        for module_changes in all_module_changes:
            module_analysis = self.analyze_module_changes(module_changes, include_graph_context)
            pr_analysis["module_analyses"].append(module_analysis)

            pr_analysis["summary"]["total_functions_changed"] += len(module_analysis["function_analyses"])
            pr_analysis["summary"]["total_components_affected"].update(module_analysis["affected_components"])
            pr_analysis["summary"]["total_flows_affected"].update(module_analysis["affected_flows"])

        pr_analysis["summary"]["total_components_affected"] = list(pr_analysis["summary"]["total_components_affected"])
        pr_analysis["summary"]["total_flows_affected"] = list(pr_analysis["summary"]["total_flows_affected"])

        logger.info(f"✅ PR Analysis Complete: "
                   f"{pr_analysis['summary']['total_functions_changed']} functions, "
                   f"{len(pr_analysis['summary']['total_components_affected'])} components, "
                   f"{len(pr_analysis['summary']['total_flows_affected'])} flows")

        return pr_analysis
