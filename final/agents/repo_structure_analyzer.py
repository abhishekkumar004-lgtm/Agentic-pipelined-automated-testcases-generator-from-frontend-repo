"""
Repo Structure Analyzer
Analyzes the frontend repository and creates high-level module structure
"""

import os
import json
from pathlib import Path
from typing import Dict, Any, List, Set
from ..core.base_agent import BaseAgent


class RepoStructureAnalyzer(BaseAgent):
    """
    Analyzes frontend repository structure and creates module mapping
    """

    def __init__(self, config):
        super().__init__(config, "RepoStructureAnalyzer")
        self.frontend_path = Path(config.FRONTEND_REPO_PATH)

    def execute(self, input_data: Any = None) -> Dict[str, Any]:
        """
        Analyze repository structure

        Returns:
            {
                'modules': {
                    'ModuleName': {
                        'path': str,
                        'components': List[str],
                        'pages': List[str],
                        'data_attributes': Set[str],
                        'description': str
                    }
                },
                'global_components': List[str],
                'common_patterns': Dict[str, Any]
            }
        """
        self.logger.info("🚀 Starting repository structure analysis")
        print(f"\n{'='*80}")
        print(f"REPO STRUCTURE ANALYZER")
        print(f"{'='*80}")
        print(f"📂 Analyzing: {self.frontend_path}")
        print(f"\n⚙️  Scanning repository...", flush=True)

        # Check cache first
        cache_key = f"repo_structure_{self.frontend_path.name}"
        cached = self.load_cached(cache_key)
        if cached:
            print(f"✅ Loaded from cache\n", flush=True)
            return cached

        try:
            structure = {
                'modules': {},
                'global_components': [],
                'common_patterns': {}
            }

            # Find src directory
            src_dir = self._find_src_directory()
            if not src_dir:
                self.logger.error("Could not find src directory")
                return structure

            # Analyze modules
            modules = self._analyze_modules(src_dir)
            structure['modules'] = modules

            # Find global components
            global_comps = self._find_global_components(src_dir)
            structure['global_components'] = global_comps

            # Detect common patterns
            patterns = self._detect_patterns(src_dir)
            structure['common_patterns'] = patterns

            # Display results
            print(f"\n✅ Analysis Complete!")
            print(f"\n{'─'*80}")
            print("REPOSITORY STRUCTURE:")
            print(f"{'─'*80}")
            print(f"📦 Modules found: {len(modules)}")
            for module_name in sorted(modules.keys()):
                module = modules[module_name]
                print(f"\n  • {module_name}")
                print(f"    Path: {module['path']}")
                print(f"    Components: {len(module['components'])}")
                print(f"    Data Attributes: {len(module['data_attributes'])}")

            print(f"\n🌐 Global Components: {len(global_comps)}")
            print(f"{'─'*80}\n", flush=True)

            # Save to file and cache
            self.save_output(structure, "repo_structure.json")
            self.save_cache(cache_key, structure)

            self.logger.info(f"✅ Found {len(modules)} modules")
            return structure

        except Exception as e:
            self.logger.error(f"❌ Analysis failed: {e}")
            print(f"\n❌ Error: {e}\n", flush=True)
            raise

    def _find_src_directory(self) -> Path:
        """Find the src directory in the repo"""
        possible_paths = [
            self.frontend_path / 'src',
            self.frontend_path / 'app',
            self.frontend_path / 'source',
            self.frontend_path
        ]

        for path in possible_paths:
            if path.exists() and path.is_dir():
                return path

        return None

    def _analyze_modules(self, src_dir: Path) -> Dict[str, Any]:
        """
        Analyze modules in src directory

        Args:
            src_dir: Source directory path

        Returns:
            Dictionary of modules
        """
        modules = {}

        # Common module directory names
        module_dirs = [
            src_dir / 'modules',
            src_dir / 'features',
            src_dir / 'pages',
            src_dir / 'screens',
            src_dir / 'views'
        ]

        for module_dir in module_dirs:
            if not module_dir.exists():
                continue

            # Scan each subdirectory as a potential module
            for item in module_dir.iterdir():
                if item.is_dir() and not item.name.startswith('.'):
                    module_name = self._normalize_module_name(item.name)
                    modules[module_name] = self._analyze_module_directory(item)

        # If no modules found, scan src directly
        if not modules:
            for item in src_dir.iterdir():
                if item.is_dir() and not item.name.startswith('.'):
                    module_name = self._normalize_module_name(item.name)
                    modules[module_name] = self._analyze_module_directory(item)

        return modules

    def _analyze_module_directory(self, module_path: Path) -> Dict[str, Any]:
        """
        Analyze a single module directory

        Args:
            module_path: Path to module

        Returns:
            Module information
        """
        components = []
        pages = []
        data_attributes = set()

        # Scan all files in module
        for file_path in module_path.rglob('*'):
            if file_path.is_file():
                # Check for component/page files
                if file_path.suffix in ['.res', '.js', '.jsx', '.tsx', '.ts']:
                    rel_path = file_path.relative_to(module_path)
                    file_name = file_path.stem

                    # Categorize
                    if 'component' in file_name.lower():
                        components.append(str(rel_path))
                    elif 'page' in file_name.lower() or 'screen' in file_name.lower():
                        pages.append(str(rel_path))
                    else:
                        components.append(str(rel_path))

                    # Extract data attributes
                    attrs = self._extract_data_attributes(file_path)
                    data_attributes.update(attrs)

        return {
            'path': str(module_path.relative_to(self.frontend_path)),
            'components': components,
            'pages': pages,
            'data_attributes': sorted(list(data_attributes)),
            'description': f'Module located at {module_path.name}'
        }

    def _extract_data_attributes(self, file_path: Path) -> Set[str]:
        """
        Extract data-* attributes from a file

        Args:
            file_path: Path to file

        Returns:
            Set of data attributes
        """
        attributes = set()

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Simple regex to find data- attributes
            import re
            # Match patterns like data-testid="value", data-id="value", etc.
            patterns = [
                r'data-([a-z-]+)=',
                r'"data-([a-z-]+)"',
                r'dataTestId\s*=',
                r'data_([a-z_]+)\s*='
            ]

            for pattern in patterns:
                matches = re.finditer(pattern, content, re.IGNORECASE)
                for match in matches:
                    if match.group(1) if len(match.groups()) > 0 else match.group(0):
                        attr = match.group(1) if len(match.groups()) > 0 else 'testid'
                        attributes.add(f'data-{attr}')

        except Exception as e:
            self.logger.debug(f"Could not read {file_path}: {e}")

        return attributes

    def _find_global_components(self, src_dir: Path) -> List[str]:
        """Find global/common components"""
        global_components = []

        common_dirs = [
            src_dir / 'components',
            src_dir / 'common',
            src_dir / 'shared',
            src_dir / 'ui'
        ]

        for common_dir in common_dirs:
            if common_dir.exists():
                for file_path in common_dir.rglob('*'):
                    if file_path.is_file() and file_path.suffix in ['.res', '.js', '.jsx', '.tsx', '.ts']:
                        rel_path = file_path.relative_to(src_dir)
                        global_components.append(str(rel_path))

        return global_components

    def _detect_patterns(self, src_dir: Path) -> Dict[str, Any]:
        """Detect common patterns in the codebase"""
        return {
            'framework': self._detect_framework(src_dir),
            'styling': self._detect_styling(src_dir),
            'state_management': self._detect_state_management(src_dir)
        }

    def _detect_framework(self, src_dir: Path) -> str:
        """Detect the frontend framework"""
        # Check for ReScript
        if list(src_dir.rglob('*.res')):
            return 'ReScript'

        # Check for React
        if list(src_dir.rglob('*.jsx')) or list(src_dir.rglob('*.tsx')):
            return 'React'

        return 'Unknown'

    def _detect_styling(self, src_dir: Path) -> str:
        """Detect styling approach"""
        if list(src_dir.rglob('*.css')):
            return 'CSS'
        if list(src_dir.rglob('*.scss')):
            return 'SCSS'
        return 'Unknown'

    def _detect_state_management(self, src_dir: Path) -> str:
        """Detect state management library"""
        # Simple detection based on common file names
        for file_path in src_dir.rglob('*.js'):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    if 'redux' in content.lower():
                        return 'Redux'
                    if 'zustand' in content.lower():
                        return 'Zustand'
                    if 'recoil' in content.lower():
                        return 'Recoil'
            except:
                continue

        return 'Unknown'

    def _normalize_module_name(self, name: str) -> str:
        """Normalize module name to PascalCase"""
        # Convert to PascalCase
        words = name.replace('-', ' ').replace('_', ' ').split()
        return ''.join(word.capitalize() for word in words)
