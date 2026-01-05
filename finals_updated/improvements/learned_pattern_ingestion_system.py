#!/usr/bin/env python3
"""
Learned Pattern Ingestion System

Uses patterns discovered by LLM to extract structured information.
Builds a dynamic extraction system that evolves with your codebase.

Process:
1. Load LLM-discovered patterns from pattern registry
2. For each file, test ALL learned patterns
3. Extract instances using LLM-generated regex
4. Store in single unified graph with rich relationships
5. Continuously improve patterns based on ingestion results
"""

import json
import re
import hashlib
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from dataclasses import dataclass

from improvements.llm_pattern_discovery import LLMPatternDiscovery, DiscoveredPattern
from improvements.ultra_enhanced_comprehensive_system import UltraEnhancedComprehensiveSystem

logger = logging.getLogger(__name__)


@dataclass
class PatternInstance:
    """Instance of a learned pattern found in code"""
    pattern_id: str
    pattern_name: str
    category: str
    importance: str
    test_value: str
    regex_match: str
    full_match: str
    context: str
    line_number: int
    file_path: str
    component_name: str
    confidence_score: float


class LearnedPatternExtractor:
    """Extracts patterns using LLM-discovered patterns"""

    def __init__(self, pattern_discovery: LLMPatternDiscovery):
        self.pattern_discovery = pattern_discovery
        self.high_value_patterns = pattern_discovery.get_high_value_patterns()

        logger.info(f"🎯 Initialized with {len(self.high_value_patterns)} high-value learned patterns")

    def extract_patterns_from_component(self, component: Dict) -> List[PatternInstance]:
        """Extract all learned patterns from a component"""
        instances = []
        content = component["content"]

        # Test each high-value pattern against this component
        for pattern in self.high_value_patterns:
            try:
                # Extract instances using the pattern's regex
                pattern_instances = self._extract_pattern_instances(content, pattern, component)
                instances.extend(pattern_instances)

            except Exception as e:
                logger.warning(f"Error extracting pattern {pattern.name} from {component['name']}: {e}")

        return instances

    def _extract_pattern_instances(self, content: str, pattern: DiscoveredPattern, component: Dict) -> List[PatternInstance]:
        """Extract instances of a single pattern using its regex"""
        instances = []

        try:
            # Use the LLM-generated regex to find matches
            regex = pattern.regex_pattern

            # Debug information
            logger.debug(f"Testing pattern {pattern.name} with regex: {regex}")

            matches = list(re.finditer(regex, content, re.MULTILINE | re.DOTALL))

            for match in matches:
                line_num = content[:match.start()].count('\n') + component["start_line"]

                # Extract context around the match
                context_size = 300
                context_start = max(0, match.start() - context_size)
                context_end = min(len(content), match.end() + context_size)
                context = content[context_start:context_end]

                instance = PatternInstance(
                    pattern_id=pattern.pattern_id,
                    pattern_name=pattern.name,
                    category=pattern.category,
                    importance=pattern.importance,
                    test_value=pattern.test_generation_value,
                    regex_match=match.group(),
                    full_match=match.group(0),
                    context=context,
                    line_number=line_num,
                    file_path=component["file_path"],
                    component_name=component["name"],
                    confidence_score=pattern.confidence_score
                )

                instances.append(instance)

            logger.debug(f"Found {len(matches)} instances of pattern {pattern.name}")

        except re.error as e:
            logger.error(f"Invalid regex for pattern {pattern.name}: {e}")

        return instances

    def get_pattern_extraction_stats(self) -> Dict[str, Any]:
        """Get statistics about pattern extraction"""
        return {
            "total_patterns": len(self.high_value_patterns),
            "high_importance": len([p for p in self.high_value_patterns if p.importance == 'HIGH']),
            "medium_importance": len([p for p in self.high_value_patterns if p.importance == 'MEDIUM']),
            "categories": list(set(p.category for p in self.high_value_patterns)),
            "patterns_by_category": {
                category: len([p for p in self.high_value_patterns if p.category == category])
                for category in set(p.category for p in self.high_value_patterns)
            }
        }


class LearnedPatternIngestionSystem(UltraEnhancedComprehensiveSystem):
    """
    Enhanced ingestion system that uses LLM-discovered patterns
    Builds on ultra-enhanced system with learned pattern extraction
    """

    def __init__(self,
                 vector_db_path: str = "./learned_pattern_vector_db",
                 pattern_registry_path: str = "./llm_pattern_registry.json",
                 llm_api_key: Optional[str] = None,
                 graph_db_config: Optional[Dict] = None):
        """Initialize with learned pattern capabilities"""

        super().__init__(vector_db_path, graph_db_config)

        self.pattern_registry_path = pattern_registry_path
        self.pattern_discovery = LLMPatternDiscovery(pattern_registry_path, llm_api_key)
        self.pattern_extractor = LearnedPatternExtractor(self.pattern_discovery)
        self.ingestion_stats = {}

        logger.info("🧠 Learned Pattern Ingestion System initialized")
        logger.info(f"   Loaded {len(self.pattern_extractor.high_value_patterns)} learned patterns")

    def ingest_repository_with_learning(self,
                                     repo_path: str,
                                     target_modules: Optional[List[str]] = None,
                                     learn_new_patterns: bool = True) -> Dict[str, Any]:
        """
        Ingest repository with continuous pattern learning

        Args:
            repo_path: Path to ReScript repository
            target_modules: Specific modules to process (None for all)
            learn_new_patterns: Whether to use LLM to discover new patterns during ingestion
        """
        logger.info("🚀 STARTING LEARNED PATTERN INGESTION")
        logger.info(f"   Repository: {repo_path}")
        logger.info(f"   Learning new patterns: {learn_new_patterns}")
        logger.info(f"   Target modules: {target_modules or 'ALL'}")

        start_time = datetime.now()
        stats = {}

        # Get all ReScript files
        rescript_files = self._get_repository_files(repo_path, target_modules)
        logger.info(f"📁 Processing {len(rescript_files)} ReScript files")

        # Statistics tracking
        total_patterns_extracted = 0
        files_processed = 0
        new_patterns_discovered = 0

        for i, file_path in enumerate(rescript_files):
            try:
                if i % 10 == 0:
                    logger.info(f"  Processing file {i+1}/{len(rescript_files)}: {Path(file_path).name}")

                # Read file content
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()

                # LLM Pattern Discovery (if enabled)
                if learn_new_patterns and i % 5 == 0:  # Learn patterns on every 5th file to manage API costs
                    discovery_results = self.pattern_discovery.analyze_file_for_patterns(
                        Path(file_path), content
                    )
                    new_patterns_discovered += len(discovery_results.get('discovered_patterns', []))

                # Standard component extraction
                file_stats = self._ingest_file_comprehensive(file_path)

                # Learned Pattern Extraction
                learned_stats = self._extract_learned_patterns_from_file(file_path, content)

                # Merge statistics
                self._merge_file_stats(stats, file_stats, learned_stats)

                total_patterns_extracted += learned_stats.get('pattern_instances', 0)
                files_processed += 1

            except Exception as e:
                logger.error(f"Error processing {file_path}: {e}")
                if 'errors' not in stats:
                    stats['errors'] = []
                stats['errors'].append({'file': file_path, 'error': str(e)})

        # Calculate final results
        duration = (datetime.now() - start_time).total_seconds()

        stats.update({
            'learned_pattern_extraction': {
                'duration_seconds': duration,
                'files_processed': files_processed,
                'total_patterns_extracted': total_patterns_extracted,
                'new_patterns_discovered': new_patterns_discovered,
                'patterns_used': len(self.pattern_extractor.high_value_patterns)
            }
        })

        # Save updated pattern registry
        self.pattern_discovery._save_pattern_registry()

        logger.info(f"✅ Learned pattern ingestion completed in {duration:.2f}s")
        logger.info(f"📊 Files processed: {files_processed}")
        logger.info(f"🎯 Patterns extracted: {total_patterns_extracted}")
        logger.info(f"🆕 New patterns discovered: {new_patterns_discovered}")

        return stats

    def _extract_learned_patterns_from_file(self, file_path: str, content: str) -> Dict[str, Any]:
        """Extract learned patterns from a single file"""
        file_stats = {
            'pattern_instances': 0,
            'patterns_by_category': {},
            'patterns_by_importance': {'HIGH': 0, 'MEDIUM': 0, 'LOW': 0}
        }

        # Extract components from file
        file_hash = hashlib.md5(content.encode()).hexdigest()
        file_id = f"file_{file_hash[:12]}"
        components = self._extract_components_comprehensive(content, file_path, file_id)

        # Extract learned patterns from each component
        for component in components:
            try:
                comp_id = self._get_component_id(component)

                # Extract pattern instances
                pattern_instances = self.pattern_extractor.extract_patterns_from_component(component)

                file_stats['pattern_instances'] += len(pattern_instances)

                # Store instances in graph
                for instance in pattern_instances:
                    instance_id = self._store_pattern_instance(instance, comp_id)
                    self._add_relationship(comp_id, "has_learned_pattern", instance_id)

                # Update category statistics
                for instance in pattern_instances:
                    category = instance.category
                    importance = instance.importance

                    file_stats['patterns_by_category'][category] = \
                        file_stats['patterns_by_category'].get(category, 0) + 1
                    file_stats['patterns_by_importance'][importance] = \
                        file_stats['patterns_by_importance'].get(importance, 0) + 1

            except Exception as e:
                logger.error(f"Error extracting learned patterns from component in {file_path}: {e}")

        return file_stats

    def _store_pattern_instance(self, instance: PatternInstance, comp_id: str) -> str:
        """Store pattern instance in vector database"""
        instance_hash = hashlib.md5(f"{instance.pattern_id}_{instance.line_number}_{instance.file_path}".encode()).hexdigest()
        instance_id = f"instance_{instance_hash[:16]}"

        doc = f"Pattern {instance.pattern_name} in {instance.component_name}"

        metadata = {
            "instance_id": instance_id,
            "pattern_id": instance.pattern_id,
            "pattern_name": instance.pattern_name,
            "category": instance.category,
            "importance": instance.importance,
            "test_value": instance.test_value,
            "line_number": instance.line_number,
            "component_name": instance.component_name,
            "file_path": instance.file_path,
            "confidence_score": instance.confidence_score,
            "level": "learned_pattern_instance"
        }

        try:
            # Store in appropriate collection based on category
            if instance.category in ['form', 'navigation', 'modal', 'api']:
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

    def _merge_file_stats(self, total_stats: Dict, file_stats: Dict, learned_stats: Dict):
        """Merge file statistics into total statistics"""
        # Merge standard stats
        for key, value in file_stats.items():
            if key in total_stats:
                total_stats[key] += value
            else:
                total_stats[key] = value

        # Merge learned pattern stats
        learned_key = 'learned_patterns'
        if learned_key not in total_stats:
            total_stats[learned_key] = {
                'total_instances': 0,
                'by_category': {},
                'by_importance': {'HIGH': 0, 'MEDIUM': 0, 'LOW': 0}
            }

        total_stats[learned_key]['total_instances'] += learned_stats.get('pattern_instances', 0)

        # Merge by category
        for category, count in learned_stats.get('patterns_by_category', {}).items():
            total_stats[learned_key]['by_category'][category] = \
                total_stats[learned_key]['by_category'].get(category, 0) + count

        # Merge by importance
        for importance, count in learned_stats.get('patterns_by_importance', {}).items():
            total_stats[learned_key]['by_importance'][importance] += count

    def get_learned_pattern_stats(self) -> Dict[str, Any]:
        """Get comprehensive statistics about learned patterns"""
        return {
            'pattern_discovery': self.pattern_discovery.get_pattern_statistics(),
            'pattern_extraction': self.pattern_extractor.get_pattern_extraction_stats()
        }

    def query_patterns_for_test_generation(self,
                                         component_name: str = None,
                                         category: str = None,
                                         min_importance: str = 'MEDIUM') -> List[Dict]:
        """
        Query patterns specifically for test generation

        Args:
            component_name: Optional component filter
            category: Optional category filter
            min_importance: Minimum importance level
        """
        # Get high-value patterns
        patterns = self.pattern_discovery.get_high_value_patterns(min_importance)

        # Filter by category if specified
        if category:
            patterns = [p for p in patterns if p.category == category]

        # Convert to test-generation format
        test_patterns = []
        for pattern in patterns:
            test_patterns.append({
                'pattern_id': pattern.pattern_id,
                'name': pattern.name,
                'category': pattern.category,
                'importance': pattern.importance,
                'test_value': pattern.test_generation_value,
                'regex': pattern.regex_pattern,
                'examples': pattern.examples[:3],  # Top 3 examples
                'relationships': pattern.relationships,
                'occurrence_count': pattern.occurrence_count,
                'confidence_score': pattern.confidence_score
            })

        return test_patterns


if __name__ == "__main__":
    import argparse
    import os

    parser = argparse.ArgumentParser(description='Learned Pattern Ingestion System')
    parser.add_argument('--repo', type=str, required=True, help='Path to ReScript repository')
    parser.add_argument('--pattern-registry', type=str, default='./llm_pattern_registry.json',
                       help='Path to LLM pattern registry')
    parser.add_argument('--vector-db', type=str, default='./learned_pattern_vector_db',
                       help='Vector database path')
    parser.add_argument('--api-key', type=str, help='OpenAI API key (or set OPENAI_API_KEY env var)')
    parser.add_argument('--modules', type=str, nargs='+', help='Target modules')
    parser.add_argument('--no-learning', action='store_true', help='Skip new pattern discovery during ingestion')
    parser.add_argument('--output', type=str, default='./learned_pattern_ingestion_report.json',
                       help='Output report path')

    args = parser.parse_args()

    # Set API key if provided
    if args.api_key:
        os.environ['OPENAI_API_KEY'] = args.api_key

    logger.info("🧠 Starting Learned Pattern Ingestion System")

    try:
        system = LearnedPatternIngestionSystem(
            vector_db_path=args.vector_db,
            pattern_registry_path=args.pattern_registry,
            llm_api_key=args.api_key
        )

        stats = system.ingest_repository_with_learning(
            repo_path=args.repo,
            target_modules=args.modules,
            learn_new_patterns=not args.no_learning
        )

        # Add pattern statistics to report
        stats['pattern_statistics'] = system.get_learned_pattern_stats()

        # Save report
        with open(args.output, 'w') as f:
            json.dump(stats, f, indent=2)

        print(f"\n✅ Learned pattern ingestion completed")
        print(f"📊 Report saved to: {args.output}")
        print(f"🗃️  Vector database: {args.vector_db}")
        print(f"🧠 Pattern registry: {args.pattern_registry}")

        # Display key results
        if 'learned_pattern_extraction' in stats:
            learned = stats['learned_pattern_extraction']
            print(f"\n📊 LEARNED PATTERN RESULTS:")
            print(f"  📁 Files processed: {learned.get('files_processed', 0)}")
            print(f"  🎯 Patterns extracted: {learned.get('total_patterns_extracted', 0)}")
            print(f"  🆕 New patterns discovered: {learned.get('new_patterns_discovered', 0)}")
            print(f"  ⏱️  Duration: {learned.get('duration_seconds', 0):.2f}s")

    except Exception as e:
        logger.error(f"❌ Fatal error: {e}", exc_info=True)
        print(f"\n❌ Ingestion failed: {e}")
        exit(1)