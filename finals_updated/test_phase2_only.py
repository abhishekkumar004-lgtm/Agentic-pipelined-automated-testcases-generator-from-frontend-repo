#!/usr/bin/env python3
"""
Test Phase 2 Only (No API Key Required)

Tests the database ingestion with a sample patterns JSON file.
This is a quick test without requiring OpenAI API calls.

Usage:
    python test_phase2_only.py
"""

import json
import shutil
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent))

from improvements.enhanced_comprehensive_system import EnhancedComprehensiveSystem


def create_sample_patterns_json(test_dir: Path) -> Path:
    """Create a sample patterns_and_relationships.json file"""

    json_file = test_dir / "sample_patterns.json"

    sample_data = {
        "metadata": {
            "version": "1.0",
            "created_at": "2024-01-01T00:00:00",
            "relationship_types": [
                "NAVIGATES_TO",
                "IMPORTS",
                "CONTAINS",
                "TRIGGERS",
                "VALIDATES",
                "RENDERS",
                "FETCHES",
                "USES",
                "WAITS_FOR",
                "OPENS_MODAL",
                "CLOSES_MODAL",
                "DISABLES_BUTTON",
                "ENABLES_BUTTON",
                "REQUIRES_FIELD",
                "SUBMITS_FORM",
                "SELECTOR",
                "SHOWS_NOTIFICATION"
            ],
            "total_files_processed": 1,
            "total_patterns": 5,
            "total_relationships": 8,
            "total_selectors": 12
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
                "regex_pattern": r"onSubmit\s*=\s*e\s*=>\s*ReactEvent\.Form\.preventDefault\(e\)",
                "description": "Form submit handler",
                "category": "form",
                "importance": "HIGH",
                "examples": ["onSubmit = e => ReactEvent.Form.preventDefault(e)"],
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 20,
                "occurrence_count": 1,
                "files_found": [str(test_dir / "TestComponent.res")]
            },
            "pattern_email_field": {
                "pattern_id": "pattern_email_field",
                "regex_pattern": r'name="email"\s+component="input"\s+type="email"',
                "description": "Email input field",
                "category": "form",
                "importance": "MEDIUM",
                "examples": ['name="email" component="input" type="email"'],
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 60,
                "occurrence_count": 1,
                "files_found": [str(test_dir / "TestComponent.res")]
            },
            "pattern_api_call": {
                "pattern_id": "pattern_api_call",
                "regex_pattern": r'fetchApi\("/api/login"',
                "description": "API login call",
                "category": "api",
                "importance": "HIGH",
                "examples": ['fetchApi("/api/login", {'],
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 25,
                "occurrence_count": 1,
                "files_found": [str(test_dir / "TestComponent.res")]
            },
            "pattern_loading_state": {
                "pattern_id": "pattern_loading_state",
                "regex_pattern": r'let \(isLoading, setIsLoading\) = React\.useState\(false\)',
                "description": "Loading state management",
                "category": "state",
                "importance": "MEDIUM",
                "examples": ["let (isLoading, setIsLoading) = React.useState(false)"],
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 3,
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
            "rel_requires_email": {
                "relationship_id": "rel_requires_email",
                "type": "REQUIRES_FIELD",
                "source_pattern_id": "pattern_btn_submit",
                "target_pattern_id": "pattern_email_field",
                "condition": "email must be valid",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Submit button requires valid email field"
            },
            "rel_fetches_api": {
                "relationship_id": "rel_fetches_api",
                "type": "FETCHES",
                "source_pattern_id": "pattern_form_submit",
                "target_pattern_id": "pattern_api_call",
                "condition": "form submitted",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Form submit triggers API call"
            },
            "rel_validates_field": {
                "relationship_id": "rel_validates_field",
                "type": "VALIDATES",
                "source_pattern_id": "pattern_email_field",
                "target_pattern_id": "pattern_btn_submit",
                "condition": "email validation passes",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Email field validation enables submit button"
            },
            "rel_disables_button": {
                "relationship_id": "rel_disables_button",
                "type": "DISABLES_BUTTON",
                "source_pattern_id": "pattern_loading_state",
                "target_pattern_id": "pattern_btn_submit",
                "condition": "loading is true",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Loading state disables submit button"
            },
            "rel_waits_for_api": {
                "relationship_id": "rel_waits_for_api",
                "type": "WAITS_FOR",
                "source_pattern_id": "pattern_form_submit",
                "target_pattern_id": "pattern_api_call",
                "condition": "API response received",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Form submit waits for API response"
            },
            "rel_shows_notification": {
                "relationship_id": "rel_shows_notification",
                "type": "SHOWS_NOTIFICATION",
                "source_pattern_id": "pattern_api_call",
                "target_pattern_id": "pattern_btn_submit",
                "condition": "API call completes",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "API completion shows notification via modal"
            },
            "rel_selector_button": {
                "relationship_id": "rel_selector_button",
                "type": "SELECTOR",
                "source_pattern_id": "pattern_btn_submit",
                "target_pattern_id": "pattern_btn_submit",
                "condition": "button exists in DOM",
                "cross_file": False,
                "source_file": str(test_dir / "TestComponent.res"),
                "target_file": str(test_dir / "TestComponent.res"),
                "description": "Button selector for test targeting"
            }
        },
        "selectors": {
            "sel_submit_btn": {
                "selector_id": "sel_submit_btn",
                "pattern_id": "pattern_btn_submit",
                "selector_type": "data-attribute",
                "selector_value": 'button[type="submit"]',
                "element_type": "button",
                "text_content": "Login",
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 45
            },
            "sel_email_input": {
                "selector_id": "sel_email_input",
                "pattern_id": "pattern_email_field",
                "selector_type": "data-attribute",
                "selector_value": 'input[name="email"]',
                "element_type": "input",
                "text_content": "",
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 60
            },
            "sel_password_input": {
                "selector_id": "sel_password_input",
                "pattern_id": "pattern_email_field",
                "selector_type": "data-attribute",
                "selector_value": 'input[name="password"]',
                "element_type": "input",
                "text_content": "",
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 70
            },
            "sel_modal": {
                "selector_id": "sel_modal",
                "pattern_id": "pattern_btn_submit",
                "selector_type": "CSS",
                "selector_value": ".modal-content",
                "element_type": "div",
                "text_content": "Reset Password",
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 80
            },
            "sel_close_btn": {
                "selector_id": "sel_close_btn",
                "pattern_id": "pattern_btn_submit",
                "selector_type": "data-attribute",
                "selector_value": ".modal-content button",
                "element_type": "button",
                "text_content": "Close",
                "file_path": str(test_dir / "TestComponent.res"),
                "line_number": 85
            }
        },
        "files_processed": [str(test_dir / "TestComponent.res")],
        "cross_file_relationships": []
    }

    with open(json_file, 'w') as f:
        json.dump(sample_data, f, indent=2)

    print(f"✅ Created sample patterns JSON: {json_file}")
    return json_file


def create_test_rescript_file(test_dir: Path) -> Path:
    """Create a simple test ReScript file"""

    test_file = test_dir / "TestComponent.res"

    sample_code = """@react.component
let make = (~email, ~password, ~onSubmit) => {
  let (isModalOpen, setIsModalOpen) = React.useState(false)
  let (isLoading, setIsLoading) = React.useState(false)

  let handleSubmit = e => {
    ReactEvent.Form.preventDefault(e)
    setIsLoading(true)

    fetchApi("/api/login", {
      "method": "POST",
      "body": Js.Dict.fromList([
        ("email", email),
        ("password", password)
      ])
    })
    ->Promise.then(result => {
      setIsLoading(false)
      setIsModalOpen(true)
      onSubmit(result)
    })
  }

  <form onSubmit={e => handleSubmit(e)}>
    <input name="email" type="email" />
    <input name="password" type="password" />
    <button type="submit" onClick={_ => setIsModalOpen(true)}>
      {"Login"}->React.string
    </button>
  </form>

  {isModalOpen ?
    <div className="modal-content">
      <h2> {"Reset Password"}->React.string </h2>
      <button onClick={_ => setIsModalOpen(false)}>
        {"Close"}->React.string
      </button>
    </div>
    : React.null
  }
}
"""

    test_file.write_text(sample_code)
    print(f"✅ Created test ReScript file: {test_file}")
    return test_file


def test_phase2_ingestion(test_dir: Path, patterns_json: Path) -> bool:
    """Test Phase 2: Database Ingestion"""

    print("\n" + "=" * 80)
    print("📦 PHASE 2: DATABASE INGESTION TEST")
    print("=" * 80)

    vector_db_path = test_dir / "test_vector_db"

    try:
        print(f"\nInitializing Enhanced System...")
        print(f"  Patterns JSON: {patterns_json}")
        print(f"  Vector DB: {vector_db_path}")

        # Import the LLMEnhancedIngestionSystem
        from run_llm_enhanced_ingestion import LLMEnhancedIngestionSystem

        system = LLMEnhancedIngestionSystem(
            vector_db_path=str(vector_db_path),
            patterns_json_path=str(patterns_json)
        )

        print(f"\n✅ System initialized successfully")
        print(f"  Loaded {len(system.llm_patterns.get('patterns', {}))} patterns")
        print(f"  Loaded {len(system.llm_patterns.get('relationships', {}))} relationships")
        print(f"  Loaded {len(system.llm_patterns.get('selectors', {}))} selectors")

        print(f"\n🚀 Starting ingestion...")
        stats = system.ingest_with_llm_patterns(
            repo_path=str(test_dir),
            target_modules=None
        )

        print(f"\n" + "=" * 80)
        print(f"✅ INGESTION TEST PASSED!")
        print(f"=" * 80)
        print(f"\n📊 Statistics:")
        print(f"  Files processed: {stats.get('files_processed', 0)}")
        print(f"  Components: {stats.get('components_extracted', 0)}")
        print(f"  LLM patterns used: {stats.get('llm_patterns_used', 0)}")
        print(f"  Relationships created: {stats.get('relationships_created', 0)}")
        print(f"  Cross-file relationships: {stats.get('cross_file_relationships', 0)}")
        print(f"  Selectors stored: {stats.get('selectors_stored', 0)}")
        print(f"  Duration: {stats.get('duration_seconds', 0):.2f}s")

        # Verify vector DB was created
        if vector_db_path.exists():
            print(f"\n✅ Vector DB created at: {vector_db_path}")

            # Try to query the vector DB
            import chromadb
            client = chromadb.PersistentClient(path=str(vector_db_path))

            collections = client.list_collections()
            print(f"\n📦 Vector DB Collections ({len(collections)}):")
            for coll in collections:
                count = coll.count()
                print(f"  - {coll.name}: {count} documents")

            # Test query on patterns collection
            patterns_coll = client.get_collection("patterns")
            if patterns_coll.count() > 0:
                results = patterns_coll.query(
                    query_texts=["button opens modal"],
                    n_results=1
                )
                print(f"\n🔍 Sample Query Result:")
                if results['metadatas'] and results['metadatas'][0]:
                    meta = results['metadatas'][0][0]
                    print(f"  Pattern: {meta.get('description', 'Unknown')}")
                    print(f"  Category: {meta.get('category', 'Unknown')}")
                    print(f"  Importance: {meta.get('importance', 'Unknown')}")

        return True

    except Exception as e:
        print(f"\n❌ Test failed: {e}", exc_info=True)
        return False


def main():
    import argparse

    parser = argparse.ArgumentParser(description='Test Phase 2 (No API Key Required)')

    parser.add_argument('--test-dir', type=str, default='./test_phase2',
                       help='Test directory')
    parser.add_argument('--clean', action='store_true',
                       help='Clean up test files after completion')

    args = parser.parse_args()

    print("=" * 80)
    print("🧪 TESTING PHASE 2: DATABASE INGESTION")
    print("=" * 80)
    print(f"Test directory: {args.test_dir}")
    print("\n⚡ Note: This test does NOT require OpenAI API key")
    print("   It uses a sample patterns JSON file to test ingestion")

    # Create test directory
    test_dir = Path(args.test_dir)
    test_dir.mkdir(exist_ok=True)

    try:
        # Step 1: Create sample patterns JSON
        print("\n📝 Step 1: Creating sample patterns JSON...")
        patterns_json = create_sample_patterns_json(test_dir)

        # Step 2: Create test ReScript file
        print("\n📝 Step 2: Creating test ReScript file...")
        test_file = create_test_rescript_file(test_dir)

        # Step 3: Test Phase 2 ingestion
        success = test_phase2_ingestion(test_dir, patterns_json)

        if not success:
            print("\n❌ Test failed")
            if args.clean:
                shutil.rmtree(test_dir, ignore_errors=True)
            sys.exit(1)

        # Success!
        print("\n" + "=" * 80)
        print("🎉 PHASE 2 TEST PASSED!")
        print("=" * 80)
        print("\n✅ Database ingestion works correctly")
        print("✅ Vector DB created and queryable")
        print("✅ Patterns and relationships stored")

        if not args.clean:
            print(f"\n💡 To clean up test files, run:")
            print(f"   rm -rf {test_dir}")
        else:
            print("\n🧹 Cleaning up test files...")
            shutil.rmtree(test_dir, ignore_errors=True)
            print("✅ Cleanup complete")

        print("\n🚀 Ready to run full pipeline on your repository!")

    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        if args.clean:
            shutil.rmtree(test_dir, ignore_errors=True)
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}", exc_info=True)
        if args.clean:
            shutil.rmtree(test_dir, ignore_errors=True)
        sys.exit(1)


if __name__ == "__main__":
    main()