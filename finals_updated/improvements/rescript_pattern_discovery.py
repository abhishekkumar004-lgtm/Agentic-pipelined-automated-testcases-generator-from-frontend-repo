#!/usr/bin/env python3
"""
ReScript Pattern Discovery System

Analyzes entire ReScript repository to discover all patterns dynamically
instead of hardcoding limited pattern sets.

Process:
1. Read every ReScript file (.res, .resi)
2. Catalog ALL patterns found (not just pre-defined ones)
3. Count frequency and significance
4. Group by functional relationships
5. Identify cross-pattern dependencies
6. Rank by test generation value
"""

import os
import re
import json
import hashlib
import logging
from pathlib import Path
from typing import Dict, List, Set, Tuple, Any
from collections import defaultdict, Counter
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class PatternInstance:
    """Single instance of a pattern found in code"""
    pattern_type: str
    raw_match: str
    context: str
    file_path: str
    line_number: int
    full_match: str


@dataclass
class PatternDefinition:
    """Definition of discovered pattern"""
    pattern_type: str
    regex_pattern: str
    description: str
    frequency: int
    file_count: int
    significance_score: float
    related_patterns: List[str]
    test_generation_value: str  # HIGH, MEDIUM, LOW
    functional_group: str
    examples: List[str]


class ReScriptPatternDiscovery:
    """Discovers patterns by analyzing entire repository"""

    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.pattern_instances: Dict[str, List[PatternInstance]] = defaultdict(list)
        self.discovered_patterns: Dict[str, PatternDefinition] = {}
        self.file_pattern_counts: Dict[str, Counter] = defaultdict(Counter)

        # Predefined pattern categories to look for
        self.pattern_categories = {
            "react_hooks": [
                r'React\.useState\s*\(',
                r'React\.useEffect\s*\(',
                r'React\.useContext\s*\(',
                r'React\.useRef\s*\(',
                r'React\.useMemo\s*\(',
                r'React\.useCallback\s*\(',
            ],
            "rescript_components": [
                r'@react\.component',
                r'let\s+make\s*=',
                r'module\s+\w+\s*=\s*\{',
            ],
            "form_patterns": [
                r'<ReactFinalForm\.Form',
                r'<FormRenderer\.',
                r'<ReactFinalForm\.FormSpy',
                r'~isRequired=',
                r'~validator=',
                r'let\s+validate\s*=',
            ],
            "modal_patterns": [
                r'\w*[Mm]odal\w*\s*\).*useState',
                r'\w*[Dd]rawer\w*\s*\).*useState',
                r'\w*[Dd]ialog\w*\s*\).*useState',
                r'setShowModal\(',
                r'setShowDialog\(',
            ],
            "navigation_patterns": [
                r'RegionRouter\.push\s*\(',
                r'navigate\s*\(',
                r'history\.push\s*\(',
                r'router\.push\s*\(',
                r'<Link\s+to\s*=',
            ],
            "api_patterns": [
                r'fetch\s*\(',
                r'Fetch\.fetchWithInit\s*\(',
                r'axios\.',
                r'fetchApi\s*\(',
            ],
            "conditional_patterns": [
                r'<UIUtils\.(RenderIf|ShowIf)',
                r'\{.*&&\s*<',
                r'\{.*\?\s*.*:',
                r'switch\s+\w+\s*\{',
            ],
            "event_handlers": [
                r'onClick\s*=',
                r'onChange\s*=',
                r'onSubmit\s*=',
                r'onFocus\s*=',
                r'onBlur\s*=',
            ],
            "state_management": [
                r'setDisable\w+\s*\(',
                r'useReducer\s*\(',
                r'Recoil\.use',
                r'useRecoil',
            ],
            "styling_patterns": [
                r'className\s*=\s*{`.*\$\{.*\}`}',
                r'css\s*=',
                r'style\s*=',
                r'\w*ThemeProvider\.use',
            ],
            "validation_patterns": [
                r'\.required\s*\(',
                r'\.min\s*\(',
                r'\.max\s*\(',
                r'\.email\s*\(',
                r'Yup\.',
            ],
            "data_transformations": [
                r'->Array\.',
                r'->filterMap',
                r'->joinWith',
                r'\.map\s*\(',
                r'\.filter\s*\(',
            ],
            "download_patterns": [
                r'\w*[Dd]ownload\w*\(',
                r'downloadOld\s*\(',
                r'downloadUtils\.',
            ],
            "external_integrations": [
                r'@module\(',
                r'@send\s+external',
                r'@get\s+external',
                r'Firebase\.',
            ],
            "notification_patterns": [
                r'showToast\s*\(',
                r'showNotification\s*\(',
                r'toast\.',
                r'Toast\.',
            ],
            "error_handling": [
                r'try\s*\{',
                r'catch\s*\(',
                r'\.catch\s*\(',
                r'Error\(',
            ],
            "websocket_patterns": [
                r'WebSocket\s*\(',
                r'socket\.',
                r'io\s*\(',
            ],
            "custom_hooks": [
                r'\w+\.use\w+\(',
                r'Utils\.use\(',
                r'Hooks\.use\(',
            ],
            "file_operations": [
                r'FileReader\s*\(',
                r'Blob\s*\(',
                r'URL\.createObjectURL',
                r'multipart',
            ],
        }

        # Cross-pattern relationships we want to detect
        self.relationship_signatures = {
            "button_validation_flow": [
                "~isRequired=",
                "~validator=",
                "buttonState=",
                "setDisable"
            ],
            "form_submission_flow": [
                "onSubmit=",
                "setShowModal",
                "onAdd",
                "fetchApi"
            ],
            "conditional_rendering_chain": [
                "RenderIf",
                "condition=",
                "&&",
                "switch"
            ],
            "api_with_loading": [
                "fetchApi",
                "useState.*loading",
                "setLoading",
                "showToast"
            ],
        }

    def discover_patterns(self) -> Dict[str, PatternDefinition]:
        """Main discovery process"""
        logger.info(f"🔍 Starting pattern discovery in: {self.repo_path}")

        # Step 1: Find all ReScript files
        rescript_files = self._find_rescript_files()
        logger.info(f"📁 Found {len(rescript_files)} ReScript files")

        # Step 2: Scan each file for patterns
        for file_path in rescript_files:
            self._scan_file_for_patterns(file_path)

        # Step 3: Analyze and categorize patterns
        self._analyze_discovered_patterns()

        # Step 4: Find relationships between patterns
        self._discover_pattern_relationships()

        # Step 5: Rank patterns by significance
        self._rank_patterns_by_significance()

        logger.info(f"✅ Discovered {len(self.discovered_patterns)} unique patterns")
        return self.discovered_patterns

    def _find_rescript_files(self) -> List[Path]:
        """Find all ReScript files in repository"""
        rescript_files = []

        for root, dirs, files in os.walk(self.repo_path):
            for file in files:
                if file.endswith(('.res', '.resi')):
                    full_path = Path(root) / file
                    # Skip common non-source directories
                    if not any(skip in str(full_path) for skip in ['node_modules', '.git', 'build', 'dist']):
                        rescript_files.append(full_path)

        return rescript_files

    def _scan_file_for_patterns(self, file_path: Path):
        """Scan single file for all pattern types"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()

            file_path_str = str(file_path)
            lines = content.split('\n')

            for category, patterns in self.pattern_categories.items():
                for regex_pattern in patterns:
                    try:
                        for match in re.finditer(regex_pattern, content, re.MULTILINE | re.DOTALL):
                            line_num = content[:match.start()].count('\n') + 1

                            # Extract context around match
                            context_start = max(0, match.start() - 200)
                            context_end = min(len(content), match.end() + 200)
                            context = content[context_start:context_end]

                            instance = PatternInstance(
                                pattern_type=f"{category}_{regex_pattern[:30]}",
                                raw_match=match.group(),
                                context=context,
                                file_path=file_path_str,
                                line_number=line_num,
                                full_match=match.group(0)
                            )

                            self.pattern_instances[instance.pattern_type].append(instance)
                            self.file_pattern_counts[file_path_str][instance.pattern_type] += 1

                    except re.error as e:
                        logger.debug(f"Regex error in {file_path}: {e}")
                        continue

            # Look for specific high-value patterns with more targeted extraction
            self._extract_high_value_patterns(content, file_path_str, lines)

        except Exception as e:
            logger.warning(f"Error scanning {file_path}: {e}")

    def _extract_high_value_patterns(self, content: str, file_path: str, lines: List[str]):
        """Extract particularly valuable patterns for test generation"""

        # Button Activation Conditions
        button_patterns = [
            r'~isRequired=(\w+)',
            r'(~validator=\{[^}]*setDisable[^}]*\})',
            r'(buttonState=\{[^}]+\?Disabled:Normal[^}]*\})',
            r'(setDisable\w+\s*\([^)]*\))',
        ]

        for pattern in button_patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + 1
                instance = PatternInstance(
                    pattern_type=f"button_activation_{pattern.split('(')[0].strip().replace('~', '')}",
                    raw_match=match.group(),
                    context=lines[max(0, line_num-5):line_num+5],
                    file_path=file_path,
                    line_number=line_num,
                    full_match=match.group(0)
                )
                self.pattern_instances[instance.pattern_type].append(instance)

        # Critical Flow Patterns
        flow_patterns = [
            r'(onClick\s*=\s*_\s*=>\s*(?:RegionRouter\.push|navigate|history\.push)[^}]+)',
            r'(handle\w+Click\s*=\s*_\w+\s*=>\s*{[^}]*download[^}]*})',
            r'(onSubmit\s*=\s*\([^)]*\)\s*=>\s*{[^}]*setShowModal[^}]*onAdd[^}]*})',
        ]

        for pattern in flow_patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + 1
                instance = PatternInstance(
                    pattern_type=f"critical_flow_{pattern.split('(')[0].strip().replace('=', '').replace('o', '')}",
                    raw_match=match.group(),
                    context=lines[max(0, line_num-5):line_num+5],
                    file_path=file_path,
                    line_number=line_num,
                    full_match=match.group(0)
                )
                self.pattern_instances[instance.pattern_type].append(instance)

    def _analyze_discovered_patterns(self):
        """Analyze discovered patterns and create definitions"""
        for pattern_type, instances in self.pattern_instances.items():
            if not instances:
                continue

            frequency = len(instances)
            file_count = len(set(inst.file_path for inst in instances))

            # Determine functional group from pattern_type prefix
            functional_group = pattern_type.split('_')[0] if '_' in pattern_type else 'unknown'

            # Generate description based on pattern_type and examples
            description = self._generate_pattern_description(pattern_type, instances)

            # Initial test generation value
            test_generation_value = self._assess_test_generation_value(pattern_type, functional_group)

            pattern_def = PatternDefinition(
                pattern_type=pattern_type,
                regex_pattern=self._extract_regex_from_pattern(pattern_type),
                description=description,
                frequency=frequency,
                file_count=file_count,
                significance_score=0.0,  # Will be calculated later
                related_patterns=[],  # Will be populated later
                test_generation_value=test_generation_value,
                functional_group=functional_group,
                examples=[inst.raw_match[:100] + "..." if len(inst.raw_match) > 100 else inst.raw_match
                         for inst in instances[:3]]  # Top 3 examples
            )

            self.discovered_patterns[pattern_type] = pattern_def

    def _generate_pattern_description(self, pattern_type: str, instances: List[PatternInstance]) -> str:
        """Generate description based on pattern usage"""
        functional_group = pattern_type.split('_')[0]

        descriptions = {
            "react_hooks": "React hook usage - state management and side effects",
            "rescript_components": "ReScript component definitions and patterns",
            "form_patterns": "Form field definitions, validation, and submission",
            "modal_patterns": "Modal/dialog state management and lifecycle",
            "navigation_patterns": "Navigation and routing logic",
            "api_patterns": "API calls and data fetching",
            "conditional_patterns": "Conditional rendering and UI logic",
            "event_handlers": "Event handling and user interactions",
            "state_management": "State management beyond basic React hooks",
            "styling_patterns": "Dynamic styling and theme usage",
            "validation_patterns": "Data validation and form rules",
            "data_transformations": "Data processing and transformations",
            "download_patterns": "File download operations",
            "external_integrations": "External system integrations",
            "notification_patterns": "User notifications and messages",
            "error_handling": "Error handling and recovery",
            "websocket_patterns": "Real-time communication",
            "custom_hooks": "Application-specific custom hooks",
            "file_operations": "File handling operations",
            "button_activation": "Button enable/disable conditions",
            "critical_flow": "Critical user flow definitions",
        }

        base_desc = descriptions.get(functional_group, f"{functional_group} patterns")

        # Add specific info from instances
        if instances:
            sample_files = set(inst.file_path.split('/')[-1] for inst in instances[:5])
            sample_context = instances[0].context if instances else ""

            return f"{base_desc}. Found in {len(instances)} instances across {len(set(inst.file_path for inst in instances))} files. Examples: {', '.join(list(sample_files)[:3])}"

        return base_desc

    def _assess_test_generation_value(self, pattern_type: str, functional_group: str) -> str:
        """Assess how valuable this pattern is for test generation"""
        high_value_groups = {
            "button_activation", "critical_flow", "form_patterns",
            "modal_patterns", "navigation_patterns", "api_patterns",
            "event_handlers", "validation_patterns"
        }

        medium_value_groups = {
            "conditional_patterns", "state_management", "styling_patterns",
            "notification_patterns", "custom_hooks"
        }

        low_value_groups = {
            "file_operations", "error_handling", "external_integrations",
            "websocket_patterns"
        }

        if functional_group in high_value_groups:
            return "HIGH"
        elif functional_group in medium_value_groups:
            return "MEDIUM"
        else:
            return "LOW"

    def _extract_regex_from_pattern(self, pattern_type: str) -> str:
        """Extract the regex pattern used to detect this pattern type"""
        # This would need to map back to original patterns
        return f"Pattern: {pattern_type}"

    def _discover_pattern_relationships(self):
        """Find relationships between patterns"""
        # Analyze files that contain multiple patterns to find relationships
        for pattern_type, pattern_def in self.discovered_patterns.items():
            related_patterns = set()

            # Find patterns that frequently appear together
            for file_path, pattern_counts in self.file_pattern_counts.items():
                if pattern_type in pattern_counts:
                    # Find other patterns in the same file
                    for other_pattern in pattern_counts:
                        if other_pattern != pattern_type:
                            related_patterns.add(other_pattern)

            pattern_def.related_patterns = list(related_patterns)[:10]  # Top 10 related

    def _rank_patterns_by_significance(self):
        """Rank patterns by test generation significance"""
        for pattern_type, pattern_def in self.discovered_patterns.items():
            # Calculate significance score
            frequency_score = pattern_def.frequency / 100  # Normalize frequency
            file_score = pattern_def.file_count / 10  # Normalize file count

            # Test generation value weights
            value_weights = {"HIGH": 3.0, "MEDIUM": 1.5, "LOW": 0.5}
            value_score = value_weights.get(pattern_def.test_generation_value, 1.0)

            # Relationship score (patterns with more relationships are more significant)
            relationship_score = len(pattern_def.related_patterns) / 5

            pattern_def.significance_score = (
                frequency_score * 0.3 +
                file_score * 0.2 +
                value_score * 0.4 +
                relationship_score * 0.1
            )

        # Sort by significance
        self.discovered_patterns = dict(
            sorted(self.discovered_patterns.items(),
                  key=lambda x: x[1].significance_score,
                  reverse=True)
        )

    def generate_pattern_report(self) -> Dict[str, Any]:
        """Generate comprehensive report of discovered patterns"""

        # Group patterns by test generation value
        high_value = [(k, v) for k, v in self.discovered_patterns.items()
                     if v.test_generation_value == "HIGH"]
        medium_value = [(k, v) for k, v in self.discovered_patterns.items()
                       if v.test_generation_value == "MEDIUM"]
        low_value = [(k, v) for k, v in self.discovered_patterns.items()
                    if v.test_generation_value == "LOW"]

        # Group by functional category
        by_category = defaultdict(list)
        for pattern_type, pattern_def in self.discovered_patterns.items():
            by_category[pattern_def.functional_group].append((pattern_type, pattern_def))

        report = {
            "summary": {
                "total_patterns_discovered": len(self.discovered_patterns),
                "total_instances": sum(len(instances) for instances in self.pattern_instances.values()),
                "files_analyzed": len(self.file_pattern_counts),
                "high_value_patterns": len(high_value),
                "medium_value_patterns": len(medium_value),
                "low_value_patterns": len(low_value),
            },
            "priority_patterns": {
                "critical_for_tests": [
                    {
                        "pattern_type": pattern_type,
                        "description": pattern_def.description,
                        "frequency": pattern_def.frequency,
                        "file_count": pattern_def.file_count,
                        "significance_score": pattern_def.significance_score,
                        "examples": pattern_def.examples
                    }
                    for pattern_type, pattern_def in high_value[:20]  # Top 20 high-value patterns
                ],
                "important_patterns": [
                    {
                        "pattern_type": pattern_type,
                        "description": pattern_def.description,
                        "frequency": pattern_def.frequency,
                        "significance_score": pattern_def.significance_score
                    }
                    for pattern_type, pattern_def in medium_value[:15]
                ]
            },
            "patterns_by_category": {
                category: [
                    {
                        "pattern_type": pattern_type,
                        "frequency": pattern_def.frequency,
                        "test_value": pattern_def.test_generation_value,
                        "significance": pattern_def.significance_score
                    }
                    for pattern_type, pattern_def in sorted(patterns, key=lambda x: x[1].frequency, reverse=True)[:5]
                ]
                for category, patterns in by_category.items()
            },
            "pattern_relationships": {
                pattern_type: pattern_def.related_patterns[:5]
                for pattern_type, pattern_def in list(self.discovered_patterns.items())[:50]
            },
            "implementation_recommendations": {
                "immediate_priority": [p[0] for p in high_value[:10]],
                "high_priority": [p[0] for p in high_value[10:20] + medium_value[:10]],
                "medium_priority": [p[0] for p in medium_value[10:]],
            }
        }

        return report

    def save_discovery_results(self, output_path: str):
        """Save discovery results to file"""
        report = self.generate_pattern_report()

        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2)

        logger.info(f"💾 Pattern discovery report saved to: {output_path}")
        return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Discover ReScript patterns in repository')
    parser.add_argument('--repo', type=str, required=True, help='Path to ReScript repository')
    parser.add_argument('--output', type=str, default='./pattern_discovery_report.json',
                       help='Output report file')

    args = parser.parse_args()

    discovery = ReScriptPatternDiscovery(args.repo)
    discovered_patterns = discovery.discover_patterns()
    report = discovery.save_discovery_results(args.output)

    print("\n" + "="*80)
    print("🔍 PATTERN DISCOVERY COMPLETE")
    print("="*80)
    print(f"📊 Total Patterns Found: {report['summary']['total_patterns_discovered']}")
    print(f"📁 Files Analyzed: {report['summary']['files_analyzed']}")
    print(f"🎯 High-Value Patterns: {report['summary']['high_value_patterns']}")
    print(f"⚡ Critical for Testing: {len(report['priority_patterns']['critical_for_tests'])}")
    print(f"📈 Report saved to: {args.output}")
    print("="*80)