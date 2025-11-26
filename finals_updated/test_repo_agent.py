#!/usr/bin/env python3
"""
Test script for the Repository Query Agent
Demonstrates capabilities with example queries
"""

import sys
from pathlib import Path

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

from agents.repo_query_agent import RepoQueryAgent


def test_agent_capabilities():
    """Test the Repository Query Agent with various queries"""

    print("🚀 Testing Repository Query Agent")
    print("=" * 50)

    try:
        # Initialize agent
        print("📡 Initializing agent...")
        agent = RepoQueryAgent()

        # Test 1: Repository statistics
        print("\n📊 Test 1: Repository Statistics")
        print("-" * 30)
        stats = agent.get_repository_stats()
        for key, value in stats.items():
            if key != 'sample_component_types':
                print(f"   • {key}: {value:,}")

        # Test 2: Component search
        print("\n🔍 Test 2: Component Search - 'payment button'")
        print("-" * 30)
        components = agent.search_components("payment button", limit=3)
        for i, comp in enumerate(components, 1):
            print(f"   {i}. {comp['component_name']} ({comp['file_path']})")
            print(f"      Type: {comp['component_type']}")

        # Test 3: DOM element search
        print("\n🎯 Test 3: DOM Element Search - 'button'")
        print("-" * 30)
        dom_elements = agent.search_dom_elements("button", limit=3)
        for i, elem in enumerate(dom_elements, 1):
            print(f"   {i}. {elem['element_type']} in {elem['component_context']}")
            print(f"      Selectors: {', '.join(elem['selector_hints'][:3])}")

        # Test 4: Component details
        print("\n🧩 Test 4: Component Details - First component")
        print("-" * 30)
        if components:
            comp_name = components[0]['component_name']
            details = agent.get_component_details(comp_name)
            if details:
                print(f"   Component: {details['component_name']}")
                print(f"   File: {details['file_path']}")
                print(f"   Imports: {', '.join(details['imports'][:5])}")
                print(f"   DOM Elements: {details['element_count']}")

                # Show a few DOM elements
                if details['dom_elements']:
                    print(f"   UI Elements:")
                    for elem in details['dom_elements'][:3]:
                        print(f"      • {elem['element_type']}: {elem['element_label']}")

        # Test 5: Q&A with LLM
        print("\n🤔 Test 5: Question Answering")
        print("-" * 30)
        test_questions = [
            "What components handle user authentication?",
            "How many payment-related components are there?",
            "What UI elements are available for forms?"
        ]

        for question in test_questions:
            print(f"\n❓ Q: {question}")
            response = agent.ask_question(question)
            print(f"💡 A: {response['answer'][:200]}...")
            print(f"📊 Found: {response['supporting_data']['components_found']} components")
            if response['supporting_data']['relevant_components']:
                print(f"🎯 Relevant: {', '.join(response['supporting_data']['relevant_components'])}")

        print("\n✅ All tests completed successfully!")

        # Interactive mode option
        print("\n" + "=" * 50)
        print("🎮 Want to try interactive mode? Run:")
        print("python3 agents/repo_query_agent.py")

        agent.close()

    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

    return True


if __name__ == "__main__":
    success = test_agent_capabilities()
    exit(0 if success else 1)