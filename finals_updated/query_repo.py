#!/usr/bin/env python3
"""
Simple CLI interface for querying the ReScript repository
Usage: python3 query_repo.py "your question about the repo"
"""

import sys
import argparse
from pathlib import Path

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

from agents.repo_query_agent import RepoQueryAgent


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(description="Query the ReScript Euler Dashboard repository")
    parser.add_argument("question", nargs="?", help="Your question about the repository")
    parser.add_argument("--component", "-c", help="Get details about a specific component")
    parser.add_argument("--search", "-s", help="Search for components matching a term")
    parser.add_argument("--dom", "-d", help="Search for DOM elements")
    parser.add_argument("--stats", action="store_true", help="Show repository statistics")
    parser.add_argument("--interactive", "-i", action="store_true", help="Start interactive mode")

    args = parser.parse_args()

    try:
        print("🤖 Repository Query Agent")
        print("=" * 40)

        # Initialize agent
        agent = RepoQueryAgent()

        if args.stats:
            # Show statistics
            stats = agent.get_repository_stats()
            print("📊 Repository Statistics:")
            for key, value in stats.items():
                if key != 'sample_component_types':
                    print(f"   • {key}: {value:,}")
            if 'sample_component_types' in stats:
                print(f"   • Component types: {list(stats['sample_component_types'].keys())}")

        elif args.component:
            # Get component details
            details = agent.get_component_details(args.component)
            if details:
                print(f"🧩 Component: {details['component_name']}")
                print(f"📁 File: {details['file_path']}")
                print(f"📦 Imports: {', '.join(details['imports'])}")
                print(f"🏗️  Elements: {details['element_count']} DOM elements")
                print(f"🔧 Type: {details['component_type']}")

                if details.get('dom_elements'):
                    print(f"\n🎯 UI Elements:")
                    for elem in details['dom_elements'][:5]:
                        print(f"   • {elem['element_type']}: {elem['element_label']}")
                        if elem['selector_hints']:
                            print(f"     Selectors: {', '.join(elem['selector_hints'][:3])}")
            else:
                print(f"❌ Component '{args.component}' not found")

        elif args.search:
            # Search components
            results = agent.search_components(args.search, limit=5)
            print(f"🔍 Components matching '{args.search}':")
            for i, comp in enumerate(results, 1):
                print(f"   {i}. {comp['component_name']} ({comp['file_path']})")
                print(f"      Type: {comp['component_type']}, Imports: {', '.join(comp['imports'][:3])}")

        elif args.dom:
            # Search DOM elements
            results = agent.search_dom_elements(args.dom, limit=5)
            print(f"🎯 DOM elements matching '{args.dom}':")
            for i, elem in enumerate(results, 1):
                print(f"   {i}. {elem['element_type']} in {elem['component_context']}")
                print(f"      Selectors: {', '.join(elem['selector_hints'][:3])}")

        elif args.question:
            # Answer question
            print(f"❓ Question: {args.question}")
            response = agent.ask_question(args.question)
            print(f"\n💡 Answer:")
            print(response['answer'])
            print(f"\n📊 Supporting data:")
            print(f"   • Components found: {response['supporting_data']['components_found']}")
            print(f"   • DOM elements found: {response['supporting_data']['dom_elements_found']}")
            if response['supporting_data']['relevant_components']:
                print(f"   • Relevant components: {', '.join(response['supporting_data']['relevant_components'])}")

        elif args.interactive:
            # Interactive mode
            print("🎮 Interactive Mode - Type 'help' for commands, 'quit' to exit")

            while True:
                try:
                    user_input = input("\n❓ > ").strip()

                    if user_input.lower() in ['quit', 'exit', 'q']:
                        break
                    elif user_input.lower() in ['help', 'h']:
                        print("Commands:")
                        print("  stats - Show repository statistics")
                        print("  component <name> - Get component details")
                        print("  search <term> - Search components")
                        print("  dom <term> - Search DOM elements")
                        print("  <question> - Ask any question about the repo")
                        print("  quit - Exit")
                    elif user_input.lower() == 'stats':
                        stats = agent.get_repository_stats()
                        for key, value in stats.items():
                            if key != 'sample_component_types':
                                print(f"   • {key}: {value:,}")
                    elif user_input.lower().startswith('component '):
                        comp_name = user_input[10:].strip()
                        details = agent.get_component_details(comp_name)
                        if details:
                            print(f"🧩 {details['component_name']} ({details['file_path']})")
                            print(f"   Elements: {details['element_count']}, Type: {details['component_type']}")
                        else:
                            print(f"❌ Component not found")
                    elif user_input.lower().startswith('search '):
                        term = user_input[7:].strip()
                        results = agent.search_components(term, limit=3)
                        for comp in results:
                            print(f"   • {comp['component_name']} ({comp['file_path']})")
                    elif user_input.lower().startswith('dom '):
                        term = user_input[4:].strip()
                        results = agent.search_dom_elements(term, limit=3)
                        for elem in results:
                            print(f"   • {elem['element_type']} in {elem['component_context']}")
                    elif user_input:
                        response = agent.ask_question(user_input)
                        print(f"💡 {response['answer']}")

                except KeyboardInterrupt:
                    break
                except Exception as e:
                    print(f"❌ Error: {e}")

        else:
            # Show help
            parser.print_help()
            print("\nExamples:")
            print("  python3 query_repo.py --stats")
            print("  python3 query_repo.py --component Button")
            print("  python3 query_repo.py --search payment")
            print("  python3 query_repo.py \"What components handle authentication?\"")
            print("  python3 query_repo.py --interactive")

        agent.close()

    except Exception as e:
        print(f"❌ Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())