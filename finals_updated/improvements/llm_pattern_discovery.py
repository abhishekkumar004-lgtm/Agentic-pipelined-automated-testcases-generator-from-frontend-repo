#!/usr/bin/env python3
"""
LLM-Powered Pattern Discovery System

Uses LLM to discover patterns while ingesting files.
Creates a living pattern registry that evolves with each ingestion.

Benefits:
✅ Discovers UNKNOWN patterns (not predefined)
✅ Learns patterns specific to YOUR codebase
✅ Evolves over time with each ingestion
✅ Creates targeted regex based on actual code
✅ Identifies relationships and test generation value

Process:
1. Read each ReScript file
2. Ask LLM to identify patterns
3. Store patterns in JSON registry with regex
4. Use learned patterns for future extractions
"""

import json
import re
import hashlib
import time
import logging
from pathlib import Path
from typing import Dict, List, Set, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from datetime import datetime
import openai  # or your preferred LLM API

logger = logging.getLogger(__name__)


@dataclass
class DiscoveredPattern:
    """Pattern discovered by LLM"""
    pattern_id: str
    name: str
    description: str
    category: str
    importance: str  # HIGH, MEDIUM, LOW for test generation
    regex_pattern: str
    examples: List[str]
    file_count: int
    occurrence_count: int
    test_generation_value: str
    relationships: List[str]
    confidence_score: float
    first_discovered: str
    last_updated: str


class LLMPatternDiscovery:
    """LLM-powered pattern discovery and registry"""

    def __init__(self, pattern_registry_path: str = "./llm_pattern_registry.json",
                 llm_api_key: Optional[str] = None):
        """
        Initialize LLM pattern discovery

        Args:
            pattern_registry_path: Path to store learned patterns
            llm_api_key: OpenAI API key (or None for default)
        """
        self.pattern_registry_path = Path(pattern_registry_path)
        self.patterns: Dict[str, DiscoveredPattern] = {}
        self.llm_api_key = llm_api_key or os.getenv('OPENAI_API_KEY')

        # Initialize OpenAI
        if self.llm_api_key:
            openai.api_key = self.llm_api_key

        # Load existing patterns if they exist
        self._load_pattern_registry()

        # Pattern discovery prompts
        self.discovery_prompt = """
        You are an expert ReScript/React code analyzer specializing in test pattern discovery.

        Analyze this ReScript file and identify ALL patterns that would be important for automated test generation.

        Focus on:
        1. Component structures and lifecycle patterns
        2. Form validation and button enablement logic
        3. Navigation and routing flows
        4. State management and data flows
        5. API interactions and side effects
        6. Conditional rendering and UI logic
        7. Event handlers and user interactions

        For EACH pattern discovered, provide:
        - Pattern name (descriptive, e.g., "Button Enablement with Form Validation")
        - Description (what it does and why it matters for testing)
        - Category (form, navigation, state, api, modal, etc.)
        - Importance (HIGH/MEDIUM/LOW for test generation)
        - Regex pattern to find similar patterns in other files
        - Examples from this file
        - Test generation challenges it solves

        Respond in JSON format with this structure:
        {
            "discovered_patterns": [
                {
                    "name": "Pattern Name",
                    "description": "Detailed description",
                    "category": "form|navigation|state|api|modal|ui|custom",
                    "importance": "HIGH|MEDIUM|LOW",
                    "regex_pattern": "regex to find this pattern",
                    "examples": ["example1", "example2"],
                    "test_challenges": ["specific testing challenges this solves"],
                    "relationships": ["other patterns this often appears with"]
                }
            ],
            "file_insights": {
                "primary_function": "What this file/component does",
                "complexity_score": "1-10",
                "test_difficulty": "1-10"
            }
        }
        """

    def _load_pattern_registry(self):
        """Load existing pattern registry"""
        if self.pattern_registry_path.exists():
            try:
                with open(self.pattern_registry_path, 'r') as f:
                    registry_data = json.load(f)

                # Convert to DiscoveredPattern objects
                for pattern_id, pattern_data in registry_data.get('patterns', {}).items():
                    self.patterns[pattern_id] = DiscoveredPattern(**pattern_data)

                logger.info(f"✅ Loaded {len(self.patterns)} learned patterns from registry")

            except Exception as e:
                logger.error(f"Error loading pattern registry: {e}")
                self.patterns = {}
        else:
            logger.info("🆕 No existing pattern registry found - starting fresh")

    def _save_pattern_registry(self):
        """Save pattern registry to disk"""
        try:
            registry_data = {
                "metadata": {
                    "total_patterns": len(self.patterns),
                    "last_updated": datetime.now().isoformat(),
                    "version": "1.0"
                },
                "patterns": {
                    pattern_id: asdict(pattern)
                    for pattern_id, pattern in self.patterns.items()
                }
            }

            # Create backup of existing registry
            if self.pattern_registry_path.exists():
                backup_path = self.pattern_registry_path.with_suffix('.json.backup')
                self.pattern_registry_path.rename(backup_path)
                logger.info(f"📁 Backed up existing registry to {backup_path}")

            # Save new registry
            self.pattern_registry_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.pattern_registry_path, 'w') as f:
                json.dump(registry_data, f, indent=2)

            logger.info(f"💾 Saved {len(self.patterns)} patterns to {self.pattern_registry_path}")

        except Exception as e:
            logger.error(f"Error saving pattern registry: {e}")

    def analyze_file_for_patterns(self, file_path: Path, file_content: str) -> Dict[str, Any]:
        """
        Analyze a single file using LLM to discover patterns

        Args:
            file_path: Path to ReScript file
            file_content: File content

        Returns:
            Discovered patterns and insights
        """
        if not self.llm_api_key:
            logger.warning("No LLM API key available - skipping pattern discovery")
            return {"discovered_patterns": [], "file_insights": {}}

        try:
            # Prepare the content for LLM
            prompt = f"{self.discovery_prompt}\n\nFile: {file_path}\n\nContent:\n```\n{file_content[:10000]}\n```"

            # Call LLM (using OpenAI as example)
            response = openai.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert ReScript/React code analyzer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,  # Lower temperature for consistent pattern recognition
                max_tokens=2000
            )

            llm_response = response.choices[0].message.content

            # Parse LLM response
            try:
                llm_data = json.loads(llm_response)
            except json.JSONDecodeError:
                # Try to extract JSON from the response
                json_match = re.search(r'\{.*\}', llm_response, re.DOTALL)
                if json_match:
                    llm_data = json.loads(json_match.group())
                else:
                    logger.error(f"Could not parse LLM response for {file_path}")
                    return {"discovered_patterns": [], "file_insights": {}}

            # Process discovered patterns
            new_patterns = []
            for pattern_data in llm_data.get('discovered_patterns', []):
                pattern_id = self._generate_pattern_id(pattern_data)

                # Update existing pattern or create new one
                if pattern_id in self.patterns:
                    # Update existing pattern
                    existing_pattern = self.patterns[pattern_id]
                    existing_pattern.occurrence_count += 1
                    existing_pattern.last_updated = datetime.now().isoformat()

                    # Add new examples if not already present
                    for example in pattern_data.get('examples', []):
                        if example not in existing_pattern.examples:
                            existing_pattern.examples.append(example)

                    # Update file count if this is a new file
                    if str(file_path) not in getattr(existing_pattern, 'files_analyzed', []):
                        existing_pattern.file_count += 1
                        if not hasattr(existing_pattern, 'files_analyzed'):
                            existing_pattern.files_analyzed = []
                        existing_pattern.files_analyzed.append(str(file_path))
                else:
                    # Create new pattern
                    new_pattern = DiscoveredPattern(
                        pattern_id=pattern_id,
                        name=pattern_data['name'],
                        description=pattern_data['description'],
                        category=pattern_data['category'],
                        importance=pattern_data['importance'],
                        regex_pattern=pattern_data['regex_pattern'],
                        examples=pattern_data.get('examples', []),
                        file_count=1,
                        occurrence_count=1,
                        test_generation_value=self._assess_test_value(pattern_data),
                        relationships=pattern_data.get('relationships', []),
                        confidence_score=0.8,  # Initial confidence from LLM
                        first_discovered=datetime.now().isoformat(),
                        last_updated=datetime.now().isoformat(),
                        files_analyzed=[str(file_path)]
                    )
                    self.patterns[pattern_id] = new_pattern
                    new_patterns.append(new_pattern)

            # Save updated registry
            self._save_pattern_registry()

            logger.info(f"🔍 Discovered {len(new_patterns)} new patterns in {file_path}")

            return {
                "discovered_patterns": [asdict(p) for p in new_patterns],
                "file_insights": llm_data.get('file_insights', {}),
                "total_patterns_in_file": len(llm_data.get('discovered_patterns', []))
            }

        except Exception as e:
            logger.error(f"Error analyzing {file_path} with LLM: {e}")
            return {"discovered_patterns": [], "file_insights": {}}

    def _generate_pattern_id(self, pattern_data: Dict) -> str:
        """Generate unique pattern ID from pattern data"""
        # Create hash from pattern name and regex
        content = f"{pattern_data['name']}_{pattern_data['regex_pattern']}"
        hash_value = hashlib.md5(content.encode()).hexdigest()[:12]

        # Create readable ID
        name_clean = re.sub(r'[^a-zA-Z0-9]', '_', pattern_data['name'])[:20]
        return f"{name_clean}_{hash_value}"

    def _assess_test_value(self, pattern_data: Dict) -> str:
        """Assess test generation value of pattern"""
        importance = pattern_data.get('importance', 'MEDIUM')
        category = pattern_data.get('category', 'custom')

        # High-value categories for testing
        high_value_categories = {'form', 'navigation', 'modal', 'api', 'state'}
        medium_value_categories = {'ui', 'event'}

        if importance == 'HIGH' and category in high_value_categories:
            return 'HIGH'
        elif importance == 'HIGH' or category in high_value_categories:
            return 'MEDIUM'
        elif category in medium_value_categories:
            return 'MEDIUM'
        else:
            return 'LOW'

    def get_high_value_patterns(self, min_importance: str = 'MEDIUM') -> List[DiscoveredPattern]:
        """Get patterns sorted by importance for test generation"""
        importance_order = {'HIGH': 3, 'MEDIUM': 2, 'LOW': 1}
        min_score = importance_order.get(min_importance, 2)

        high_value_patterns = [
            pattern for pattern in self.patterns.values()
            if importance_order.get(pattern.importance, 1) >= min_score
        ]

        # Sort by test generation value and occurrence count
        return sorted(
            high_value_patterns,
            key=lambda p: (
                importance_order.get(p.test_generation_value, 1) * -1,
                p.occurrence_count * -1,
                p.confidence_score * -1
            )
        )

    def get_patterns_for_category(self, category: str) -> List[DiscoveredPattern]:
        """Get all patterns for a specific category"""
        return [
            pattern for pattern in self.patterns.values()
            if pattern.category == category
        ]

    def get_pattern_statistics(self) -> Dict[str, Any]:
        """Get statistics about discovered patterns"""
        total_patterns = len(self.patterns)
        if total_patterns == 0:
            return {"total_patterns": 0}

        # Count by category
        categories = {}
        importance_counts = {'HIGH': 0, 'MEDIUM': 0, 'LOW': 0}
        total_occurrences = 0

        for pattern in self.patterns.values():
            # Category counts
            if pattern.category not in categories:
                categories[pattern.category] = 0
            categories[pattern.category] += 1

            # Importance counts
            importance_counts[pattern.importance] += 1
            total_occurrences += pattern.occurrence_count

        return {
            "total_patterns": total_patterns,
            "categories": categories,
            "importance_distribution": importance_counts,
            "total_occurrences": total_occurrences,
            "average_occurrences_per_pattern": total_occurrences / total_patterns,
            "last_updated": datetime.now().isoformat()
        }

    def test_pattern_regex(self, pattern_id: str, test_content: str) -> int:
        """Test a pattern's regex against content to validate it"""
        if pattern_id not in self.patterns:
            return 0

        pattern = self.patterns[pattern_id]

        try:
            matches = list(re.finditer(pattern.regex_pattern, test_content, re.MULTILINE | re.DOTALL))
            return len(matches)
        except re.error as e:
            logger.error(f"Invalid regex pattern for {pattern_id}: {e}")
            return 0

    def refine_pattern_from_feedback(self, pattern_id: str, feedback: Dict[str, Any]):
        """
        Refine a pattern based on feedback (/false positives, missed patterns)

        Args:
            pattern_id: Pattern to refine
            feedback: Feedback data with corrections
        """
        if pattern_id not in self.patterns:
            logger.error(f"Pattern {pattern_id} not found")
            return

        pattern = self.patterns[pattern_id]

        # Update pattern based on feedback
        if feedback.get('improved_regex'):
            old_regex = pattern.regex_pattern
            pattern.regex_pattern = feedback['improved_regex']
            pattern.last_updated = datetime.now().isoformat()

            # Adjust confidence based on feedback
            confidence_change = feedback.get('confidence_change', 0)
            pattern.confidence_score = max(0, min(1, pattern.confidence_score + confidence_change))

            logger.info(f"🔄 Refined pattern {pattern.name}: {old_regex} → {pattern.regex_pattern}")

        # Add new examples if provided
        for example in feedback.get('new_examples', []):
            if example not in pattern.examples:
                pattern.examples.append(example)

        # Save updated pattern
        self._save_pattern_registry()


if __name__ == "__main__":
    import argparse
    import os

    parser = argparse.ArgumentParser(description='LLM Pattern Discovery System')
    parser.add_argument('--file', type=str, help='Single ReScript file to analyze')
    parser.add_argument('--directory', type=str, help='Directory of ReScript files to analyze')
    parser.add_argument('--registry', type=str, default='./llm_pattern_registry.json',
                       help='Pattern registry file')
    parser.add_argument('--api-key', type=str, help='OpenAI API key (or set OPENAI_API_KEY env var)')
    parser.add_argument('--stats', action='store_true', help='Show pattern statistics')

    args = parser.parse_args()

    # Set API key if provided
    if args.api_key:
        os.environ['OPENAI_API_KEY'] = args.api_key

    discovery = LLMPatternDiscovery(args.registry)

    if args.stats:
        # Show statistics
        stats = discovery.get_pattern_statistics()
        print("\n📊 PATTERNS REGISTRY STATISTICS:")
        print(json.dumps(stats, indent=2))

        # Show high-value patterns
        high_value = discovery.get_high_value_patterns()
        print(f"\n🎯 HIGH-VALUE PATTERNS ({len(high_value)}):")
        for pattern in high_value[:10]:
            print(f"  • {pattern.name} ({pattern.importance}, {pattern.occurrence_count} occurrences)")

    elif args.file:
        # Analyze single file
        with open(args.file, 'r') as f:
            content = f.read()

        print(f"\n🔍 Analyzing: {args.file}")
        results = discovery.analyze_file_for_patterns(Path(args.file), content)

        print(f"✅ Discovered {len(results.get('discovered_patterns', []))} patterns")
        for pattern in results.get('discovered_patterns', []):
            print(f"  • {pattern['name']} ({pattern['importance']})")

    elif args.directory:
        # Analyze directory
        rescript_files = list(Path(args.directory).rglob('*.res'))
        print(f"\n🔍 Analyzing {len(rescript_files)} ReScript files...")

        total_new_patterns = 0
        for i, file_path in enumerate(rescript_files[:10]):  # Limit to 10 for demo
            print(f"  [{i+1}/10] {file_path.name}")

            with open(file_path, 'r') as f:
                content = f.read()

            results = discovery.analyze_file_for_patterns(file_path, content)
            total_new_patterns += len(results.get('discovered_patterns', []))

            # Rate limiting
            time.sleep(1)

        print(f"\n✅ Total new patterns discovered: {total_new_patterns}")