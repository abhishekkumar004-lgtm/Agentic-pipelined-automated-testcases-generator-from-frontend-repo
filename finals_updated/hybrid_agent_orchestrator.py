#!/usr/bin/env python3
"""
Hybrid Agent Orchestrator - Multi-Database Integration
Integrates all three vector databases for optimal test generation
"""

import sys
import os
import json
import asyncio
from typing import Dict, List, Any, Optional, Union
import chromadb
from chromadb.config import Settings
from datetime import datetime
import logging

sys.path.append('.')

class HybridAgentOrchestrator:
    """Enhanced agent orchestrator that routes queries across three vector databases"""

    def __init__(self):
        """Initialize connections to all three vector databases"""
        self.final_db_path = "../final/chroma_db"
        self.legacy_db_path = "./data/vector/chroma_data"
        self.enhanced_db_path = "./enhanced_chroma_unified"

        # Database clients
        self.final_client = None
        self.legacy_client = None
        self.enhanced_client = None

        # Collections cache
        self.collections_cache = {}

        # Agent routing configuration
        self.agent_routing = {
            # Primary Final DB agents
            "RepositoryAnalysisAgent": {"primary": "final", "secondary": []},
            "CodeAnalysisAgent": {"primary": "final", "secondary": ["legacy"]},
            "PatternMatchingAgent": {"primary": "final", "secondary": []},
            "ContextRetrievalAgent": {"primary": "final", "secondary": ["enhanced"]},

            # Primary Legacy DB agents
            "DOMAnalysisAgent": {"primary": "legacy", "secondary": []},
            "ElementExtractorAgent": {"primary": "legacy", "secondary": ["enhanced"]},
            "NavigationAgent": {"primary": "legacy", "secondary": []},
            "SelectorExtractionAgent": {"primary": "legacy", "secondary": []},

            # Primary Enhanced DB agents
            "TestGeneratorAgent": {"primary": "enhanced", "secondary": ["legacy"]},
            "AccuracyTrackingAgent": {"primary": "enhanced", "secondary": []},
            "MetadataAgent": {"primary": "enhanced", "secondary": []},
            "SelectorStrategyAgent": {"primary": "enhanced", "secondary": ["legacy"]},

            # Multi-database agents
            "ComponentAnalysisAgent": {"primary": "final", "secondary": ["legacy", "enhanced"]},
            "FormAnalysisAgent": {"primary": "enhanced", "secondary": ["final"]},
            "TestValidationAgent": {"primary": "enhanced", "secondary": ["legacy", "final"]}
        }

        # Statistics
        self.query_stats = {
            "final_queries": 0,
            "legacy_queries": 0,
            "enhanced_queries": 0,
            "multi_db_queries": 0,
            "total_queries": 0
        }

    def initialize_databases(self):
        """Initialize connections to all vector databases"""
        print("🔄 Initializing Hybrid Vector Database System...")

        try:
            # Final database (1.9GB)
            self.final_client = chromadb.PersistentClient(
                path=self.final_db_path,
                settings=Settings(anonymized_telemetry=False)
            )
            print(f"✅ Final Database connected: {self.final_db_path}")

            # Legacy database (516MB)
            self.legacy_client = chromadb.PersistentClient(
                path=self.legacy_db_path,
                settings=Settings(anonymized_telemetry=False)
            )
            print(f"✅ Legacy Database connected: {self.legacy_db_path}")

            # Enhanced database (326MB)
            self.enhanced_client = chromadb.PersistentClient(
                path=self.enhanced_db_path,
                settings=Settings(anonymized_telemetry=False)
            )
            print(f"✅ Enhanced Database connected: {self.enhanced_db_path}")

            # Cache collections for faster access
            self._cache_collections()

        except Exception as e:
            print(f"❌ Error initializing databases: {e}")
            raise

    def _cache_collections(self):
        """Cache collection references for faster queries"""
        print("📚 Caching collection references...")

        try:
            self.collections_cache = {
                "final": {
                    "rescript_euler_dashboard": self.final_client.get_collection("rescript_euler_dashboard")
                },
                "legacy": {
                    "dom_elements": self.legacy_client.get_collection("dom_elements"),
                    "components": self.legacy_client.get_collection("components")
                },
                "enhanced": {
                    "file_contents_real": self.enhanced_client.get_collection("file_contents_real"),
                    "jsx_elements_real": self.enhanced_client.get_collection("jsx_elements_real"),
                    "component_patterns_real": self.enhanced_client.get_collection("component_patterns_real"),
                    "selector_examples_real": self.enhanced_client.get_collection("selector_examples_real"),
                    "module_metadata": self.enhanced_client.get_collection("module_metadata"),
                    "function_definitions_real": self.enhanced_client.get_collection("function_definitions_real"),
                    "form_sections_real": self.enhanced_client.get_collection("form_sections_real")
                }
            }
            print(f"✅ Cached {sum(len(db_cols) for db_cols in self.collections_cache.values())} collections")

        except Exception as e:
            print(f"⚠️ Warning: Could not cache some collections: {e}")

    def route_agent_query(self, agent_type: str, query: str, task_context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Route agent query to appropriate database(s) based on agent type"""
        self.query_stats["total_queries"] += 1

        if agent_type not in self.agent_routing:
            print(f"⚠️ Unknown agent type: {agent_type}, using multi-database query")
            return self._multi_database_query(query, task_context)

        routing_config = self.agent_routing[agent_type]
        primary_db = routing_config["primary"]
        secondary_dbs = routing_config.get("secondary", [])

        print(f"📊 Routing {agent_type} → Primary: {primary_db}, Secondary: {secondary_dbs}")

        # Query primary database
        primary_results = self._query_database(primary_db, query, task_context)

        # If primary results are insufficient, query secondary databases
        results = {"primary": primary_results}

        if secondary_dbs and (not primary_results or len(primary_results.get("results", [])) < 5):
            results["secondary"] = {}
            for secondary_db in secondary_dbs:
                secondary_results = self._query_database(secondary_db, query, task_context)
                results["secondary"][secondary_db] = secondary_results

        # Update statistics
        if primary_db == "final":
            self.query_stats["final_queries"] += 1
        elif primary_db == "legacy":
            self.query_stats["legacy_queries"] += 1
        elif primary_db == "enhanced":
            self.query_stats["enhanced_queries"] += 1

        if secondary_dbs:
            self.query_stats["multi_db_queries"] += 1

        return results

    def _query_database(self, database: str, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Query a specific database"""
        try:
            if database == "final":
                return self._query_final_database(query, context)
            elif database == "legacy":
                return self._query_legacy_database(query, context)
            elif database == "enhanced":
                return self._query_enhanced_database(query, context)
            else:
                return {"error": f"Unknown database: {database}"}

        except Exception as e:
            return {"error": f"Error querying {database}: {str(e)}"}

    def _query_final_database(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Query the final database (1.9GB) for comprehensive code analysis"""
        try:
            collection = self.collections_cache["final"]["rescript_euler_dashboard"]

            # Query with vector similarity search
            results = collection.query(
                query_texts=[query],
                n_results=min(10, collection.count()),
                include=['documents', 'metadatas']
            )

            return {
                "database": "final",
                "collection": "rescript_euler_dashboard",
                "query": query,
                "results": results,
                "result_count": len(results['documents'][0]) if results['documents'] else 0
            }

        except Exception as e:
            return {"error": f"Final database query error: {str(e)}"}

    def _query_legacy_database(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Query the legacy database (516MB) for DOM elements and components"""
        try:
            results = {}

            # Query DOM elements for UI-related queries
            if any(keyword in query.lower() for keyword in ['element', 'selector', 'button', 'input', 'form', 'dom']):
                dom_collection = self.collections_cache["legacy"]["dom_elements"]
                dom_results = dom_collection.query(
                    query_texts=[query],
                    n_results=min(15, dom_collection.count()),
                    include=['documents', 'metadatas']
                )
                results["dom_elements"] = dom_results

            # Query components for component-related queries
            if any(keyword in query.lower() for keyword in ['component', 'function', 'code', 'module']):
                comp_collection = self.collections_cache["legacy"]["components"]
                comp_results = comp_collection.query(
                    query_texts=[query],
                    n_results=min(8, comp_collection.count()),
                    include=['documents', 'metadatas']
                )
                results["components"] = comp_results

            return {
                "database": "legacy",
                "collections": list(results.keys()),
                "query": query,
                "results": results,
                "result_count": sum(len(r['documents'][0]) if r['documents'] else 0 for r in results.values())
            }

        except Exception as e:
            return {"error": f"Legacy database query error: {str(e)}"}

    def _query_enhanced_database(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Query the enhanced database (326MB) for test intelligence and metadata"""
        try:
            results = {}

            # Determine which collections to query based on query content
            collection_mapping = {
                'file_contents_real': ['file', 'content', 'source', 'code'],
                'jsx_elements_real': ['jsx', 'element', 'tag', 'html'],
                'selector_examples_real': ['selector', 'testid', 'xpath', 'css'],
                'component_patterns_real': ['pattern', 'workflow', 'interaction'],
                'form_sections_real': ['form', 'section', 'field'],
                'function_definitions_real': ['function', 'method', 'definition'],
                'module_metadata': ['module', 'metadata', 'analysis']
            }

            query_lower = query.lower()

            for collection_name, keywords in collection_mapping.items():
                if any(keyword in query_lower for keyword in keywords):
                    try:
                        collection = self.collections_cache["enhanced"][collection_name]
                        if collection.count() > 0:
                            collection_results = collection.query(
                                query_texts=[query],
                                n_results=min(12, collection.count()),
                                include=['documents', 'metadatas']
                            )
                            results[collection_name] = collection_results
                    except Exception as e:
                        print(f"⚠️ Error querying {collection_name}: {e}")

            # If no specific collections matched, query the most relevant ones
            if not results:
                default_collections = ['file_contents_real', 'jsx_elements_real', 'selector_examples_real']
                for collection_name in default_collections:
                    try:
                        collection = self.collections_cache["enhanced"][collection_name]
                        if collection.count() > 0:
                            collection_results = collection.query(
                                query_texts=[query],
                                n_results=5,
                                include=['documents', 'metadatas']
                            )
                            results[collection_name] = collection_results
                    except Exception as e:
                        print(f"⚠️ Error querying default {collection_name}: {e}")

            return {
                "database": "enhanced",
                "collections": list(results.keys()),
                "query": query,
                "results": results,
                "result_count": sum(len(r['documents'][0]) if r['documents'] else 0 for r in results.values())
            }

        except Exception as e:
            return {"error": f"Enhanced database query error: {str(e)}"}

    def _multi_database_query(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Query all databases for comprehensive results"""
        self.query_stats["multi_db_queries"] += 1

        return {
            "final": self._query_final_database(query, context),
            "legacy": self._query_legacy_database(query, context),
            "enhanced": self._query_enhanced_database(query, context),
            "query": query,
            "query_type": "multi_database"
        }

    def submit_enhanced_test_generation_task(self, module_name: str, task_description: str) -> Dict[str, Any]:
        """Submit enhanced test generation task using all three databases"""
        print(f"\n🚀 ENHANCED TEST GENERATION: {module_name}")
        print(f"📋 Task: {task_description}")
        print("=" * 60)

        # Step 1: Code Analysis (Final Database)
        print("1️⃣ Code Analysis (Final Database)")
        code_query = f"component module {module_name} function implementation"
        code_analysis = self.route_agent_query("CodeAnalysisAgent", code_query)

        # Step 2: DOM Element Extraction (Legacy Database)
        print("2️⃣ DOM Element Extraction (Legacy Database)")
        dom_query = f"{module_name} button input form element selector"
        dom_analysis = self.route_agent_query("ElementExtractorAgent", dom_query)

        # Step 3: Test Intelligence (Enhanced Database)
        print("3️⃣ Test Intelligence (Enhanced Database)")
        test_query = f"{module_name} test pattern workflow form section"
        test_intelligence = self.route_agent_query("TestGeneratorAgent", test_query)

        # Step 4: Multi-Database Comprehensive Analysis
        print("4️⃣ Comprehensive Analysis (All Databases)")
        comprehensive_query = f"{module_name} complete analysis component form test"
        comprehensive_analysis = self.route_agent_query("ComponentAnalysisAgent", comprehensive_query)

        return {
            "module_name": module_name,
            "task_description": task_description,
            "timestamp": datetime.now().isoformat(),
            "analyses": {
                "code_analysis": code_analysis,
                "dom_analysis": dom_analysis,
                "test_intelligence": test_intelligence,
                "comprehensive_analysis": comprehensive_analysis
            },
            "database_usage": {
                "final_used": bool(code_analysis.get("primary")),
                "legacy_used": bool(dom_analysis.get("primary")),
                "enhanced_used": bool(test_intelligence.get("primary")),
                "multi_db_used": bool(comprehensive_analysis.get("primary"))
            }
        }

    def get_orchestrator_stats(self) -> Dict[str, Any]:
        """Get orchestrator usage statistics"""
        return {
            "query_statistics": self.query_stats,
            "database_connections": {
                "final": bool(self.final_client),
                "legacy": bool(self.legacy_client),
                "enhanced": bool(self.enhanced_client)
            },
            "collections_cached": {
                db: len(collections) for db, collections in self.collections_cache.items()
            },
            "agent_routing_rules": len(self.agent_routing),
            "total_databases": 3,
            "estimated_total_size": "~2.7GB"
        }

def demo_hybrid_orchestrator():
    """Demonstration of hybrid orchestrator capabilities"""
    print("🎯 HYBRID AGENT ORCHESTRATOR DEMO")
    print("=" * 50)

    # Initialize orchestrator
    orchestrator = HybridAgentOrchestrator()
    orchestrator.initialize_databases()

    # Demo 1: PaymentLinks test generation
    print(f"\n📋 DEMO 1: PaymentLinks Module Test Generation")
    payment_task = orchestrator.submit_enhanced_test_generation_task(
        module_name="PaymentLinks",
        task_description="Generate comprehensive test cases for PaymentLinks form creation and validation"
    )

    # Demo 2: Individual agent queries
    print(f"\n📋 DEMO 2: Individual Agent Queries")

    # Code analysis query
    code_result = orchestrator.route_agent_query(
        "CodeAnalysisAgent",
        "PaymentLinks component form validation logic"
    )

    # DOM extraction query
    dom_result = orchestrator.route_agent_query(
        "ElementExtractorAgent",
        "payment form input button selectors"
    )

    # Test generation query
    test_result = orchestrator.route_agent_query(
        "TestGeneratorAgent",
        "PaymentLinks form sections and workflow patterns"
    )

    # Print statistics
    print(f"\n📊 ORCHESTRATOR STATISTICS:")
    stats = orchestrator.get_orchestrator_stats()
    for category, data in stats.items():
        print(f"   {category}: {data}")

    return orchestrator

if __name__ == "__main__":
    demo_hybrid_orchestrator()