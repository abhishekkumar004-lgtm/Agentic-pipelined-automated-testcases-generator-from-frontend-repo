#!/usr/bin/env python3
"""
TestStore Manager Agent
Manages PostgreSQL test intelligence database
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


class TestStoreManagerAgent(LayeredAgent):
    """
    TestStore Manager Agent - Knowledge Store Layer

    Capabilities:
    - Store test context and metadata in PostgreSQL
    - Track test execution history and results
    - Manage test configurations and environments
    - Store QA feedback and improvement suggestions
    - Maintain test performance metrics
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize TestStore Manager Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.KNOWLEDGE_STORE,
            dependencies=["vector_store_manager", "graph_store_manager"],
            max_concurrent_tasks=3,
            timeout_seconds=300
        )

        capabilities = [
            AgentCapability(
                name="store_test_context",
                description="Store test context and metadata in database",
                input_schema={
                    "type": "object",
                    "properties": {
                        "graph_result": {"type": "object"},
                        "storage_result": {"type": "object"},
                        "analysis_result": {"type": "object"},
                        "repository_path": {"type": "string"}
                    },
                    "required": ["graph_result", "storage_result", "analysis_result", "repository_path"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "teststore_id": {"type": "string"},
                        "context_records_stored": {"type": "integer"},
                        "teststore_summary": {"type": "object"}
                    }
                }
            ),
            AgentCapability(
                name="store_test_results",
                description="Store test execution results",
                input_schema={
                    "type": "object",
                    "properties": {
                        "test_execution_id": {"type": "string"},
                        "test_results": {"type": "object"},
                        "execution_metadata": {"type": "object"}
                    },
                    "required": ["test_execution_id", "test_results"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "result_storage_id": {"type": "string"},
                        "records_stored": {"type": "integer"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="teststore_manager",
            agent_name="TestStore Manager",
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
            logger.info("🗃️ TestStore Manager connected to databases")
        except Exception as e:
            logger.error(f"❌ Failed to connect to databases: {e}")
            self.db_manager = None

        logger.info("📊 TestStore Manager Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content
                action = content.get("action")

                if action == "store_test_context":
                    return self._handle_context_storage_request(message)
                elif action == "store_test_results":
                    return self._handle_results_storage_request(message)

        except Exception as e:
            logger.error(f"❌ TestStore Manager error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_context_storage_request(self, message: AgentMessage) -> AgentMessage:
        """Handle test context storage request"""
        content = message.content
        payload = content.get("payload", {})

        graph_result = payload.get("graph_result")
        storage_result = payload.get("storage_result")
        analysis_result = payload.get("analysis_result")
        repository_path = payload.get("repository_path")

        if not all([graph_result, storage_result, analysis_result, repository_path]):
            return self._create_error_response(
                message,
                "graph_result, storage_result, analysis_result, and repository_path are required"
            )

        if not self.db_manager:
            return self._create_error_response(message, "Database manager not available")

        logger.info(f"📊 Storing test context from graph: {graph_result.get('graph_storage_id')}")

        try:
            teststore_result = self._store_test_context(graph_result, storage_result, analysis_result, repository_path)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send completion notification back to orchestrator
            return AgentMessage(
                id=f"teststore_complete_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="orchestrator",
                message_type=MessageType.NOTIFICATION,
                content={
                    "event": "ingestion_phase_completed",
                    "teststore_result": teststore_result,
                    "ready_for_test_generation": True
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ TestStore storage failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _handle_results_storage_request(self, message: AgentMessage) -> AgentMessage:
        """Handle test results storage request"""
        content = message.content
        payload = content.get("payload", {})

        test_execution_id = payload.get("test_execution_id")
        test_results = payload.get("test_results")
        execution_metadata = payload.get("execution_metadata", {})

        if not test_execution_id or not test_results:
            return self._create_error_response(message, "test_execution_id and test_results are required")

        try:
            result_storage = self._store_test_results(test_execution_id, test_results, execution_metadata)

            return AgentMessage(
                id=f"result_storage_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id=message.sender_id,
                message_type=MessageType.RESPONSE,
                content={
                    "result_storage": result_storage
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Test result storage failed: {e}")
            return self._create_error_response(message, str(e))

    def _store_test_context(self, graph_result: Dict[str, Any], storage_result: Dict[str, Any],
                          analysis_result: Dict[str, Any], repository_path: str) -> Dict[str, Any]:
        """Store test context and metadata in PostgreSQL"""

        teststore_id = f"teststore_{int(datetime.now().timestamp())}"
        teststore_start = datetime.now()

        if not self.db_manager or not self.db_manager.teststore_db:
            raise ValueError("TestStore database manager not available")

        context_records_stored = 0
        storage_errors = []

        logger.info("📊 Storing test context data in PostgreSQL")

        try:
            teststore_db = self.db_manager.teststore_db

            # Store repository context
            repo_context = self._create_repository_context(analysis_result, repository_path)
            repo_record_id = teststore_db.store_repository_context(repo_context)
            if repo_record_id:
                context_records_stored += 1

            # Store component context records
            components_analyzed = analysis_result.get("components_analyzed", [])
            for component in components_analyzed:
                try:
                    component_context = self._create_component_context(component, graph_result, storage_result)
                    comp_record_id = teststore_db.store_component_context(component_context)
                    if comp_record_id:
                        context_records_stored += 1
                except Exception as e:
                    error_msg = f"Failed to store component context for {component.get('component_name', 'unknown')}: {e}"
                    storage_errors.append(error_msg)
                    logger.warning(f"⚠️ {error_msg}")

            # Store DOM element context records
            dom_elements = storage_result.get("extraction_result", {}).get("dom_elements", [])
            dom_contexts = self._create_dom_contexts(dom_elements, components_analyzed)
            for dom_context in dom_contexts:
                try:
                    dom_record_id = teststore_db.store_dom_context(dom_context)
                    if dom_record_id:
                        context_records_stored += 1
                except Exception as e:
                    error_msg = f"Failed to store DOM context for {dom_context.get('element_id', 'unknown')}: {e}"
                    storage_errors.append(error_msg)
                    logger.warning(f"⚠️ {error_msg}")

            # Store graph metrics and relationships
            graph_metrics = graph_result.get("graph_summary", {}).get("graph_metrics", {})
            metrics_context = self._create_metrics_context(graph_metrics, analysis_result, storage_result)
            metrics_record_id = teststore_db.store_metrics_context(metrics_context)
            if metrics_record_id:
                context_records_stored += 1

        except Exception as e:
            logger.error(f"❌ TestStore context storage error: {e}")
            raise

        teststore_duration = (datetime.now() - teststore_start).total_seconds()

        teststore_result = {
            "teststore_id": teststore_id,
            "graph_storage_id": graph_result.get("graph_storage_id"),
            "storage_id": storage_result.get("storage_id"),
            "analysis_id": analysis_result.get("analysis_id"),
            "repository_path": repository_path,
            "teststore_timestamp": datetime.now().isoformat(),
            "teststore_duration": teststore_duration,
            "context_records_stored": context_records_stored,
            "storage_errors": storage_errors,
            "teststore_summary": {
                "success_rate": (context_records_stored / (len(components_analyzed) + len(dom_elements) + 2)) * 100 if
                               (len(components_analyzed) + len(dom_elements) + 2) > 0 else 0,
                "total_items_processed": len(components_analyzed) + len(dom_elements) + 2,
                "total_records_stored": context_records_stored,
                "error_count": len(storage_errors),
                "ingestion_phase_complete": True
            }
        }

        logger.info(f"✅ TestStore context storage completed: {context_records_stored} records in {teststore_duration:.2f}s")
        return teststore_result

    def _create_repository_context(self, analysis_result: Dict[str, Any], repository_path: str) -> Dict[str, Any]:
        """Create repository-level context record"""

        analysis_summary = analysis_result.get("analysis_summary", {})

        return {
            "repository_path": repository_path,
            "analysis_id": analysis_result.get("analysis_id"),
            "analysis_timestamp": analysis_result.get("analysis_timestamp"),
            "total_components": analysis_summary.get("components_found", 0),
            "component_types": json.dumps(analysis_summary.get("component_types", {})),
            "complexity_distribution": json.dumps(analysis_summary.get("complexity_distribution", {})),
            "language_distribution": json.dumps(analysis_summary.get("language_distribution", {})),
            "import_relationships": analysis_summary.get("import_relationships", 0),
            "created_at": datetime.now().isoformat()
        }

    def _create_component_context(self, component: Dict[str, Any], graph_result: Dict[str, Any],
                                storage_result: Dict[str, Any]) -> Dict[str, Any]:
        """Create component-level context record"""

        complexity_metrics = component.get("complexity_metrics", {})
        dom_structure = component.get("dom_structure", {})

        return {
            "component_name": component.get("component_name"),
            "file_path": component.get("file_path"),
            "component_type": component.get("component_type"),
            "language": component.get("language"),
            "content_hash": component.get("content_hash"),
            "lines_of_code": complexity_metrics.get("lines_of_code", 0),
            "complexity_rating": complexity_metrics.get("overall_complexity", "unknown"),
            "jsx_elements_count": complexity_metrics.get("jsx_elements_count", 0),
            "imports_count": complexity_metrics.get("imports_count", 0),
            "exports_count": complexity_metrics.get("exports_count", 0),
            "max_nesting_depth": dom_structure.get("max_nesting_depth", 0),
            "total_dom_elements": dom_structure.get("total_elements", 0),
            "hooks_used": json.dumps(component.get("hooks_used", [])),
            "props_structure": json.dumps(component.get("props", {})),
            "imports_list": json.dumps([imp.get("module", "") for imp in component.get("imports", [])]),
            "analysis_timestamp": component.get("analysis_timestamp"),
            "created_at": datetime.now().isoformat()
        }

    def _create_dom_contexts(self, dom_elements: List[Dict[str, Any]],
                           components_analyzed: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Create DOM element context records"""

        dom_contexts = []

        # Create component lookup for context
        component_lookup = {comp.get("component_name"): comp for comp in components_analyzed}

        for element in dom_elements:
            component_context = element.get("component_context", "")
            component_data = component_lookup.get(component_context, {})

            dom_context = {
                "element_id": element.get("element_id"),
                "component_name": component_context,
                "element_tag": element.get("tag"),
                "element_type": element.get("original_tag"),
                "semantic_label": element.get("semantic_label"),
                "semantic_category": element.get("semantic_category", "content"),
                "is_interactive": element.get("is_interactive", False),
                "is_form_element": element.get("is_form_element", False),
                "is_navigation": element.get("is_navigation", False),
                "is_custom_component": element.get("is_custom_component", False),
                "text_content": element.get("text_content", ""),
                "css_selectors": json.dumps(element.get("css_selectors", [])),
                "xpath_selectors": json.dumps(element.get("xpath_selectors", [])),
                "selector_hints": json.dumps(element.get("selector_hints", [])),
                "interaction_patterns": json.dumps(element.get("interaction_patterns", [])),
                "accessibility_info": json.dumps(element.get("accessibility_info", {})),
                "attributes": json.dumps(element.get("attributes", [])),
                "component_file_path": component_data.get("file_path", ""),
                "component_type": component_data.get("component_type", ""),
                "created_at": datetime.now().isoformat()
            }

            dom_contexts.append(dom_context)

        return dom_contexts

    def _create_metrics_context(self, graph_metrics: Dict[str, Any], analysis_result: Dict[str, Any],
                              storage_result: Dict[str, Any]) -> Dict[str, Any]:
        """Create metrics context record"""

        return {
            "analysis_id": analysis_result.get("analysis_id"),
            "repository_path": analysis_result.get("repository_path"),
            "total_components": graph_metrics.get("total_components", 0),
            "total_import_relationships": graph_metrics.get("total_import_relationships", 0),
            "external_dependencies": graph_metrics.get("external_dependencies", 0),
            "internal_dependencies": graph_metrics.get("internal_dependencies", 0),
            "dependency_density": graph_metrics.get("dependency_density", 0.0),
            "average_imports_per_component": graph_metrics.get("average_imports_per_component", 0.0),
            "graph_connectivity": graph_metrics.get("graph_connectivity", 0.0),
            "component_type_distribution": json.dumps(graph_metrics.get("component_type_distribution", {})),
            "complexity_distribution": json.dumps(graph_metrics.get("complexity_distribution", {})),
            "storage_success_rate": storage_result.get("storage_summary", {}).get("success_rate", 0.0),
            "extraction_duration": storage_result.get("extraction_result", {}).get("extraction_duration", 0.0),
            "analysis_duration": analysis_result.get("analysis_duration", 0.0),
            "created_at": datetime.now().isoformat()
        }

    def _store_test_results(self, test_execution_id: str, test_results: Dict[str, Any],
                          execution_metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Store test execution results"""

        result_storage_id = f"results_{int(datetime.now().timestamp())}"

        if not self.db_manager or not self.db_manager.teststore_db:
            raise ValueError("TestStore database manager not available")

        try:
            teststore_db = self.db_manager.teststore_db

            # Store main test execution record
            execution_record = {
                "test_execution_id": test_execution_id,
                "execution_timestamp": datetime.now().isoformat(),
                "test_status": test_results.get("status", "unknown"),
                "total_tests": test_results.get("total_tests", 0),
                "passed_tests": test_results.get("passed_tests", 0),
                "failed_tests": test_results.get("failed_tests", 0),
                "skipped_tests": test_results.get("skipped_tests", 0),
                "execution_duration": test_results.get("execution_duration", 0.0),
                "test_framework": execution_metadata.get("framework", "unknown"),
                "browser": execution_metadata.get("browser", "unknown"),
                "environment": execution_metadata.get("environment", "unknown"),
                "metadata": json.dumps(execution_metadata),
                "created_at": datetime.now().isoformat()
            }

            execution_record_id = teststore_db.store_test_execution(execution_record)

            records_stored = 1 if execution_record_id else 0

            # Store individual test case results
            test_cases = test_results.get("test_cases", [])
            for test_case in test_cases:
                test_case_record = {
                    "test_execution_id": test_execution_id,
                    "test_case_name": test_case.get("name"),
                    "test_status": test_case.get("status"),
                    "execution_time": test_case.get("execution_time", 0.0),
                    "error_message": test_case.get("error_message"),
                    "stack_trace": test_case.get("stack_trace"),
                    "screenshots": json.dumps(test_case.get("screenshots", [])),
                    "selectors_used": json.dumps(test_case.get("selectors_used", [])),
                    "created_at": datetime.now().isoformat()
                }

                test_case_id = teststore_db.store_test_case_result(test_case_record)
                if test_case_id:
                    records_stored += 1

            return {
                "result_storage_id": result_storage_id,
                "test_execution_id": test_execution_id,
                "records_stored": records_stored,
                "execution_record_id": execution_record_id,
                "storage_timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"❌ Test results storage error: {e}")
            raise

    def get_teststore_statistics(self) -> Dict[str, Any]:
        """Get TestStore database statistics"""
        if not self.db_manager:
            return {"error": "Database manager not available"}

        try:
            health = self.db_manager.health_check()
            teststore_stats = health.get("teststore_db", {})

            return {
                "database_status": teststore_stats.get("status", "unknown"),
                "last_update": datetime.now().isoformat(),
                "connection_info": teststore_stats.get("connection_info", {})
            }
        except Exception as e:
            return {"error": str(e)}

    def query_test_history(self, component_name: str, limit: int = 10) -> Dict[str, Any]:
        """Query test execution history for a component"""
        if not self.db_manager or not self.db_manager.teststore_db:
            return {"error": "TestStore database not available"}

        try:
            teststore_db = self.db_manager.teststore_db

            # This would query the test execution history
            # Implementation would depend on the actual database schema
            history = teststore_db.get_component_test_history(component_name, limit)

            return {
                "component_name": component_name,
                "test_history": history,
                "query_timestamp": datetime.now().isoformat()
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