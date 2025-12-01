#!/usr/bin/env python3
"""
COMPLETE UNIFIED PIPELINE

Runs the complete comprehensive pipeline:
1. Setup/verify comprehensive DB
2. Ingest repository (if needed)
3. Generate tests for module
4. Verify tests (anti-hallucination)
5. Output verified tests

ONE COMMAND TO RULE THEM ALL!

Usage:
    # First time (setup + ingest + generate):
    python run_complete_pipeline.py --repo /path/to/repo --module PaymentLinks --flow "create payment link"

    # Subsequent runs (just generate from existing DB):
    python run_complete_pipeline.py --repo /path/to/repo --module PaymentLinks --flow "create payment link" --skip-ingest
"""

import sys
import os
import argparse
import logging
import json
from pathlib import Path
from datetime import datetime

# Add to path
sys.path.append(str(Path(__file__).parent))

from setup_comprehensive_database import setup_vector_db, verify_database_setup
from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem
from improvements.verification_anti_hallucination_system import VerificationAntiHallucinationSystem
from core.enhanced_agent_orchestrator import EnhancedAgentOrchestrator

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(
        description='Run complete comprehensive pipeline',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # First time setup and run:
  python run_complete_pipeline.py --repo ~/projects/my-repo --module PaymentLinks --flow "create payment link"

  # Subsequent runs (skip ingestion):
  python run_complete_pipeline.py --repo ~/projects/my-repo --module PaymentLinks --flow "create payment link" --skip-ingest

  # Custom settings:
  python run_complete_pipeline.py --repo ~/projects/my-repo --module PaymentLinks --flow "create payment link" --min-confidence 0.8 --output ./tests
        '''
    )

    parser.add_argument('--repo', type=str, required=True,
                       help='Path to ReScript repository (REQUIRED)')
    parser.add_argument('--module', type=str, required=True,
                       help='Module name to generate tests for (REQUIRED)')
    parser.add_argument('--flow', type=str, required=True,
                       help='User flow description (REQUIRED)')

    parser.add_argument('--vector-db-path', type=str, default='./comprehensive_vector_db',
                       help='Path to vector database')
    parser.add_argument('--skip-setup', action='store_true',
                       help='Skip database setup (use if DB already exists)')
    parser.add_argument('--skip-ingest', action='store_true',
                       help='Skip repository ingestion (use if already ingested)')
    parser.add_argument('--skip-verify', action='store_true',
                       help='Skip test verification (not recommended!)')

    parser.add_argument('--min-confidence', type=float, default=0.7,
                       help='Minimum selector confidence threshold')
    parser.add_argument('--output', type=str, default='./generated_tests',
                       help='Output directory for generated tests')

    args = parser.parse_args()

    logger.info("=" * 80)
    logger.info("🚀 COMPLETE COMPREHENSIVE PIPELINE")
    logger.info("=" * 80)
    logger.info(f"Repository: {args.repo}")
    logger.info(f"Module: {args.module}")
    logger.info(f"Flow: {args.flow}")
    logger.info(f"Vector DB: {args.vector_db_path}")
    logger.info(f"Min Confidence: {args.min_confidence}")
    logger.info(f"Output: {args.output}")
    logger.info("=" * 80)

    # Verify repository exists
    if not Path(args.repo).exists():
        logger.error(f"❌ Repository path does not exist: {args.repo}")
        sys.exit(1)

    start_time = datetime.now()

    # ========================================================================
    # PHASE 1: SETUP DATABASE
    # ========================================================================
    if not args.skip_setup:
        logger.info("\n" + "=" * 80)
        logger.info("PHASE 1: DATABASE SETUP")
        logger.info("=" * 80)

        # Check if DB already exists
        if Path(args.vector_db_path).exists():
            logger.info("📁 Vector DB path exists - verifying...")
            verification = verify_database_setup(args.vector_db_path)

            if verification["status"] == "ready":
                logger.info("✅ Existing database verified - ready to use!")
            else:
                logger.warning("⚠️  Existing database incomplete - recreating...")
                setup_success = setup_vector_db(args.vector_db_path)

                if not setup_success:
                    logger.error("❌ Database setup failed")
                    sys.exit(1)
        else:
            logger.info("📁 Creating new vector database...")
            setup_success = setup_vector_db(args.vector_db_path)

            if not setup_success:
                logger.error("❌ Database setup failed")
                sys.exit(1)

        logger.info("✅ Phase 1 complete: Database ready")
    else:
        logger.info("\n⏭️  Skipping database setup (--skip-setup)")

    # ========================================================================
    # PHASE 2: INGEST REPOSITORY
    # ========================================================================
    if not args.skip_ingest:
        logger.info("\n" + "=" * 80)
        logger.info("PHASE 2: REPOSITORY INGESTION")
        logger.info("=" * 80)
        logger.info("⚠️  This may take 5-30 minutes depending on repository size")
        logger.info("⚠️  Database size will be 5-15 GB (this is GOOD for accuracy!)")

        try:
            # Initialize comprehensive system
            comprehensive_system = ComprehensiveVectorGraphSystem(
                vector_db_path=args.vector_db_path
            )

            # Run comprehensive ingestion
            logger.info(f"\n🔍 Ingesting repository: {args.repo}")
            ingestion_stats = comprehensive_system.ingest_repository_comprehensive(
                repo_path=args.repo,
                target_modules=[args.module] if args.module else None
            )

            logger.info("\n📊 Ingestion Statistics:")
            logger.info(f"  Files processed: {ingestion_stats['files_processed']}")
            logger.info(f"  Components extracted: {ingestion_stats['components_extracted']}")
            logger.info(f"  Functions extracted: {ingestion_stats['functions_extracted']}")
            logger.info(f"  Fields extracted: {ingestion_stats['fields_extracted']}")
            logger.info(f"  Selectors generated: {ingestion_stats['selectors_generated']}")
            logger.info(f"  Relationships mapped: {ingestion_stats['relationships_mapped']}")
            logger.info(f"  Duration: {ingestion_stats.get('duration_seconds', 0):.2f}s")

            if ingestion_stats.get('errors'):
                logger.warning(f"\n⚠️  {len(ingestion_stats['errors'])} errors occurred during ingestion")
                for error in ingestion_stats['errors'][:5]:
                    logger.warning(f"  - {error.get('file', '')}: {error.get('error', '')}")

            logger.info("\n✅ Phase 2 complete: Repository ingested")

            # Save ingestion report
            report_path = Path(args.output) / "ingestion_report.json"
            report_path.parent.mkdir(exist_ok=True, parents=True)
            with open(report_path, 'w') as f:
                json.dump(ingestion_stats, f, indent=2)
            logger.info(f"💾 Ingestion report saved: {report_path}")

        except Exception as e:
            logger.error(f"❌ Ingestion failed: {e}", exc_info=True)
            sys.exit(1)
    else:
        logger.info("\n⏭️  Skipping repository ingestion (--skip-ingest)")

    # ========================================================================
    # PHASE 3: GENERATE TESTS
    # ========================================================================
    logger.info("\n" + "=" * 80)
    logger.info("PHASE 3: TEST GENERATION")
    logger.info("=" * 80)

    try:
        # Initialize enhanced orchestrator
        logger.info("🔧 Initializing Enhanced Agent Orchestrator...")
        orchestrator = EnhancedAgentOrchestrator(
            vector_db_path=args.vector_db_path,
            repo_path=args.repo if not args.skip_verify else None
        )

        # Execute comprehensive pipeline
        logger.info(f"\n🎯 Generating tests for: {args.module} - {args.flow}")
        result = orchestrator.execute_comprehensive_pipeline(
            module_name=args.module,
            user_flow=args.flow,
            min_confidence=args.min_confidence
        )

        if result["status"] != "completed":
            logger.error(f"❌ Test generation failed: {result.get('error', 'Unknown error')}")
            sys.exit(1)

        logger.info("\n📊 Test Generation Results:")
        logger.info(f"  Fields found: {result.get('fields_found', 0)}")
        logger.info(f"  Sections: {len(result.get('sections', {}))}")
        for section, count in result.get('sections', {}).items():
            logger.info(f"    - {section}: {count} fields")
        logger.info(f"  Scenarios generated: {result.get('scenarios_generated', 0)}")

        logger.info("\n✅ Phase 3 complete: Tests generated")

    except Exception as e:
        logger.error(f"❌ Test generation failed: {e}", exc_info=True)
        sys.exit(1)

    # ========================================================================
    # PHASE 4: VERIFY TESTS (Anti-Hallucination)
    # ========================================================================
    if not args.skip_verify:
        logger.info("\n" + "=" * 80)
        logger.info("PHASE 4: TEST VERIFICATION (Anti-Hallucination)")
        logger.info("=" * 80)

        verification = result.get('verification', {})

        if verification.get('status') == 'skipped':
            logger.warning("⚠️  Verification was skipped (no repo path)")
        elif verification.get('passed'):
            logger.info("✅ ✅ ✅ VERIFICATION PASSED! ✅ ✅ ✅")
            logger.info(f"\nConfidence: {verification.get('confidence', 0):.1%}")
            logger.info(f"Verified checks: {verification.get('verified_count', 0)}")
            logger.info(f"Failed checks: {verification.get('failed_count', 0)}")
            logger.info(f"Hallucinations detected: {verification.get('hallucinations', 0)}")

            if verification.get('issues'):
                logger.error(f"\n❌ Issues found ({len(verification['issues'])}):")
                for issue in verification['issues']:
                    logger.error(f"  - {issue}")

            if verification.get('warnings'):
                logger.warning(f"\n⚠️  Warnings ({len(verification['warnings'])}):")
                for warning in verification['warnings'][:10]:
                    logger.warning(f"  - {warning}")
                if len(verification['warnings']) > 10:
                    logger.warning(f"  ... and {len(verification['warnings']) - 10} more warnings")

            logger.info("\n✅ Phase 4 complete: Tests verified")
        else:
            logger.error("❌ VERIFICATION FAILED")
            logger.error(f"Confidence: {verification.get('confidence', 0):.1%}")
            logger.error("\nIssues:")
            for issue in verification.get('issues', []):
                logger.error(f"  - {issue}")
            logger.warning("\n⚠️  Tests may contain hallucinations - review before using!")

    else:
        logger.warning("\n⏭️  Skipping test verification (--skip-verify)")
        logger.warning("⚠️  WARNING: Tests not verified! May contain hallucinations!")

    # ========================================================================
    # PHASE 5: SAVE OUTPUT
    # ========================================================================
    logger.info("\n" + "=" * 80)
    logger.info("PHASE 5: SAVE OUTPUT")
    logger.info("=" * 80)

    output_dir = Path(args.output)
    output_dir.mkdir(exist_ok=True, parents=True)

    # Save scenarios JSON
    scenarios_file = output_dir / f"{args.module}_scenarios.json"
    with open(scenarios_file, 'w') as f:
        json.dump(result, f, indent=2)
    logger.info(f"✅ Scenarios saved: {scenarios_file}")

    # Save Playwright test code
    test_file = output_dir / f"{args.module}.spec.ts"
    with open(test_file, 'w') as f:
        f.write(result.get('test_code', ''))
    logger.info(f"✅ Test code saved: {test_file}")

    # Save verification report
    if result.get('verification'):
        verification_file = output_dir / f"{args.module}_verification.json"
        with open(verification_file, 'w') as f:
            json.dump(result['verification'], f, indent=2)
        logger.info(f"✅ Verification report saved: {verification_file}")

    logger.info("\n✅ Phase 5 complete: Output saved")

    # ========================================================================
    # FINAL SUMMARY
    # ========================================================================
    duration = (datetime.now() - start_time).total_seconds()

    logger.info("\n" + "=" * 80)
    logger.info("✅ ✅ ✅ PIPELINE COMPLETED SUCCESSFULLY! ✅ ✅ ✅")
    logger.info("=" * 80)

    logger.info(f"\nTotal Duration: {duration:.2f} seconds")

    logger.info(f"\n📊 Results Summary:")
    logger.info(f"  Module: {args.module}")
    logger.info(f"  Flow: {args.flow}")
    logger.info(f"  Fields found: {result.get('fields_found', 0)}")
    logger.info(f"  Scenarios generated: {result.get('scenarios_generated', 0)}")

    if result.get('verification'):
        ver = result['verification']
        logger.info(f"  Verification confidence: {ver.get('confidence', 0):.1%}")
        logger.info(f"  Hallucinations: {ver.get('hallucinations', 0)}")

    logger.info(f"\n📁 Generated Files:")
    logger.info(f"  📄 {scenarios_file}")
    logger.info(f"  📄 {test_file}")
    if result.get('verification'):
        logger.info(f"  📄 {verification_file}")

    logger.info(f"\n🚀 Next Steps:")
    logger.info(f"  1. Review generated tests: {test_file}")
    logger.info(f"  2. Run tests: npx playwright test {test_file}")

    if result.get('verification', {}).get('passed'):
        logger.info(f"\n✅ Tests are verified and ready to use!")
    else:
        logger.warning(f"\n⚠️  Review verification report before using tests")

    logger.info("\n" + "=" * 80)


if __name__ == "__main__":
    main()
