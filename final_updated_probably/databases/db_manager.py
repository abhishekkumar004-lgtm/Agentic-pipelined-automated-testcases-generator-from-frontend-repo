"""
Unified Database Manager
Coordinates Vector DB, Graph DB, and TestStore DB operations
"""

from typing import Dict, List, Any, Optional
import logging
from datetime import datetime
import asyncio
from concurrent.futures import ThreadPoolExecutor

from .vector.chroma_manager import ChromaVectorDB
from .graph.neo4j_manager import Neo4jGraphDB, ComponentNode, NavigationEdge
from .teststore.postgres_manager import PostgresTestStore, TestCase, TestResult


class DatabaseManager:
    """
    Unified interface to all three databases
    Provides high-level operations that coordinate across multiple stores
    """

    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize all database connections

        Args:
            config: Configuration dictionary with database settings
        """
        self.config = config or {}
        self.logger = logging.getLogger(__name__)

        # Initialize databases
        self._init_vector_db()
        self._init_graph_db()
        self._init_teststore_db()

        # Thread pool for async operations
        self.executor = ThreadPoolExecutor(max_workers=5)

        self.logger.info("DatabaseManager initialized successfully")

    def _init_vector_db(self):
        """Initialize ChromaDB Vector Database"""
        try:
            vector_config = self.config.get("vector_db", {})
            persist_dir = vector_config.get("persist_directory", "./data/vector/chroma_data")
            self.vector_db = ChromaVectorDB(persist_directory=persist_dir)
        except Exception as e:
            self.logger.error(f"Failed to initialize Vector DB: {e}")
            raise

    def _init_graph_db(self):
        """Initialize Neo4j Graph Database"""
        try:
            graph_config = self.config.get("graph_db", {})
            self.graph_db = Neo4jGraphDB(
                uri=graph_config.get("uri", "bolt://localhost:7687"),
                username=graph_config.get("username", "neo4j"),
                password=graph_config.get("password", "password")
            )
        except Exception as e:
            self.logger.error(f"Failed to initialize Graph DB: {e}")
            raise

    def _init_teststore_db(self):
        """Initialize PostgreSQL TestStore"""
        try:
            postgres_config = self.config.get("teststore_db", {})
            self.teststore_db = PostgresTestStore(
                host=postgres_config.get("host", "localhost"),
                port=postgres_config.get("port", 5432),
                database=postgres_config.get("database", "test_intelligence"),
                username=postgres_config.get("username", "postgres"),
                password=postgres_config.get("password", "password")
            )
        except Exception as e:
            self.logger.error(f"Failed to initialize TestStore DB: {e}")
            raise

    def store_complete_component(self,
                                component_name: str,
                                file_path: str,
                                component_code: str,
                                component_type: str,
                                imports: List[str],
                                props: Dict[str, Any],
                                dom_structure: Dict[str, Any],
                                dom_elements: List[Dict[str, Any]],
                                metadata: Optional[Dict] = None) -> Dict[str, str]:
        """
        Store component across all three databases

        Args:
            component_name: Name of the component
            file_path: Path to component file
            component_code: Source code
            component_type: Type of component
            imports: Import dependencies
            props: Component props
            dom_structure: DOM structure
            dom_elements: List of DOM elements
            metadata: Additional metadata

        Returns:
            Dictionary with IDs from each database
        """
        try:
            ids = {}

            # Store in Vector DB
            vector_id = self.vector_db.store_component(
                file_path=file_path,
                component_name=component_name,
                component_code=component_code,
                imports=imports,
                props=props,
                dom_structure=dom_structure,
                metadata=metadata
            )
            ids['vector_db'] = vector_id

            # Store in Graph DB
            component_node = ComponentNode(
                name=component_name,
                file_path=file_path,
                component_type=component_type,
                props=props,
                dom_elements=[elem.get('label', '') for elem in dom_elements]
            )
            graph_id = self.graph_db.create_component_node(component_node, metadata)
            ids['graph_db'] = graph_id

            # Store DOM elements
            for dom_elem in dom_elements:
                self.vector_db.store_dom_element(
                    element_label=dom_elem.get('label', ''),
                    element_type=dom_elem.get('type', ''),
                    selector_hints=dom_elem.get('selectors', []),
                    text_content=dom_elem.get('text', ''),
                    class_names=dom_elem.get('classes', []),
                    appears_after=dom_elem.get('appears_after', []),
                    component_context=component_name,
                    xpath_candidates=dom_elem.get('xpath_candidates', [])
                )

                self.graph_db.create_dom_element_node(
                    label=dom_elem.get('label', ''),
                    element_type=dom_elem.get('type', ''),
                    component_name=component_name,
                    selectors=dom_elem.get('selectors', []),
                    appears_after=dom_elem.get('appears_after', [])
                )

            # Create import relationships
            for imported_component in imports:
                self.graph_db.create_import_relationship(component_name, imported_component)

            self.logger.info(f"Successfully stored component {component_name} across all databases")
            return ids

        except Exception as e:
            self.logger.error(f"Error storing component {component_name}: {e}")
            raise

    def store_complete_test_case(self,
                                test_name: str,
                                module_name: str,
                                test_script: str,
                                test_flow: List[str],
                                test_steps: List[Dict],
                                selectors_used: List[str],
                                assertions: List[Dict],
                                components_tested: List[str],
                                generation_mode: str,
                                pr_number: Optional[int] = None,
                                metadata: Optional[Dict] = None) -> Dict[str, str]:
        """
        Store test case across all databases

        Args:
            test_name: Test case name
            module_name: Module being tested
            test_script: Generated script
            test_flow: High-level flow
            test_steps: Detailed steps
            selectors_used: Selectors used
            assertions: Test assertions
            components_tested: Components covered
            generation_mode: How test was generated
            pr_number: PR number if applicable
            metadata: Additional metadata

        Returns:
            Dictionary with IDs from each database
        """
        try:
            ids = {}

            # Store in Vector DB
            vector_id = self.vector_db.store_test_case(
                test_name=test_name,
                test_flow=test_flow,
                module_name=module_name,
                test_steps=test_steps,
                selectors_used=selectors_used,
                assertions=assertions,
                test_script=test_script,
                generation_mode=generation_mode,
                pr_number=pr_number,
                metadata=metadata
            )
            ids['vector_db'] = vector_id

            # Store in Graph DB
            graph_id = self.graph_db.create_test_node(
                test_name=test_name,
                module_name=module_name,
                test_flow=test_flow,
                components_tested=components_tested,
                selectors_used=selectors_used,
                generation_mode=generation_mode,
                pr_number=pr_number,
                metadata=metadata
            )
            ids['graph_db'] = graph_id

            # Store in TestStore
            test_case = TestCase(
                name=test_name,
                module_name=module_name,
                test_script=test_script,
                test_flow=test_flow,
                selectors_used=selectors_used,
                generation_mode=generation_mode,
                pr_number=pr_number,
                metadata=metadata
            )
            teststore_id = self.teststore_db.store_test_case(test_case)
            ids['teststore_db'] = teststore_id

            self.logger.info(f"Successfully stored test case {test_name} across all databases")
            return ids

        except Exception as e:
            self.logger.error(f"Error storing test case {test_name}: {e}")
            raise

    def analyze_pr_impact(self, pr_number: int, changed_files: List[str],
                         diff_content: str, changed_components: List[str]) -> Dict[str, Any]:
        """
        Analyze PR impact across all databases

        Args:
            pr_number: GitHub PR number
            changed_files: List of changed files
            diff_content: Git diff content
            changed_components: Components that changed

        Returns:
            Complete impact analysis
        """
        try:
            # Get impact analysis from Graph DB
            graph_impact = self.graph_db.get_component_impact_analysis(changed_components)

            # Store PR analysis in Vector DB
            self.vector_db.store_pr_changes(
                pr_number=pr_number,
                changed_files=changed_files,
                diff_content=diff_content,
                changed_components=changed_components,
                breaking_changes=graph_impact.get('navigation_breaks', []),
                affected_tests=[test['test_name'] for test in graph_impact.get('affected_tests', [])],
                impact_analysis=graph_impact
            )

            # Create PR node in Graph DB
            self.graph_db.create_pr_node(
                pr_number=pr_number,
                changed_components=changed_components,
                breaking_changes=graph_impact.get('navigation_breaks', []),
                affected_tests=[test['test_name'] for test in graph_impact.get('affected_tests', [])]
            )

            # Get affected tests from TestStore
            affected_tests = []
            for component in changed_components:
                # This would need to be implemented based on component-test mapping
                pass

            # Combine all analysis
            complete_analysis = {
                'pr_number': pr_number,
                'changed_components': changed_components,
                'graph_impact': graph_impact,
                'affected_tests': affected_tests,
                'breaking_changes': graph_impact.get('navigation_breaks', []),
                'downstream_components': graph_impact.get('downstream_components', []),
                'recommendations': self._generate_pr_recommendations(graph_impact)
            }

            return complete_analysis

        except Exception as e:
            self.logger.error(f"Error analyzing PR {pr_number}: {e}")
            raise

    def get_test_generation_context(self, module_name: str, user_flow: List[str]) -> Dict[str, Any]:
        """
        Get comprehensive context for test generation

        Args:
            module_name: Module to generate tests for
            user_flow: User-described flow

        Returns:
            Complete context for test generation
        """
        try:
            context = {
                'module_name': module_name,
                'user_flow': user_flow
            }

            # Get components from Vector DB
            component_search = self.vector_db.search_components(
                query=f"module {module_name} components",
                n_results=20
            )
            context['components'] = component_search['results']

            # Get DOM elements from Vector DB
            dom_search = self.vector_db.search_dom_elements(
                query=' '.join(user_flow),
                n_results=30
            )
            context['dom_elements'] = dom_search['results']

            # Get navigation paths from Graph DB
            if len(user_flow) > 1:
                # Try to find navigation path
                navigation_path = []
                for i in range(len(user_flow) - 1):
                    path = self.graph_db.get_navigation_path(user_flow[i], user_flow[i + 1])
                    navigation_path.extend(path)
                context['navigation_paths'] = navigation_path

            # Get existing tests for reference
            existing_tests = self.teststore_db.get_tests_by_module(module_name)
            context['existing_tests'] = existing_tests

            # Get unreliable selectors to avoid
            unreliable_selectors = self.teststore_db.get_unreliable_selectors()
            context['unreliable_selectors'] = unreliable_selectors

            return context

        except Exception as e:
            self.logger.error(f"Error getting test generation context: {e}")
            raise

    def update_test_from_pr_analysis(self, test_name: str, pr_number: int,
                                   updated_selectors: Dict[str, str],
                                   updated_script: str,
                                   change_reason: str) -> bool:
        """
        Update test case based on PR analysis

        Args:
            test_name: Test to update
            pr_number: PR that triggered update
            updated_selectors: Old -> New selector mapping
            updated_script: Updated test script
            change_reason: Reason for change

        Returns:
            Success status
        """
        try:
            # Update in Vector DB
            test_search = self.vector_db.search_tests(f"test name {test_name}", n_results=1)
            if test_search['results']:
                test_data = test_search['results'][0]
                self.vector_db.update_test_from_pr(
                    test_data['id'],
                    pr_number,
                    updated_script
                )

            # Update TestStore with new version
            existing_tests = self.teststore_db.get_tests_by_module("unknown")  # Would need module lookup
            for test in existing_tests:
                if test['name'] == test_name:
                    # Store new version
                    updated_test = TestCase(
                        name=test_name,
                        module_name=test['module_name'],
                        test_script=updated_script,
                        test_flow=test['test_flow'],
                        selectors_used=list(updated_selectors.values()),
                        generation_mode='pr_based',
                        pr_number=pr_number
                    )
                    self.teststore_db.store_test_case(updated_test)

                    # Store version info
                    self.teststore_db.store_test_version(
                        test_case_id=test['id'],
                        version=test['version'] + 1,
                        pr_number=pr_number,
                        change_type='updated',
                        change_reason=change_reason
                    )
                    break

            return True

        except Exception as e:
            self.logger.error(f"Error updating test {test_name}: {e}")
            return False

    def store_feedback_across_dbs(self, feedback_type: str, content: str,
                                 test_name: Optional[str] = None,
                                 component_name: Optional[str] = None,
                                 selector: Optional[str] = None,
                                 suggested_fix: Optional[str] = None) -> Dict[str, str]:
        """Store feedback across all relevant databases"""
        try:
            ids = {}

            # Store in Vector DB
            vector_id = self.vector_db.store_feedback(
                feedback_type=feedback_type,
                content=content,
                component_name=component_name,
                selector=selector,
                suggested_fix=suggested_fix
            )
            ids['vector_db'] = vector_id

            # Store in TestStore
            teststore_id = self.teststore_db.store_feedback(
                feedback_type=feedback_type,
                content=content,
                component_name=component_name,
                selector=selector,
                suggested_fix=suggested_fix
            )
            ids['teststore_db'] = teststore_id

            return ids

        except Exception as e:
            self.logger.error(f"Error storing feedback: {e}")
            raise

    def _generate_pr_recommendations(self, graph_impact: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on PR impact analysis"""
        recommendations = []

        if graph_impact.get('affected_tests'):
            recommendations.append(f"Update {len(graph_impact['affected_tests'])} affected test(s)")

        if graph_impact.get('navigation_breaks'):
            recommendations.append("Fix navigation flow breaks detected")

        if graph_impact.get('downstream_components'):
            recommendations.append(f"Verify {len(graph_impact['downstream_components'])} downstream component(s)")

        return recommendations

    def health_check(self) -> Dict[str, Any]:
        """Check health of all databases"""
        try:
            health_status = {
                'vector_db': self.vector_db.health_check(),
                'graph_db': self.graph_db.health_check(),
                'teststore_db': self.teststore_db.health_check(),
                'overall_status': 'healthy'
            }

            # Check if any database is unhealthy
            for db_name, status in health_status.items():
                if isinstance(status, dict) and status.get('status') != 'healthy':
                    health_status['overall_status'] = 'degraded'
                    break

            return health_status

        except Exception as e:
            return {
                'overall_status': 'error',
                'error': str(e)
            }

    def close_all_connections(self):
        """Close all database connections"""
        try:
            self.graph_db.close()
            self.teststore_db.close()
            # ChromaDB doesn't need explicit closing
            self.executor.shutdown(wait=True)
            self.logger.info("All database connections closed")
        except Exception as e:
            self.logger.error(f"Error closing connections: {e}")


# Convenience functions for common operations

def create_database_manager(config_path: Optional[str] = None) -> DatabaseManager:
    """Create DatabaseManager with optional config file"""
    config = {}

    if config_path:
        import json
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
        except Exception as e:
            logging.warning(f"Could not load config from {config_path}: {e}")

    return DatabaseManager(config)


async def async_store_component(db_manager: DatabaseManager, component_data: Dict[str, Any]):
    """Async wrapper for storing components"""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(
        db_manager.executor,
        db_manager.store_complete_component,
        **component_data
    )