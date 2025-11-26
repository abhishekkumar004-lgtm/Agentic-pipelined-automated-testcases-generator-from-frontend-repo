#!/usr/bin/env python3
"""
Vector Store Manager Agent
Manages ChromaDB vector storage for components and DOM elements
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


class VectorStoreManagerAgent(LayeredAgent):
    """
    Vector Store Manager Agent - Knowledge Store Layer

    Capabilities:
    - Store component analysis results in ChromaDB
    - Store DOM elements with semantic information
    - Perform semantic search across stored data
    - Manage vector embeddings and metadata
    - Optimize vector storage performance
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Vector Store Manager Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.KNOWLEDGE_STORE,
            dependencies=["repository_scanner", "component_analyzer", "dom_extractor"],
            max_concurrent_tasks=3,
            timeout_seconds=300
        )

        capabilities = [
            AgentCapability(
                name="store_component_data",
                description="Store component and DOM data in vector database",
                input_schema={
                    "type": "object",
                    "properties": {
                        "extraction_result": {"type": "object"},
                        "analysis_result": {"type": "object"},
                        "repository_path": {"type": "string"}
                    },
                    "required": ["extraction_result", "analysis_result", "repository_path"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "storage_id": {"type": "string"},
                        "components_stored": {"type": "integer"},
                        "elements_stored": {"type": "integer"},
                        "storage_summary": {"type": "object"}
                    }
                }
            ),
            AgentCapability(
                name="search_components",
                description="Search components using semantic similarity",
                input_schema={
                    "type": "object",
                    "properties": {
                        "query": {"type": "string"},
                        "limit": {"type": "integer", "default": 10},
                        "filters": {"type": "object"}
                    },
                    "required": ["query"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "search_id": {"type": "string"},
                        "results": {"type": "array"},
                        "result_count": {"type": "integer"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="vector_store_manager",
            agent_name="Vector Store Manager",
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
            logger.info("📊 Vector Store Manager connected to databases")
        except Exception as e:
            logger.error(f"❌ Failed to connect to databases: {e}")
            self.db_manager = None

        logger.info("🗄️ Vector Store Manager Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content
                action = content.get("action")

                if action == "store_component_data":
                    return self._handle_storage_request(message)
                elif action == "search_components":
                    return self._handle_search_request(message)

        except Exception as e:
            logger.error(f"❌ Vector Store Manager error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_storage_request(self, message: AgentMessage) -> AgentMessage:
        """Handle component data storage request"""
        content = message.content
        payload = content.get("payload", {})

        extraction_result = payload.get("extraction_result")
        analysis_result = payload.get("analysis_result")
        repository_path = payload.get("repository_path")

        if not all([extraction_result, analysis_result, repository_path]):
            return self._create_error_response(message, "extraction_result, analysis_result, and repository_path are required")

        if not self.db_manager:
            return self._create_error_response(message, "Database manager not available")

        logger.info(f"📥 Storing component data from extraction: {extraction_result.get('extraction_id')}")

        try:
            storage_result = self._store_component_data(extraction_result, analysis_result, repository_path)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Graph Store Manager
            return AgentMessage(
                id=f"storage_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="graph_store_manager",
                message_type=MessageType.REQUEST,
                content={
                    "action": "store_component_relationships",
                    "payload": {
                        "storage_result": storage_result,
                        "analysis_result": analysis_result,
                        "repository_path": repository_path
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Storage failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _handle_search_request(self, message: AgentMessage) -> AgentMessage:
        """Handle search request"""
        content = message.content
        payload = content.get("payload", {})

        query = payload.get("query")
        limit = payload.get("limit", 10)
        filters = payload.get("filters", {})

        if not query:
            return self._create_error_response(message, "query is required")

        if not self.db_manager:
            return self._create_error_response(message, "Database manager not available")

        try:
            search_result = self._search_components(query, limit, filters)

            return AgentMessage(
                id=f"search_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id=message.sender_id,
                message_type=MessageType.RESPONSE,
                content={
                    "search_result": search_result
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Search failed: {e}")
            return self._create_error_response(message, str(e))

    def _store_component_data(self, extraction_result: Dict[str, Any],
                            analysis_result: Dict[str, Any], repository_path: str) -> Dict[str, Any]:
        """Store component and DOM data in vector database"""

        storage_id = f"storage_{int(datetime.now().timestamp())}"
        storage_start = datetime.now()

        components_analyzed = analysis_result.get("components_analyzed", [])
        dom_elements = extraction_result.get("dom_elements", [])

        components_stored = 0
        elements_stored = 0
        storage_errors = []

        logger.info(f"📊 Storing {len(components_analyzed)} components and {len(dom_elements)} DOM elements")

        # Store components
        for component in components_analyzed:
            try:
                component_doc_id = self._store_component(component, repository_path)
                if component_doc_id:
                    components_stored += 1
                    logger.debug(f"✅ Stored component: {component.get('component_name')}")
            except Exception as e:
                error_msg = f"Failed to store component {component.get('component_name', 'unknown')}: {e}"
                storage_errors.append(error_msg)
                logger.warning(f"⚠️ {error_msg}")

        # Store DOM elements
        for element in dom_elements:
            try:
                element_doc_id = self._store_dom_element(element, repository_path)
                if element_doc_id:
                    elements_stored += 1
                    logger.debug(f"✅ Stored DOM element: {element.get('semantic_label')}")
            except Exception as e:
                error_msg = f"Failed to store DOM element {element.get('element_id', 'unknown')}: {e}"
                storage_errors.append(error_msg)
                logger.warning(f"⚠️ {error_msg}")

        storage_duration = (datetime.now() - storage_start).total_seconds()

        # Get updated database statistics
        db_health = self.db_manager.health_check()
        vector_stats = db_health.get('vector_db', {})

        storage_result = {
            "storage_id": storage_id,
            "extraction_id": extraction_result.get("extraction_id"),
            "analysis_id": analysis_result.get("analysis_id"),
            "repository_path": repository_path,
            "storage_timestamp": datetime.now().isoformat(),
            "storage_duration": storage_duration,
            "components_stored": components_stored,
            "elements_stored": elements_stored,
            "storage_errors": storage_errors,
            "storage_summary": {
                "success_rate": ((components_stored + elements_stored) /
                               (len(components_analyzed) + len(dom_elements))) * 100 if
                               (len(components_analyzed) + len(dom_elements)) > 0 else 0,
                "total_items_processed": len(components_analyzed) + len(dom_elements),
                "total_items_stored": components_stored + elements_stored,
                "error_count": len(storage_errors),
                "database_stats": vector_stats
            }
        }

        logger.info(f"✅ Storage completed: {components_stored} components, {elements_stored} elements in {storage_duration:.2f}s")
        return storage_result

    def _store_component(self, component: Dict[str, Any], repository_path: str) -> Optional[str]:
        """Store a single component in vector database"""

        if not self.db_manager or not self.db_manager.vector_db:
            return None

        component_name = component.get("component_name")
        if not component_name:
            return None

        file_path = component.get("file_path", "")

        # Prepare component metadata
        imports = component.get("imports", [])
        import_modules = [imp.get("module", "") for imp in imports if imp.get("module")]

        props = component.get("props", {})
        dom_structure = component.get("dom_structure", {})

        # Read source code content
        try:
            full_path = Path(repository_path) / file_path
            with open(full_path, 'r', encoding='utf-8') as f:
                source_code = f.read()
        except Exception:
            source_code = ""

        # Store using the existing ChromaDB manager
        return self.db_manager.vector_db.store_component(
            file_path=file_path,
            component_name=component_name,
            component_code=source_code,
            imports=import_modules,
            props=props,
            dom_structure=dom_structure,
            metadata={
                "component_type": component.get("component_type", "unknown"),
                "language": component.get("language", "unknown"),
                "complexity_metrics": json.dumps(component.get("complexity_metrics", {})),
                "jsx_elements_count": len(component.get("jsx_elements", [])),
                "hooks_used": json.dumps(component.get("hooks_used", [])),
                "exports_count": len(component.get("exports", []))
            }
        )

    def _store_dom_element(self, element: Dict[str, Any], repository_path: str) -> Optional[str]:
        """Store a single DOM element in vector database"""

        if not self.db_manager or not self.db_manager.vector_db:
            return None

        element_label = element.get("semantic_label", "")
        if not element_label:
            return None

        element_type = element.get("tag", "unknown")
        selector_hints = element.get("selector_hints", [])
        text_content = element.get("text_content", "")
        css_selectors = element.get("css_selectors", [])
        component_context = element.get("component_context", "unknown")
        xpath_selectors = element.get("xpath_selectors", [])

        # Extract class names from CSS selectors
        class_names = [sel[1:] for sel in css_selectors if sel.startswith('.')]

        # Create appears_after conditions (simplified)
        appears_after = []
        if element.get("is_conditional"):
            appears_after.append(f"condition_{element.get('condition', 'unknown')}")

        return self.db_manager.vector_db.store_dom_element(
            element_label=element_label,
            element_type=element_type,
            selector_hints=selector_hints,
            text_content=text_content,
            class_names=class_names,
            appears_after=appears_after,
            component_context=component_context,
            xpath_candidates=xpath_selectors,
            metadata={
                "is_interactive": element.get("is_interactive", False),
                "is_form_element": element.get("is_form_element", False),
                "is_navigation": element.get("is_navigation", False),
                "semantic_category": element.get("semantic_category", "content"),
                "interaction_patterns": json.dumps(element.get("interaction_patterns", [])),
                "accessibility_info": json.dumps(element.get("accessibility_info", {})),
                "attributes": json.dumps(element.get("attributes", [])),
                "is_custom_component": element.get("is_custom_component", False)
            }
        )

    def _search_components(self, query: str, limit: int, filters: Dict[str, Any]) -> Dict[str, Any]:
        """Search components using semantic similarity"""

        search_id = f"search_{int(datetime.now().timestamp())}"
        search_start = datetime.now()

        if not self.db_manager or not self.db_manager.vector_db:
            raise ValueError("Database manager not available")

        # Perform vector search
        search_results = self.db_manager.vector_db.search_components(query, limit)

        # Apply additional filters if specified
        filtered_results = self._apply_filters(search_results, filters)

        search_duration = (datetime.now() - search_start).total_seconds()

        return {
            "search_id": search_id,
            "query": query,
            "limit": limit,
            "filters": filters,
            "search_timestamp": datetime.now().isoformat(),
            "search_duration": search_duration,
            "results": filtered_results.get("results", []),
            "result_count": len(filtered_results.get("results", [])),
            "total_matches": search_results.get("count", 0)
        }

    def _apply_filters(self, search_results: Dict[str, Any], filters: Dict[str, Any]) -> Dict[str, Any]:
        """Apply additional filters to search results"""

        if not filters or not search_results.get("results"):
            return search_results

        filtered_results = []

        for result in search_results.get("results", []):
            metadata = result.get("metadata", {})

            # Apply filters
            include_result = True

            # Component type filter
            if filters.get("component_type") and metadata.get("component_type") != filters["component_type"]:
                include_result = False

            # Language filter
            if filters.get("language") and metadata.get("language") != filters["language"]:
                include_result = False

            # File path filter
            if filters.get("file_path_contains"):
                file_path = metadata.get("file_path", "")
                if filters["file_path_contains"] not in file_path:
                    include_result = False

            # Complexity filter
            if filters.get("max_complexity"):
                try:
                    complexity_metrics = json.loads(metadata.get("complexity_metrics", "{}"))
                    lines_of_code = complexity_metrics.get("lines_of_code", 0)
                    if lines_of_code > filters["max_complexity"]:
                        include_result = False
                except:
                    pass

            # Distance threshold filter
            if filters.get("max_distance"):
                distance = result.get("distance", 1.0)
                if distance > filters["max_distance"]:
                    include_result = False

            if include_result:
                filtered_results.append(result)

        return {
            "results": filtered_results,
            "count": len(filtered_results)
        }

    def get_storage_statistics(self) -> Dict[str, Any]:
        """Get vector storage statistics"""
        if not self.db_manager:
            return {"error": "Database manager not available"}

        try:
            health = self.db_manager.health_check()
            vector_stats = health.get("vector_db", {})

            return {
                "database_status": vector_stats.get("status", "unknown"),
                "components_stored": vector_stats.get("components", 0),
                "dom_elements_stored": vector_stats.get("dom_elements", 0),
                "test_cases_stored": vector_stats.get("test_cases", 0),
                "pr_changes_stored": vector_stats.get("pr_changes", 0),
                "feedback_stored": vector_stats.get("feedback", 0),
                "navigation_flows_stored": vector_stats.get("navigation_flows", 0),
                "last_update": datetime.now().isoformat()
            }
        except Exception as e:
            return {"error": str(e)}

    def optimize_storage(self) -> Dict[str, Any]:
        """Optimize vector storage performance"""
        # This would implement storage optimization strategies
        # For now, return a placeholder
        return {
            "optimization_id": f"opt_{int(datetime.now().timestamp())}",
            "optimizations_applied": [],
            "performance_improvement": 0,
            "timestamp": datetime.now().isoformat()
        }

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