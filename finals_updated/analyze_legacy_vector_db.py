#!/usr/bin/env python3
"""
Analyze Legacy Vector Database Content and Structure
Compare with enhanced vector store to understand storage differences
"""

import chromadb
from chromadb.config import Settings
import sys

def analyze_legacy_vector_db():
    """Analyze the legacy vector database structure and content"""
    print("🔍 ANALYZING LEGACY VECTOR DATABASE")
    print("=" * 60)

    # Connect to legacy ChromaDB
    try:
        legacy_client = chromadb.PersistentClient(
            path="./data/vector/chroma_data",
            settings=Settings(anonymized_telemetry=False)
        )
        print(f"📍 Legacy Vector DB: ./data/vector/chroma_data (516 MB)")

        # Get all collections
        legacy_collections = legacy_client.list_collections()
        print(f"📚 Legacy Collections: {len(legacy_collections)}")

        for collection in legacy_collections:
            print(f"\n📁 Collection: {collection.name}")
            count = collection.count()
            print(f"   📊 Items: {count:,}")

            if count > 0:
                # Get sample data to understand structure
                results = collection.get(limit=3, include=['documents', 'metadatas'])

                print(f"   📄 Sample Content:")
                for i, (id_val, document, metadata) in enumerate(zip(results['ids'][:3], results['documents'][:3], results['metadatas'][:3])):
                    print(f"      {i+1}. ID: {id_val[:50]}...")
                    print(f"         📏 Document Length: {len(document)} chars")
                    print(f"         📋 Metadata Keys: {list(metadata.keys()) if metadata else 'None'}")
                    if document:
                        # Show first 200 chars of document
                        preview = document[:200].replace('\n', ' ')
                        print(f"         📄 Content Preview: {preview}...")
                    print()

    except Exception as e:
        print(f"❌ Error accessing legacy vector DB: {e}")

def analyze_enhanced_vector_db():
    """Analyze the enhanced vector database structure and content"""
    print("\n🔍 ANALYZING ENHANCED VECTOR DATABASE")
    print("=" * 60)

    # Connect to enhanced ChromaDB
    try:
        enhanced_client = chromadb.PersistentClient(
            path="./enhanced_chroma_unified",
            settings=Settings(anonymized_telemetry=False)
        )
        print(f"📍 Enhanced Vector DB: ./enhanced_chroma_unified (24 MB)")

        # Get all collections
        enhanced_collections = enhanced_client.list_collections()
        print(f"📚 Enhanced Collections: {len(enhanced_collections)}")

        for collection in enhanced_collections:
            print(f"\n📁 Collection: {collection.name}")
            count = collection.count()
            print(f"   📊 Items: {count:,}")

            if count > 0:
                # Get sample data to understand structure
                results = collection.get(limit=3, include=['documents', 'metadatas'])

                print(f"   📄 Sample Content:")
                for i, (id_val, document, metadata) in enumerate(zip(results['ids'][:3], results['documents'][:3], results['metadatas'][:3])):
                    print(f"      {i+1}. ID: {id_val[:50]}...")
                    print(f"         📏 Document Length: {len(document)} chars")
                    print(f"         📋 Metadata Keys: {list(metadata.keys()) if metadata else 'None'}")
                    if document:
                        # Show first 200 chars of document
                        preview = document[:200].replace('\n', ' ')
                        print(f"         📄 Content Preview: {preview}...")
                    print()

    except Exception as e:
        print(f"❌ Error accessing enhanced vector DB: {e}")

def compare_storage_strategies():
    """Compare storage strategies between legacy and enhanced"""
    print("\n📊 STORAGE STRATEGY COMPARISON")
    print("=" * 60)

    print("🏛️ Legacy Vector DB (516 MB):")
    print("   📁 Collections: 6 (components, dom_elements, feedback, navigation_flows, pr_changes, test_cases)")
    print("   💾 Storage: Full code content with embeddings")
    print("   📄 Document Size: Large code blocks and complete files")
    print("   🎯 Focus: Comprehensive code storage for similarity search")

    print("\n🆕 Enhanced Vector DB (24 MB):")
    print("   📁 Collections: 7 (jsx_elements_real, form_sections_real, etc.)")
    print("   💾 Storage: Metadata-focused with code snippets")
    print("   📄 Document Size: Small targeted extracts")
    print("   🎯 Focus: Structured data for test generation")

    print("\n💡 RECOMMENDATIONS:")
    print("   1. Hybrid Approach: Use both databases for different purposes")
    print("   2. Legacy DB: Code similarity search, full context analysis")
    print("   3. Enhanced DB: Structured test generation, metadata queries")
    print("   4. Migration Strategy: Add full code content to enhanced collections")

def suggest_hybrid_migration():
    """Suggest how to use both databases effectively"""
    print("\n🔀 HYBRID DATABASE STRATEGY")
    print("=" * 60)

    print("🎯 Proposed Architecture:")
    print("   📊 Legacy Vector Store (516 MB):")
    print("      - Keep for: Code similarity search, context analysis")
    print("      - Collections: components, dom_elements, navigation_flows")
    print("      - Usage: Finding similar patterns, code understanding")

    print("\n   🆕 Enhanced Vector Store (Expanded):")
    print("      - Add: Full ReScript code content with metadata")
    print("      - Collections: Current + full_code_blocks, function_definitions")
    print("      - Usage: Test generation, structured queries")

    print("\n   🔗 Integration Points:")
    print("      - Agent Router: Direct queries to appropriate database")
    print("      - Code Analysis Agent: Use legacy for context")
    print("      - Test Generator: Use enhanced for structured data")
    print("      - Pattern Matcher: Cross-reference both databases")

    print("\n🚀 Implementation Steps:")
    print("   1. Preserve legacy database as-is")
    print("   2. Enhance current database with full code content")
    print("   3. Update agent orchestrator for dual database queries")
    print("   4. Create unified search interface")

if __name__ == "__main__":
    analyze_legacy_vector_db()
    analyze_enhanced_vector_db()
    compare_storage_strategies()
    suggest_hybrid_migration()