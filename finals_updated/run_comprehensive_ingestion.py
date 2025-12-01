#!/usr/bin/env python3
"""
Run Comprehensive Ingestion on Your ReScript Repository

This script will:
1. Scan your entire repository
2. Extract EVERYTHING at all levels
3. Build complete vector DB (10GB+ is OK)
4. Build complete graph DB with all relationships
5. Verify all selectors
6. Generate confidence scores

Usage:
    python run_comprehensive_ingestion.py --repo /path/to/your/rescript/repo
    python run_comprehensive_ingestion.py --repo /path/to/your/rescript/repo --module PaymentLinks
"""

import sys
import argparse
import logging
import json
from pathlib import Path
from datetime import datetime

# Add improvements directory to path
sys.path.append(str(Path(__file__).parent))

from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description='Run comprehensive repository ingestion')

    parser.add_argument('--repo', type=str, required=True,
                       help='Path to ReScript repository')
    parser.add_argument('--module', type=str, nargs='+',
                       help='Target modules (e.g., PaymentLinks Merchants). Leave empty for all.')
    parser.add_argument('--vector-db-path', type=str, default='./comprehensive_vector_db',
                       help='Path to store vector database')
    parser.add_argument('--min-confidence', type=float, default=0.7,
                       help='Minimum selector confidence threshold')
    parser.add_argument('--output-report', type=str, default='./ingestion_report.json',
                       help='Path to save ingestion report')

    args = parser.parse_args()

    logger.info("=" * 80)
    logger.info("COMPREHENSIVE REPOSITORY INGESTION")
    logger.info("=" * 80)
    logger.info(f"Repository: {args.repo}")
    logger.info(f"Target modules: {args.module or 'ALL'}")
    logger.info(f"Vector DB path: {args.vector_db_path}")
    logger.info(f"Min confidence: {args.min_confidence}")
    logger.info("=" * 80)

    # Verify repository exists
    repo_path = Path(args.repo)
    if not repo_path.exists():
        logger.error(f"❌ Repository path does not exist: {args.repo}")
        sys.exit(1)

    logger.info(f"✅ Repository found: {args.repo}")

    # Initialize comprehensive system
    logger.info("🔧 Initializing comprehensive vector+graph system...")
    system = ComprehensiveVectorGraphSystem(vector_db_path=args.vector_db_path)

    # Run comprehensive ingestion
    logger.info("🚀 Starting comprehensive ingestion...")
    logger.info("⚠️  This may take a while and create a large database (10GB+ is normal)")
    logger.info("⚠️  The larger the database, the more accurate the results!")

    start_time = datetime.now()

    try:
        ingestion_stats = system.ingest_repository_comprehensive(
            repo_path=args.repo,
            target_modules=args.module
        )

        duration = (datetime.now() - start_time).total_seconds()

        logger.info("=" * 80)
        logger.info(f"✅ INGESTION COMPLETED in {duration:.2f} seconds")
        logger.info("=" * 80)

        # Print detailed stats
        logger.info("\n📊 INGESTION STATISTICS:")
        logger.info(f"  Files processed: {ingestion_stats['files_processed']}")
        logger.info(f"  Components extracted: {ingestion_stats['components_extracted']}")
        logger.info(f"  Functions extracted: {ingestion_stats['functions_extracted']}")
        logger.info(f"  Fields extracted: {ingestion_stats['fields_extracted']}")
        logger.info(f"  Selectors generated: {ingestion_stats['selectors_generated']}")
        logger.info(f"  Relationships mapped: {ingestion_stats['relationships_mapped']}")

        if ingestion_stats.get('errors'):
            logger.warning(f"\n⚠️  {len(ingestion_stats['errors'])} errors occurred:")
            for error in ingestion_stats['errors'][:5]:  # Show first 5
                logger.warning(f"  - {error['file']}: {error['error']}")

        # Get system stats
        logger.info("\n📈 SYSTEM STATISTICS:")
        sys_stats = system.get_system_stats()
        logger.info(json.dumps(sys_stats, indent=2))

        # Query fields for each module
        if args.module:
            for module in args.module:
                logger.info(f"\n🔍 FIELDS FOR MODULE: {module}")
                fields = system.query_fields_for_module(module, min_confidence=args.min_confidence)

                logger.info(f"Found {len(fields)} fields with confidence >= {args.min_confidence}")

                for field in fields[:20]:  # Show first 20
                    logger.info(f"\n  📋 Field: {field['field_name']}")
                    logger.info(f"     Type: {field['field_type']}")
                    logger.info(f"     Required: {field['required']}")
                    logger.info(f"     Component: {field['component_name']}")
                    logger.info(f"     File: {field['file_path']}:{field['line_number']}")

                    if field.get('primary_selector'):
                        sel = field['primary_selector']
                        logger.info(f"     Primary Selector: {sel['selector']}")
                        logger.info(f"     Confidence: {sel['confidence']:.2f}")
                        logger.info(f"     Type: {sel['type']}")

                    if len(field['selectors']) > 1:
                        logger.info(f"     Fallback selectors: {len(field['selectors']) - 1}")

        # Save comprehensive report
        report = {
            "ingestion_stats": ingestion_stats,
            "system_stats": sys_stats,
            "configuration": {
                "repo_path": args.repo,
                "target_modules": args.module,
                "vector_db_path": args.vector_db_path,
                "min_confidence": args.min_confidence
            },
            "timestamp": datetime.now().isoformat(),
            "duration_seconds": duration
        }

        # Add field details for each module
        if args.module:
            report["module_fields"] = {}
            for module in args.module:
                fields = system.query_fields_for_module(module, min_confidence=args.min_confidence)
                report["module_fields"][module] = {
                    "total_fields": len(fields),
                    "fields": fields
                }

        with open(args.output_report, 'w') as f:
            json.dump(report, f, indent=2)

        logger.info(f"\n💾 Report saved to: {args.output_report}")

        # Summary
        logger.info("\n" + "=" * 80)
        logger.info("✅ INGESTION COMPLETE!")
        logger.info("=" * 80)
        logger.info("\nWhat was created:")
        logger.info(f"  📁 Vector Database: {args.vector_db_path}")
        logger.info(f"  📊 Ingestion Report: {args.output_report}")
        logger.info(f"\nDatabase contains:")
        logger.info(f"  {ingestion_stats['components_extracted']} components")
        logger.info(f"  {ingestion_stats['fields_extracted']} form fields")
        logger.info(f"  {ingestion_stats['selectors_generated']} selector candidates")
        logger.info(f"  {ingestion_stats['relationships_mapped']} relationships")
        logger.info("\n✅ Ready to generate accurate tests!")

    except Exception as e:
        logger.error(f"\n❌ INGESTION FAILED: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
