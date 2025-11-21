#!/usr/bin/env python3
"""
Main Entry Point for Enhanced Test Generation System
Streamlined approach with 3 agents and repository structure analysis
"""

import sys
import argparse
import logging
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from final.core.config import Config
from final.agents import (
    PromptElaborator,
    TestcaseDivider,
    TestcaseEnhancer,
    TodoFillerAgent,
    RepoStructureAnalyzer,
    XPathGenerator,
    TestFunctionGenerator
)
from final.utils import TestcaseStorage


def setup_logging(verbose: bool = False):
    """
    Setup logging configuration

    Args:
        verbose: Enable verbose logging
    """
    level = logging.DEBUG if verbose else logging.INFO

    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def main(module: str, summary: str, force_repo_scan: bool = False):
    """
    Main pipeline execution

    Args:
        module: Module name (e.g., 'UserManagement')
        summary: Test case summary (e.g., 'login click create check created')
        force_repo_scan: Force repository structure analysis
    """
    print(f"\n{'='*80}")
    print("ENHANCED TEST GENERATION SYSTEM")
    print(f"{'='*80}")
    print(f"📦 Module: {module}")
    print(f"📝 Summary: {summary}")
    print(f"{'='*80}\n")

    # Load configuration
    config = Config()

    if not config.validate():
        print("\n❌ Configuration validation failed. Please check your .env file.")
        return 1

    print("✅ Configuration loaded successfully")
    print(f"   Frontend Repo: {config.FRONTEND_REPO_PATH}")
    print(f"   Output Dir: {config.OUTPUT_DIR}")
    print(f"   AI Model: {config.AI_MODEL}\n")

    # Initialize storage
    storage = TestcaseStorage(config.OUTPUT_DIR)

    # Initialize agents
    print("🤖 Initializing agents...")
    agent1 = PromptElaborator(config)
    agent2 = TestcaseDivider(config)
    agent3 = TestcaseEnhancer(config)
    agent4 = TodoFillerAgent(config)
    repo_analyzer = RepoStructureAnalyzer(config)
    xpath_generator = XPathGenerator(
        frontend_repo_path=config.FRONTEND_REPO_PATH,
        output_dir=config.OUTPUT_DIR
    )
    test_function_generator = TestFunctionGenerator(
        output_dir=config.OUTPUT_DIR
    )
    print("✅ All agents initialized\n")

    try:
        # Step 0: Analyze repository structure (one-time or forced)
        print(f"\n{'#'*80}")
        print("STEP 0: REPOSITORY STRUCTURE ANALYSIS")
        print(f"{'#'*80}")

        if force_repo_scan:
            print("🔄 Forcing repository scan...")

        repo_structure = repo_analyzer.execute()

        # Step 0.5: Generate XPaths for the module
        print(f"\n{'#'*80}")
        print("STEP 0.5: XPATH GENERATION")
        print(f"{'#'*80}")

        # Find the actual module name in the repo structure (case-insensitive match)
        actual_module_name = module
        for repo_module in repo_structure.get('modules', {}).keys():
            if repo_module.lower() == module.lower():
                actual_module_name = repo_module
                break

        xpath_result = xpath_generator.execute(actual_module_name)
        xpath_file = config.OUTPUT_DIR / f"xpaths_{module.lower()}.json"

        print(f"✅ Generated {xpath_result.get('total_elements', 0)} XPath mappings")
        print(f"💾 XPaths saved to: {xpath_file}")

        # Step 1: Elaborate prompt
        print(f"\n{'#'*80}")
        print("STEP 1: PROMPT ELABORATION")
        print(f"{'#'*80}")

        elaborated = agent1.execute({
            'module': module,
            'summary': summary
        })

        # Step 2: Divide into testcases
        print(f"\n{'#'*80}")
        print("STEP 2: TESTCASE DIVISION")
        print(f"{'#'*80}")

        divided = agent2.execute(elaborated)

        # Step 3: Enhance testcases with self-loop
        print(f"\n{'#'*80}")
        print("STEP 3: TESTCASE ENHANCEMENT (WITH SELF-LOOP)")
        print(f"{'#'*80}")

        enhanced = agent3.execute({
            'module': module,
            'testcases': divided['testcases'],
            'repo_structure': repo_structure
        })

        # Step 4: Store and parse testcases
        print(f"\n{'#'*80}")
        print("STEP 4: TESTCASE STORAGE & PARSING")
        print(f"{'#'*80}")

        # Save enhanced testcases
        testcases_file = storage.save_testcases(
            module=module,
            testcases=enhanced['enhanced_testcases'],
            metadata={
                'original_summary': summary,
                'iterations': enhanced['total_iterations'],
                'repo_structure_modules': list(repo_structure.get('modules', {}).keys())
            }
        )

        # Parse into detailed list
        testcases_data = storage.load_testcases(testcases_file)
        testcases_list = storage.parse_testcases_to_list(testcases_data)

        # Display summary
        storage.display_testcases_summary(testcases_list)

        # Export detailed list
        detailed_export = storage.export_to_json(
            testcases_list,
            f"{module.lower()}_detailed_testcases.json"
        )

        # Step 5: Generate Test Functions
        print(f"\n{'#'*80}")
        print("STEP 5: TEST FUNCTION GENERATION")
        print(f"{'#'*80}")

        test_function_result = test_function_generator.execute(
            module_name=module,
            testcases=testcases_list,
            xpaths=xpath_result
        )

        # Step 6: Fill TODOs with Agent 4
        print(f"\n{'#'*80}")
        print("STEP 6: TODO FILLING WITH AI")
        print(f"{'#'*80}")

        todo_fill_result = agent4.execute({
            'module_name': module,
            'test_file_path': test_function_result['test_file'],
            'xpaths': xpath_result,
            'frontend_repo_path': config.FRONTEND_REPO_PATH
        })

        # Final Summary
        print(f"\n{'='*80}")
        print("PIPELINE COMPLETE ✅")
        print(f"{'='*80}")
        print(f"\n📊 Summary:")
        print(f"   Module: {module}")
        print(f"   Original Summary: {summary}")
        print(f"   Total Testcases: {len(testcases_list)}")
        print(f"   Enhanced: {len(storage.get_enhanced_testcases(testcases_list))}")
        print(f"   High Priority: {len(storage.filter_by_priority(testcases_list, 'High'))}")
        print(f"   Medium Priority: {len(storage.filter_by_priority(testcases_list, 'Medium'))}")
        print(f"   Low Priority: {len(storage.filter_by_priority(testcases_list, 'Low'))}")

        print(f"\n📁 Output Files:")
        print(f"   Testcases: {testcases_file}")
        print(f"   Detailed List: {detailed_export}")
        print(f"   XPath Mappings: {xpath_file}")
        print(f"   Test Functions (Original): {test_function_result['test_file']}")
        print(f"   Test Functions (Filled): {todo_fill_result['filled_file']}")

        print(f"\n📝 TODO Filling Summary:")
        print(f"   TODOs Found: {todo_fill_result['todos_found']}")
        print(f"   TODOs Filled: {todo_fill_result['todos_filled']}")
        print(f"   TODOs Remaining: {todo_fill_result['todos_remaining']}")
        print(f"   Total Iterations: {todo_fill_result.get('total_iterations', 1)}")
        if todo_fill_result['todos_found'] > 0:
            success_rate = (todo_fill_result['todos_filled'] / todo_fill_result['todos_found'] * 100)
            print(f"   Success Rate: {success_rate:.1f}%")

        # Show iteration breakdown if available
        if 'iteration_results' in todo_fill_result and todo_fill_result['iteration_results']:
            print(f"\n   Iteration Breakdown:")
            for iter_result in todo_fill_result['iteration_results']:
                print(f"      Iteration {iter_result['iteration']}: {iter_result['todos_filled']}/{iter_result['todos_found']} filled ({iter_result['success_rate']:.1f}%)")

        print(f"\n📊 XPath Summary:")
        if xpath_result.get('summary'):
            summary = xpath_result['summary']
            print(f"   Total XPaths: {summary.get('total', 0)}")
            print(f"   High Confidence: {summary.get('high_confidence', 0)} (using ID/data-testid)")
            print(f"   Medium Confidence: {summary.get('medium_confidence', 0)}")
            print(f"   Low Confidence: {summary.get('low_confidence', 0)}")

        print(f"\n🎉 Test case generation completed successfully!")
        print(f"{'='*80}\n")

        return 0

    except Exception as e:
        logging.error(f"Pipeline failed: {e}", exc_info=True)
        print(f"\n❌ Pipeline failed: {e}")
        return 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='Enhanced Test Generation System',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate test cases
  python final/main.py --module UserManagement --summary "login click create check created"

  # Force repository scan
  python final/main.py --module Orders --summary "create order verify" --force-scan

  # Verbose logging
  python final/main.py --module Dashboard --summary "open dashboard verify widgets" --verbose
        """
    )

    parser.add_argument(
        '--module',
        required=True,
        help='Module name (e.g., UserManagement, Orders, Dashboard)'
    )

    parser.add_argument(
        '--summary',
        required=True,
        help='Test case summary (e.g., "login click create check created")'
    )

    parser.add_argument(
        '--force-scan',
        action='store_true',
        help='Force repository structure analysis (ignore cache)'
    )

    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose logging'
    )

    args = parser.parse_args()

    # Setup logging
    setup_logging(args.verbose)

    # Run main pipeline
    sys.exit(main(
        module=args.module,
        summary=args.summary,
        force_repo_scan=args.force_scan
    ))
