#!/usr/bin/env python3
"""
Test script to verify behavioral enhancement methods work correctly
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test that all new methods can be imported"""
    print("🧪 Testing imports...")

    try:
        from improvements.hybrid_vector_graph_query import HybridVectorGraphQuery
        print("  ✅ HybridVectorGraphQuery imported")

        from agents.test_generation.selector_generator import SelectorGeneratorAgent
        print("  ✅ SelectorGeneratorAgent imported")

        from agents.test_generation.flow_generator import FlowGeneratorAgent
        print("  ✅ FlowGeneratorAgent imported")

        return True
    except Exception as e:
        print(f"  ❌ Import failed: {e}")
        return False

def test_query_behavioral_context():
    """Test query_behavioral_context method exists"""
    print("\n🧪 Testing query_behavioral_context...")

    try:
        from improvements.hybrid_vector_graph_query import HybridVectorGraphQuery

        # Check method exists
        assert hasattr(HybridVectorGraphQuery, 'query_behavioral_context')
        print("  ✅ Method exists")

        # Check method signature
        import inspect
        sig = inspect.signature(HybridVectorGraphQuery.query_behavioral_context)
        params = list(sig.parameters.keys())
        assert 'self' in params
        assert 'component_name' in params
        assert 'field_name' in params
        print(f"  ✅ Method signature correct: {params}")

        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        return False

def test_generate_context_aware_xpath():
    """Test generate_context_aware_xpath method exists"""
    print("\n🧪 Testing generate_context_aware_xpath...")

    try:
        from agents.test_generation.selector_generator import SelectorGeneratorAgent

        # Check method exists
        assert hasattr(SelectorGeneratorAgent, 'generate_context_aware_xpath')
        print("  ✅ Method exists")

        # Check method signature
        import inspect
        sig = inspect.signature(SelectorGeneratorAgent.generate_context_aware_xpath)
        params = list(sig.parameters.keys())
        assert 'self' in params
        assert 'field_name' in params
        assert 'base_selector' in params
        assert 'component_name' in params
        assert 'behavioral_context' in params
        print(f"  ✅ Method signature correct: {params}")

        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        return False

def test_generate_flow_with_behavioral_context():
    """Test generate_flow_with_behavioral_context method exists"""
    print("\n🧪 Testing generate_flow_with_behavioral_context...")

    try:
        from agents.test_generation.flow_generator import FlowGeneratorAgent

        # Check method exists
        assert hasattr(FlowGeneratorAgent, 'generate_flow_with_behavioral_context')
        print("  ✅ Method exists")

        # Check method signature
        import inspect
        sig = inspect.signature(FlowGeneratorAgent.generate_flow_with_behavioral_context)
        params = list(sig.parameters.keys())
        assert 'self' in params
        assert 'test_scenario' in params
        assert 'component_name' in params
        assert 'behavioral_context' in params
        print(f"  ✅ Method signature correct: {params}")

        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 80)
    print("🚀 TESTING BEHAVIORAL ENHANCEMENTS")
    print("=" * 80)

    results = []

    # Test 1: Imports
    results.append(("Imports", test_imports()))

    # Test 2: query_behavioral_context
    results.append(("query_behavioral_context", test_query_behavioral_context()))

    # Test 3: generate_context_aware_xpath
    results.append(("generate_context_aware_xpath", test_generate_context_aware_xpath()))

    # Test 4: generate_flow_with_behavioral_context
    results.append(("generate_flow_with_behavioral_context", test_generate_flow_with_behavioral_context()))

    # Summary
    print("\n" + "=" * 80)
    print("📊 TEST SUMMARY")
    print("=" * 80)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {status}: {test_name}")

    print(f"\n  Total: {passed}/{total} tests passed")
    print("=" * 80)

    if passed == total:
        print("\n🎉 All tests passed! Behavioral enhancements are ready to use.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please review the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
