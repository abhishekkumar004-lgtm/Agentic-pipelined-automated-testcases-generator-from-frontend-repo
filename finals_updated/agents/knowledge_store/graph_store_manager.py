#!/usr/bin/env python3
"""
Graph Store Manager Agent
Manages Neo4j graph database for component relationships and navigation flows
"""

import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType
from databases.db_manager import DatabaseManager

logger = logging.getLogger(__name__)


class GraphStoreManagerAgent(LayeredAgent):
    """
    Graph Store Manager Agent - Knowledge Store Layer

    Capabilities:
    - Store component relationship graphs in Neo4j
    - Map import/export dependencies
    - Track navigation flows and user journeys
    - Build component hierarchy trees
    - Analyze dependency chains
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Graph Store Manager Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.KNOWLEDGE_STORE,
            dependencies=["vector_store_manager"],
            max_concurrent_tasks=2,
            timeout_seconds=300
        )

        capabilities = [
            AgentCapability(
                name="store_component_relationships",
                description="Store component relationships and dependencies in graph database",
                input_schema={
                    "type": "object",
                    "properties": {
                        "storage_result": {"type": "object"},
                        "analysis_result": {"type": "object"},
                        "repository_path": {"type": "string"}
                    },
                    "required": ["storage_result", "analysis_result", "repository_path"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "graph_storage_id": {"type": "string"},
                        "nodes_created": {"type": "integer"},
                        "relationships_created": {"type": "integer"},
                        "graph_summary": {"type": "object"}
                    }
                }
            ),
            AgentCapability(
                name="analyze_dependencies",
                description="Analyze component dependency chains",
                input_schema={
                    "type": "object",
                    "properties": {
                        "component_name": {"type": "string"},
                        "analysis_type": {"type": "string", "enum": ["dependencies", "dependents", "full_graph"]}
                    },
                    "required": ["component_name", "analysis_type"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "analysis_id": {"type": "string"},
                        "dependency_chain": {"type": "array"},
                        "graph_metrics": {"type": "object"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="graph_store_manager",
            agent_name="Graph Store Manager",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}

        # Initialize database manager
        db_config = {
            'vector_db': {'persist_directory': str(Path('./data/vector/chroma_data'))},
            'graph_db': {'uri': 'bolt://localhost:7687', 'username': 'neo4j', 'password': 'password'},
            'teststore_db': {
                'host': 'localhost', 'port': 5433, 'database': 'test_intelligence',
                'user': 'postgres', 'password': 'password'
            }
        }

        try:
            self.db_manager = DatabaseManager(db_config)
            logger.info("🔗 Graph Store Manager connected to databases")
        except Exception as e:
            logger.error(f"❌ Failed to connect to databases: {e}")
            self.db_manager = None

        logger.info("🕸️ Graph Store Manager Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content
                action = content.get("action")

                if action == "store_component_relationships":
                    return self._handle_relationship_storage_request(message)
                elif action == "analyze_dependencies":
                    return self._handle_dependency_analysis_request(message)

        except Exception as e:
            logger.error(f"❌ Graph Store Manager error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_relationship_storage_request(self, message: AgentMessage) -> AgentMessage:
        """Handle component relationship storage request"""
        content = message.content
        payload = content.get("payload", {})

        storage_result = payload.get("storage_result")
        analysis_result = payload.get("analysis_result")
        repository_path = payload.get("repository_path")

        if not all([storage_result, analysis_result, repository_path]):
            return self._create_error_response(message, "storage_result, analysis_result, and repository_path are required")

        if not self.db_manager:
            return self._create_error_response(message, "Database manager not available")

        logger.info(f"🔗 Storing component relationships from analysis: {analysis_result.get('analysis_id')}")

        try:
            graph_result = self._store_component_relationships(storage_result, analysis_result, repository_path)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to TestStore Manager
            return AgentMessage(
                id=f"graph_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="teststore_manager",
                message_type=MessageType.REQUEST,
                content={
                    "action": "store_test_context",
                    "payload": {
                        "graph_result": graph_result,
                        "storage_result": storage_result,
                        "analysis_result": analysis_result,
                        "repository_path": repository_path
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Graph storage failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _handle_dependency_analysis_request(self, message: AgentMessage) -> AgentMessage:
        """Handle dependency analysis request"""
        content = message.content
        payload = content.get("payload", {})

        component_name = payload.get("component_name")
        analysis_type = payload.get("analysis_type", "dependencies")

        if not component_name:
            return self._create_error_response(message, "component_name is required")

        try:
            analysis_result = self._analyze_dependencies(component_name, analysis_type)

            return AgentMessage(
                id=f"dependency_analysis_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id=message.sender_id,
                message_type=MessageType.RESPONSE,
                content={
                    "analysis_result": analysis_result
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Dependency analysis failed: {e}")
            return self._create_error_response(message, str(e))

    def _store_component_relationships(self, storage_result: Dict[str, Any],
                                     analysis_result: Dict[str, Any], repository_path: str) -> Dict[str, Any]:
        """Store component relationships in graph database"""

        graph_storage_id = f"graph_{int(datetime.now().timestamp())}"
        graph_start = datetime.now()

        if not self.db_manager or not self.db_manager.graph_db:
            raise ValueError("Graph database manager not available")

        components_analyzed = analysis_result.get("components_analyzed", [])
        import_graph = analysis_result.get("import_graph", {})

        nodes_created = 0
        relationships_created = 0
        graph_errors = []

        logger.info(f"🕸️ Creating graph from {len(components_analyzed)} components")

        try:
            graph_db = self.db_manager.graph_db

            # Create component nodes
            for component in components_analyzed:
                try:
                    node_result = self._create_component_node(graph_db, component, repository_path)
                    if node_result:
                        nodes_created += 1
                        logger.debug(f"✅ Created node for component: {component.get('component_name')}")
                except Exception as e:
                    error_msg = f"Failed to create node for component {component.get('component_name', 'unknown')}: {e}"
                    graph_errors.append(error_msg)
                    logger.warning(f"⚠️ {error_msg}")

            # Create import relationships
            for edge in import_graph.get("edges", []):
                try:
                    rel_result = self._create_import_relationship(graph_db, edge)
                    if rel_result:
                        relationships_created += 1
                        logger.debug(f"✅ Created relationship: {edge.get('from')} -> {edge.get('to')}")
                except Exception as e:
                    error_msg = f"Failed to create relationship {edge.get('from', 'unknown')} -> {edge.get('to', 'unknown')}: {e}"
                    graph_errors.append(error_msg)
                    logger.warning(f"⚠️ {error_msg}")

            # Create directory structure relationships
            directory_relationships = self._create_directory_relationships(graph_db, components_analyzed)
            relationships_created += directory_relationships

            # Create navigation flows (if any)
            navigation_flows = self._create_navigation_flows(graph_db, components_analyzed)
            relationships_created += navigation_flows

        except Exception as e:
            logger.error(f"❌ Graph storage error: {e}")
            raise

        graph_duration = (datetime.now() - graph_start).total_seconds()

        # Analyze graph metrics
        graph_metrics = self._calculate_graph_metrics(components_analyzed, import_graph)

        graph_result = {
            "graph_storage_id": graph_storage_id,
            "storage_id": storage_result.get("storage_id"),
            "analysis_id": analysis_result.get("analysis_id"),
            "repository_path": repository_path,
            "graph_timestamp": datetime.now().isoformat(),
            "graph_duration": graph_duration,
            "nodes_created": nodes_created,
            "relationships_created": relationships_created,
            "graph_errors": graph_errors,
            "graph_summary": {
                "success_rate": ((nodes_created + relationships_created) /
                               (len(components_analyzed) + len(import_graph.get("edges", [])))) * 100 if
                               (len(components_analyzed) + len(import_graph.get("edges", []))) > 0 else 0,
                "total_items_processed": len(components_analyzed) + len(import_graph.get("edges", [])),
                "total_items_stored": nodes_created + relationships_created,
                "error_count": len(graph_errors),
                "graph_metrics": graph_metrics
            }
        }

        logger.info(f"✅ Graph storage completed: {nodes_created} nodes, {relationships_created} relationships in {graph_duration:.2f}s")
        return graph_result

    def _create_component_node(self, graph_db: Any, component: Dict[str, Any], repository_path: str) -> bool:
        """Create a component node in the graph"""

        component_name = component.get("component_name")
        if not component_name:
            return False

        # Prepare node properties
        properties = {
            "name": component_name,
            "file_path": component.get("file_path", ""),
            "component_type": component.get("component_type", "unknown"),
            "language": component.get("language", "unknown"),
            "content_hash": component.get("content_hash", ""),
            "analysis_timestamp": component.get("analysis_timestamp", ""),
            "created_at": datetime.now().isoformat()
        }

        # Add complexity metrics
        complexity_metrics = component.get("complexity_metrics", {})
        properties.update({
            "lines_of_code": complexity_metrics.get("lines_of_code", 0),
            "effective_lines": complexity_metrics.get("effective_lines", 0),
            "jsx_elements_count": complexity_metrics.get("jsx_elements_count", 0),
            "imports_count": complexity_metrics.get("imports_count", 0),
            "exports_count": complexity_metrics.get("exports_count", 0),
            "complexity_rating": complexity_metrics.get("overall_complexity", "unknown")
        })

        # Add DOM structure info
        dom_structure = component.get("dom_structure", {})
        properties.update({
            "max_nesting_depth": dom_structure.get("max_nesting_depth", 0),
            "total_elements": dom_structure.get("total_elements", 0),
            "dom_complexity_score": dom_structure.get("complexity_score", 0)
        })

        try:
            # Create the component node
            graph_db.create_component_node(
                component_id=component_name,
                component_name=component_name,
                file_path=component.get("file_path", ""),
                component_type=component.get("component_type", "unknown"),
                metadata=properties
            )
            return True
        except Exception as e:
            logger.warning(f"Failed to create component node: {e}")
            return False

    def _create_import_relationship(self, graph_db: Any, edge: Dict[str, Any]) -> bool:
        """Create an import relationship between components"""

        from_component = edge.get("from")
        to_module = edge.get("to")
        import_type = edge.get("type", "unknown")
        import_items = edge.get("items", [])

        if not from_component or not to_module:
            return False

        try:
            # Determine if this is a local component import or external dependency
            is_local = import_type == "local_import" or to_module.startswith(('./', '../'))

            if is_local:
                # Try to resolve the module path to a component name
                to_component = self._resolve_module_to_component(to_module)
                if to_component:
                    graph_db.create_component_relationship(
                        from_component=from_component,
                        to_component=to_component,
                        relationship_type="IMPORTS",
                        metadata={
                            "import_path": to_module,
                            "import_items": import_items,
                            "import_type": import_type,
                            "created_at": datetime.now().isoformat()
                        }
                    )
                    return True
            else:
                # External dependency - create dependency node and relationship
                graph_db.create_dependency_node(
                    dependency_name=to_module,
                    dependency_type="external",
                    metadata={
                        "import_items": import_items,
                        "created_at": datetime.now().isoformat()
                    }
                )

                graph_db.create_component_dependency_relationship(
                    component_name=from_component,
                    dependency_name=to_module,
                    metadata={
                        "import_items": import_items,
                        "import_type": import_type,
                        "created_at": datetime.now().isoformat()
                    }
                )
                return True

        except Exception as e:
            logger.warning(f"Failed to create import relationship: {e}")
            return False

        return False

    def _resolve_module_to_component(self, module_path: str) -> Optional[str]:
        """Resolve a module path to a component name"""
        # This is a simplified implementation
        # In a real system, you'd maintain a mapping of file paths to component names

        # Remove file extensions and path separators
        clean_path = module_path.replace('./', '').replace('../', '').replace('/', '_')
        clean_path = clean_path.replace('.res', '').replace('.jsx', '').replace('.tsx', '')

        # Capitalize first letter to match component naming
        if clean_path:
            return clean_path.split('_')[-1].capitalize()

        return None

    def _create_directory_relationships(self, graph_db: Any, components: List[Dict[str, Any]]) -> int:
        """Create directory structure relationships"""
        relationships_created = 0

        # Group components by directory
        dir_groups = {}
        for component in components:
            file_path = component.get("file_path", "")
            directory = str(Path(file_path).parent)

            if directory not in dir_groups:
                dir_groups[directory] = []
            dir_groups[directory].append(component.get("component_name"))

        # Create directory nodes and relationships
        for directory, component_names in dir_groups.items():
            try:
                # Create directory node
                graph_db.create_directory_node(
                    directory_path=directory,
                    metadata={
                        "component_count": len(component_names),
                        "created_at": datetime.now().isoformat()
                    }
                )

                # Create CONTAINS relationships
                for component_name in component_names:
                    if component_name:
                        graph_db.create_directory_relationship(
                            directory_path=directory,
                            component_name=component_name,
                            relationship_type="CONTAINS"
                        )
                        relationships_created += 1

            except Exception as e:
                logger.warning(f"Failed to create directory relationship for {directory}: {e}")

        return relationships_created

    def _create_navigation_flows(self, graph_db: Any, components: List[Dict[str, Any]]) -> int:
        """Create navigation flow relationships based on component analysis"""
        flows_created = 0

        # Identify navigation components
        navigation_components = []
        for component in components:
            component_name = component.get("component_name", "").lower()
            component_type = component.get("component_type", "")

            # Check if this looks like a navigation component
            is_navigation = any(nav_term in component_name for nav_term in
                              ['nav', 'menu', 'header', 'sidebar', 'router', 'link'])

            if is_navigation:
                navigation_components.append(component.get("component_name"))

        # Create navigation flow relationships (simplified)
        try:
            if navigation_components:
                for nav_component in navigation_components:
                    # Create navigation relationships to other components
                    for component in components:
                        comp_name = component.get("component_name")
                        if comp_name and comp_name != nav_component:
                            # Create potential navigation relationship
                            graph_db.create_component_relationship(
                                from_component=nav_component,
                                to_component=comp_name,
                                relationship_type="NAVIGATES_TO",
                                metadata={
                                    "flow_type": "navigation",
                                    "probability": 0.5,  # Default probability
                                    "created_at": datetime.now().isoformat()
                                }
                            )
                            flows_created += 1

        except Exception as e:
            logger.warning(f"Failed to create navigation flows: {e}")

        return flows_created

    def _calculate_graph_metrics(self, components: List[Dict], import_graph: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate graph metrics and analysis"""

        total_components = len(components)
        total_imports = len(import_graph.get("edges", []))

        # Component type distribution
        type_distribution = {}
        complexity_distribution = {"low": 0, "medium": 0, "high": 0, "very_high": 0}

        for component in components:
            comp_type = component.get("component_type", "unknown")
            type_distribution[comp_type] = type_distribution.get(comp_type, 0) + 1

            complexity = component.get("complexity_metrics", {}).get("overall_complexity", "unknown")
            if complexity in complexity_distribution:
                complexity_distribution[complexity] += 1

        # Import analysis
        external_deps = len([e for e in import_graph.get("edges", []) if e.get("type") == "external_import"])
        internal_deps = len([e for e in import_graph.get("edges", []) if e.get("type") == "local_import"])

        # Calculate dependency density
        max_possible_deps = total_components * (total_components - 1)
        dependency_density = (internal_deps / max_possible_deps) * 100 if max_possible_deps > 0 else 0

        return {
            "total_components": total_components,
            "total_import_relationships": total_imports,
            "external_dependencies": external_deps,
            "internal_dependencies": internal_deps,
            "dependency_density": dependency_density,
            "component_type_distribution": type_distribution,
            "complexity_distribution": complexity_distribution,
            "average_imports_per_component": total_imports / total_components if total_components > 0 else 0,
            "graph_connectivity": internal_deps / total_components if total_components > 0 else 0
        }

    def _analyze_dependencies(self, component_name: str, analysis_type: str) -> Dict[str, Any]:
        """Analyze dependency chains for a specific component"""

        analysis_id = f"dep_analysis_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        if not self.db_manager or not self.db_manager.graph_db:
            raise ValueError("Graph database manager not available")

        try:
            graph_db = self.db_manager.graph_db

            if analysis_type == "dependencies":
                # Find what this component depends on
                dependency_chain = graph_db.get_component_dependencies(component_name, max_depth=5)

            elif analysis_type == "dependents":
                # Find what depends on this component
                dependency_chain = graph_db.get_component_dependents(component_name, max_depth=5)

            elif analysis_type == "full_graph":
                # Get full dependency graph
                dependencies = graph_db.get_component_dependencies(component_name, max_depth=3)
                dependents = graph_db.get_component_dependents(component_name, max_depth=3)
                dependency_chain = {
                    "dependencies": dependencies,
                    "dependents": dependents,
                    "full_graph": True
                }

            else:
                raise ValueError(f"Unknown analysis type: {analysis_type}")

            analysis_duration = (datetime.now() - analysis_start).total_seconds()

            # Calculate metrics
            if isinstance(dependency_chain, list):
                chain_length = len(dependency_chain)
                unique_components = len(set(dep.get("component", "") for dep in dependency_chain))
            else:
                chain_length = len(dependency_chain.get("dependencies", [])) + len(dependency_chain.get("dependents", []))
                unique_components = len(set([dep.get("component", "") for dep in dependency_chain.get("dependencies", [])] +
                                          [dep.get("component", "") for dep in dependency_chain.get("dependents", [])]))

            return {
                "analysis_id": analysis_id,
                "component_name": component_name,
                "analysis_type": analysis_type,
                "analysis_timestamp": datetime.now().isoformat(),
                "analysis_duration": analysis_duration,
                "dependency_chain": dependency_chain,
                "graph_metrics": {
                    "chain_length": chain_length,
                    "unique_components": unique_components,
                    "dependency_depth": self._calculate_dependency_depth(dependency_chain),
                    "complexity_score": self._calculate_dependency_complexity(dependency_chain)
                }
            }

        except Exception as e:
            logger.error(f"❌ Dependency analysis failed: {e}")
            raise

    def _calculate_dependency_depth(self, dependency_chain: Any) -> int:
        """Calculate maximum dependency depth"""
        if isinstance(dependency_chain, list):
            return len(dependency_chain)
        elif isinstance(dependency_chain, dict):
            deps_depth = len(dependency_chain.get("dependencies", []))
            dependents_depth = len(dependency_chain.get("dependents", []))
            return max(deps_depth, dependents_depth)
        return 0

    def _calculate_dependency_complexity(self, dependency_chain: Any) -> str:
        """Calculate dependency complexity rating"""
        depth = self._calculate_dependency_depth(dependency_chain)

        if depth <= 2:
            return "low"
        elif depth <= 5:
            return "medium"
        elif depth <= 10:
            return "high"
        else:
            return "very_high"

    def get_graph_statistics(self) -> Dict[str, Any]:
        """Get graph database statistics"""
        if not self.db_manager:
            return {"error": "Database manager not available"}

        try:
            health = self.db_manager.health_check()
            graph_stats = health.get("graph_db", {})

            return {
                "database_status": graph_stats.get("status", "unknown"),
                "nodes_count": graph_stats.get("nodes", 0),
                "relationships_count": graph_stats.get("relationships", 0),
                "last_update": datetime.now().isoformat()
            }
        except Exception as e:
            return {"error": str(e)}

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

    def __del__(self):
        """Cleanup database connections"""
        if hasattr(self, 'db_manager') and self.db_manager:
            try:
                self.db_manager.close_all_connections()
            except:
                pass