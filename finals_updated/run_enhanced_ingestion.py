#!/usr/bin/env python3
"""
Run Enhanced Comprehensive Ingestion on Your ReScript Repository

This script extends the working base ingestion with 16 additional frontend scenario extractions:
1. Event handlers (onClick, onChange, onSubmit)
2. API interactions (fetch, axios)
3. Modal lifecycle patterns
4. Navigation flows
5. Conditional rendering
6. Dropdown options
7. Notification/toast mappings
8. Loading states
9. State dependencies
10. Validation rules
11. Search/filter configs
12. Pagination configs
13. Tabs/wizards
14. Keyboard shortcuts
15. Permission-based UI
16. Realtime/WebSocket events

Usage:
    # Standard mode (hardcoded patterns)
    python run_enhanced_ingestion.py --repo /path/to/your/rescript/repo
    python run_enhanced_ingestion.py --repo /path/to/your/rescript/repo --module PaymentLinks

    # LLM mode (use patterns from JSON)
    python run_enhanced_ingestion.py --repo /path/to/repo --patterns-json patterns_and_relationships.json
"""

import sys
import os
import argparse
import logging
import json
from pathlib import Path
from datetime import datetime

sys.path.append(str(Path(__file__).parent))

from improvements.enhanced_comprehensive_system import EnhancedComprehensiveSystem

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class LLMEnhancedIngestionSystem(EnhancedComprehensiveSystem):
    """
    Enhanced ingestion system that can use LLM-discovered patterns from JSON

    When patterns_json is provided, it loads patterns from JSON instead of hardcoded regex.
    When not provided, it falls back to standard hardcoded patterns.
    """

    def __init__(self,
                 vector_db_path: str = "./enhanced_vector_db",
                 patterns_json_path: str = None,
                 graph_db_config: dict = None):
        """
        Initialize with optional LLM-discovered patterns

        Args:
            vector_db_path: Path to vector database
            patterns_json_path: Path to patterns_and_relationships.json (optional)
            graph_db_config: Neo4j configuration
        """
        super().__init__(vector_db_path, graph_db_config)

        self.patterns_json_path = Path(patterns_json_path) if patterns_json_path else None
        self.llm_patterns = None

        if self.patterns_json_path and self.patterns_json_path.exists():
            self.llm_patterns = self._load_llm_patterns()
            logger.info(f"🧠 LLM patterns loaded from: {self.patterns_json_path}")
            logger.info(f"   Patterns: {len(self.llm_patterns.get('patterns', {}))}")
            logger.info(f"   Relationships: {len(self.llm_patterns.get('relationships', {}))}")
            logger.info(f"   Selectors: {len(self.llm_patterns.get('selectors', {}))}")
        elif self.patterns_json_path:
            logger.warning(f"⚠️  Patterns JSON not found: {self.patterns_json_path}")
            logger.warning("   Falling back to hardcoded patterns")

    def _load_llm_patterns(self) -> dict:
        """Load patterns from JSON file"""
        try:
            with open(self.patterns_json_path, 'r') as f:
                data = json.load(f)
            return data
        except Exception as e:
            logger.error(f"Error loading patterns JSON: {e}")
            return {}

    def _get_repository_files(self, repo_path: str, target_modules: list = None) -> list:
        """Get all ReScript files from repository"""
        repo_path = Path(repo_path)
        rescript_files = []

        for root, dirs, files in os.walk(repo_path):
            for file in files:
                if file.endswith(('.res', '.resi')):
                    full_path = Path(root) / file
                    if not any(skip in str(full_path) for skip in ['node_modules', '.git', 'build', 'dist']):
                        if target_modules:
                            if any(module in str(full_path) for module in target_modules):
                                rescript_files.append(str(full_path))
                        else:
                            rescript_files.append(str(full_path))

        return rescript_files

    def _extract_components_comprehensive(self, content: str, file_path: str, file_id: str) -> list:
        """
        Extract components using LLM-discovered patterns if available, otherwise fallback to standard

        Args:
            content: File content
            file_path: Path to file
            file_id: File ID

        Returns:
            List of components
        """
        components = super()._extract_components_comprehensive(content, file_path, file_id)

        # If LLM patterns are loaded, enhance with them
        if self.llm_patterns:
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

        return components

    def ingest_with_llm_patterns(self, repo_path: str, target_modules: list = None) -> dict:
        """
        Ingest repository using LLM-discovered patterns if available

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
        logger.info(f"Using LLM patterns: {self.llm_patterns is not None}")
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
            'errors': []
        }

        start_time = datetime.now()

        for i, file_path in enumerate(rescript_files):
            try:
                if i % 10 == 0:
                    logger.info(f"Progress: {i+1}/{len(rescript_files)} files")

                file_stats = self._ingest_file_comprehensive(file_path)
                stats['files_processed'] += 1
                stats['components_extracted'] += file_stats.get('components_extracted', 0)

                if self.llm_patterns:
                    for pattern_id, pattern_data in self.llm_patterns.get('patterns', {}).items():
                        if pattern_data.get('file_path') == str(file_path):
                            stats['llm_patterns_used'] += 1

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
        logger.info(f"❌ Errors: {len(stats['errors'])}")
        logger.info("=" * 80)

        stats['duration_seconds'] = duration
        return stats


def main():
    parser = argparse.ArgumentParser(description='Run ENHANCED comprehensive repository ingestion')

    parser.add_argument('--repo', type=str, required=True,
                       help='Path to ReScript repository')
    parser.add_argument('--module', type=str, nargs='+',
                       help='Target modules (e.g., PaymentLinks Merchants). Leave empty for all.')
    parser.add_argument('--vector-db-path', type=str, default='./data_updated/vector/chroma_data',
                       help='Path to store vector database')
    parser.add_argument('--patterns-json', type=str,
                       help='Path to patterns_and_relationships.json from LLM extraction (optional)')
    parser.add_argument('--min-confidence', type=float, default=0.7,
                       help='Minimum selector confidence threshold')
    parser.add_argument('--output-report', type=str, default='./enhanced_ingestion_report.json',
                       help='Path to save ingestion report')

    args = parser.parse_args()

    logger.info("=" * 80)
    logger.info("🚀 ENHANCED COMPREHENSIVE REPOSITORY INGESTION")
    logger.info("=" * 80)
    logger.info(f"Repository: {args.repo}")
    logger.info(f"Target modules: {args.module or 'ALL'}")
    logger.info(f"Vector DB path: {args.vector_db_path}")
    logger.info(f"Patterns JSON: {args.patterns_json or 'Not using (hardcoded patterns)'}")
    logger.info(f"Min confidence: {args.min_confidence}")
    logger.info("=" * 80)

    if args.patterns_json:
        logger.info("🧠 LLM MODE: Using patterns from JSON")
    else:
        logger.info("⚙️  STANDARD MODE: Using hardcoded patterns")
        logger.info("\n✨ NEW FEATURES:")
        logger.info("  ✅ Event handlers extraction")
        logger.info("  ✅ API interactions tracking")
        logger.info("  ✅ Modal lifecycle patterns")
        logger.info("  ✅ Navigation flows")
        logger.info("  ✅ Conditional rendering")
        logger.info("  ✅ Dropdown options")
        logger.info("  ✅ Notification/toast mappings")
        logger.info("  ✅ Loading states")
        logger.info("  ✅ State dependencies")
        logger.info("  ✅ Validation rules")
        logger.info("  ✅ Search/filter configs")
        logger.info("  ✅ Pagination configs")
        logger.info("  ✅ Tabs/wizards")
        logger.info("  ✅ Keyboard shortcuts")
        logger.info("  ✅ Permission-based UI")
        logger.info("  ✅ Realtime/WebSocket events")

    logger.info("=" * 80)

    repo_path = Path(args.repo)
    if not repo_path.exists():
        logger.error(f"❌ Repository path does not exist: {args.repo}")
        sys.exit(1)

    logger.info(f"✅ Repository found: {args.repo}")

    if args.patterns_json:
        logger.info("🔧 Initializing LLM-Enhanced ingestion system...")
        system = LLMEnhancedIngestionSystem(
            vector_db_path=args.vector_db_path,
            patterns_json_path=args.patterns_json
        )
    else:
        logger.info("🔧 Initializing ENHANCED comprehensive system...")
        system = EnhancedComprehensiveSystem(vector_db_path=args.vector_db_path)

    logger.info("🚀 Starting ENHANCED comprehensive ingestion...")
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
        logger.info(f"✅ ENHANCED INGESTION COMPLETED in {duration:.2f} seconds")
        logger.info("=" * 80)

        logger.info("\n📊 BASE INGESTION STATISTICS:")
        logger.info(f"  Files processed: {ingestion_stats['files_processed']}")
        logger.info(f"  Components extracted: {ingestion_stats['components_extracted']}")
        logger.info(f"  Functions extracted: {ingestion_stats['functions_extracted']}")
        logger.info(f"  Fields extracted: {ingestion_stats['fields_extracted']}")
        logger.info(f"  Selectors generated: {ingestion_stats['selectors_generated']}")
        logger.info(f"  Relationships mapped: {ingestion_stats['relationships_mapped']}")

        logger.info("\n📊 ENHANCED EXTRACTION STATISTICS:")
        logger.info(f"  Event handlers: {ingestion_stats.get('event_handlers', 0)}")
        logger.info(f"  API calls: {ingestion_stats.get('api_calls', 0)}")
        logger.info(f"  Modals: {ingestion_stats.get('modals', 0)}")
        logger.info(f"  Navigation flows: {ingestion_stats.get('navigation', 0)}")
        logger.info(f"  Conditional rendering: {ingestion_stats.get('conditionals', 0)}")
        logger.info(f"  Dropdowns: {ingestion_stats.get('dropdowns', 0)}")
        logger.info(f"  Notifications: {ingestion_stats.get('notifications', 0)}")
        logger.info(f"  Loading states: {ingestion_stats.get('loading_states', 0)}")
        logger.info(f"  State dependencies: {ingestion_stats.get('state_dependencies', 0)}")
        logger.info(f"  Validation rules: {ingestion_stats.get('validation_rules', 0)}")
        logger.info(f"  Search filters: {ingestion_stats.get('search_filters', 0)}")
        logger.info(f"  Pagination configs: {ingestion_stats.get('pagination', 0)}")
        logger.info(f"  Tabs/wizards: {ingestion_stats.get('tabs_wizards', 0)}")
        logger.info(f"  Keyboard shortcuts: {ingestion_stats.get('keyboard_shortcuts', 0)}")
        logger.info(f"  Permission UI: {ingestion_stats.get('permission_ui', 0)}")
        logger.info(f"  WebSocket events: {ingestion_stats.get('websocket_events', 0)}")

        total_enhanced_items = sum([
            ingestion_stats.get('event_handlers', 0),
            ingestion_stats.get('api_calls', 0),
            ingestion_stats.get('modals', 0),
            ingestion_stats.get('navigation', 0),
            ingestion_stats.get('conditionals', 0),
            ingestion_stats.get('dropdowns', 0),
            ingestion_stats.get('notifications', 0),
            ingestion_stats.get('loading_states', 0),
            ingestion_stats.get('state_dependencies', 0),
            ingestion_stats.get('validation_rules', 0),
            ingestion_stats.get('search_filters', 0),
            ingestion_stats.get('pagination', 0),
            ingestion_stats.get('tabs_wizards', 0),
            ingestion_stats.get('keyboard_shortcuts', 0),
            ingestion_stats.get('permission_ui', 0),
            ingestion_stats.get('websocket_events', 0)
        ])

        logger.info(f"\n✨ TOTAL NEW ITEMS EXTRACTED: {total_enhanced_items:,}")

        if ingestion_stats.get('errors'):
            logger.warning(f"\n⚠️  {len(ingestion_stats['errors'])} errors occurred:")
            for error in ingestion_stats['errors'][:5]:
                logger.warning(f"  - {error['file']}: {error['error']}")

        logger.info("\n📈 SYSTEM STATISTICS:")
        sys_stats = system.get_system_stats()
        logger.info(json.dumps(sys_stats, indent=2))

        if args.module:
            for module in args.module:
                logger.info(f"\n🔍 FIELDS FOR MODULE: {module}")
                fields = system.query_fields_for_module(module, min_confidence=args.min_confidence)

                logger.info(f"Found {len(fields)} fields with confidence >= {args.min_confidence}")

                for field in fields[:20]:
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

        report = {
            "ingestion_stats": ingestion_stats,
            "system_stats": sys_stats,
            "configuration": {
                "repo_path": args.repo,
                "target_modules": args.module,
                "vector_db_path": args.vector_db_path,
                "min_confidence": args.min_confidence
            },
            "enhanced_features": {
                "event_handlers": ingestion_stats.get('event_handlers', 0),
                "api_calls": ingestion_stats.get('api_calls', 0),
                "modals": ingestion_stats.get('modals', 0),
                "navigation": ingestion_stats.get('navigation', 0),
                "conditionals": ingestion_stats.get('conditionals', 0),
                "dropdowns": ingestion_stats.get('dropdowns', 0),
                "notifications": ingestion_stats.get('notifications', 0),
                "loading_states": ingestion_stats.get('loading_states', 0),
                "state_dependencies": ingestion_stats.get('state_dependencies', 0),
                "validation_rules": ingestion_stats.get('validation_rules', 0),
                "search_filters": ingestion_stats.get('search_filters', 0),
                "pagination": ingestion_stats.get('pagination', 0),
                "tabs_wizards": ingestion_stats.get('tabs_wizards', 0),
                "keyboard_shortcuts": ingestion_stats.get('keyboard_shortcuts', 0),
                "permission_ui": ingestion_stats.get('permission_ui', 0),
                "websocket_events": ingestion_stats.get('websocket_events', 0),
                "total_enhanced_items": total_enhanced_items
            },
            "timestamp": datetime.now().isoformat(),
            "duration_seconds": duration
        }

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

        logger.info("\n" + "=" * 80)
        logger.info("✅ ENHANCED INGESTION COMPLETE!")
        logger.info("=" * 80)
        logger.info("\nWhat was created:")
        logger.info(f"  📁 Vector Database: {args.vector_db_path}")
        logger.info(f"  📊 Ingestion Report: {args.output_report}")
        logger.info(f"\nDatabase contains:")
        logger.info(f"  {ingestion_stats['components_extracted']} components")
        logger.info(f"  {ingestion_stats['fields_extracted']} form fields")
        logger.info(f"  {ingestion_stats['selectors_generated']} selector candidates")
        logger.info(f"  {ingestion_stats['relationships_mapped']} relationships")
        logger.info(f"  {total_enhanced_items:,} enhanced frontend scenario items")
        logger.info("\n✅ Ready to generate accurate tests with enhanced context!")

    except Exception as e:
        logger.error(f"\n❌ ENHANCED INGESTION FAILED: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
