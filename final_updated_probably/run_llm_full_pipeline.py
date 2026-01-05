#!/usr/bin/env python3
"""
Complete LLM-Based Ingestion Pipeline

Runs both phases:
1. LLM Pattern Extraction (Phase 1)
2. Database Ingestion (Phase 2)

Usage:
    python run_llm_full_pipeline.py --repo /path/to/repo
    python run_llm_full_pipeline.py --repo /path/to/repo --modules PaymentLinks Merchants
"""

import sys
import argparse
import subprocess
import logging
from pathlib import Path
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def run_phase_1(repo_path: str, modules: list, api_key: str, output_json: str) -> bool:
    """
    Run Phase 1: LLM Pattern Extraction

    Args:
        repo_path: Path to ReScript repository
        modules: Target modules (optional)
        api_key: OpenAI API key
        output_json: Output JSON path

    Returns:
        Success status
    """
    logger.info("=" * 80)
    logger.info("🧠 PHASE 1: LLM PATTERN EXTRACTION")
    logger.info("=" * 80)

    cmd = [
        sys.executable,
        "improvements/llm_pattern_relationship_extractor.py",
        "--repo", repo_path,
        "--output", output_json
    ]

    if modules:
        cmd.extend(["--modules"] + modules)

    if api_key:
        cmd.extend(["--api-key", api_key])

    logger.info(f"Running: {' '.join(cmd)}")

    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        logger.info(result.stdout)
        if result.stderr:
            logger.debug(result.stderr)
        logger.info("✅ Phase 1 completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"❌ Phase 1 failed: {e}")
        logger.error(f"stdout: {e.stdout}")
        logger.error(f"stderr: {e.stderr}")
        return False


def run_phase_2(repo_path: str, patterns_json: str, modules: list, vector_db: str) -> bool:
    """
    Run Phase 2: Database Ingestion

    Args:
        repo_path: Path to ReScript repository
        patterns_json: Path to patterns JSON
        modules: Target modules (optional)
        vector_db: Vector DB path

    Returns:
        Success status
    """
    logger.info("\n" + "=" * 80)
    logger.info("📦 PHASE 2: DATABASE INGESTION")
    logger.info("=" * 80)

    cmd = [
        sys.executable,
        "run_enhanced_ingestion.py",
        "--repo", repo_path,
        "--patterns-json", patterns_json,
        "--vector-db-path", vector_db
    ]

    if modules:
        cmd.extend(["--modules"] + modules)

    logger.info(f"Running: {' '.join(cmd)}")

    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        logger.info(result.stdout)
        if result.stderr:
            logger.debug(result.stderr)
        logger.info("✅ Phase 2 completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"❌ Phase 2 failed: {e}")
        logger.error(f"stdout: {e.stdout}")
        logger.error(f"stderr: {e.stderr}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description='Complete LLM-Based Ingestion Pipeline (Phase 1 + Phase 2)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Full pipeline with all files
  python run_llm_full_pipeline.py --repo /path/to/repo

  # Target specific modules
  python run_llm_full_pipeline.py --repo /path/to/repo --modules PaymentLinks Merchants

  # Custom paths
  python run_llm_full_pipeline.py --repo /path/to/repo --patterns-json patterns.json --vector-db ./vector_db

  # Provide API key directly
  python run_llm_full_pipeline.py --repo /path/to/repo --api-key your-openai-key
        """
    )

    parser.add_argument('--repo', type=str, required=True,
                       help='Path to ReScript repository')
    parser.add_argument('--modules', type=str, nargs='+',
                       help='Target modules (e.g., PaymentLinks Merchants)')
    parser.add_argument('--patterns-json', type=str, default='./patterns_and_relationships.json',
                       help='Path to patterns JSON (output of Phase 1)')
    parser.add_argument('--vector-db', type=str, default='./llm_enhanced_vector_db',
                       help='Path to vector database')
    parser.add_argument('--api-key', type=str, help='OpenAI API key (or set OPENAI_API_KEY env var)')
    parser.add_argument('--skip-phase-1', action='store_true',
                       help='Skip Phase 1 if patterns JSON already exists')
    parser.add_argument('--skip-phase-2', action='store_true',
                       help='Skip Phase 2 (only run Phase 1)')

    args = parser.parse_args()

    # Validate repository
    if not Path(args.repo).exists():
        logger.error(f"❌ Repository path does not exist: {args.repo}")
        sys.exit(1)

    logger.info("=" * 80)
    logger.info("🚀 COMPLETE LLM-BASED INGESTION PIPELINE")
    logger.info("=" * 80)
    logger.info(f"Repository: {args.repo}")
    logger.info(f"Target modules: {args.modules or 'ALL'}")
    logger.info(f"Patterns JSON: {args.patterns_json}")
    logger.info(f"Vector DB: {args.vector_db}")
    logger.info(f"Skip Phase 1: {args.skip_phase_1}")
    logger.info(f"Skip Phase 2: {args.skip_phase_2}")
    logger.info("=" * 80)

    start_time = datetime.now()
    phase_1_success = True
    phase_2_success = True

    # Phase 1: LLM Pattern Extraction
    if not args.skip_phase_1:
        phase_1_success = run_phase_1(
            repo_path=args.repo,
            modules=args.modules,
            api_key=args.api_key,
            output_json=args.patterns_json
        )

        if not phase_1_success:
            logger.error("\n❌ Pipeline stopped: Phase 1 failed")
            sys.exit(1)
    else:
        logger.info("⏭️  Skipping Phase 1 (using existing patterns JSON)")

        if not Path(args.patterns_json).exists():
            logger.error(f"❌ Patterns JSON not found: {args.patterns_json}")
            logger.error("   Cannot skip Phase 1 without existing patterns")
            sys.exit(1)

        logger.info(f"✅ Using existing patterns JSON: {args.patterns_json}")

    # Phase 2: Database Ingestion
    if not args.skip_phase_2:
        phase_2_success = run_phase_2(
            repo_path=args.repo,
            patterns_json=args.patterns_json,
            modules=args.modules,
            vector_db=args.vector_db
        )

        if not phase_2_success:
            logger.error("\n❌ Pipeline stopped: Phase 2 failed")
            sys.exit(1)
    else:
        logger.info("⏭️  Skipping Phase 2")

    # Final summary
    duration = (datetime.now() - start_time).total_seconds()

    logger.info("\n" + "=" * 80)
    logger.info("✅ COMPLETE PIPELINE FINISHED")
    logger.info("=" * 80)
    logger.info(f"⏱️  Total duration: {duration:.2f}s ({duration/60:.2f} minutes)")
    logger.info("\n📊 Phase Status:")
    logger.info(f"  Phase 1 (LLM Extraction): {'✅ Success' if phase_1_success else '❌ Failed'}")
    logger.info(f"  Phase 2 (Database Ingestion): {'✅ Success' if phase_2_success else '❌ Skipped/Fail'}")
    logger.info("\n📁 Output:")
    logger.info(f"  Patterns JSON: {args.patterns_json}")
    logger.info(f"  Vector DB: {args.vector_db}")
    logger.info("\n✅ Ready for test generation!")


if __name__ == "__main__":
    main()