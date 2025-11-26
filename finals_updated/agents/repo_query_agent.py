#!/usr/bin/env python3
"""
Repository Query Agent

A specialized agent that can answer questions about the ReScript Euler Dashboard repository
using the populated vector database. Provides semantic search capabilities and intelligent
responses about components, UI elements, and code structure.
"""

import sys
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from databases.db_manager import DatabaseManager
from core.llm_client import LLMClient
from core.config import Config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RepoQueryAgent:
    """
    Repository Query Agent for answering questions about the ReScript codebase

    Capabilities:
    - Semantic search across components
    - DOM element queries
    - Component relationship analysis
    - Code structure exploration
    - UI pattern identification
    """

    def __init__(self, config_path: Optional[str] = None):
        """Initialize the Repository Query Agent"""
        self.config = Config() if not config_path else Config(config_path)
        self.llm_client = LLMClient(self.config)

        # Initialize database connections
        db_config = {
            'vector_db': {'persist_directory': str(Path('./data/vector/chroma_data'))},
            'graph_db': {'uri': 'bolt://localhost:7687', 'username': 'neo4j', 'password': 'password'},
            'teststore_db': {'host': 'localhost', 'port': 5433, 'database': 'test_intelligence', 'user': 'postgres', 'password': 'password'}
        }

        try:
            self.db_manager = DatabaseManager(db_config)
            logger.info("✅ Connected to vector database successfully")

            # Verify database health
            collections = self.db_manager.vector_db.client.list_collections()
            component_count = next((c.count() for c in collections if c.name == 'components'), 0)
            dom_count = next((c.count() for c in collections if c.name == 'dom_elements'), 0)

            logger.info(f"📊 Database status: {component_count:,} components, {dom_count:,} DOM elements")

        except Exception as e:
            logger.error(f"❌ Failed to connect to databases: {e}")
            raise

    def search_components(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Search for components using semantic similarity

        Args:
            query: Natural language query
            limit: Number of results to return

        Returns:
            List of matching components with metadata
        """
        try:
            # Direct search using ChromaDB
            collections = self.db_manager.vector_db.client.list_collections()
            components_collection = next((c for c in collections if c.name == 'components'), None)

            if not components_collection:
                return []

            results = components_collection.query(
                query_texts=[query],
                n_results=limit,
                include=['metadatas', 'documents', 'distances']
            )

            formatted_results = []
            if results and results.get('metadatas') and results['metadatas'][0]:
                for i, metadata in enumerate(results['metadatas'][0]):
                    component = {
                        'component_name': metadata.get('component_name', 'Unknown'),
                        'file_path': metadata.get('file_path', 'Unknown'),
                        'imports': metadata.get('imports', '').split(', ') if metadata.get('imports') else [],
                        'props': metadata.get('props', '{}'),
                        'component_type': metadata.get('component_type', 'unknown'),
                        'timestamp': metadata.get('timestamp', ''),
                        'relevance_score': results.get('distances', [[1.0]])[0][i] if results.get('distances') else 1.0
                    }

                    # Add document content if available
                    if results.get('documents') and results['documents'][0] and i < len(results['documents'][0]):
                        component['content_preview'] = results['documents'][0][i][:300] + "..."

                    formatted_results.append(component)

            return formatted_results

        except Exception as e:
            logger.error(f"Error searching components: {e}")
            return []

    def search_dom_elements(self, query: str, component_filter: Optional[str] = None, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Search for DOM elements with optional component filtering

        Args:
            query: Search query for DOM elements
            component_filter: Optional component name to filter by
            limit: Number of results to return

        Returns:
            List of matching DOM elements
        """
        try:
            # Build where clause for filtering
            where_clause = None
            if component_filter:
                where_clause = {"component_context": {"$eq": component_filter}}

            # Search DOM elements
            collections = self.db_manager.vector_db.client.list_collections()
            dom_collection = next((c for c in collections if c.name == 'dom_elements'), None)

            if not dom_collection:
                return []

            if where_clause:
                results = dom_collection.query(query_texts=[query], n_results=limit, where=where_clause)
            else:
                results = dom_collection.query(query_texts=[query], n_results=limit)

            formatted_results = []
            if results and results['metadatas']:
                for i, metadata in enumerate(results['metadatas'][0]):
                    element = {
                        'element_label': metadata.get('element_label', 'Unknown'),
                        'element_type': metadata.get('element_type', 'Unknown'),
                        'component_context': metadata.get('component_context', 'Unknown'),
                        'selector_hints': metadata.get('selector_hints', '').split(', ') if metadata.get('selector_hints') else [],
                        'class_names': metadata.get('class_names', '').split(', ') if metadata.get('class_names') else [],
                        'xpath_candidates': metadata.get('xpath_candidates', '').split(', ') if metadata.get('xpath_candidates') else [],
                        'relevance_score': results.get('distances', [[1.0]])[0][i] if results.get('distances') else 1.0
                    }
                    formatted_results.append(element)

            return formatted_results

        except Exception as e:
            logger.error(f"Error searching DOM elements: {e}")
            return []

    def get_component_details(self, component_name: str) -> Optional[Dict[str, Any]]:
        """
        Get detailed information about a specific component

        Args:
            component_name: Name of the component

        Returns:
            Detailed component information or None if not found
        """
        try:
            # Search for exact component match
            collections = self.db_manager.vector_db.client.list_collections()
            components_collection = next((c for c in collections if c.name == 'components'), None)

            if not components_collection:
                return None

            # Try to get component by name
            results = components_collection.get(
                where={"component_name": {"$eq": component_name}},
                include=['metadatas', 'documents']
            )

            if not results['metadatas']:
                # Try fuzzy search if exact match fails
                fuzzy_results = self.search_components(component_name, limit=1)
                if fuzzy_results:
                    component_name = fuzzy_results[0]['component_name']
                    results = components_collection.get(
                        where={"component_name": {"$eq": component_name}},
                        include=['metadatas', 'documents']
                    )

            if results['metadatas']:
                metadata = results['metadatas'][0]
                document = results['documents'][0] if results['documents'] else ""

                # Parse props if available
                props = {}
                try:
                    props_str = metadata.get('props', '{}')
                    props = json.loads(props_str) if props_str != '{}' else {}
                except:
                    props = {}

                # Parse DOM structure if available
                dom_structure = {}
                try:
                    dom_str = metadata.get('dom_structure', '{}')
                    dom_structure = json.loads(dom_str) if dom_str != '{}' else {}
                except:
                    dom_structure = {}

                # Get related DOM elements
                dom_elements = self.search_dom_elements("", component_filter=component_name, limit=20)

                return {
                    'component_name': metadata.get('component_name', 'Unknown'),
                    'file_path': metadata.get('file_path', 'Unknown'),
                    'imports': metadata.get('imports', '').split(', ') if metadata.get('imports') else [],
                    'props': props,
                    'dom_structure': dom_structure,
                    'component_type': metadata.get('component_type', 'unknown'),
                    'timestamp': metadata.get('timestamp', ''),
                    'hash': metadata.get('hash', ''),
                    'source_code': document,
                    'dom_elements': dom_elements,
                    'element_count': len(dom_elements)
                }

            return None

        except Exception as e:
            logger.error(f"Error getting component details: {e}")
            return None

    def ask_question(self, question: str) -> Dict[str, Any]:
        """
        Answer a question about the repository using vector search and LLM

        Args:
            question: User's question about the repository

        Returns:
            Structured response with answer and supporting data
        """
        try:
            logger.info(f"🤔 Processing question: {question}")

            # Determine query type and search strategy
            question_lower = question.lower()

            # Search for relevant components
            component_results = self.search_components(question, limit=5)

            # Search for relevant DOM elements if question is about UI
            dom_results = []
            if any(term in question_lower for term in ['button', 'input', 'form', 'element', 'ui', 'interface', 'click', 'select']):
                dom_results = self.search_dom_elements(question, limit=5)

            # Prepare context for LLM
            context = self._prepare_context(question, component_results, dom_results)

            # Generate response using LLM
            system_prompt = """You are an expert ReScript/React developer assistant with deep knowledge of the Euler Dashboard repository.

Your role is to answer questions about the codebase using the provided search results from the vector database.
Be specific, accurate, and helpful. Include relevant component names, file paths, and code details when available.

When answering:
1. Be direct and specific
2. Mention relevant components by name
3. Include file paths when helpful
4. Suggest related components if applicable
5. Provide actionable insights for developers
"""

            user_prompt = f"""Question: {question}

Context from repository search:
{context}

Please provide a comprehensive answer based on the search results."""

            response = self.llm_client.query(user_prompt, system=system_prompt)

            return {
                'question': question,
                'answer': response,
                'supporting_data': {
                    'components_found': len(component_results),
                    'dom_elements_found': len(dom_results),
                    'relevant_components': [c['component_name'] for c in component_results[:3]],
                    'search_results': {
                        'components': component_results,
                        'dom_elements': dom_results
                    }
                },
                'timestamp': datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"Error answering question: {e}")
            return {
                'question': question,
                'answer': f"I encountered an error while processing your question: {str(e)}",
                'supporting_data': {'error': str(e)},
                'timestamp': datetime.now().isoformat()
            }

    def _prepare_context(self, question: str, component_results: List[Dict], dom_results: List[Dict]) -> str:
        """Prepare context for LLM from search results"""
        context_parts = []

        if component_results:
            context_parts.append("=== RELEVANT COMPONENTS ===")
            for i, comp in enumerate(component_results[:3], 1):
                context_parts.append(f"{i}. {comp['component_name']} ({comp['file_path']})")
                context_parts.append(f"   Imports: {', '.join(comp['imports'][:5])}")
                context_parts.append(f"   Type: {comp['component_type']}")
                if comp.get('content_preview'):
                    context_parts.append(f"   Preview: {comp['content_preview']}")
                context_parts.append("")

        if dom_results:
            context_parts.append("=== RELEVANT UI ELEMENTS ===")
            for i, elem in enumerate(dom_results[:3], 1):
                context_parts.append(f"{i}. {elem['element_type']} in {elem['component_context']}")
                context_parts.append(f"   Selectors: {', '.join(elem['selector_hints'][:3])}")
                context_parts.append("")

        return "\n".join(context_parts)

    def get_repository_stats(self) -> Dict[str, Any]:
        """Get overall repository statistics"""
        try:
            collections = self.db_manager.vector_db.client.list_collections()

            stats = {}
            for collection in collections:
                stats[collection.name] = collection.count()

            # Get some sample component types
            if stats.get('components', 0) > 0:
                components_collection = next((c for c in collections if c.name == 'components'), None)
                sample = components_collection.get(limit=10, include=['metadatas'])

                component_types = {}
                for metadata in sample['metadatas']:
                    comp_type = metadata.get('component_type', 'unknown')
                    component_types[comp_type] = component_types.get(comp_type, 0) + 1

                stats['sample_component_types'] = component_types

            return stats

        except Exception as e:
            logger.error(f"Error getting repository stats: {e}")
            return {'error': str(e)}

    def close(self):
        """Close database connections"""
        if hasattr(self, 'db_manager'):
            self.db_manager.close_all_connections()
            logger.info("🔒 Database connections closed")


def main():
    """Interactive CLI for testing the Repository Query Agent"""
    print("🤖 Repository Query Agent - ReScript Euler Dashboard")
    print("=" * 60)
    print("Ask me anything about the repository!")
    print("Commands: 'stats', 'component <name>', 'quit'")
    print()

    try:
        agent = RepoQueryAgent()

        # Show repository stats
        stats = agent.get_repository_stats()
        print(f"📊 Repository loaded: {stats.get('components', 0):,} components, {stats.get('dom_elements', 0):,} DOM elements")
        print()

        while True:
            try:
                user_input = input("❓ Ask your question: ").strip()

                if user_input.lower() in ['quit', 'exit', 'q']:
                    break
                elif user_input.lower() == 'stats':
                    stats = agent.get_repository_stats()
                    print("\n📊 Repository Statistics:")
                    for key, value in stats.items():
                        if key != 'sample_component_types':
                            print(f"   • {key}: {value:,}")
                    if 'sample_component_types' in stats:
                        print(f"   • Sample component types: {stats['sample_component_types']}")
                    print()
                elif user_input.lower().startswith('component '):
                    component_name = user_input[10:].strip()
                    details = agent.get_component_details(component_name)
                    if details:
                        print(f"\n🧩 Component: {details['component_name']}")
                        print(f"   📁 File: {details['file_path']}")
                        print(f"   📦 Imports: {', '.join(details['imports'][:5])}")
                        print(f"   🏗️  Elements: {details['element_count']} DOM elements")
                        print(f"   🔧 Type: {details['component_type']}")
                        if details.get('dom_elements'):
                            print(f"   🎯 UI Elements:")
                            for elem in details['dom_elements'][:3]:
                                print(f"      • {elem['element_type']}: {elem['element_label']}")
                    else:
                        print(f"\n❌ Component '{component_name}' not found")
                    print()
                elif user_input:
                    print("\n🔍 Searching repository...")
                    response = agent.ask_question(user_input)
                    print(f"\n💡 Answer:")
                    print(response['answer'])
                    print(f"\n📊 Found: {response['supporting_data']['components_found']} components, {response['supporting_data']['dom_elements_found']} DOM elements")
                    if response['supporting_data']['relevant_components']:
                        print(f"🎯 Relevant components: {', '.join(response['supporting_data']['relevant_components'])}")
                    print()

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
                print()

    except Exception as e:
        print(f"❌ Failed to initialize agent: {e}")
        return 1

    finally:
        if 'agent' in locals():
            agent.close()
        print("\n👋 Thanks for using Repository Query Agent!")

    return 0


if __name__ == "__main__":
    exit(main())