"""
Configuration Loader
"""

import yaml
import json
from pathlib import Path
from typing import Dict, Any


class ConfigLoader:
    """
    Loads and validates configuration
    """

    @staticmethod
    def load(config_path: str) -> Dict[str, Any]:
        """
        Load configuration from file

        Args:
            config_path: Path to config file

        Returns:
            Configuration dictionary
        """
        config_file = Path(config_path)

        if not config_file.exists():
            raise FileNotFoundError(f"Config file not found: {config_path}")

        # Load based on extension
        if config_file.suffix in ['.yaml', '.yml']:
            with open(config_file, 'r') as f:
                config = yaml.safe_load(f)
        elif config_file.suffix == '.json':
            with open(config_file, 'r') as f:
                config = json.load(f)
        else:
            raise ValueError(f"Unsupported config format: {config_file.suffix}")

        # Validate and set defaults
        config = ConfigLoader._validate_config(config)

        return config

    @staticmethod
    def _validate_config(config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate and set default values

        Args:
            config: Raw configuration

        Returns:
            Validated configuration
        """
        # Set defaults
        defaults = {
            'llm': {
                'provider': 'openai',
                'model': 'gpt-4-turbo',
                'temperature': 0.2
            },
            'repositories': {
                'frontend': {
                    'path': '',
                    'type': 'rescript'
                },
                'automation': {
                    'path': '',
                    'type': 'python',
                    'framework': 'pytest'
                }
            },
            'vector_db': {
                'provider': 'chromadb',
                'persist_directory': './vector_store'
            },
            'cache': {
                'directory': './cache',
                'ttl': 3600
            },
            'output': {
                'directory': './output',
                'pages_directory': 'pages/',
                'tests_directory': 'tests/',
                'dry_run': True,
                'auto_format': True
            }
        }

        # Merge with defaults
        merged = ConfigLoader._deep_merge(defaults, config)

        return merged

    @staticmethod
    def _deep_merge(base: Dict, override: Dict) -> Dict:
        """
        Deep merge two dictionaries

        Args:
            base: Base dictionary
            override: Override dictionary

        Returns:
            Merged dictionary
        """
        result = base.copy()

        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = ConfigLoader._deep_merge(result[key], value)
            else:
                result[key] = value

        return result

    @staticmethod
    def create_default_config(output_path: str = 'config.yaml'):
        """
        Create a default configuration file

        Args:
            output_path: Where to save the config
        """
        default_config = {
            'llm': {
                'provider': 'openai',
                'model': 'gpt-4-turbo',
                'temperature': 0.2
            },
            'repositories': {
                'frontend': {
                    'path': '/path/to/rescript/repo',
                    'type': 'rescript'
                },
                'automation': {
                    'path': '/path/to/python/tests',
                    'type': 'python',
                    'framework': 'pytest'
                }
            },
            'vector_db': {
                'provider': 'chromadb',
                'persist_directory': './vector_store'
            },
            'cache': {
                'directory': './cache',
                'ttl': 3600
            },
            'output': {
                'directory': './output',
                'pages_directory': 'pages/',
                'tests_directory': 'tests/',
                'dry_run': True,
                'auto_format': True
            }
        }

        with open(output_path, 'w') as f:
            yaml.dump(default_config, f, default_flow_style=False, sort_keys=False)

        print(f"Created default config: {output_path}")
