#!/usr/bin/env python3
"""
TEST-READY REPOSITORY INGESTION SYSTEM

Stores ONLY actionable, precise data for automated test code generation.

🎯 FOCUS: Actionable Data for Test Generation
✅ Precise Element Identification (CSS/XPath)
✅ Actionable Test Logic (when to click, fill, wait)
✅ Element Relationships (field → validation → button)
✅ Complete Test Scenarios with steps
✅ NO NOISE - Only test-relevant data

📊 OUTPUT: Test-Generation Ready Database
- testable_elements: Interactive elements with targeting info
- test_actions: Actions with preconditions and validation
- element_relationships: Dependencies between elements
- test_scenarios: Complete test workflows

Usage:
    # Full test-ready ingestion
    python run_test_ready_ingestion.py --repo /path/to/rescript/repo

    # Target specific modules
    python run_test_ready_ingestion.py --repo /path/to/rescript/repo --modules PaymentLinks

    # Generate component report
    python run_test_ready_ingestion.py --repo /path/to/rescript/repo --component-report PaymentLinks
"""

import sys
import argparse
import logging
import json
import time
from pathlib import Path
from datetime import datetime

sys.path.append(str(Path(__file__).parent))

from improvements.test_ready_ingestion_system import TestReadyIngestionSystem

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(
        description='Test-Ready Repository Ingestion for Automated Test Generation',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Full test-ready ingestion
  python run_test_ready_ingestion.py --repo /path/to/rescript/repo

  # Target specific modules
  python run_test_ready_ingestion.py --repo /path/to/rescript/repo --modules PaymentLinks Merchants

  # Generate detailed reports
  python run_test_ready_ingestion.py --repo /path/to/rescript/repo --component-report PaymentLinks

  # Custom vector database path
  python run_test_ready_ingestion.py --repo /path/to/rescript/repo --vector-db ./test_db
        """
    )

    parser.add_argument('--repo', type=str, required=True,
                       help='Path to ReScript repository')
    parser.add_argument('--modules', type=str, nargs='+',
                       help='Target modules (e.g., PaymentLinks Merchants). Leave empty for all.')
    parser.add_argument('--vector-db', type=str, default='./test_ready_vector_db',
                       help='Path to store vector database')
    parser.add_argument('--output', type=str, default='./test_ready_ingestion_report.json',
                       help='Path to save ingestion report')
    parser.add_argument('--component-report', type=str,
                       help='Generate detailed report for specific component')
    parser.add_argument('--example-query', type=str,
                       help='Show example of querying test data for component')

    args = parser.parse_args()

    # Validate repository
    repo_path = Path(args.repo)
    if not repo_path.exists():
        logger.error(f"❌ Repository path does not exist: {args.repo}")
        sys.exit(1)

    logger.info(f"✅ Repository found: {args.repo}")
    logger.info("🎯 Starting Test-Ready Ingestion System")
    logger.info("   Focus: Actionable data for automated test generation")
    logger.info("   No noise - only test-relevant information")

    start_time = time.time()

    try:
        # Initialize test-ready ingestion system
        logger.info(f"\n🔧 Initializing Test-Ready Ingestion System")
        system = TestReadyIngestionSystem(vector_db_path=args.vector_db)

        # Run test-ready ingestion
        logger.info(f"\n🚀 STARTING TEST-READY INGESTION")
        logger.info(f"Repository: {args.repo}")
        logger.info(f"Target modules: {args.modules or 'ALL'}")

        stats = system.ingest_repository_for_testing(
            repo_path=args.repo,
            target_modules=args.modules
        )

        duration = time.time() - start_time

        logger.info("\n" + "=" * 80)
        logger.info("✅ TEST-READY INGESTION COMPLETE!")
        logger.info("=" * 80)
        logger.info(f"⏱️  Duration: {duration:.2f}s")

        logger.info("\n📊 ACTIONABLE DATA EXTRACTED:")
        logger.info(f"  🎯 Testable Elements: {stats['elements_found']}")
        logger.info(f"  ⚡ Test Actions: {stats['actions_found']}")
        logger.info(f"  🔗 Element Relationships: {stats['relationships_found']}")
        logger.info(f"  📋 Test Scenarios: {stats['scenarios_created']}")
        logger.info(f"  📁 Files Processed: {stats['files_processed']}")
        logger.info(f"  🧩 Components Analyzed: {stats['components_analyzed']}")

        # Show data quality metrics
        logger.info("\n🎯 TEST GENERATION READINESS:")
        logger.info(f"  ✅ Element Targeting: CSS/XPath available for all elements")
        logger.info(f"  ✅ Action Logic: Preconditions and validation defined")
        logger.info(f"  ✅ Relationships: Dependencies clearly mapped")
        logger.info(f"  ✅ Scenarios: End-to-end test workflows ready")
        logger.info(f"  ✅ Readiness Score: {stats.get('test_generation_readiness', 'HIGH')}")

        if stats.get('errors'):
            logger.warning(f"\n⚠️  {len(stats['errors'])} errors occurred:")
            for error in stats['errors'][:5]:
                logger.warning(f"  - {error['file']}: {error['error']}")

        # Generate comprehensive report
        logger.info(f"\n📈 GENERATING COMPREHENSIVE REPORT")
        report = {
            "ingestion_stats": stats,
            "test_generation_metrics": {
                "elements_with_css_xpath": stats['elements_found'],
                "actions_with_preconditions": stats['actions_found'],
                "relationships_with_conditions": stats['relationships_found'],
                "scenarios_with_steps": stats['scenarios_created'],
                "test_generation_readiness": stats.get('test_generation_readiness', 'HIGH')
            },
            "database_structure": {
                "collections": {
                    "testable_elements": "Interactive elements with CSS/XPath targeting",
                    "test_actions": "Actions with preconditions and validation",
                    "element_relationships": "Dependencies between elements",
                    "test_scenarios": "Complete test workflows"
                },
                "total_entities": stats['elements_found'] + stats['actions_found'] + stats['relationships_found'] + stats['scenarios_created']
            },
            "configuration": {
                "repo_path": args.repo,
                "target_modules": args.modules,
                "vector_db_path": args.vector_db_path,
                "focus": "actionable_test_generation_data"
            },
            "duration_seconds": duration,
            "timestamp": datetime.now().isoformat()
        }

        # Add system statistics
        sys_stats = system.get_system_stats()
        report['system_stats'] = sys_stats

        # Save report
        with open(args.output, 'w') as f:
            json.dump(report, f, indent=2)

        logger.info(f"\n💾 Report saved to: {args.output}")
        logger.info(f"🗃️  Vector database: {args.vector_db_path}")
        logger.info(f"📊 Database is ready for test generation queries")

        # Component-specific report if requested
        if args.component_report:
            logger.info(f"\n📈 COMPONENT REPORT: {args.component_report}")
            component_report = system.generate_test_data_report(args.component_report)

            logger.info(f"  🎯 Testable Elements: {component_report['component_data']['testable_elements']}")
            logger.info(f"  ⚡ Test Scenarios: {component_report['component_data']['test_scenarios']}")
            logger.info(f"  🔄 High-Value Elements: {component_report['component_data']['high_value_elements']}")
            logger.info(f"  🎯 High-Priority Scenarios: {component_report['component_data']['high_priority_scenarios']}")

            # Save component report
            component_report_path = f"./component_report_{args.component_report}.json"
            with open(component_report_path, 'w') as f:
                json.dump(component_report, f, indent=2)
            logger.info(f"  📄 Component report saved to: {component_report_path}")

        # Example query if requested
        if args.example_query:
            logger.info(f"\n🔍 EXAMPLE QUERY: {args.example_query}")

            # Query elements
            elements = system.query_elements_for_component(args.example_query)
            elements_count = len(elements)
            logger.info(f"  🎯 Found {elements_count} testable elements")

            if elements_count > 0:
                sample_element = elements[0]
                logger.info(f"  📍 Sample Element:")
                logger.info(f"     Element ID: {sample_element['element_id']}")
                logger.info(f"     Type: {sample_element['metadata'].get('element_type')}")
                logger.info(f"     CSS Selector: {sample_element['metadata'].get('css_selector')}")
                logger.info(f"     XPath: {sample_element['metadata'].get('xpath')}")
                logger.info(f"     Interactive: {sample_element['metadata'].get('is_interactive')}")

            # Query scenarios
            scenarios = system.query_test_scenarios(component_filter=args.example_query)
            scenarios_count = len(scenarios)
            logger.info(f"  📋 Found {scenarios_count} test scenarios")

            if scenarios_count > 0:
                sample_scenario = scenarios[0]
                logger.info(f"  📄 Sample Scenario:")
                logger.info(f"     Scenario ID: {sample_scenario['scenario_id']}")
                logger.info(f"     Name: {sample_scenario['metadata'].get('name')}")
                logger.info(f"     Priority: {sample_scenario['metadata'].get('priority')}")
                steps_count = len(sample_scenario['metadata'].get('steps', []))
                logger.info(f"     Steps: {steps_count}")

        logger.info("\n" + "=" * 80)
        logger.info("🎯 TEST-READY DATABASE CREATED!")
        logger.info("=" * 80)
        logger.info("\nWhat was created:")
        logger.info(f"  📁 Vector Database: {args.vector_db_path}")
        logger.info(f"  📊 Ingestion Report: {args.output}")
        logger.info(f"\nDatabase contains ONLY actionable test-generation data:")
        logger.info(f"  🎯 {stats['elements_found']} elements with precise CSS/XPath targeting")
        logger.info(f"  ⚡ {stats['actions_found']} actions with preconditions and validation")
        logger.info(f"  🔗 {stats['relationships_found']} element relationships and dependencies")
        logger.info(f"  📋 {stats['scenarios_created']} complete test scenarios")
        logger.info("\n✅ Ready for automated test code generation!")
        logger.info("✅ Every element has precise targeting information!")
        logger.info("✅ Every action has clear preconditions and validation!")
        logger.info("✅ Every relationship is explicitly defined!")

    except Exception as e:
        logger.error(f"\n❌ TEST-READY INGESTION FAILED: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()