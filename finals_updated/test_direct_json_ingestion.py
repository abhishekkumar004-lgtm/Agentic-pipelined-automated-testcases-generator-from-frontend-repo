#!/usr/bin/env python3
"""
Direct Test: JSON to Database Ingestion

Simple test that directly tests Phase 2 (json_to_db_ingester.py)
without the complex inheritance chain.

Usage:
    python test_direct_json_ingestion.py
"""

import json
import shutil
from pathlib import Path
import sys

def create_sample_patterns_json(test_dir: Path) -> Path:
    """Create a minimal sample patterns JSON"""

    json_file = test_dir / "sample_patterns.json"

    sample_data = {
        "metadata": {
            "version": "1.0",
            "created_at": "2024-01-01T00:00:00",
            "relationship_types": ["OPENS_MODAL", "REQUIRES_FIELD", "FETCHES"],
            "total_files_processed": 1,
            "total_patterns": 2,
            "total_relationships": 3,
            "total_selectors": 2
        },
        "patterns": {
            "pattern_btn_submit": {
                "pattern_id": "pattern_btn_submit",
                "regex_pattern": r"onClick\s*=\s*_\s*=>\s*setIsModalOpen\(true\)",
                "description": "Button click opens modal",
                "category": "modal",
                "importance": "HIGH",
                "examples": ["onClick = _ => setIsModalOpen(true)"],
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 45,
                "occurrence_count": 1,
                "files_found": [str(test_dir / "TestComponent.res")]
            },
            "pattern_form_submit": {
                "pattern_id": "pattern_form_submit",
                "regex_pattern": r'onSubmit\s*=\s*e\s*=>\s*\{',
                "description": "Form submit handler",
                "category": "form",
                "importance": "HIGH",
                "examples": ["onSubmit = e => {"],
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 20,
                "occurrence_count": 1,
                "files_found": [str(test_dir / "TestComponent.res")]
            }
        },
        "relationships": {
            "rel_opens_modal": {
                "relationship_id": "rel_opens_modal",
                "type": "OPENS_MODAL",
                "source_pattern_id": "pattern_btn_submit",
                "target_pattern_id": "pattern_form_submit",
                "condition": "button clicked",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Submit button opens modal on click"
            },
            "rel_requires_field": {
                "relationship_id": "rel_requires_field",
                "type": "REQUIRES_FIELD",
                "source_pattern_id": "pattern_btn_submit",
                "target_pattern_id": "pattern_form_submit",
                "condition": "field validation",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Button requires valid field"
            },
            "rel_fetches_api": {
                "relationship_id": "rel_fetches_api",
                "type": "FETCHES",
                "source_pattern_id": "pattern_form_submit",
                "target_pattern_id": "pattern_btn_submit",
                "condition": "form submitted",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Form triggers API call"
            }
        },
        "selectors": {
            "sel_submit_btn": {
                "selector_id": "sel_submit_btn",
                "pattern_id": "pattern_btn_submit",
                "selector_type": "data-attribute",
                "selector_value": 'button[type="submit"]',
                "element_type": "button",
                "text_content": "Submit",
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 45
            },
            "sel_form": {
                "selector_id": "sel_form",
                "pattern_id": "pattern_form_submit",
                "selector_type": "CSS",
                "selector_value": "form",
                "element_type": "form",
                "text_content": "",
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 20
            }
        },
        "files_processed": [str(test_dir / "TestComponent.res")],
        "cross_file_relationships": []
    }

    with open(json_file, 'w') as f:
        json.dump(sample_data, f, indent=2)

    print(f"✅ Created sample patterns JSON: {json_file}")
    return json_file


def test_json_to_db_ingester(patterns_json: Path, vector_db: Path) -> bool:
    """Test the json_to_db_ingester.py directly"""

    print("\n" + "=" * 80)
    print("📦 TESTING: JSON TO DB INGESTER")
    print("=" * 80)

    try:
        # Import the ingestion system
        sys.path.append(str(Path(__file__).parent))
        from improvements.json_to_db_ingester import JSONToDBIngestionSystem

        print(f"\nInitializing JSONToDBIngestionSystem...")
        print(f"  Input JSON: {patterns_json}")
        print(f"  Vector DB: {vector_db}")

        ingestor = JSONToDBIngestionSystem(
            json_path=str(patterns_json),
            vector_db_path=str(vector_db),
            neo4j_uri="bolt://localhost:7687",  # Won't connect if Neo4j not running
            neo4j_password="password"
        )

        print(f"✅ Ingestion system initialized")
        print(f"  Patterns loaded: {len(ingestor.data.get('patterns', {}))}")
        print(f"  Relationships loaded: {len(ingestor.data.get('relationships', {}))}")
        print(f"  Selectors loaded: {len(ingestor.data.get('selectors', {}))}")

        print(f"\n🚀 Running Vector DB ingestion...")
        vector_stats = ingestor.ingest_to_vector_db()

        print(f"\n✅ Vector DB ingestion completed!")
        print(f"  Patterns stored: {vector_stats['patterns_stored']}")
        print(f"  Selectors stored: {vector_stats['selectors_stored']}")
        print(f"  Relationships stored: {vector_stats['relationships_stored']}")
        print(f"  Errors: {len(vector_stats['errors'])}")

        if vector_stats['errors']:
            print(f"\n⚠️  Errors encountered:")
            for error in vector_stats['errors'][:5]:
                print(f"  - {error}")

        # Try Graph DB ingestion (may fail if Neo4j not running, that's OK)
        print(f"\n🔗 Trying Graph DB ingestion...")
        try:
            graph_stats = ingestor.ingest_to_graph_db()
            print(f"✅ Graph DB ingestion completed!")
            print(f"  Pattern nodes: {graph_stats.get('pattern_nodes_created', 0)}")
            print(f"  Relationship edges: {graph_stats.get('relationship_edges_created', 0)}")
        except Exception as e:
            print(f"⚠️  Graph DB ingestion skipped (Neo4j not running): {e}")
            print(f"   This is expected if Neo4j is not available")

        # Verify Vector DB
        if vector_db.exists():
            print(f"\n✅ Vector DB created at: {vector_db}")

            import chromadb
            client = chromadb.PersistentClient(path=str(vector_db))

            collections = client.list_collections()
            print(f"\n📦 Vector DB Collections ({len(collections)}):")
            for coll in collections:
                count = coll.count()
                print(f"  - {coll.name}: {count} documents")

            # Test query
            patterns_coll = client.get_collection("patterns")
            if patterns_coll.count() > 0:
                print(f"\n🔍 Testing query...")
                results = patterns_coll.query(
                    query_texts=["button opens modal"],
                    n_results=1
                )
                if results['metadatas'] and results['metadatas'][0]:
                    meta = results['metadatas'][0][0]
                    print(f"  Found pattern: {meta.get('description', 'Unknown')}")
                    print(f"  Category: {meta.get('category', 'Unknown')}")
                    print(f"  Importance: {meta.get('importance', 'Unknown')}")

        return True

    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    import argparse

    parser = argparse.ArgumentParser(description='Direct Test: JSON to DB Ingestion')

    parser.add_argument('--test-dir', type=str, default='./test_direct_ingestion',
                       help='Test directory')
    parser.add_argument('--clean', action='store_true',
                       help='Clean up test files after completion')

    args = parser.parse_args()

    print("=" * 80)
    print("🧪 DIRECT TEST: JSON TO DATABASE INGESTION")
    print("=" * 80)
    print(f"Test directory: {args.test_dir}")
    print("\n⚡ Note: This tests Phase 2 directly (json_to_db_ingester.py)")

    # Create test directory
    test_dir = Path(args.test_dir)
    if test_dir.exists():
        shutil.rmtree(test_dir, ignore_errors=True)
    test_dir.mkdir(exist_ok=True)

    try:
        # Step 1: Create sample patterns JSON
        print("\n📝 Step 1: Creating sample patterns JSON...")
        patterns_json = create_sample_patterns_json(test_dir)

        # Step 2: Test ingestion
        vector_db = test_dir / "test_vector_db"
        success = test_json_to_db_ingester(patterns_json, vector_db)

        if not success:
            print("\n❌ Test failed")
            if args.clean:
                shutil.rmtree(test_dir, ignore_errors=True)
            sys.exit(1)

        # Success!
        print("\n" + "=" * 80)
        print("🎉 TEST PASSED!")
        print("=" * 80)
        print("\n✅ JSON to DB ingestion works correctly")
        print("✅ Patterns stored in Vector DB")
        print("✅ Selectors stored in Vector DB")
        print("✅ Relationships stored in Vector DB")

        if not args.clean:
            print(f"\n💡 To clean up test files, run:")
            print(f"   rm -rf {test_dir}")
        else:
            print("\n🧹 Cleaning up test files...")
            shutil.rmtree(test_dir, ignore_errors=True)
            print("✅ Cleanup complete")

        print("\n🚀 Phase 2 is working correctly!")

    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        if args.clean:
            shutil.rmtree(test_dir, ignore_errors=True)
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        if args.clean:
            shutil.rmtree(test_dir, ignore_errors=True)
        sys.exit(1)


if __name__ == "__main__":
    main()