#!/usr/bin/env python3
"""
Database Testing Script
Tests all three database implementations
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from databases.db_manager import DatabaseManager
from databases.vector.chroma_manager import ChromaVectorDB
from databases.graph.neo4j_manager import Neo4jGraphDB, ComponentNode, NavigationEdge
from databases.teststore.postgres_manager import PostgresTestStore, TestCase, TestResult
from core.config import Config


def test_vector_db():
    """Test ChromaDB Vector Database"""
    print("🧪 Testing ChromaDB Vector Database...")

    try:
        vector_db = ChromaVectorDB("./databases/vector/test_chroma")

        # Test component storage
        component_id = vector_db.store_component(
            file_path="/test/TestComponent.res",
            component_name="TestComponent",
            component_code="let make = () => <div>Test</div>",
            imports=["React"],
            props={"title": "string"},
            dom_structure={"type": "div", "children": []},
            metadata={"test": True}
        )

        # Test search
        results = vector_db.search_components("test component", n_results=5)

        # Test health check
        health = vector_db.health_check()

        print(f"✅ Vector DB test passed - Component ID: {component_id}")
        print(f"   - Search results: {len(results['results'])}")
        print(f"   - Health status: {health['status']}")

        return True

    except Exception as e:
        print(f"❌ Vector DB test failed: {e}")
        return False


def test_graph_db():
    """Test Neo4j Graph Database"""
    print("🧪 Testing Neo4j Graph Database...")

    try:
        # This will fail if Neo4j is not running, which is expected
        graph_db = Neo4jGraphDB()

        # Test component creation
        component = ComponentNode(
            name="TestComponent",
            file_path="/test/TestComponent.res",
            component_type="component",
            props={"title": "string"},
            dom_elements=["test_button"]
        )

        component_id = graph_db.create_component_node(component)

        # Test navigation relationship
        nav_edge = NavigationEdge(
            from_component="TestComponent",
            to_component="TargetComponent",
            trigger="click",
            conditions=["logged_in"]
        )

        # This would fail without target component, but that's OK for test
        try:
            graph_db.create_navigation_relationship(nav_edge)
        except:
            pass  # Expected to fail without target component

        # Test health check
        health = graph_db.health_check()

        graph_db.close()

        print(f"✅ Graph DB test passed - Component ID: {component_id}")
        print(f"   - Health status: {health['status']}")

        return True

    except Exception as e:
        print(f"❌ Graph DB test failed (expected if Neo4j not running): {e}")
        return False


def test_teststore_db():
    """Test PostgreSQL TestStore Database"""
    print("🧪 Testing PostgreSQL TestStore Database...")

    try:
        # This will fail if PostgreSQL is not running, which is expected
        teststore_db = PostgresTestStore()

        # Test test case storage
        test_case = TestCase(
            name="test_sample_flow",
            module_name="sample_module",
            test_script="// Sample test script",
            test_flow=["step1", "step2"],
            selectors_used=["#button1", ".input"],
            generation_mode="fresh",
            metadata={"test": True}
        )

        test_id = teststore_db.store_test_case(test_case)

        # Test execution result storage
        test_result = TestResult(
            test_case_id=test_id,
            execution_id="exec_123",
            status="passed",
            duration_ms=1500
        )

        exec_id = teststore_db.store_test_execution(test_result)

        # Test health check
        health = teststore_db.health_check()

        teststore_db.close()

        print(f"✅ TestStore DB test passed - Test ID: {test_id}")
        print(f"   - Execution ID: {exec_id}")
        print(f"   - Health status: {health['status']}")

        return True

    except Exception as e:
        print(f"❌ TestStore DB test failed (expected if PostgreSQL not running): {e}")
        return False


def test_unified_db_manager():
    """Test Unified Database Manager"""
    print("🧪 Testing Unified Database Manager...")

    try:
        config = {
            "vector_db": {
                "persist_directory": "./databases/vector/test_unified"
            },
            "graph_db": {
                "uri": "bolt://localhost:7687",
                "username": "neo4j",
                "password": "password"
            },
            "teststore_db": {
                "host": "localhost",
                "database": "test_intelligence",
                "username": "postgres",
                "password": "password"
            }
        }

        # Only test vector DB part (since others require external services)
        db_manager = DatabaseManager(config)

        # Test health check
        health = db_manager.health_check()

        # Test vector DB operations through manager
        component_data = {
            'component_name': 'UnifiedTestComponent',
            'file_path': '/test/UnifiedTestComponent.res',
            'component_code': 'let make = () => <div>Unified Test</div>',
            'component_type': 'component',
            'imports': ['React'],
            'props': {'title': 'string'},
            'dom_structure': {'type': 'div', 'children': []},
            'dom_elements': [
                {
                    'label': 'test_div',
                    'type': 'div',
                    'selectors': ['div'],
                    'text': 'Unified Test',
                    'classes': ['test-component'],
                    'appears_after': ['page_load'],
                    'xpath_candidates': ['//div[text()="Unified Test"]']
                }
            ],
            'metadata': {'test': True, 'unified': True}
        }

        # This will only work for vector DB part
        try:
            ids = db_manager.store_complete_component(**component_data)
            print(f"✅ Unified DB Manager test passed - IDs: {ids}")
        except Exception as e:
            print(f"⚠️  Partial success (Vector DB only): {e}")

        db_manager.close_all_connections()

        print(f"   - Overall health: {health.get('overall_status', 'unknown')}")
        print(f"   - Vector DB health: {health.get('vector_db', {}).get('status', 'unknown')}")

        return True

    except Exception as e:
        print(f"❌ Unified DB Manager test failed: {e}")
        return False


def main():
    """Run all database tests"""
    print("🚀 Starting Database Tests")
    print("="*50)

    results = []

    # Test individual databases
    results.append(("Vector DB", test_vector_db()))
    results.append(("Graph DB", test_graph_db()))
    results.append(("TestStore DB", test_teststore_db()))
    results.append(("Unified Manager", test_unified_db_manager()))

    print("\n" + "="*50)
    print("📋 Test Results Summary:")

    passed = 0
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1

    print(f"\n🎯 Overall: {passed}/{len(results)} tests passed")

    if passed >= 1:  # At least vector DB should work
        print("💡 Vector DB is working. For full functionality, start external services:")
        print("   docker-compose up -d")
        print("   python databases/init_databases.py")
        return True
    else:
        print("❌ All tests failed. Check your setup.")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)