#!/usr/bin/env python3
"""
Frontend Repository Analysis Script
Analyzes the ReScript Euler Dashboard and populates databases
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from ingestion.rescript_analyzer import ReScriptAnalyzer
from databases.db_manager import DatabaseManager
from core.config import Config
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def analyze_frontend_repo():
    """Analyze the ReScript frontend repository and populate databases"""

    logger.info("🚀 Starting Frontend Repository Analysis")

    try:
        # Load configuration
        config = Config()

        # Validate frontend repo path
        if not config.FRONTEND_REPO_PATH:
            logger.error("❌ FRONTEND_REPO_PATH not configured in .env file")
            logger.info("Please set: FRONTEND_REPO_PATH=/path/to/rescript-euler-dashboard")
            return False

        if not os.path.exists(config.FRONTEND_REPO_PATH):
            logger.error(f"❌ Frontend repository not found: {config.FRONTEND_REPO_PATH}")
            return False

        logger.info(f"📁 Analyzing repository: {config.FRONTEND_REPO_PATH}")

        # Initialize database manager with data directory
        db_config = {
            "vector_db": {
                "persist_directory": str(Path("./data/vector/chroma_data"))
            },
            "graph_db": {
                "uri": "bolt://localhost:7687",
                "username": "neo4j",
                "password": "password"
            },
            "teststore_db": {
                "host": "localhost",
                "port": 5433,
                "database": "test_intelligence",
                "username": "postgres",
                "password": "password"
            }
        }

        db_manager = DatabaseManager(db_config)

        # Check database health before proceeding
        health = db_manager.health_check()
        logger.info(f"📊 Database status: {health.get('overall_status', 'unknown')}")

        if health.get('vector_db', {}).get('status') != 'healthy':
            logger.warning("⚠️ Vector DB not healthy, but proceeding...")

        # Initialize ReScript analyzer
        analyzer = ReScriptAnalyzer(config.FRONTEND_REPO_PATH, db_manager)

        # Run the analysis
        results = analyzer.analyze_repository()

        # Display results
        print("\n" + "="*60)
        print("📋 ANALYSIS RESULTS SUMMARY")
        print("="*60)
        print(f"📁 Total files processed:     {results['total_files']}")
        print(f"🧩 Components analyzed:       {results['components_analyzed']}")
        print(f"🔗 Import relationships:      {results['imports_mapped']}")
        print(f"🧭 Navigation flows:          {results['navigation_flows']}")
        print(f"⚠️  Errors encountered:       {len(results['errors'])}")

        if results['errors']:
            print("\n❌ Errors:")
            for error in results['errors'][:5]:  # Show first 5 errors
                print(f"   • {error}")

        # Final database health check
        final_health = db_manager.health_check()
        print(f"\n📊 Final database status:     {final_health.get('overall_status', 'unknown')}")

        # Show vector DB stats
        vector_stats = final_health.get('vector_db', {})
        if isinstance(vector_stats, dict):
            print(f"   📊 Components stored:       {vector_stats.get('components', 0)}")
            print(f"   📊 DOM elements stored:     {vector_stats.get('dom_elements', 0)}")

        db_manager.close_all_connections()

        if results['components_analyzed'] > 0:
            logger.info("🎉 Frontend repository analysis completed successfully!")
            logger.info(f"✅ Successfully analyzed {results['components_analyzed']} components")
            logger.info("💡 You can now use the test generation system with this repository data")
            return True
        else:
            logger.warning("⚠️  No components were analyzed. Check your repository structure.")
            return False

    except Exception as e:
        logger.error(f"❌ Analysis failed: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = analyze_frontend_repo()
    sys.exit(0 if success else 1)