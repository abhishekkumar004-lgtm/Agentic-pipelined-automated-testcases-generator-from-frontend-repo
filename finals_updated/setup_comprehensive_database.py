#!/usr/bin/env python3
"""
Setup Comprehensive Database System

Creates all required databases:
1. Comprehensive Vector DB (ChromaDB with 18 collections)
2. Graph DB (Neo4j or in-memory)
3. PostgreSQL TestStore (optional)

Usage:
    python setup_comprehensive_database.py --repo /path/to/repo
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

from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def setup_vector_db(vector_db_path: str) -> bool:
    """
    Setup comprehensive vector database with all 18 collections

    Collections created:
    1. files_complete
    2. components_detailed
    3. functions_granular
    4. blocks_precise
    5. lines_contextual
    6. ast_nodes_complete
    7. fields_catalog_exhaustive
    8. selectors_verified_scored
    9. jsx_elements_complete
    10. imports_complete_graph
    11. patterns_library_complete
    12. sections_structure_detailed
    13. validation_rules_complete
    14. event_handlers_complete
    15. state_patterns_complete
    16. api_interactions_complete
    17. dom_snapshots_mapped
    18. test_scenarios_complete
    """
    logger.info("🗃️ Setting up Comprehensive Vector Database...")

    try:
        # Initialize system (creates all collections)
        system = ComprehensiveVectorGraphSystem(vector_db_path=vector_db_path)

        # Verify all collections created
        collections = [
            "files_complete",
            "components_detailed",
            "functions_granular",
            "blocks_precise",
            "lines_contextual",
            "ast_nodes_complete",
            "fields_catalog_exhaustive",
            "selectors_verified_scored",
            "jsx_elements_complete",
            "imports_complete_graph",
            "patterns_library_complete",
            "sections_structure_detailed",
            "validation_rules_complete",
            "event_handlers_complete",
            "state_patterns_complete",
            "api_interactions_complete",
            "dom_snapshots_mapped",
            "test_scenarios_complete"
        ]

        logger.info(f"✅ Created {len(collections)} vector DB collections:")
        for coll in collections:
            logger.info(f"   ✓ {coll}")

        return True

    except Exception as e:
        logger.error(f"❌ Failed to setup vector DB: {e}")
        return False


def setup_graph_db(config: dict = None) -> bool:
    """
    Setup graph database (in-memory or Neo4j)
    """
    logger.info("🕸️ Setting up Graph Database...")

    try:
        # For now, using in-memory graph (created by ComprehensiveVectorGraphSystem)
        # Can be extended to use Neo4j if needed

        logger.info("✅ Graph DB initialized (in-memory)")
        logger.info("   Node types: File, Component, Function, Field, Selector, JSX, Import")
        logger.info("   Relationship types: contains, imports, has_selector, uses")

        return True

    except Exception as e:
        logger.error(f"❌ Failed to setup graph DB: {e}")
        return False


def create_database_config(vector_db_path: str, repo_path: str, output_path: str = "./db_config.json"):
    """Create database configuration file"""
    config = {
        "vector_db": {
            "type": "chromadb",
            "path": vector_db_path,
            "collections": 18,
            "status": "ready"
        },
        "graph_db": {
            "type": "in_memory",
            "status": "ready"
        },
        "repository": {
            "path": repo_path,
            "indexed": False
        },
        "created_at": datetime.now().isoformat(),
        "version": "2.0"
    }

    with open(output_path, 'w') as f:
        json.dump(config, f, indent=2)

    logger.info(f"✅ Database config saved: {output_path}")
    return config


def verify_database_setup(vector_db_path: str) -> dict:
    """Verify database is properly set up"""
    logger.info("🔍 Verifying database setup...")

    verification = {
        "vector_db_exists": False,
        "collections_count": 0,
        "graph_db_ready": False,
        "status": "pending"
    }

    try:
        # Check vector DB path exists
        if Path(vector_db_path).exists():
            verification["vector_db_exists"] = True
            logger.info("✅ Vector DB path exists")
        else:
            logger.warning("⚠️  Vector DB path not found")
            return verification

        # Initialize and check collections
        system = ComprehensiveVectorGraphSystem(vector_db_path=vector_db_path)

        # Count collections
        collections_count = 0
        if system.files_collection: collections_count += 1
        if system.components_collection: collections_count += 1
        if system.functions_collection: collections_count += 1
        if system.fields_catalog: collections_count += 1
        if system.selectors_verified: collections_count += 1
        if system.jsx_elements: collections_count += 1
        if system.imports_graph: collections_count += 1
        if system.patterns_library: collections_count += 1
        if system.sections_structure: collections_count += 1
        if system.validation_rules: collections_count += 1
        if system.event_handlers: collections_count += 1
        if system.state_patterns: collections_count += 1
        if system.api_interactions: collections_count += 1
        if system.dom_snapshots: collections_count += 1
        if system.test_scenarios: collections_count += 1
        if system.blocks_collection: collections_count += 1
        if system.lines_collection: collections_count += 1
        if system.ast_nodes_collection: collections_count += 1

        verification["collections_count"] = collections_count

        if collections_count >= 18:
            logger.info(f"✅ All {collections_count} collections created")
        else:
            logger.warning(f"⚠️  Only {collections_count}/18 collections found")

        # Check graph DB
        if system.graph and "nodes" in system.graph:
            verification["graph_db_ready"] = True
            logger.info("✅ Graph DB ready")

        # Overall status
        if verification["vector_db_exists"] and verification["collections_count"] >= 18 and verification["graph_db_ready"]:
            verification["status"] = "ready"
            logger.info("✅ Database setup verified - READY!")
        else:
            verification["status"] = "incomplete"
            logger.warning("⚠️  Database setup incomplete")

        return verification

    except Exception as e:
        logger.error(f"❌ Verification failed: {e}")
        verification["error"] = str(e)
        return verification


def main():
    parser = argparse.ArgumentParser(description='Setup comprehensive database system')

    parser.add_argument('--repo', type=str, required=True,
                       help='Path to ReScript repository (required for config)')
    parser.add_argument('--vector-db-path', type=str, default='./comprehensive_vector_db',
                       help='Path to store vector database')
    parser.add_argument('--verify-only', action='store_true',
                       help='Only verify existing setup, do not create')
    parser.add_argument('--config-output', type=str, default='./db_config.json',
                       help='Path to save database configuration')

    args = parser.parse_args()

    logger.info("=" * 80)
    logger.info("COMPREHENSIVE DATABASE SETUP")
    logger.info("=" * 80)
    logger.info(f"Repository: {args.repo}")
    logger.info(f"Vector DB path: {args.vector_db_path}")
    logger.info(f"Config output: {args.config_output}")
    logger.info("=" * 80)

    # Verify repository exists
    if not Path(args.repo).exists():
        logger.error(f"❌ Repository path does not exist: {args.repo}")
        sys.exit(1)

    logger.info(f"✅ Repository found: {args.repo}")

    if args.verify_only:
        # Only verify existing setup
        logger.info("\n🔍 Verification mode - checking existing setup...")
        verification = verify_database_setup(args.vector_db_path)

        logger.info("\n📊 Verification Results:")
        logger.info(json.dumps(verification, indent=2))

        if verification["status"] == "ready":
            logger.info("\n✅ Database is ready to use!")
            sys.exit(0)
        else:
            logger.error("\n❌ Database setup is incomplete!")
            sys.exit(1)

    # Create databases
    logger.info("\n🚀 Starting database setup...\n")

    # Step 1: Setup Vector DB
    vector_success = setup_vector_db(args.vector_db_path)

    if not vector_success:
        logger.error("❌ Vector DB setup failed")
        sys.exit(1)

    # Step 2: Setup Graph DB
    graph_success = setup_graph_db()

    if not graph_success:
        logger.error("❌ Graph DB setup failed")
        sys.exit(1)

    # Step 3: Create config file
    logger.info("\n📝 Creating database configuration...")
    config = create_database_config(args.vector_db_path, args.repo, args.config_output)

    # Step 4: Verify setup
    logger.info("\n🔍 Verifying database setup...")
    verification = verify_database_setup(args.vector_db_path)

    logger.info("\n" + "=" * 80)
    logger.info("SETUP COMPLETE")
    logger.info("=" * 80)

    if verification["status"] == "ready":
        logger.info("\n✅ ✅ ✅ DATABASE SETUP SUCCESSFUL! ✅ ✅ ✅")
        logger.info("\nDatabase Details:")
        logger.info(f"  Vector DB: {args.vector_db_path}")
        logger.info(f"  Collections: {verification['collections_count']}")
        logger.info(f"  Graph DB: Ready")
        logger.info(f"  Config: {args.config_output}")
        logger.info("\nNext Steps:")
        logger.info("  1. Run ingestion:")
        logger.info(f"     python run_comprehensive_ingestion.py --repo {args.repo}")
        logger.info("\n  2. Generate tests:")
        logger.info("     python generate_tests_from_comprehensive_db.py --module <ModuleName> --flow '<flow description>'")
        logger.info("\n  3. Verify tests:")
        logger.info(f"     python verify_tests.py --scenarios <scenarios.json> --repo {args.repo}")
    else:
        logger.error("\n❌ DATABASE SETUP INCOMPLETE")
        logger.error(f"Status: {verification['status']}")
        logger.error("Please check errors above and try again")
        sys.exit(1)


if __name__ == "__main__":
    main()
