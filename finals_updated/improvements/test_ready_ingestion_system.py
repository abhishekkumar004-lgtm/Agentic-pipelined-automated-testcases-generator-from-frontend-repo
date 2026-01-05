#!/usr/bin/env python3
"""
Test-Ready Data Ingestion System

Stores ONLY actionable test-generation data in vector database.
No noise - just precise information needed for automated test code generation.

Data Storage:
✅ Testable Elements (buttons, inputs, etc.) with CSS/XPath
✅ Test Actions (click, fill, wait) with preconditions
✅ Element Relationships (enables, disables, validates)
✅ Complete Test Scenarios with steps
✅ Precise element identification for reliable targeting

Vector Collections:
- testable_elements: Elements that can be interacted with
- test_actions: Actions that can be performed
- element_relationships: Dependencies between elements
- test_scenarios: Complete test workflows
"""

import json
import hashlib
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime

from improvements.code_generation_focused_extraction import CodeGenerationFocusedExtractor
from improvements.ultra_enhanced_comprehensive_system import UltraEnhancedComprehensiveSystem

logger = logging.getLogger(__name__)


class TestReadyIngestionSystem(UltraEnhancedComprehensiveSystem):
    """
    Ingestion system that stores only test-generation-ready data
    Maintains single unified graph with precise, actionable relationships
    """

    def __init__(self, vector_db_path: str = "./test_ready_vector_db",
                 graph_db_config: Optional[Dict] = None):
        """
        Initialize test-ready ingestion system
        """
        super().__init__(vector_db_path, graph_db_config)

        self.test_extractor = CodeGenerationFocusedExtractor()

        # Collections for test-ready data
        self.testable_elements = self.db.get_or_create_collection("testable_elements")
        self.test_actions = self.db.get_or_create_collection("test_actions")
        self.element_relationships = self.db.get_or_create_collection("element_relationships")
        self.test_scenarios = self.db.get_or_create_collection("test_scenarios")

        logger.info("🎯 Test-Ready Ingestion System initialized")
        logger.info("   Collections: testable_elements, test_actions, element_relationships, test_scenarios")
        logger.info("   Focus: Actionable data for automated test generation")

    def ingest_repository_for_testing(self, repo_path: str, target_modules: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Ingest repository focusing ONLY on test-generation data
        """
        logger.info("🎯 STARTING TEST-READY INGESTION")
        logger.info(f"Repository: {repo_path}")
        logger.info(f"Focus: Extracting only actionable test-generation data")

        start_time = datetime.now()
        stats = {
            'files_processed': 0,
            'components_analyzed': 0,
            'elements_found': 0,
            'actions_found': 0,
            'relationships_found': 0,
            'scenarios_created': 0,
            'errors': []
        }

        rescript_files = self._get_repository_files(repo_path, target_modules)

        for i, file_path in enumerate(rescript_files):
            try:
                if i % 10 == 0:
                    logger.info(f"Processing file {i+1}/{len(rescript_files)}: {Path(file_path).name}")

                # Process file for test-ready data
                file_stats = self._process_file_for_test_data(file_path)

                # Update statistics
                self._merge_file_stats(stats, file_stats)

            except Exception as e:
                logger.error(f"Error processing {file_path}: {e}")
                stats['errors'].append({'file': file_path, 'error': str(e)})
                continue

        duration = (datetime.now() - start_time).total_seconds()

        logger.info(f"✅ Test-Ready ingestion completed in {duration:.2f}s")
        logger.info(f"📊 Elements: {stats['elements_found']}")
        logger.info(f"⚡ Actions: {stats['actions_found']}")
        logger.info(f"🔗 Relationships: {stats['relationships_found']}")
        logger.info(f"📋 Scenarios: {stats['scenarios_created']}")

        stats['duration'] = duration
        stats['test_generation_readiness'] = 'HIGH'

        return stats

    def _process_file_for_test_data(self, file_path: str) -> Dict[str, Any]:
        """Process single file for test-generation data"""
        stats = {
            'file_path': file_path,
            'elements_found': 0,
            'actions_found': 0,
            'relationships_found': 0,
            'scenarios_created': 0,
            'components_analyzed': 0
        }

        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()

            # Extract components from file
            file_hash = hashlib.md5(content.encode()).hexdigest()
            file_id = f"file_{file_hash[:12]}"
            components = self._extract_components_comprehensive(content, file_path, file_id)

            for component in components:
                # Extract test-generation data from component
                test_data = self.test_extractor.extract_for_code_generation(component)

                # Store test-ready data in vector collections
                self._store_test_element_data(test_data, component)

                # Update statistics
                stats['elements_found'] += len(test_data.get('elements', []))
                stats['actions_found'] += len(test_data.get('actions', []))
                stats['relationships_found'] += len(test_data.get('relationships', []))
                stats['scenarios_created'] += len(test_data.get('scenarios', []))
                stats['components_analyzed'] += 1

        except Exception as e:
            logger.error(f"Error processing {file_path} for test data: {e}")

        return stats

    def _store_test_element_data(self, test_data: Dict[str, Any], component: Dict):
        """Store test-generation data in vector collections"""
        comp_id = self._get_component_id(component)
        component_name = component['name']

        # Store testable elements
        for element_data in test_data.get('elements', []):
            element_id = element_data['element_id']

            # Create vector document for element
            doc_content = f"Interactive element: {element_data['element_type']} in {element_data['component_name']}"
            doc_content += f" CSS: {element_data['css_selector']} XPath: {element_data['xpath']}"
            doc_content += f" Text: {element_data['text_content']} Name: {element_data['name']}"

            metadata = {
                'element_id': element_id,
                'component_id': comp_id,
                'component_name': component_name,
                'file_path': element_data['file_path'],
                'line_number': element_data['line_number'],
                'element_type': element_data['element_type'],
                'css_selector': element_data['css_selector'],
                'xpath': element_data['xpath'],
                'text_content': element_data['text_content'],
                'name': element_data['name'],
                'id': element_data['id'],
                'is_interactive': element_data['is_interactive'],
                'attributes': element_data['attributes'],
                'level': 'testable_element'
            }

            try:
                self.testable_elements.add(
                    documents=[doc_content],
                    metadatas=[metadata],
                    ids=[element_id]
                )
            except Exception as e:
                logger.debug(f"Element {element_id} already exists: {e}")

            # Add relationship to component
            self._add_relationship(comp_id, "has_test_element", element_id)

        # Store test actions
        for action_data in test_data.get('actions', []):
            action_id = action_data['action_id']

            doc_content = f"Test action: {action_data['action_type']} on {action_data['target_element_id']}"
            doc_content += f" Preconditions: {', '.join(action_data['preconditions'])}"
            doc_content += f" Validation: {action_data['validation_logic']}"
            doc_content += f" Wait for: {', '.join(action_data['wait_conditions'])}"

            metadata = {
                'action_id': action_id,
                'component_id': comp_id,
                'component_name': component_name,
                'file_path': action_data['file_path'],
                'line_number': action_data['line_number'],
                'action_type': action_data['action_type'],
                'target_element_id': action_data['target_element_id'],
                'preconditions': action_data['preconditions'],
                'validation_logic': action_data['validation_logic'],
                'wait_conditions': action_data['wait_conditions'],
                'test_value': action_data['test_value'],
                'level': 'test_action'
            }

            try:
                self.test_actions.add(
                    documents=[doc_content],
                    metadatas=[metadata],
                    ids=[action_id]
                )
            except Exception as e:
                logger.debug(f"Action {action_id} already exists: {e}")

            # Add relationship to component and target element
            self._add_relationship(comp_id, "has_test_action", action_id)
            if action_data['target_element_id']:
                self._add_relationship(action_data['target_element_id'], "has_action", action_id)

        # Store element relationships
        for relationship_data in test_data.get('relationships', []):
            relationship_id = relationship_data['relationship_id']

            doc_content = f"Relationship: {relationship_data['source_element_id']} {relationship_data['relationship_type']} {relationship_data['target_element_id']}"
            doc_content += f" Condition: {relationship_data['condition']}"
            doc_content += f" Test implication: {relationship_data['test_implication']}"

            metadata = {
                'relationship_id': relationship_id,
                'component_id': comp_id,
                'component_name': component_name,
                'source_element_id': relationship_data['source_element_id'],
                'target_element_id': relationship_data['target_element_id'],
                'relationship_type': relationship_data['relationship_type'],
                'condition': relationship_data['condition'],
                'test_implication': relationship_data['test_implication'],
                'level': 'element_relationship'
            }

            try:
                self.element_relationships.add(
                    documents=[doc_content],
                    metadatas=[metadata],
                    ids=[relationship_id]
                )
            except Exception as e:
                logger.debug(f"Relationship {relationship_id} already exists: {e}")

            # Add relationships between entities
            source_id = self._get_entity_id(relationship_data['source_element_id'], 'element')
            target_id = self._get_entity_id(relationship_data['target_element_id'], 'element')
            if source_id and target_id:
                self._add_relationship(source_id, relationship_data['relationship_type'], target_id)

        # Store test scenarios
        for scenario_data in test_data.get('scenarios', []):
            scenario_id = scenario_data['scenario_id']

            doc_content = f"Test scenario: {scenario_data['name']}"
            doc_content += f" Description: {scenario_data['description']}"
            doc_content += f" Steps: {len(scenario_data.get('steps', []))}"
            doc_content += f" Priority: {scenario_data['priority']}"

            metadata = {
                'scenario_id': scenario_id,
                'component_id': comp_id,
                'component_name': component_name,
                'file_path': scenario_data['file_path'],
                'name': scenario_data['name'],
                'description': scenario_data['description'],
                'steps': scenario_data.get('steps', []),
                'validation_points': scenario_data.get('validation_points', []),
                'priority': scenario_data['priority'],
                'level': 'test_scenario'
            }

            try:
                self.test_scenarios.add(
                    documents=[doc_content],
                    metadatas=[metadata],
                    ids=[scenario_id]
                )
            except Exception as e:
                logger.debug(f"Scenario {scenario_id} already exists: {e}")

            # Add relationship to component
            self._add_relationship(comp_id, "has_test_scenario", scenario_id)

    def _get_entity_id(self, element_ref: str, element_type: str) -> Optional[str]:
        """Try to get actual entity ID from reference"""
        # Handle special references
        if element_ref == "form_validation":
            return None  # Skip virtual entities for now
        if element_ref == "ui_state":
            return None

        # Try to find actual element
        try:
            results = self.testable_elements.query(
                query_texts=[element_ref],
                n_results=1
            )

            if results['ids'] and results['ids'][0]:
                return results['ids'][0][0]

        except Exception:
            pass

        return element_ref  # Return original if not found

    def query_elements_for_component(self, component_name: str) -> List[Dict]:
        """Query all testable elements for a specific component"""
        try:
            results = self.testable_elements.query(
                query_texts=[component_name],
                n_results=20
            )

            elements = []
            if results['ids'] and results['metadatas']:
                for i, element_id in enumerate(results['ids'][0]):
                    metadata = results['metadatas'][0][i]
                    doc = results['documents'][0][i]

                    elements.append({
                        'element_id': element_id,
                        'document': doc,
                        'metadata': metadata
                    })

            return elements

        except Exception as e:
            logger.error(f"Error querying elements for {component_name}: {e}")
            return []

    def query_test_scenarios(self, priority_filter: str = None, component_filter: str = None) -> List[Dict]:
        """Query test scenarios with optional filters"""
        try:
            query_text = component_filter if component_filter else "test scenario"
            results = self.test_scenarios.query(
                query_texts=[query_text],
                n_results=50
            )

            scenarios = []
            if results['ids'] and results['metadatas']:
                for i, scenario_id in enumerate(results['ids'][0]):
                    metadata = results['metadatas'][0][i]
                    doc = results['documents'][0][i]

                    # Apply priority filter if specified
                    if priority_filter and metadata.get('priority') != priority_filter:
                        continue

                    scenarios.append({
                        'scenario_id': scenario_id,
                        'document': doc,
                        'metadata': metadata
                    })

            return scenarios

        except Exception as e:
            logger.error(f"Error querying test scenarios: {e}")
            return []

    def query_element_actions(self, element_id: str) -> List[Dict]:
        """Query all actions that target a specific element"""
        try:
            results = self.test_actions.query(
                query_texts=[element_id],
                n_results=10
            )

            actions = []
            if results['ids'] and results['metadatas']:
                for i, action_id in enumerate(results['ids'][0]):
                    metadata = results['metadatas'][0][i]
                    doc = results['documents'][0][i]

                    # Only include actions targeting this element
                    if metadata.get('target_element_id') == element_id:
                        actions.append({
                            'action_id': action_id,
                            'document': doc,
                            'metadata': metadata
                        })

            return actions

        except Exception as e:
            logger.error(f"Error querying actions for {element_id}: {e}")
            return []

    def query_element_relationships(self, element_id: str) -> List[Dict]:
        """Query all relationships involving a specific element"""
        try:
            results = self.element_relationships.query(
                query_texts=[element_id],
                n_results=20
            )

            relationships = []
            if results['ids'] and results['metadatas']:
                for i, rel_id in enumerate(results['ids'][0]):
                    metadata = results['metadatas'][0][i]
                    doc = results['documents'][0][i]

                    # Only include relationships involving this element
                    if (metadata.get('source_element_id') == element_id or
                        metadata.get('target_element_id') == element_id):
                        relationships.append({
                            'relationship_id': rel_id,
                            'document': doc,
                            'metadata': metadata
                        })

            return relationships

        except Exception as e:
            logger.error(f"Error querying relationships for {element_id}: {e}")
            return []

    def generate_test_data_report(self, component_name: str = None) -> Dict[str, Any]:
        """Generate comprehensive report of test-generation data"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'components_analyzed': self.ingestion_stats.get('components_analyzed', 0),
            'summary': {},
            'test_readiness': 'HIGH'
        }

        # Component-specific data
        if component_name:
            elements = self.query_elements_for_component(component_name)
            scenarios = self.query_test_scenarios(component_filter=component_name)

            report['component_data'] = {
                'component_name': component_name,
                'testable_elements': len(elements),
                'test_scenarios': len(scenarios),
                'high_value_elements': len([e for e in elements if e['metadata'].get('is_interactive')]),
                'high_priority_scenarios': len([s for s in scenarios if s['metadata'].get('priority') == 'HIGH'])
            }

        # Global statistics
        try:
            # Count elements by type
            all_elements = self.testable_elements.get()
            element_types = {}
            for metadata in all_elements['metadatas']:
                element_type = metadata.get('element_type', 'unknown')
                element_types[element_type] = element_types.get(element_type, 0) + 1

            # Count actions by type
            all_actions = self.test_actions.get()
            action_types = {}
            test_values = {'HIGH': 0, 'MEDIUM': 0, 'LOW': 0}
            for metadata in all_actions['metadatas']:
                action_type = metadata.get('action_type', 'unknown')
                action_types[action_type] = action_types.get(action_type, 0) + 1

                test_value = metadata.get('test_value', 'MEDIUM')
                test_values[test_value] = test_values.get(test_value, 0) + 1

            report['summary'] = {
                'total_elements': all_elements['ids'] and len(all_elements['ids'][0]) or 0,
                'total_actions': all_actions['ids'] and len(all_actions['ids'][0]) or 0,
                'element_types': element_types,
                'action_types': action_types,
                'test_value_distribution': test_values,
                'high_value_data': test_values['HIGH'] + test_values['MEDIUM']
            }

        except Exception as e:
            logger.error(f"Error generating summary: {e}")

        return report

    def _merge_file_stats(self, total_stats: Dict, file_stats: Dict):
        """Merge file statistics into total statistics"""
        for key, value in file_stats.items():
            if key != 'file_path' and key in total_stats:
                total_stats[key] += value
            elif key != 'file_path':
                total_stats[key] = value


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Test-Ready Data Ingestion System')
    parser.add_argument('--repo', type=str, required=True, help='Path to ReScript repository')
    parser.add_argument('--modules', type=str, nargs='+', help='Target modules')
    parser.add_argument('--vector-db', type=str, default='./test_ready_vector_db', help='Vector database path')
    parser.add_argument('--component', type=str, help='Generate report for specific component')

    args = parser.parse_args()

    system = TestReadyIngestionSystem(vector_db_path=args.vector_db)

    stats = system.ingest_repository_for_testing(args.repo, args.modules)

    print(f"\n✅ Test-Ready ingestion completed")
    print(f"📊 Elements: {stats['elements_found']}")
    print(f"⚡ Actions: {stats['actions_found']}")
    print(f"🔗 Relationships: {stats['relationships_found']}")
    print(f"📋 Scenarios: {stats['scenarios_created']}")

    # Generate component-specific report if requested
    if args.component:
        report = system.generate_test_data_report(args.component)
        print(f"\n📈 Component Report for {args.component}:")
        print(json.dumps(report['component_data'], indent=2))