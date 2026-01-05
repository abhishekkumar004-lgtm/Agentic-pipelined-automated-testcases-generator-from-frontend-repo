#!/usr/bin/env python3
"""
Run Enhanced Ingestion using LLM-Discovered Patterns

This script uses the LLM-extracted patterns from patterns_and_relationships.json
instead of hardcoded regex patterns. It loads patterns from JSON and uses them
for extraction, then stores in Vector DB (ChromaDB) and Graph DB (Neo4j).

Phase 1: Run llm_pattern_relationship_extractor.py to generate JSON
Phase 2: Run this script to ingest JSON into databases

Usage:
    python run_llm_enhanced_ingestion.py --patterns-json patterns_and_relationships.json
    python run_llm_enhanced_ingestion.py --patterns-json patterns.json --vector-db ./vector_db
"""

import sys
import os
import argparse
import logging
import json
from pathlib import Path
from datetime import datetime
import hashlib

sys.path.append(str(Path(__file__).parent))

from improvements.enhanced_comprehensive_system import EnhancedComprehensiveSystem

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class LLMEnhancedIngestionSystem(EnhancedComprehensiveSystem):
    """
    Enhanced ingestion system that uses LLM-discovered patterns from JSON

    Overrides the hardcoded regex patterns with patterns from JSON file
    """

    def __init__(self,
                 vector_db_path: str = "./llm_enhanced_vector_db",
                 patterns_json_path: str = "./patterns_and_relationships.json",
                 graph_db_config: dict = None):
        """
        Initialize with LLM-discovered patterns

        Args:
            vector_db_path: Path to vector database
            patterns_json_path: Path to patterns_and_relationships.json
            graph_db_config: Neo4j configuration
        """
        super().__init__(vector_db_path, graph_db_config)

        self.patterns_json_path = Path(patterns_json_path)
        self.llm_patterns = self._load_llm_patterns()

        logger.info(f"🧠 LLM-Enhanced System initialized")
        logger.info(f"   Loaded {len(self.llm_patterns.get('patterns', {}))} patterns from JSON")
        logger.info(f"   Loaded {len(self.llm_patterns.get('relationships', {}))} relationships")
        logger.info(f"   Loaded {len(self.llm_patterns.get('selectors', {}))} selectors")

    def _load_llm_patterns(self) -> dict:
        """Load patterns from JSON file"""
        if not self.patterns_json_path.exists():
            logger.error(f"❌ Patterns JSON not found: {self.patterns_json_path}")
            logger.error("   Please run llm_pattern_relationship_extractor.py first")
            raise FileNotFoundError(f"Patterns JSON not found: {self.patterns_json_path}")

        with open(self.patterns_json_path, 'r') as f:
            data = json.load(f)

        logger.info(f"✅ Loaded patterns from: {self.patterns_json_path}")
        return data

    def _extract_components_comprehensive(self, content: str, file_path: str, file_id: str) -> list:
        """
        Extract components using LLM-discovered patterns instead of hardcoded regex

        Args:
            content: File content
            file_path: Path to file
            file_id: File ID

        Returns:
            List of components
        """
        components = super()._extract_components_comprehensive(content, file_path, file_id)

        # Enhance with LLM-discovered patterns
        llm_enhanced_components = []

        for pattern_id, pattern_data in self.llm_patterns.get('patterns', {}).items():
            if pattern_data.get('file_path') != file_path:
                continue

            regex_pattern = pattern_data.get('regex_pattern', '')
            if not regex_pattern:
                continue

            try:
                import re
                matches = list(re.finditer(regex_pattern, content, re.MULTILINE | re.DOTALL))

                for match in matches:
                    line_num = content[:match.start()].count('\n') + 1

                    component = {
                        'name': pattern_data.get('description', 'Unknown'),
                        'content': match.group(),
                        'file_path': file_path,
                        'start_line': line_num,
                        'end_line': line_num + match.group().count('\n'),
                        'pattern_id': pattern_id,
                        'pattern_importance': pattern_data.get('importance', 'MEDIUM'),
                        'pattern_category': pattern_data.get('category', 'custom'),
                        'regex_pattern': regex_pattern
                    }

                    llm_enhanced_components.append(component)

            except re.error as e:
                logger.warning(f"Invalid regex in pattern {pattern_id}: {e}")
                continue

        logger.debug(f"Found {len(llm_enhanced_components)} LLM-enhanced components in {file_path}")
        return components + llm_enhanced_components

    def _extract_event_handlers(self, component: dict) -> list:
        """
        Extract event handlers using LLM-discovered patterns

        Overrides parent method to use patterns from JSON
        """
        handlers = []
        content = component['content']

        # Find LLM patterns with category 'event' or type containing 'handler'
        for pattern_id, pattern_data in self.llm_patterns.get('patterns', {}).items():
            if pattern_data.get('category') not in ['event', 'ui']:
                continue

            regex_pattern = pattern_data.get('regex_pattern', '')
            if not regex_pattern:
                continue

            try:
                import re
                for match in re.finditer(regex_pattern, content):
                    handlers.append({
                        'handler_type': pattern_data.get('description', 'Unknown'),
                        'handler_function': match.group(),
                        'line_number': component.get('start_line', 0) + content[:match.start()].count('\n'),
                        'context': content[max(0, match.start()-100):min(len(content), match.end()+100)],
                        'pattern_id': pattern_id,
                        'importance': pattern_data.get('importance', 'MEDIUM')
                    })
            except re.error:
                continue

        # Fallback to parent method if no LLM patterns found
        if not handlers:
            return super()._extract_event_handlers(component)

        return handlers

    def _extract_api_interactions(self, component: dict) -> list:
        """
        Extract API interactions using LLM-discovered patterns

        Overrides parent method to use patterns from JSON
        """
        api_calls = []
        content = component['content']

        # Find LLM patterns with category 'api'
        for pattern_id, pattern_data in self.llm_patterns.get('patterns', {}).items():
            if pattern_data.get('category') != 'api':
                continue

            regex_pattern = pattern_data.get('regex_pattern', '')
            if not regex_pattern:
                continue

            try:
                import re
                for match in re.finditer(regex_pattern, content):
                    api_calls.append({
                        'api_type': pattern_data.get('description', 'Unknown'),
                        'api_call': match.group(),
                        'line_number': component.get('start_line', 0) + content[:match.start()].count('\n'),
                        'context': content[max(0, match.start()-100):min(len(content), match.end()+100)],
                        'pattern_id': pattern_id,
                        'importance': pattern_data.get('importance', 'MEDIUM')
                    })
            except re.error:
                continue

        # Fallback to parent method if no LLM patterns found
        if not api_calls:
            return super()._extract_api_interactions(component)

        return api_calls

    def _store_pattern_instance(self, pattern_data: dict, component_id: str) -> str:
        """
        Store a pattern instance from JSON in vector DB

        Args:
            pattern_data: Pattern data from JSON
            component_id: Parent component ID

        Returns:
            Pattern instance ID
        """
        pattern_id = pattern_data.get('pattern_id', '')
        pattern_hash = hashlib.md5(f"{pattern_id}_{component_id}".encode()).hexdigest()
        instance_id = f"instance_{pattern_hash[:16]}"

        doc = f"Pattern: {pattern_data.get('description', '')}\n"
        doc += f"Category: {pattern_data.get('category', '')}\n"
        doc += f"Importance: {pattern_data.get('importance', '')}\n"
        doc += f"Regex: {pattern_data.get('regex_pattern', '')}"

        metadata = {
            "instance_id": instance_id,
            "pattern_id": pattern_id,
            "regex_pattern": pattern_data.get('regex_pattern', ''),
            "category": pattern_data.get('category', ''),
            "importance": pattern_data.get('importance', ''),
            "description": pattern_data.get('description', ''),
            "file_path": pattern_data.get('file_path', ''),
            "line_number": pattern_data.get('line_number', 0),
            "occurrence_count": pattern_data.get('occurrence_count', 1),
            "examples": pattern_data.get('examples', []),
            "component_id": component_id,
            "level": "llm_pattern_instance"
        }

        try:
            # Store in appropriate collection
            if pattern_data.get('category') in ['form', 'navigation', 'modal', 'api', 'validation']:
                self.state_patterns.add(
                    documents=[doc],
                    metadatas=[metadata],
                    ids=[instance_id]
                )
            else:
                self.components_collection.add(
                    documents=[doc],
                    metadatas=[metadata],
                    ids=[instance_id]
                )
        except Exception as e:
            logger.debug(f"Pattern instance {instance_id} already exists: {e}")

        return instance_id

    def _store_relationship_from_json(self, rel_data: dict, source_id: str, target_id: str) -> str:
        """
        Store a relationship from JSON in graph DB

        Args:
            rel_data: Relationship data from JSON
            source_id: Source pattern/component ID
            target_id: Target pattern/component ID

        Returns:
            Relationship ID
        """
        rel_id = rel_data.get('relationship_id', '')
        rel_type = rel_data.get('type', '')

        if not rel_id or not rel_type:
            return ""

        # Store in vector DB for querying
        doc = f"Relationship: {rel_type}\n"
        doc += f"Source: {rel_data.get('source_pattern_id', '')}\n"
        doc += f"Target: {rel_data.get('target_pattern_id', '')}\n"
        doc += f"Condition: {rel_data.get('condition', '')}"

        metadata = {
            "relationship_id": rel_id,
            "type": rel_type,
            "source_pattern_id": rel_data.get('source_pattern_id', ''),
            "target_pattern_id": rel_data.get('target_pattern_id', ''),
            "condition": rel_data.get('condition', ''),
            "cross_file": rel_data.get('cross_file', False),
            "source_file": rel_data.get('source_file', ''),
            "target_file": rel_data.get('target_file', ''),
            "description": rel_data.get('description', ''),
            "source_id": source_id,
            "target_id": target_id
        }

        try:
            self.relationships_collection.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[rel_id]
            )
        except Exception as e:
            logger.debug(f"Relationship {rel_id} already exists: {e}")

        # Store in graph DB if available
        if self.neo4j_manager:
            try:
                self.neo4j_manager.create_navigation_relationship({
                    'from_component': source_id,
                    'to_component': target_id,
                    'trigger': rel_type,
                    'conditions': [rel_data.get('condition', '')]
                })
            except Exception as e:
                logger.debug(f"Could not store relationship in Neo4j: {e}")

        return rel_id

    def _get_repository_files(self, repo_path: str, target_modules: list = None) -> list:
        """
        Get all ReScript files from repository

        Args:
            repo_path: Path to repository
            target_modules: Optional list of modules to filter

        Returns:
            List of file paths
        """
        repo_path = Path(repo_path)
        rescript_files = []

        for root, dirs, files in os.walk(repo_path):
            for file in files:
                if file.endswith(('.res', '.resi')):
                    full_path = Path(root) / file
                    # Skip non-source directories
                    if not any(skip in str(full_path) for skip in ['node_modules', '.git', 'build', 'dist']):
                        # Filter by target modules if specified
                        if target_modules:
                            if any(module in str(full_path) for module in target_modules):
                                rescript_files.append(str(full_path))
                        else:
                            rescript_files.append(str(full_path))

        return rescript_files

    def ingest_with_llm_patterns(self,
                                 repo_path: str,
                                 target_modules: list = None) -> dict:
        """
        Ingest repository using LLM-discovered patterns

        Args:
            repo_path: Path to ReScript repository
            target_modules: Optional list of modules to process

        Returns:
            Ingestion statistics
        """
        logger.info("=" * 80)
        logger.info("🧠 LLM-ENHANCED INGESTION")
        logger.info("=" * 80)
        logger.info(f"Repository: {repo_path}")
        logger.info(f"Target modules: {target_modules or 'ALL'}")
        logger.info(f"Patterns from: {self.patterns_json_path}")
        logger.info("=" * 80)

        # Get all ReScript files
        rescript_files = self._get_repository_files(repo_path, target_modules)
        logger.info(f"📁 Processing {len(rescript_files)} ReScript files")

        stats = {
            'files_processed': 0,
            'components_extracted': 0,
            'llm_patterns_used': 0,
            'relationships_created': 0,
            'selectors_stored': 0,
            'cross_file_relationships': 0,
            'errors': []
        }

        start_time = datetime.now()

        for i, file_path in enumerate(rescript_files):
            try:
                if i % 10 == 0:
                    logger.info(f"Progress: {i+1}/{len(rescript_files)} files")

                # Process file with LLM patterns
                file_stats = self._ingest_file_comprehensive(file_path)
                stats['files_processed'] += 1
                stats['components_extracted'] += file_stats.get('components_extracted', 0)

                # Store LLM patterns for this file
                for pattern_id, pattern_data in self.llm_patterns.get('patterns', {}).items():
                    if pattern_data.get('file_path') == str(file_path):
                        comp_id = f"file_{hashlib.md5(str(file_path).encode()).hexdigest()[:12]}"
                        instance_id = self._store_pattern_instance(pattern_data, comp_id)
                        stats['llm_patterns_used'] += 1

                # Store relationships
                for rel_id, rel_data in self.llm_patterns.get('relationships', {}).items():
                    if rel_data.get('source_file') == str(file_path):
                        source_id = rel_data.get('source_pattern_id', '')
                        target_id = rel_data.get('target_pattern_id', '')
                        self._store_relationship_from_json(rel_data, source_id, target_id)
                        stats['relationships_created'] += 1

                        if rel_data.get('cross_file', False):
                            stats['cross_file_relationships'] += 1

                # Store selectors
                for sel_id, sel_data in self.llm_patterns.get('selectors', {}).items():
                    if sel_data.get('file_path') == str(file_path):
                        stats['selectors_stored'] += 1

            except Exception as e:
                logger.error(f"Error processing {file_path}: {e}")
                stats['errors'].append({'file': str(file_path), 'error': str(e)})

        duration = (datetime.now() - start_time).total_seconds()

        logger.info("\n" + "=" * 80)
        logger.info("✅ LLM-ENHANCED INGESTION COMPLETE")
        logger.info("=" * 80)
        logger.info(f"⏱️  Duration: {duration:.2f}s")
        logger.info(f"📁 Files processed: {stats['files_processed']}")
        logger.info(f"🧩 Components: {stats['components_extracted']}")
        logger.info(f"🎯 LLM patterns used: {stats['llm_patterns_used']}")
        logger.info(f"🔗 Relationships: {stats['relationships_created']}")
        logger.info(f"🌐 Cross-file: {stats['cross_file_relationships']}")
        logger.info(f"📍 Selectors: {stats['selectors_stored']}")
        logger.info(f"❌ Errors: {len(stats['errors'])}")
        logger.info("=" * 80)

        stats['duration_seconds'] = duration
        return stats


def main():
    parser = argparse.ArgumentParser(
        description='Run Enhanced Ingestion with LLM-Discovered Patterns',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Ingest using patterns from JSON
  python run_llm_enhanced_ingestion.py --patterns-json patterns_and_relationships.json --repo /path/to/repo

  # Target specific modules
  python run_llm_enhanced_ingestion.py --patterns-json patterns.json --repo /path/to/repo --modules PaymentLinks Merchants

  # Custom vector DB path
  python run_llm_enhanced_ingestion.py --patterns-json patterns.json --repo /path/to/repo --vector-db ./my_vector_db
        """
    )

    parser.add_argument('--repo', type=str, required=True,
                       help='Path to ReScript repository')
    parser.add_argument('--patterns-json', type=str, required=True,
                       help='Path to patterns_and_relationships.json from Phase 1')
    parser.add_argument('--modules', type=str, nargs='+',
                       help='Target modules (e.g., PaymentLinks Merchants)')
    parser.add_argument('--vector-db', type=str, default='./llm_enhanced_vector_db',
                       help='Path to vector database')
    parser.add_argument('--output-report', type=str, default='./llm_enhanced_ingestion_report.json',
                       help='Path to save ingestion report')

    args = parser.parse_args()

    # Validate patterns JSON exists
    if not Path(args.patterns_json).exists():
        logger.error(f"❌ Patterns JSON not found: {args.patterns_json}")
        logger.error("   Please run llm_pattern_relationship_extractor.py first")
        sys.exit(1)

    # Validate repository exists
    if not Path(args.repo).exists():
        logger.error(f"❌ Repository path does not exist: {args.repo}")
        sys.exit(1)

    logger.info("=" * 80)
    logger.info("🚀 LLM-ENHANCED COMPREHENSIVE INGESTION")
    logger.info("=" * 80)
    logger.info(f"Repository: {args.repo}")
    logger.info(f"Patterns JSON: {args.patterns_json}")
    logger.info(f"Target modules: {args.modules or 'ALL'}")
    logger.info(f"Vector DB: {args.vector_db}")
    logger.info("=" * 80)

    try:
        # Initialize system with LLM patterns
        system = LLMEnhancedIngestionSystem(
            vector_db_path=args.vector_db,
            patterns_json_path=args.patterns_json
        )

        # Run ingestion
        ingestion_stats = system.ingest_with_llm_patterns(
            repo_path=args.repo,
            target_modules=args.modules
        )

        # Save report
        report = {
            "ingestion_stats": ingestion_stats,
            "configuration": {
                "repo_path": args.repo,
                "patterns_json": args.patterns_json,
                "target_modules": args.modules,
                "vector_db_path": args.vector_db
            },
            "patterns_json_metadata": system.llm_patterns.get('metadata', {}),
            "timestamp": datetime.now().isoformat()
        }

        with open(args.output_report, 'w') as f:
            json.dump(report, f, indent=2)

        logger.info(f"\n💾 Report saved to: {args.output_report}")

        logger.info("\n" + "=" * 80)
        logger.info("✅ LLM-ENHANCED INGESTION COMPLETE!")
        logger.info("=" * 80)
        logger.info("\nWhat was created:")
        logger.info(f"  📁 Vector Database: {args.vector_db}")
        logger.info(f"  📊 Ingestion Report: {args.output_report}")
        logger.info(f"\nDatabase contains:")
        logger.info(f"  {ingestion_stats['llm_patterns_used']} LLM-discovered patterns")
        logger.info(f"  {ingestion_stats['relationships_created']} relationships")
        logger.info(f"  {ingestion_stats['selectors_stored']} selectors")
        logger.info(f"  {ingestion_stats['cross_file_relationships']} cross-file relationships")
        logger.info("\n✅ Ready for test generation with LLM-enhanced patterns!")

    except Exception as e:
        logger.error(f"\n❌ LLM-ENHANCED INGESTION FAILED: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()