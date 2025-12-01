#!/usr/bin/env python3
"""
Hybrid Vector + Graph Query System
Combines ChromaDB vector search with Neo4j graph traversal
"""

import logging
from typing import Dict, List, Any, Optional
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem
from databases.graph.neo4j_manager import Neo4jGraphDB

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HybridVectorGraphQuery:
    """
    Combines Vector DB (semantic search) + Graph DB (relationship traversal)
    for maximum accuracy in field extraction
    """

    def __init__(self, vector_db_path: str = "./comprehensive_vector_db",
                 neo4j_uri: str = "bolt://localhost:7687",
                 neo4j_user: str = "neo4j",
                 neo4j_password: str = "password"):
        """Initialize hybrid system"""

        # Vector DB for semantic search
        self.vector_system = ComprehensiveVectorGraphSystem(vector_db_path=vector_db_path)

        # Neo4j Graph DB for relationship traversal
        try:
            self.graph_db = Neo4jGraphDB(
                uri=neo4j_uri,
                username=neo4j_user,
                password=neo4j_password
            )
            self.graph_available = True
            logger.info("✅ Neo4j Graph DB connected")
        except Exception as e:
            logger.warning(f"Neo4j not available: {e}. Using in-memory graph only.")
            self.graph_available = False

    def query_fields_with_relationships(self, module_name: str,
                                       min_confidence: float = 0.7) -> List[Dict]:
        """
        Query fields using BOTH vector search AND graph relationships

        Process:
        1. Vector search: Find fields semantically related to module
        2. Graph traversal: Find related components via imports/usage
        3. Expand: Get fields from related components
        4. Deduplicate and rank by confidence
        """

        logger.info(f"🔍 Hybrid query for module: {module_name}")

        # STEP 1: Vector search for direct fields
        vector_fields = self.vector_system.query_fields_for_module(
            module_name=module_name,
            min_confidence=min_confidence
        )
        logger.info(f"📊 Vector search found: {len(vector_fields)} fields")

        # STEP 2: Graph traversal for related components
        if self.graph_available:
            related_components = self._get_related_components(module_name)
            logger.info(f"🔗 Graph found {len(related_components)} related components")

            # STEP 3: Get fields from related components
            for comp in related_components:
                comp_fields = self.vector_system.query_fields_for_module(
                    module_name=comp,
                    min_confidence=min_confidence
                )
                vector_fields.extend(comp_fields)

        # STEP 4: Deduplicate by field_name
        unique_fields = {}
        for field in vector_fields:
            field_name = field.get('field_name')
            if field_name:
                # Keep highest confidence version
                if field_name not in unique_fields:
                    unique_fields[field_name] = field
                else:
                    existing_conf = unique_fields[field_name].get('primary_selector', {}).get('confidence', 0)
                    new_conf = field.get('primary_selector', {}).get('confidence', 0)
                    if new_conf > existing_conf:
                        unique_fields[field_name] = field

        result = list(unique_fields.values())
        logger.info(f"✅ Total unique fields after graph expansion: {len(result)}")

        return result

    def _get_related_components(self, module_name: str) -> List[str]:
        """Get components related via imports or usage"""
        if not self.graph_available:
            return []

        related = []

        try:
            with self.graph_db.driver.session() as session:
                # Find components that import or are imported by this module
                query = """
                MATCH (c:Component {name: $module_name})
                OPTIONAL MATCH (c)-[:IMPORTS|USES*1..2]-(related:Component)
                RETURN DISTINCT related.name as name
                """

                result = session.run(query, module_name=module_name)
                for record in result:
                    if record["name"]:
                        related.append(record["name"])
        except Exception as e:
            logger.warning(f"Graph query failed: {e}")

        return related

    def get_component_hierarchy(self, component_name: str) -> Dict[str, Any]:
        """Get complete component hierarchy with all relationships"""
        if not self.graph_available:
            return {}

        try:
            with self.graph_db.driver.session() as session:
                query = """
                MATCH (c:Component {name: $component_name})
                OPTIONAL MATCH (c)-[r:IMPORTS|USES|CONTAINS]->(related)
                RETURN c, collect({type: type(r), node: related}) as relationships
                """

                result = session.run(query, component_name=component_name)
                record = result.single()

                if record:
                    return {
                        "component": dict(record["c"]),
                        "relationships": record["relationships"]
                    }
        except Exception as e:
            logger.error(f"Failed to get component hierarchy: {e}")

        return {}


def main():
    """Demo hybrid query"""
    hybrid = HybridVectorGraphQuery(
        vector_db_path="./comprehensive_vector_db",
        neo4j_uri="bolt://localhost:7687",
        neo4j_user="neo4j",
        neo4j_password="password"
    )

    # Query with relationship expansion
    fields = hybrid.query_fields_with_relationships(
        module_name="PaymentLinks",
        min_confidence=0.7
    )

    print(f"\n✅ Found {len(fields)} fields with relationship expansion")
    print("\nSample fields:")
    for field in fields[:10]:
        print(f"  - {field['field_name']} ({field['field_type']})")
        if field.get('primary_selector'):
            print(f"    Selector: {field['primary_selector']['selector']}")
            print(f"    Confidence: {field['primary_selector']['confidence']}")


if __name__ == "__main__":
    main()
