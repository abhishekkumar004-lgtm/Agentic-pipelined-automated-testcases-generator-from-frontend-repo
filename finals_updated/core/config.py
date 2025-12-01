"""
Configuration management using .env file
"""

import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv


class Config:
    """Configuration loader and manager"""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        """Initialize configuration from .env file"""
        if self._initialized:
            return

        # Load .env file
        env_path = Path(__file__).parent.parent / '.env'
        load_dotenv(env_path)

        # Paths
        self.FRONTEND_REPO_PATH = os.getenv('FRONTEND_REPO_PATH', '')
        self.AUTOMATION_REPO_PATH = os.getenv('AUTOMATION_REPO_PATH', '')
        self.OUTPUT_DIR = Path(os.getenv('OUTPUT_DIR', './finals_updated/output'))
        self.CACHE_DIR = Path(os.getenv('CACHE_DIR', './finals_updated/cache'))
        self.LOGS_DIR = Path(os.getenv('LOGS_DIR', './finals_updated/logs'))

        # AI Configuration
        # Anthropic API (Primary - via Juspay Grid)
        self.ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY', '')
        self.ANTHROPIC_BASE_URL = os.getenv('ANTHROPIC_BASE_URL', '')
        self.ANTHROPIC_MODEL = os.getenv('ANTHROPIC_MODEL', '')

        # Vertex AI (Fallback)
        self.GOOGLE_CLOUD_PROJECT = os.getenv('GOOGLE_CLOUD_PROJECT', '')
        self.GOOGLE_CLOUD_REGION = os.getenv('GOOGLE_CLOUD_REGION', 'us-east5')

        # Model settings
        self.AI_MODEL = os.getenv('AI_MODEL', 'claude-sonnet-4-5')
        self.AI_TEMPERATURE = float(os.getenv('AI_TEMPERATURE', '0.3'))
        self.AI_MAX_TOKENS = int(os.getenv('AI_MAX_TOKENS', '64000'))

        # Agent Configuration
        self.AGENT3_SELF_LOOP_ITERATIONS = int(os.getenv('AGENT3_SELF_LOOP_ITERATIONS', '2'))
        self.AGENT4_TODO_FILL_ITERATIONS = int(os.getenv('AGENT4_TODO_FILL_ITERATIONS', '3'))
        self.MAX_RETRIES = int(os.getenv('MAX_RETRIES', '3'))
        self.ENABLE_CACHING = os.getenv('ENABLE_CACHING', 'true').lower() == 'true'

        # Domain Expert Configuration
        self.ENABLE_DOMAIN_EXPERT = os.getenv('ENABLE_DOMAIN_EXPERT', 'true').lower() == 'true'
        self.DOMAIN_EXPERT_CONSULTATION_LEVEL = os.getenv('DOMAIN_EXPERT_CONSULTATION_LEVEL', 'medium')  # low/medium/high

        # Module Structure
        self.MODULE_STRUCTURE_FILE = Path(os.getenv('MODULE_STRUCTURE_FILE',
                                                     './finals_updated/config/module_structure.json'))

        # Output Settings
        self.SAVE_INTERMEDIATE_RESULTS = os.getenv('SAVE_INTERMEDIATE_RESULTS', 'true').lower() == 'true'
        self.PRETTY_PRINT_JSON = os.getenv('PRETTY_PRINT_JSON', 'true').lower() == 'true'

        # Application Context (for grounding agents in reality)
        self.APP_DASHBOARD_URL = os.getenv('APP_DASHBOARD_URL', '')
        self.APP_NAME = os.getenv('APP_NAME', 'Hyperswitch Control Center')
        self.APP_DESCRIPTION = os.getenv('APP_DESCRIPTION', 'Payment analytics and merchant observability dashboard')

        # Create directories
        self.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        self.CACHE_DIR.mkdir(parents=True, exist_ok=True)
        self.LOGS_DIR.mkdir(parents=True, exist_ok=True)

        self._initialized = True

    def validate(self) -> bool:
        """
        Validate that all required configuration is present

        Returns:
            True if valid, False otherwise
        """
        errors = []

        if not self.FRONTEND_REPO_PATH:
            errors.append("FRONTEND_REPO_PATH is not set")
        elif not Path(self.FRONTEND_REPO_PATH).exists():
            errors.append(f"FRONTEND_REPO_PATH does not exist: {self.FRONTEND_REPO_PATH}")

        if not self.GOOGLE_CLOUD_PROJECT and not self.ANTHROPIC_API_KEY:
            errors.append("Either GOOGLE_CLOUD_PROJECT (for Vertex AI) or ANTHROPIC_API_KEY must be set")

        if errors:
            print("Configuration errors:")
            for error in errors:
                print(f"  ❌ {error}")
            return False

        return True

    def __repr__(self):
        """String representation of config"""
        return f"""Config(
  Frontend Repo: {self.FRONTEND_REPO_PATH}
  Output Dir: {self.OUTPUT_DIR}
  AI Model: {self.AI_MODEL}
  Agent3 Iterations: {self.AGENT3_SELF_LOOP_ITERATIONS}
)"""