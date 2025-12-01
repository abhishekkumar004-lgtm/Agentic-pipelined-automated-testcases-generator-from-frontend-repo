#!/usr/bin/env python3
"""
Comprehensive Analysis of All Vector Databases
Analyzes the three vector stores: final (1.9GB), legacy (516MB), enhanced (326MB)
"""

import chromadb
from chromadb.config import Settings
import os

def analyze_database(path, name, description):
    """Analyze a single ChromaDB database"""
    print(f"\n🔍 ANALYZING {name.upper()}")
    print(f"📍 Path: {path}")
    print(f"📄 Description: {description}")
    print("-" * 50)

    try:
        client = chromadb.PersistentClient(
            path=path,
            settings=Settings(anonymized_telemetry=False)
        )

        collections = client.list_collections()
        print(f"📚 Collections: {len(collections)}")

        total_items = 0
        total_content_chars = 0

        for collection in collections:
            count = collection.count()
            total_items += count
            print(f"\n   📁 {collection.name}: {count:,} items")

            if count > 0:
                # Sample a few documents to understand content depth
                sample_results = collection.get(
                    limit=3,
                    include=['documents', 'metadatas']
                )

                avg_doc_length = 0
                if sample_results['documents']:
                    doc_lengths = [len(doc) for doc in sample_results['documents']]
                    avg_doc_length = sum(doc_lengths) / len(doc_lengths)
                    total_content_chars += avg_doc_length * count

                print(f"      📊 Average Document Length: {avg_doc_length:.0f} chars")

                # Show sample metadata structure
                if sample_results['metadatas'] and sample_results['metadatas'][0]:
                    metadata_keys = list(sample_results['metadatas'][0].keys())
                    print(f"      📋 Metadata Keys: {metadata_keys[:5]}...")  # Show first 5 keys

                # Show sample content preview
                if sample_results['documents'] and sample_results['documents'][0]:
                    preview = sample_results['documents'][0][:100].replace('\n', ' ')
                    print(f"      📄 Content Preview: {preview}...")

        print(f"\n📊 SUMMARY FOR {name.upper()}:")
        print(f"   📄 Total Items: {total_items:,}")
        print(f"   💾 Estimated Content: {total_content_chars/1024/1024:.1f} MB of text")

        return {
            "name": name,
            "path": path,
            "collections": len(collections),
            "total_items": total_items,
            "estimated_content_mb": total_content_chars/1024/1024
        }

    except Exception as e:
        print(f"❌ Error analyzing {name}: {e}")
        return None

def create_hybrid_strategy(db_analysis):
    """Create a strategy for using all databases together"""
    print(f"\n🔀 HYBRID DATABASE INTEGRATION STRATEGY")
    print("=" * 60)

    print(f"📊 Database Overview:")
    for db in db_analysis:
        if db:
            print(f"   • {db['name']}: {db['total_items']:,} items, ~{db['estimated_content_mb']:.1f} MB content")

    print(f"\n🎯 Proposed Agent Integration:")

    print(f"\n1️⃣ FINAL DATABASE (1.9GB) - Primary Code Repository")
    print(f"   🎯 Usage: Main code analysis, comprehensive pattern matching")
    print(f"   🤖 Agents: CodeAnalysisAgent, PatternMatchingAgent, ContextRetrievalAgent")
    print(f"   📊 Priority: Highest - for deep code understanding")

    print(f"\n2️⃣ LEGACY DATABASE (516MB) - Structured Data & DOM")
    print(f"   🎯 Usage: DOM elements, component structure, navigation flows")
    print(f"   🤖 Agents: DOMAnalysisAgent, NavigationAgent, ElementExtractorAgent")
    print(f"   📊 Priority: High - for test generation and UI analysis")

    print(f"\n3️⃣ ENHANCED DATABASE (326MB) - Metadata & Test Intelligence")
    print(f"   🎯 Usage: Test metadata, selector strategies, form sections")
    print(f"   🤖 Agents: TestGeneratorAgent, SelectorAgent, MetadataAgent")
    print(f"   📊 Priority: Medium - for structured test generation")

    print(f"\n🔗 Agent Routing Strategy:")
    print(f"   📝 Code Analysis Queries → Final Database")
    print(f"   🎯 DOM/Selector Queries → Legacy Database")
    print(f"   🧪 Test Generation Queries → Enhanced Database")
    print(f"   🔍 Comprehensive Search → All three databases")

    print(f"\n⚡ Performance Optimization:")
    print(f"   • Use Final DB for initial code understanding")
    print(f"   • Use Legacy DB for specific element location")
    print(f"   • Use Enhanced DB for test metadata and accuracy tracking")
    print(f"   • Implement query routing based on agent type and task")

def suggest_agent_modifications():
    """Suggest modifications to agent orchestrator"""
    print(f"\n🔧 AGENT ORCHESTRATOR MODIFICATIONS")
    print("=" * 60)

    modifications = {
        "RepositoryAnalysisAgent": {
            "database": "final",
            "reason": "Needs comprehensive code access for analysis"
        },
        "ComponentAnalysisAgent": {
            "database": "final + legacy",
            "reason": "Needs both code content and DOM structure"
        },
        "TestGeneratorAgent": {
            "database": "enhanced + legacy",
            "reason": "Needs metadata from enhanced, selectors from legacy"
        },
        "SelectorExtractionAgent": {
            "database": "legacy",
            "reason": "DOM elements and selector hints in legacy DB"
        },
        "FormAnalysisAgent": {
            "database": "enhanced + final",
            "reason": "Form structure metadata + actual form code"
        },
        "PatternMatchingAgent": {
            "database": "final",
            "reason": "Needs full code content for pattern recognition"
        },
        "AccuracyTrackingAgent": {
            "database": "enhanced",
            "reason": "Accuracy metrics stored in enhanced DB"
        }
    }

    print(f"📋 Recommended Agent Database Assignments:")
    for agent, config in modifications.items():
        print(f"\n   🤖 {agent}:")
        print(f"      📊 Database(s): {config['database']}")
        print(f"      💡 Reason: {config['reason']}")

    print(f"\n🚀 Implementation Code Example:")
    print(f'''
class EnhancedAgentOrchestrator:
    def __init__(self):
        self.final_db = chromadb.PersistentClient("../final/chroma_db")
        self.legacy_db = chromadb.PersistentClient("./data/vector/chroma_data")
        self.enhanced_db = chromadb.PersistentClient("./enhanced_chroma_unified")

    def route_query(self, agent_type, query):
        if agent_type in ["RepositoryAnalysisAgent", "PatternMatchingAgent"]:
            return self.query_final_db(query)
        elif agent_type in ["SelectorExtractionAgent", "DOMAnalysisAgent"]:
            return self.query_legacy_db(query)
        elif agent_type in ["TestGeneratorAgent", "AccuracyTrackingAgent"]:
            return self.query_enhanced_db(query)
        else:
            # Multi-database query for comprehensive agents
            return self.query_all_databases(query)
''')

def main():
    """Main analysis function"""
    print("🔍 COMPREHENSIVE VECTOR DATABASE ANALYSIS")
    print("=" * 70)

    # Database configurations
    databases = [
        {
            "path": "../final/chroma_db",
            "name": "Final",
            "description": "Primary code repository (1.9GB) with comprehensive ReScript analysis"
        },
        {
            "path": "./data/vector/chroma_data",
            "name": "Legacy",
            "description": "Legacy vector store (516MB) with DOM elements and components"
        },
        {
            "path": "./enhanced_chroma_unified",
            "name": "Enhanced",
            "description": "Enhanced vector store (326MB) with metadata and test intelligence"
        }
    ]

    # Analyze each database
    db_analysis = []
    for db_config in databases:
        result = analyze_database(db_config["path"], db_config["name"], db_config["description"])
        if result:
            db_analysis.append(result)

    # Create integration strategy
    create_hybrid_strategy(db_analysis)
    suggest_agent_modifications()

    print(f"\n🎉 CONCLUSION:")
    print(f"You have three complementary vector databases that together provide:")
    print(f"• 📚 Comprehensive code coverage (Final DB)")
    print(f"• 🎯 Detailed DOM/UI elements (Legacy DB)")
    print(f"• 🧪 Test intelligence metadata (Enhanced DB)")
    print(f"• 💡 Total coverage: ~2.7GB of structured ReScript analysis data")

if __name__ == "__main__":
    main()