#!/usr/bin/env python3
"""
Verify Generated Tests - Anti-Hallucination Check

Verifies that generated tests have:
- Real fields (no phantom fields)
- Real selectors (verified in code)
- Correct XPaths
- Possible navigation flows
- No hallucinations

Usage:
    python verify_tests.py --scenarios ./generated_tests/PaymentLinks_scenarios.json --repo /path/to/repo
"""

import sys
import json
import argparse
from pathlib import Path
from typing import Dict, List, Any

sys.path.append(str(Path(__file__).parent))

from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem
from improvements.verification_anti_hallucination_system import VerificationAntiHallucinationSystem

import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description='Verify generated tests for hallucinations')

    parser.add_argument('--scenarios', type=str, required=True,
                       help='Path to generated scenarios JSON file')
    parser.add_argument('--repo', type=str, required=True,
                       help='Path to source repository')
    parser.add_argument('--vector-db-path', type=str, default='./comprehensive_vector_db',
                       help='Path to comprehensive vector database')
    parser.add_argument('--output', type=str, default='./verification_report.json',
                       help='Path to save verification report')

    args = parser.parse_args()

    logger.info("=" * 80)
    logger.info("TEST VERIFICATION - ANTI-HALLUCINATION CHECK")
    logger.info("=" * 80)
    logger.info(f"Scenarios: {args.scenarios}")
    logger.info(f"Repository: {args.repo}")
    logger.info(f"Vector DB: {args.vector_db_path}")
    logger.info("=" * 80)

    # Load scenarios
    logger.info(f"📖 Loading scenarios from {args.scenarios}")
    with open(args.scenarios, 'r') as f:
        test_data = json.load(f)

    scenarios = test_data.get('test_scenarios', [])
    module_name = test_data.get('module_name', 'Unknown')

    logger.info(f"✅ Loaded {len(scenarios)} scenarios for module {module_name}")

    # Initialize systems
    logger.info("🔧 Initializing verification system...")
    comprehensive_system = ComprehensiveVectorGraphSystem(vector_db_path=args.vector_db_path)
    verification_system = VerificationAntiHallucinationSystem(comprehensive_system, args.repo)

    # Get fields from vector DB
    logger.info(f"🔍 Querying fields for module {module_name}...")
    fields = comprehensive_system.query_fields_for_module(module_name, min_confidence=0.7)

    logger.info(f"📋 Found {len(fields)} fields in comprehensive DB")

    # Run complete test suite verification
    logger.info("\n🔒 Starting complete test suite verification...")
    logger.info("   This will verify:")
    logger.info("   ✓ All fields are real (exist in code)")
    logger.info("   ✓ All selectors are verified")
    logger.info("   ✓ All navigation flows are possible")
    logger.info("   ✓ No phantom fields or elements")
    logger.info("")

    result = verification_system.verify_complete_test_suite(scenarios, fields)

    # Print results
    logger.info("\n" + "=" * 80)
    logger.info("VERIFICATION RESULTS")
    logger.info("=" * 80)

    if result.passed:
        logger.info("✅ VERIFICATION PASSED!")
    else:
        logger.warning("⚠️  VERIFICATION HAS ISSUES")

    logger.info(f"\nOverall Confidence: {result.confidence:.1%}")
    logger.info(f"Verified Checks: {result.verified_count}")
    logger.info(f"Failed Checks: {result.failed_count}")

    # Details
    logger.info(f"\nTest Suite Details:")
    logger.info(f"  Total scenarios: {result.details.get('total_scenarios', 0)}")
    logger.info(f"  Total fields: {result.details.get('total_fields', 0)}")
    logger.info(f"  Verified fields: {result.details.get('verified_fields', 0)}")
    logger.info(f"  Field coverage: {result.details.get('coverage', 0):.1%}")

    # Phantom fields check
    phantom_fields = result.details.get('phantom_fields', [])
    if phantom_fields:
        logger.error(f"\n❌ PHANTOM FIELDS DETECTED: {len(phantom_fields)}")
        for phantom in phantom_fields:
            logger.error(f"   - {phantom}")
    else:
        logger.info(f"\n✅ No phantom fields detected")

    # Issues
    if result.issues:
        logger.error(f"\n❌ CRITICAL ISSUES ({len(result.issues)}):")
        for issue in result.issues:
            logger.error(f"   - {issue}")
    else:
        logger.info(f"\n✅ No critical issues")

    # Warnings
    if result.warnings:
        logger.warning(f"\n⚠️  WARNINGS ({len(result.warnings)}):")
        for warning in result.warnings[:10]:  # Show first 10
            logger.warning(f"   - {warning}")

        if len(result.warnings) > 10:
            logger.warning(f"   ... and {len(result.warnings) - 10} more warnings")
    else:
        logger.info(f"\n✅ No warnings")

    # Get verification statistics
    stats = verification_system.get_verification_stats()

    logger.info(f"\n📊 VERIFICATION STATISTICS:")
    logger.info(f"  Total verifications: {stats['total_verifications']}")
    logger.info(f"  Passed: {stats['passed_verifications']} ({stats.get('pass_rate', 0):.1%})")
    logger.info(f"  Failed: {stats['failed_verifications']}")
    logger.info(f"  Hallucinations detected: {stats['hallucinations_detected']}")
    logger.info(f"  Average confidence: {stats.get('average_confidence', 0):.1%}")

    # Save verification report
    report = {
        "verification_result": {
            "passed": result.passed,
            "confidence": result.confidence,
            "verified_count": result.verified_count,
            "failed_count": result.failed_count,
            "issues": result.issues,
            "warnings": result.warnings,
            "details": result.details
        },
        "verification_stats": stats,
        "module_name": module_name,
        "scenarios_file": args.scenarios,
        "repository": args.repo,
        "timestamp": str(Path(args.scenarios).stat().st_mtime)
    }

    with open(args.output, 'w') as f:
        json.dump(report, f, indent=2)

    logger.info(f"\n💾 Verification report saved: {args.output}")

    # Final summary
    logger.info("\n" + "=" * 80)

    if result.passed and stats.get('hallucinations_detected', 0) == 0:
        logger.info("✅ ✅ ✅ TEST SUITE VERIFIED - NO HALLUCINATIONS DETECTED! ✅ ✅ ✅")
    elif result.passed:
        logger.warning("⚠️  TEST SUITE PASSED BUT WITH WARNINGS")
    else:
        logger.error("❌ TEST SUITE VERIFICATION FAILED - ISSUES DETECTED")

    logger.info("=" * 80)

    # Return exit code
    if result.passed and len(result.issues) == 0:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
