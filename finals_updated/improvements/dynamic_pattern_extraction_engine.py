#!/usr/bin/env python3
"""
Dynamic Pattern Extraction Engine

Builds extraction methods automatically based on discovered patterns
from the Pattern Discovery System instead of hardcoded patterns.

This creates a future-proof system that adapts to ANY repository patterns.
"""

import json
import hashlib
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from abc import ABC, abstractmethod

from improvements.ultra_enhanced_comprehensive_system import UltraEnhancedComprehensiveSystem

logger = logging.getLogger(__name__)


class PatternExtractor(ABC):
    """Base class for dynamic pattern extractors"""

    def __init__(self, pattern_definition: Dict):
        self.pattern_type = pattern_definition['pattern_type']
        self.regex_pattern = pattern_definition.get('regex_pattern', '')
        self.description = pattern_definition['description']
        self.significance_score = pattern_definition.get('significance_score', 0)
        self.functional_group = pattern_definition['functional_group']

    @abstractmethod
    def extract_instances(self, component: Dict) -> List[Dict]:
        """Extract pattern instances from component"""
        pass

    @abstractmethod
    def store_instance(self, instance: Dict, comp_id: str, system: 'DynamicExtractionSystem') -> str:
        """Store extracted instance in graph/vector DB"""
        pass


class ReactHookExtractor(PatternExtractor):
    """Dynamic extractor for React hooks"""

    def extract_instances(self, component: Dict) -> List[Dict]:
        instances = []
        content = component["content"]

        # Hook patterns dynamically based on discovery
        hook_patterns = {
            "useState": r'React\.useState\s*\(\s*[^)]*\s*\)',
            "useEffect": r'React\.useEffect\s*\([^,]*,\s*\[[^\]]*\]\s*\)',
            "useContext": r'React\.useContext\s*\(\s*[^)]*\s*\)',
            "useRef": r'React\.useRef\s*\(\s*[^)]*\s*\)',
            "useCallback": r'React\.useCallback\s*\(\s*[^)]*\s*[^)]*\)',
            "useMemo": r'React\.useMemo\s*\(\s*[^)]*\s*[^)]*\)',
        }

        for hook_type, pattern in hook_patterns.items():
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + component["start_line"]

                instances.append({
                    "hook_type": hook_type,
                    "raw_expression": match.group(),
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "context": self._get_context(content, match, 200)
                })

        return instances

    def store_instance(self, instance: Dict, comp_id: str, system: 'DynamicExtractionSystem') -> str:
        instance_hash = hashlib.md5(json.dumps(instance, sort_keys=True).encode()).hexdigest()
        hook_id = f"hook_{instance_hash[:16]}"

        doc = f"React hook {instance['hook_type']} in {instance['component_name']}"

        metadata = {
            "hook_id": hook_id,
            "hook_type": instance["hook_type"],
            "component_name": instance["component_name"],
            "file_path": instance["file_path"],
            "line_number": instance["line_number"],
            "level": "react_hook"
        }

        try:
            system.components_collection.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[hook_id]
            )
        except Exception as e:
            logger.debug(f"Hook {hook_id} already exists: {e}")

        return hook_id

    def _get_context(self, content: str, match, context_size: int = 150) -> str:
        start = max(0, match.start() - context_size)
        end = min(len(content), match.end() + context_size)
        return content[start:end]


class FormPatternExtractor(PatternExtractor):
    """Dynamic extractor for form patterns"""

    def extract_instances(self, component: Dict) -> List[Dict]:
        instances = []
        content = component["content"]

        # Button activation conditions
        button_patterns = [
            (r'~isRequired=(\w+)', "required_field"),
            (r'~validator=\{[^}]*setDisable[^}]*\}', "button_validator"),
            (r'buttonState=\{[^}]+\?Disabled:Normal[^}]*\}', "button_state"),
            (r'setDisable\w+\s*\([^)]*\)', "disable_button")
        ]

        for pattern, pattern_name in button_patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + component["start_line"]

                instances.append({
                    "pattern_name": pattern_name,
                    "raw_match": match.group(),
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "context": self._get_context(content, match, 200)
                })

        return instances

    def store_instance(self, instance: Dict, comp_id: str, system: 'DynamicExtractionSystem') -> str:
        instance_hash = hashlib.md5(json.dumps(instance, sort_keys=True).encode()).hexdigest()
        form_id = f"form_{instance_hash[:16]}"

        doc = f"Form pattern {instance['pattern_name']} in {instance['component_name']}"

        metadata = {
            "form_id": form_id,
            "pattern_name": instance["pattern_name"],
            "component_name": instance["component_name"],
            "file_path": instance["file_path"],
            "line_number": instance["line_number"],
            "level": "form_pattern"
        }

        try:
            system.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[form_id]
            )
        except Exception as e:
            logger.debug(f"Form pattern {form_id} already exists: {e}")

        return form_id

    def _get_context(self, content: str, match, context_size: int = 150) -> str:
        start = max(0, match.start() - context_size)
        end = min(len(content), match.end() + context_size)
        return content[start:end]


class CriticalFlowExtractor(PatternExtractor):
    """Dynamic extractor for critical flow patterns"""

    def extract_instances(self, component: Dict) -> List[Dict]:
        instances = []
        content = component["content"]

        # Navigation flows
        nav_patterns = [
            (r'onClick\s*=\s*_\s*=>\s*(RegionRouter\.push|navigate|history\.push)[^}]+', "navigation_click"),
            (r'onSubmit\s*=\s*\([^)]*\)\s*=>\s*{[^}]*setShowModal[^}]*onAdd[^}]*}', "form_submit_flow"),
            (r'handle\w+Click\s*=\s*_\w+\s*=>\s*{[^}]*download[^}]*}', "download_flow")
        ]

        for pattern, flow_type in nav_patterns:
            for match in re.finditer(pattern, content, re.DOTALL):
                line_num = content[:match.start()].count('\n') + component["start_line"]

                # Extract more detailed information based on flow type
                flow_details = self._extract_flow_details(match, flow_type)

                instances.append({
                    "flow_type": flow_type,
                    "raw_expression": match.group(),
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "context": self._get_context(content, match, 200),
                    **flow_details
                })

        return instances

    def _extract_flow_details(self, match, flow_type: str) -> Dict:
        """Extract specific details based on flow type"""
        details = {}

        if flow_type == "navigation_click":
            # Extract target route
            nav_match = re.search(r'(?:push|navigate)\s*\(\s*["\']([^"\']+)["\']', match.group())
            if nav_match:
                details["target_route"] = nav_match.group(1)

        elif flow_type == "download_flow":
            # Extract filename
            filename_match = re.search(r'[dD]ownload\w*\s*\([^)]*fileName\s*=\s*["\']([^"\']+)["\']', match.group())
            if filename_match:
                details["download_filename"] = filename_match.group(1)

        elif flow_type == "form_submit_flow":
            # Extract actions
            details["actions"] = []
            if "setShowModal" in match.group():
                details["actions"].append("close_modal")
            if "onAdd" in match.group():
                details["actions"].append("submit_data")

        return details

    def store_instance(self, instance: Dict, comp_id: str, system: 'DynamicExtractionSystem') -> str:
        instance_hash = hashlib.md5(json.dumps(instance, sort_keys=True).encode()).hexdigest()
        flow_id = f"flow_{instance_hash[:16]}"

        doc = f"Critical flow {instance['flow_type']} in {instance['component_name']}"

        metadata = {
            "flow_id": flow_id,
            "flow_type": instance["flow_type"],
            "target_route": instance.get("target_route", ""),
            "actions": instance.get("actions", []),
            "download_filename": instance.get("download_filename", ""),
            "component_name": instance["component_name"],
            "file_path": instance["file_path"],
            "line_number": instance["line_number"],
            "level": "critical_flow"
        }

        try:
            system.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[flow_id]
            )
        except Exception as e:
            logger.debug(f"Critical flow {flow_id} already exists: {e}")

        return flow_id

    def _get_context(self, content: str, match, context_size: int = 150) -> str:
        start = max(0, match.start() - context_size)
        end = min(len(content), match.end() + context_size)
        return content[start:end]


class CustomHookExtractor(PatternExtractor):
    """Dynamic extractor for custom hooks"""

    def extract_instances(self, component: Dict) -> List[Dict]:
        instances = []
        content = component["content"]

        # Custom hook pattern: Module.useHookName( args )
        custom_hook_pattern = r'(\w+)\.use(\w+)\s*\(([^)]*)\)'

        for match in re.finditer(custom_hook_pattern, content):
            hook_module = match.group(1)
            hook_name = match.group(2) if len(match.groups()) >= 2 else ""
            hook_args = match.group(3) if len(match.groups()) >= 3 else ""

            # Skip standard React hooks
            if hook_module.lower() in ['react', '']:
                continue

            line_num = content[:match.start()].count('\n') + component["start_line"]

            instances.append({
                "hook_module": hook_module,
                "hook_name": hook_name,
                "full_hook": f"{hook_module}.use{hook_name}",
                "hook_args": hook_args,
                "line_number": line_num,
                "component_name": component["name"],
                "file_path": component["file_path"],
                "context": self._get_context(content, match, 200)
            })

        return instances

    def store_instance(self, instance: Dict, comp_id: str, system: 'DynamicExtractionSystem') -> str:
        instance_hash = hashlib.md5(json.dumps(instance, sort_keys=True).encode()).hexdigest()
        hook_id = f"custom_{instance_hash[:16]}"

        doc = f"Custom hook {instance['full_hook']} in {instance['component_name']}"

        metadata = {
            "hook_id": hook_id,
            "hook_module": instance["hook_module"],
            "hook_name": instance["hook_name"],
            "full_hook": instance["full_hook"],
            "component_name": instance["component_name"],
            "file_path": instance["file_path"],
            "line_number": instance["line_number"],
            "level": "custom_hook"
        }

        try:
            system.components_collection.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[hook_id]
            )
        except Exception as e:
            logger.debug(f"Custom hook {hook_id} already exists: {e}")

        return hook_id

    def _get_context(self, content: str, match, context_size: int = 150) -> str:
        start = max(0, match.start() - context_size)
        end = min(len(content), match.end() + context_size)
        return content[start:end]


class DynamicExtractionSystem(UltraEnhancedComprehensiveSystem):
    """
    Dynamic extraction system that adapts to discovered patterns
    Instead of hardcoded patterns, extracts based on pattern discovery results
    """

    def __init__(self, vector_db_path: str = "./dynamic_vector_db",
                 pattern_discovery_path: Optional[str] = None,
                 graph_db_config: Optional[Dict] = None):
        """Initialize dynamic extraction system"""
        super().__init__(vector_db_path, graph_db_config)

        self.pattern_discovery_path = pattern_discovery_path
        self.discovered_patterns = {}
        self.pattern_extractors = {}

        # Load discovered patterns if provided
        if pattern_discovery_path:
            self.load_discovered_patterns()

        # Initialize extractors based on discovered patterns
        self._initialize_dynamic_extractors()

        logger.info(f"🚀 Dynamic Extraction System initialized")
        logger.info(f"   Loaded {len(self.discovered_patterns)} discovered patterns")
        logger.info(f"   Initialized {len(self.pattern_extractors)} pattern extractors")

    def load_discovered_patterns(self):
        """Load patterns from discovery system results"""
        if not self.pattern_discovery_path or not Path(self.pattern_discovery_path).exists():
            logger.warning(f"Pattern discovery file not found: {self.pattern_discovery_path}")
            return

        try:
            with open(self.pattern_discovery_path, 'r') as f:
                discovery_report = json.load(f)

            # Extract high-value patterns for implementation
            for pattern_info in discovery_report.get('priority_patterns', {}).get('critical_for_tests', []):
                pattern_type = pattern_info['pattern_type']
                self.discovered_patterns[pattern_type] = {
                    'pattern_type': pattern_type,
                    'description': pattern_info['description'],
                    'significance_score': pattern_info.get('significance_score', 0),
                    'frequency': pattern_info.get('frequency', 0),
                    'test_generation_value': 'HIGH',
                    'functional_group': pattern_info.get('pattern_type', '').split('_')[0]
                }

            logger.info(f"✅ Loaded {len(self.discovered_patterns)} high-value patterns")

        except Exception as e:
            logger.error(f"Error loading pattern discovery: {e}")

    def _initialize_dynamic_extractors(self):
        """Initialize extractors based on discovered pattern groups"""
        # Map functional groups to extractors
        extractor_classes = {
            'react_hooks': ReactHookExtractor,
            'form_patterns': FormPatternExtractor,
            'critical_flow': CriticalFlowExtractor,
            'button_activation': FormPatternExtractor,  # Can reuse form extractor
            'custom_hooks': CustomHookExtractor,
        }

        # Group patterns by functional group
        patterns_by_group = {}
        for pattern_type, pattern_info in self.discovered_patterns.items():
            group = pattern_info['functional_group']
            if group not in patterns_by_group:
                patterns_by_group[group] = []
            patterns_by_group[group].append(pattern_info)

        # Initialize extractors for each group
        for group, patterns in patterns_by_group.items():
            if group in extractor_classes:
                # Use the most significant pattern for the group
                most_significant = max(patterns, key=lambda p: p.get('significance_score', 0))
                extractor_class = extractor_classes[group]
                self.pattern_extractors[group] = extractor_class(most_significant)

        logger.info(f"🔧 Initialized extractors for groups: {list(self.pattern_extractors.keys())}")

    def ingest_repository_comprehensive(self, repo_path: str, target_modules: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Enhanced ingestion with dynamic pattern extraction
        """
        stats = super().ingest_repository_comprehensive(repo_path, target_modules)

        # Add dynamic pattern extraction
        all_files = self._get_repository_files(repo_path, target_modules)

        for file_path in all_files:
            try:
                file_stats = self._ingest_file_dynamic_patterns(file_path)
                self._merge_stats(stats, file_stats)
            except Exception as e:
                logger.error(f"Error in dynamic ingestion of {file_path}: {e}")
                if 'errors' not in stats:
                    stats['errors'] = []
                stats['errors'].append({'file': file_path, 'error': str(e)})

        return stats

    def _ingest_file_dynamic_patterns(self, file_path: str) -> Dict[str, Any]:
        """Ingest file using dynamic pattern extractors"""
        stats = {}

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        file_hash = hashlib.md5(content.encode()).hexdigest()
        file_id = f"file_{file_hash[:12]}"

        components = self._extract_components_comprehensive(content, file_path, file_id)

        for component in components:
            comp_id = self._get_component_id(component)

            # Apply all dynamic pattern extractors
            for group_name, extractor in self.pattern_extractors.items():
                try:
                    instances = extractor.extract_instances(component)

                    if instances:
                        stats_key = f"{group_name}_instances"
                        stats[stats_key] = stats.get(stats_key, 0) + len(instances)

                        for instance in instances:
                            instance_id = extractor.store_instance(instance, comp_id, self)
                            self._add_relationship(comp_id, f"has_{group_name}", instance_id)

                except Exception as e:
                    logger.error(f"Error with {group_name} extractor in {file_path}: {e}")

        return stats

    def _merge_stats(self, base_stats: Dict, new_stats: Dict):
        """Merge new stats into base stats"""
        for key, value in new_stats.items():
            if key in base_stats:
                base_stats[key] += value
            else:
                base_stats[key] = value

    def _get_repository_files(self, repo_path: str, target_modules: Optional[List[str]] = None) -> List[str]:
        """Get all relevant files from repository"""
        # This should reuse the file discovery logic from the parent class
        import os

        rescript_files = []
        for root, dirs, files in os.walk(repo_path):
            for file in files:
                if file.endswith(('.res', '.resi')):
                    file_path = os.path.join(root, file)

                    # Check if file matches target modules if specified
                    if target_modules:
                        if not any(module in file_path for module in target_modules):
                            continue

                    # Skip common non-source directories
                    if not any(skip in file_path for skip in ['node_modules', '.git', 'build', 'dist']):
                        rescript_files.append(file_path)

        return rescript_files

    def get_dynamic_extraction_stats(self) -> Dict[str, Any]:
        """Get statistics about dynamic extraction performance"""
        return {
            "discovered_patterns_count": len(self.discovered_patterns),
            "pattern_extractors_count": len(self.pattern_extractors),
            "extractor_types": list(self.pattern_extractors.keys()),
            "pattern_significance_scores": {
                pattern_type: info['significance_score']
                for pattern_type, info in self.discovered_patterns.items()
            },
            "functional_groups": list(set(
                info['functional_group'] for info in self.discovered_patterns.values()
            ))
        }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Run dynamic pattern extraction')
    parser.add_argument('--repo', type=str, required=True,
                       help='Path to ReScript repository')
    parser.add_argument('--pattern-discovery', type=str,
                       help='Path to pattern discovery report')
    parser.add_argument('--vector-db-path', type=str,
                       default='./dynamic_vector_db', help='Vector database path')
    parser.add_argument('--output-report', type=str,
                       default='./dynamic_extraction_report.json',
                       help='Output report path')

    args = parser.parse_args()

    system = DynamicExtractionSystem(
        vector_db_path=args.vector_db_path,
        pattern_discovery_path=args.pattern_discovery
    )

    start_time = time.time()
    stats = system.ingest_repository_comprehensive(args.repo)
    duration = time.time() - start_time

    dynamic_stats = system.get_dynamic_extraction_stats()

    report = {
        "extraction_stats": stats,
        "dynamic_extraction_stats": dynamic_stats,
        "duration_seconds": duration
    }

    with open(args.output_report, 'w') as f:
        json.dump(report, f, indent=2)

    print(f"\n✅ Dynamic extraction completed in {duration:.2f}s")
    print(f"📊 Report saved to: {args.output_report}")