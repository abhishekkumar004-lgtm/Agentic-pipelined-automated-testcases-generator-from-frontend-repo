"""
Neo4j Graph Database Manager
Handles component relationships, navigation flows, and test dependencies
"""

from neo4j import GraphDatabase, Driver
from typing import Dict, List, Any, Optional, Tuple
import logging
import json
from datetime import datetime
from dataclasses import dataclass
import os


@dataclass
class ComponentNode:
    """Represents a component in the graph"""
    name: str
    file_path: str
    component_type: str  # 'page', 'component', 'form', 'table', etc.
    props: Dict[str, Any]
    dom_elements: List[str]


@dataclass
class NavigationEdge:
    """Represents a navigation relationship"""
    from_component: str
    to_component: str
    trigger: str  # 'click', 'submit', 'route', etc.
    conditions: List[str]  # Prerequisites
    weight: float = 1.0


class Neo4jGraphDB:
    """
    Graph database for Test Intelligence System
    Manages:
    - Component import relationships
    - Navigation flows and dependencies
    - DOM element hierarchies
    - Test case dependencies
    - PR impact propagation
    """

    def __init__(self, uri: str = "bolt://localhost:7687",
                 username: str = "neo4j",
                 password: str = "password"):
        """Initialize Neo4j connection"""
        self.uri = uri
        self.username = username
        self.password = password

        # Get credentials from environment if available
        self.username = os.getenv("NEO4J_USERNAME", username)
        self.password = os.getenv("NEO4J_PASSWORD", password)
        self.uri = os.getenv("NEO4J_URI", uri)

        try:
            self.driver = GraphDatabase.driver(self.uri, auth=(self.username, self.password))
            self._verify_connectivity()
            self._create_constraints()
            logging.info("Neo4j connection established successfully")
        except Exception as e:
            logging.error(f"Failed to connect to Neo4j: {e}")
            raise

    def _verify_connectivity(self):
        """Verify database connection"""
        with self.driver.session() as session:
            session.run("RETURN 1")

    def _create_constraints(self):
        """Create necessary constraints and indexes"""
        constraints = [
            # Unique constraints
            "CREATE CONSTRAINT component_name_unique IF NOT EXISTS FOR (c:Component) REQUIRE c.name IS UNIQUE",
            "CREATE CONSTRAINT page_name_unique IF NOT EXISTS FOR (p:Page) REQUIRE p.name IS UNIQUE",
            "CREATE CONSTRAINT test_name_unique IF NOT EXISTS FOR (t:Test) REQUIRE t.name IS UNIQUE",
            "CREATE CONSTRAINT pr_number_unique IF NOT EXISTS FOR (pr:PR) REQUIRE pr.number IS UNIQUE",

            # Indexes for performance
            "CREATE INDEX component_file_path IF NOT EXISTS FOR (c:Component) ON (c.file_path)",
            "CREATE INDEX dom_element_label IF NOT EXISTS FOR (d:DOMElement) ON (d.label)",
            "CREATE INDEX test_module IF NOT EXISTS FOR (t:Test) ON (t.module_name)",
            "CREATE INDEX navigation_trigger IF NOT EXISTS FOR ()-[r:NAVIGATES_TO]->() ON (r.trigger)"
        ]

        with self.driver.session() as session:
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    # Constraint might already exist
                    logging.debug(f"Constraint creation result: {e}")

    def create_component_node(self, component: ComponentNode, metadata: Optional[Dict] = None) -> str:
        """
        Create a component node in the graph

        Args:
            component: Component information
            metadata: Additional metadata

        Returns:
            Component node ID
        """
        with self.driver.session() as session:
            query = """
            CREATE (c:Component {
                name: $name,
                file_path: $file_path,
                component_type: $component_type,
                props: $props,
                dom_elements: $dom_elements,
                created_at: $created_at,
                metadata: $metadata
            })
            RETURN c.name as name
            """

            result = session.run(query,
                name=component.name,
                file_path=component.file_path,
                component_type=component.component_type,
                props=json.dumps(component.props),
                dom_elements=component.dom_elements,
                created_at=datetime.now().isoformat(),
                metadata=json.dumps(metadata or {})
            )

            return result.single()["name"]

    def create_page_node(self, page_name: str, route: str, components: List[str],
                        loading_conditions: List[str], metadata: Optional[Dict] = None) -> str:
        """
        Create a page node representing a full page/route

        Args:
            page_name: Name of the page
            route: URL route
            components: Components used in this page
            loading_conditions: Conditions for page to load
            metadata: Additional metadata

        Returns:
            Page node ID
        """
        with self.driver.session() as session:
            query = """
            CREATE (p:Page {
                name: $name,
                route: $route,
                components: $components,
                loading_conditions: $loading_conditions,
                created_at: $created_at,
                metadata: $metadata
            })
            RETURN p.name as name
            """

            result = session.run(query,
                name=page_name,
                route=route,
                components=components,
                loading_conditions=loading_conditions,
                created_at=datetime.now().isoformat(),
                metadata=json.dumps(metadata or {})
            )

            return result.single()["name"]

    def create_dom_element_node(self, label: str, element_type: str,
                               component_name: str, selectors: List[str],
                               appears_after: List[str], metadata: Optional[Dict] = None) -> str:
        """
        Create DOM element node and link to component

        Args:
            label: Element semantic label
            element_type: HTML element type
            component_name: Parent component
            selectors: XPath/CSS selectors
            appears_after: Prerequisites
            metadata: Additional metadata

        Returns:
            DOM element ID
        """
        with self.driver.session() as session:
            # Create DOM element
            query = """
            MERGE (d:DOMElement {label: $label, component: $component_name})
            SET d.element_type = $element_type,
                d.selectors = $selectors,
                d.appears_after = $appears_after,
                d.created_at = $created_at,
                d.metadata = $metadata

            WITH d
            MATCH (c:Component {name: $component_name})
            MERGE (c)-[:CONTAINS]->(d)

            RETURN d.label as label
            """

            result = session.run(query,
                label=label,
                component_name=component_name,
                element_type=element_type,
                selectors=selectors,
                appears_after=appears_after,
                created_at=datetime.now().isoformat(),
                metadata=json.dumps(metadata or {})
            )

            return result.single()["label"]

    def create_navigation_relationship(self, navigation: NavigationEdge) -> bool:
        """
        Create navigation relationship between components

        Args:
            navigation: Navigation edge information

        Returns:
            Success status
        """
        with self.driver.session() as session:
            query = """
            MATCH (from_comp:Component {name: $from_component})
            MATCH (to_comp:Component {name: $to_component})

            MERGE (from_comp)-[r:NAVIGATES_TO]->(to_comp)
            SET r.trigger = $trigger,
                r.conditions = $conditions,
                r.weight = $weight,
                r.created_at = $created_at

            RETURN r.trigger as trigger
            """

            result = session.run(query,
                from_component=navigation.from_component,
                to_component=navigation.to_component,
                trigger=navigation.trigger,
                conditions=navigation.conditions,
                weight=navigation.weight,
                created_at=datetime.now().isoformat()
            )

            return result.single() is not None

    def create_import_relationship(self, importer: str, imported: str, import_type: str = "imports") -> bool:
        """
        Create import relationship between components

        Args:
            importer: Component doing the import
            imported: Component being imported
            import_type: Type of import

        Returns:
            Success status
        """
        with self.driver.session() as session:
            query = """
            MATCH (importer:Component {name: $importer})
            MATCH (imported:Component {name: $imported})

            MERGE (importer)-[r:IMPORTS]->(imported)
            SET r.import_type = $import_type,
                r.created_at = $created_at

            RETURN r.import_type as import_type
            """

            result = session.run(query,
                importer=importer,
                imported=imported,
                import_type=import_type,
                created_at=datetime.now().isoformat()
            )

            return result.single() is not None

    def create_test_node(self, test_name: str, module_name: str, test_flow: List[str],
                        components_tested: List[str], selectors_used: List[str],
                        generation_mode: str, pr_number: Optional[int] = None,
                        metadata: Optional[Dict] = None) -> str:
        """
        Create test case node and relationships

        Args:
            test_name: Name of the test
            module_name: Module being tested
            test_flow: Test flow steps
            components_tested: Components covered by test
            selectors_used: Selectors used in test
            generation_mode: How test was generated
            pr_number: PR number if applicable
            metadata: Additional metadata

        Returns:
            Test node ID
        """
        with self.driver.session() as session:
            # Create test node
            query = """
            CREATE (t:Test {
                name: $name,
                module_name: $module_name,
                test_flow: $test_flow,
                components_tested: $components_tested,
                selectors_used: $selectors_used,
                generation_mode: $generation_mode,
                pr_number: $pr_number,
                created_at: $created_at,
                metadata: $metadata
            })
            RETURN t.name as name
            """

            result = session.run(query,
                name=test_name,
                module_name=module_name,
                test_flow=test_flow,
                components_tested=components_tested,
                selectors_used=selectors_used,
                generation_mode=generation_mode,
                pr_number=pr_number,
                created_at=datetime.now().isoformat(),
                metadata=json.dumps(metadata or {})
            )

            test_id = result.single()["name"]

            # Create relationships to tested components
            for component in components_tested:
                self._create_test_component_relationship(test_name, component)

            return test_id

    def _create_test_component_relationship(self, test_name: str, component_name: str) -> bool:
        """Create relationship between test and component"""
        with self.driver.session() as session:
            query = """
            MATCH (t:Test {name: $test_name})
            MATCH (c:Component {name: $component_name})

            MERGE (t)-[r:TESTS]->(c)
            SET r.created_at = $created_at

            RETURN r
            """

            result = session.run(query,
                test_name=test_name,
                component_name=component_name,
                created_at=datetime.now().isoformat()
            )

            return result.single() is not None

    def create_pr_node(self, pr_number: int, changed_components: List[str],
                      breaking_changes: List[str], affected_tests: List[str],
                      metadata: Optional[Dict] = None) -> str:
        """
        Create PR node and impact relationships

        Args:
            pr_number: GitHub PR number
            changed_components: Components modified
            breaking_changes: Breaking changes detected
            affected_tests: Tests that need updates
            metadata: Additional metadata

        Returns:
            PR node ID
        """
        with self.driver.session() as session:
            # Create PR node
            query = """
            CREATE (pr:PR {
                number: $number,
                changed_components: $changed_components,
                breaking_changes: $breaking_changes,
                affected_tests: $affected_tests,
                created_at: $created_at,
                metadata: $metadata
            })
            RETURN pr.number as number
            """

            result = session.run(query,
                number=pr_number,
                changed_components=changed_components,
                breaking_changes=breaking_changes,
                affected_tests=affected_tests,
                created_at=datetime.now().isoformat(),
                metadata=json.dumps(metadata or {})
            )

            pr_id = str(result.single()["number"])

            # Create impact relationships
            for component in changed_components:
                self._create_pr_component_relationship(pr_number, component, "MODIFIES")

            for test in affected_tests:
                self._create_pr_test_relationship(pr_number, test, "AFFECTS")

            return pr_id

    def _create_pr_component_relationship(self, pr_number: int, component_name: str, relationship_type: str) -> bool:
        """Create relationship between PR and component"""
        with self.driver.session() as session:
            query = f"""
            MATCH (pr:PR {{number: $pr_number}})
            MATCH (c:Component {{name: $component_name}})

            MERGE (pr)-[r:{relationship_type}]->(c)
            SET r.created_at = $created_at

            RETURN r
            """

            result = session.run(query,
                pr_number=pr_number,
                component_name=component_name,
                created_at=datetime.now().isoformat()
            )

            return result.single() is not None

    def _create_pr_test_relationship(self, pr_number: int, test_name: str, relationship_type: str) -> bool:
        """Create relationship between PR and test"""
        with self.driver.session() as session:
            query = f"""
            MATCH (pr:PR {{number: $pr_number}})
            MATCH (t:Test {{name: $test_name}})

            MERGE (pr)-[r:{relationship_type}]->(t)
            SET r.created_at = $created_at

            RETURN r
            """

            result = session.run(query,
                pr_number=pr_number,
                test_name=test_name,
                created_at=datetime.now().isoformat()
            )

            return result.single() is not None

    def get_navigation_path(self, start_component: str, end_component: str) -> List[Dict[str, Any]]:
        """
        Find navigation path between components

        Args:
            start_component: Starting component
            end_component: Target component

        Returns:
            List of navigation steps
        """
        with self.driver.session() as session:
            query = """
            MATCH path = shortestPath((start:Component {name: $start})-[:NAVIGATES_TO*]->(end:Component {name: $end}))
            UNWIND relationships(path) as rel
            RETURN
                startNode(rel).name as from_component,
                endNode(rel).name as to_component,
                rel.trigger as trigger,
                rel.conditions as conditions,
                rel.weight as weight
            """

            result = session.run(query, start=start_component, end=end_component)
            return [dict(record) for record in result]

    def get_component_dependencies(self, component_name: str) -> Dict[str, List[str]]:
        """
        Get all dependencies for a component

        Args:
            component_name: Component to analyze

        Returns:
            Dictionary with imports and dependencies
        """
        with self.driver.session() as session:
            # Get imports
            import_query = """
            MATCH (c:Component {name: $component_name})-[:IMPORTS]->(imported:Component)
            RETURN imported.name as imported_component
            """

            # Get components that import this one
            imported_by_query = """
            MATCH (importer:Component)-[:IMPORTS]->(c:Component {name: $component_name})
            RETURN importer.name as importing_component
            """

            # Get navigation targets
            navigates_to_query = """
            MATCH (c:Component {name: $component_name})-[:NAVIGATES_TO]->(target:Component)
            RETURN target.name as navigation_target
            """

            imports = [record["imported_component"] for record in session.run(import_query, component_name=component_name)]
            imported_by = [record["importing_component"] for record in session.run(imported_by_query, component_name=component_name)]
            navigates_to = [record["navigation_target"] for record in session.run(navigates_to_query, component_name=component_name)]

            return {
                "imports": imports,
                "imported_by": imported_by,
                "navigates_to": navigates_to
            }

    def get_tests_affected_by_component_change(self, component_name: str) -> List[Dict[str, Any]]:
        """
        Find all tests affected by a component change

        Args:
            component_name: Component that changed

        Returns:
            List of affected tests
        """
        with self.driver.session() as session:
            query = """
            MATCH (c:Component {name: $component_name})
            OPTIONAL MATCH (t1:Test)-[:TESTS]->(c)
            OPTIONAL MATCH (c)-[:NAVIGATES_TO*1..3]->(downstream:Component)<-[:TESTS]-(t2:Test)
            OPTIONAL MATCH (upstream:Component)-[:NAVIGATES_TO*1..3]->(c)<-[:TESTS]-(t3:Test)

            WITH collect(DISTINCT t1) + collect(DISTINCT t2) + collect(DISTINCT t3) as all_tests
            UNWIND all_tests as test
            WHERE test IS NOT NULL

            RETURN DISTINCT
                test.name as test_name,
                test.module_name as module_name,
                test.generation_mode as generation_mode,
                test.selectors_used as selectors_used
            """

            result = session.run(query, component_name=component_name)
            return [dict(record) for record in result]

    def get_component_impact_analysis(self, component_names: List[str]) -> Dict[str, Any]:
        """
        Analyze impact of changes to multiple components

        Args:
            component_names: List of components that changed

        Returns:
            Impact analysis results
        """
        impact_analysis = {
            "changed_components": component_names,
            "affected_tests": [],
            "navigation_breaks": [],
            "downstream_components": []
        }

        for component in component_names:
            # Get affected tests
            affected_tests = self.get_tests_affected_by_component_change(component)
            impact_analysis["affected_tests"].extend(affected_tests)

            # Get navigation dependencies
            deps = self.get_component_dependencies(component)
            impact_analysis["downstream_components"].extend(deps["navigates_to"])

        # Remove duplicates
        impact_analysis["affected_tests"] = list({test["test_name"]: test for test in impact_analysis["affected_tests"]}.values())
        impact_analysis["downstream_components"] = list(set(impact_analysis["downstream_components"]))

        return impact_analysis

    def validate_test_sequence(self, test_flow: List[str]) -> Dict[str, Any]:
        """
        Validate that a test sequence is valid based on navigation graph

        Args:
            test_flow: List of components in test flow

        Returns:
            Validation results
        """
        validation_result = {
            "valid": True,
            "issues": [],
            "suggestions": []
        }

        with self.driver.session() as session:
            for i in range(len(test_flow) - 1):
                current = test_flow[i]
                next_component = test_flow[i + 1]

                # Check if navigation is possible
                query = """
                MATCH (current:Component {name: $current})
                MATCH (next:Component {name: $next})
                OPTIONAL MATCH path = (current)-[:NAVIGATES_TO*1..3]->(next)
                RETURN path IS NOT NULL as can_navigate, length(path) as path_length
                """

                result = session.run(query, current=current, next=next_component)
                record = result.single()

                if not record["can_navigate"]:
                    validation_result["valid"] = False
                    validation_result["issues"].append(f"No navigation path from {current} to {next_component}")

        return validation_result

    def health_check(self) -> Dict[str, Any]:
        """Check database health and return statistics"""
        with self.driver.session() as session:
            stats_query = """
            CALL db.labels() YIELD label
            CALL apoc.cypher.run('MATCH (n:' + label + ') RETURN count(n) as count', {}) YIELD value
            RETURN label, value.count as count
            """

            try:
                # Basic node counts
                basic_stats = {}
                for node_type in ["Component", "Page", "Test", "DOMElement", "PR"]:
                    count_query = f"MATCH (n:{node_type}) RETURN count(n) as count"
                    result = session.run(count_query)
                    basic_stats[node_type.lower() + "s"] = result.single()["count"]

                # Relationship counts
                rel_query = """
                MATCH ()-[r]->()
                RETURN type(r) as relationship_type, count(r) as count
                """
                relationships = {}
                result = session.run(rel_query)
                for record in result:
                    relationships[record["relationship_type"]] = record["count"]

                return {
                    "status": "healthy",
                    "node_counts": basic_stats,
                    "relationship_counts": relationships
                }

            except Exception as e:
                return {
                    "status": "error",
                    "error": str(e)
                }

    def close(self):
        """Close database connection"""
        if self.driver:
            self.driver.close()