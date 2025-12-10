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

    def query_behavioral_context(self, component_name: str,
                                 field_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Query ALL behavioral data for a component/field

        Returns behavioral context including:
        - event_handlers: onClick, onChange events that trigger actions
        - state_patterns: Modal states, loading states, toast messages
        - validation_rules: Field validation rules and error messages
        - api_interactions: API endpoints and response patterns
        - parent_component: Parent component name
        - modal_context: Modal identifier if field is in a modal

        This data enables:
        1. Context-aware xpath generation (scoped to modal/component)
        2. Flow sequencing (knowing which button opens which modal)
        3. Validation testing (positive + negative cases)
        4. Wait conditions (loading states, modal visibility)
        """

        logger.info(f"🔍 Querying behavioral context for: {component_name}")

        context = {
            'event_handlers': [],
            'state_patterns': [],
            'validation_rules': [],
            'api_interactions': [],
            'parent_component': component_name,
            'modal_context': None,
            'component_data_attr': None
        }

        # Query event handlers
        if self.vector_system.event_handlers:
            try:
                events = self.vector_system.event_handlers.query(
                    query_texts=[component_name],
                    n_results=20
                )

                for i, doc in enumerate(events['documents'][0]):
                    meta = events['metadatas'][0][i]
                    handler_data = {
                        'event': meta.get('event_type', ''),
                        'handler': doc[:200],
                        'component': meta.get('component_name', ''),
                        'file': meta.get('file_path', ''),
                        'full_handler': doc
                    }
                    context['event_handlers'].append(handler_data)

                logger.info(f"  ✅ Found {len(context['event_handlers'])} event handlers")
            except Exception as e:
                logger.warning(f"  ⚠️ Event handler query failed: {e}")

        # Query state patterns
        if self.vector_system.state_patterns:
            try:
                states = self.vector_system.state_patterns.query(
                    query_texts=[component_name],
                    n_results=20
                )

                for i, doc in enumerate(states['documents'][0]):
                    meta = states['metadatas'][0][i]
                    state_data = {
                        'state': meta.get('state_name', ''),
                        'type': meta.get('state_type', ''),
                        'component': meta.get('component_name', ''),
                        'pattern': doc,
                        'file': meta.get('file_path', '')
                    }
                    context['state_patterns'].append(state_data)

                    # Detect modal context
                    state_type = state_data.get('type', '').lower()
                    state_name = state_data.get('state', '').lower()

                    if 'modal' in state_type or 'modal' in state_name:
                        # Extract modal identifier
                        if not context['modal_context']:
                            modal_name = state_data['state'].replace('Modal', '').replace('modal', '')
                            # Convert camelCase to kebab-case
                            import re
                            modal_context = re.sub('([a-z])([A-Z])', r'\1-\2', modal_name).lower()
                            context['modal_context'] = modal_context
                            context['component_data_attr'] = f"data-modal='{modal_context}'"
                            logger.info(f"  🎯 Detected modal context: {modal_context}")

                logger.info(f"  ✅ Found {len(context['state_patterns'])} state patterns")
            except Exception as e:
                logger.warning(f"  ⚠️ State pattern query failed: {e}")

        # Query validation rules (if field_name provided)
        if field_name and self.vector_system.validation_rules:
            try:
                validations = self.vector_system.validation_rules.query(
                    query_texts=[field_name, component_name],
                    n_results=10
                )

                for i, doc in enumerate(validations['documents'][0]):
                    meta = validations['metadatas'][0][i]
                    context['validation_rules'].append({
                        'field': meta.get('field_name', ''),
                        'rules': meta.get('validation_chain', ''),
                        'error_message': meta.get('error_message', ''),
                        'pattern': doc,
                        'file': meta.get('file_path', '')
                    })

                logger.info(f"  ✅ Found {len(context['validation_rules'])} validation rules for {field_name}")
            except Exception as e:
                logger.warning(f"  ⚠️ Validation rule query failed: {e}")

        # Query API interactions
        if self.vector_system.api_interactions:
            try:
                apis = self.vector_system.api_interactions.query(
                    query_texts=[component_name],
                    n_results=10
                )

                for i, doc in enumerate(apis['documents'][0]):
                    meta = apis['metadatas'][0][i]
                    context['api_interactions'].append({
                        'endpoint': meta.get('endpoint', ''),
                        'method': meta.get('method', ''),
                        'success_code': meta.get('success_status', ''),
                        'pattern': doc,
                        'component': meta.get('component_name', '')
                    })

                logger.info(f"  ✅ Found {len(context['api_interactions'])} API interactions")
            except Exception as e:
                logger.warning(f"  ⚠️ API interaction query failed: {e}")

        # If no modal context detected but we have component name, create a data attribute
        if not context['modal_context'] and component_name:
            # Convert component name to data attribute format
            import re
            data_attr = re.sub('([a-z])([A-Z])', r'\1-\2', component_name).lower()
            context['component_data_attr'] = f"data-component='{data_attr}'"

        logger.info(f"✅ Behavioral context retrieved for {component_name}")
        logger.info(f"   Event handlers: {len(context['event_handlers'])}")
        logger.info(f"   State patterns: {len(context['state_patterns'])}")
        logger.info(f"   Validation rules: {len(context['validation_rules'])}")
        logger.info(f"   API interactions: {len(context['api_interactions'])}")
        logger.info(f"   Modal context: {context['modal_context']}")

        return context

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
