"""
Base Agent class for all agents in the system
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from pathlib import Path
import json
import logging
from datetime import datetime


class BaseAgent(ABC):
    """Base class for all agents"""

    def __init__(self, config, name: str):
        """
        Initialize base agent

        Args:
            config: Configuration object
            name: Agent name
        """
        self.config = config
        self.name = name
        self.logger = logging.getLogger(f"Agent.{name}")

        # Setup logging
        self._setup_logging()

    def _setup_logging(self):
        """Setup logging for this agent"""
        log_file = self.config.LOGS_DIR / f"{self.name}.log"

        # Create file handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)

        # Create console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        # Add handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        self.logger.setLevel(logging.DEBUG)

    def save_output(self, data: Any, filename: str):
        """
        Save agent output to file

        Args:
            data: Data to save
            filename: Output filename
        """
        if not self.config.SAVE_INTERMEDIATE_RESULTS:
            return

        output_path = self.config.OUTPUT_DIR / filename

        with open(output_path, 'w', encoding='utf-8') as f:
            if isinstance(data, (dict, list)):
                json.dump(data, f, indent=2 if self.config.PRETTY_PRINT_JSON else None)
            else:
                f.write(str(data))

        self.logger.info(f"💾 Saved output to: {output_path}")

    def load_cached(self, cache_key: str) -> Optional[Any]:
        """
        Load cached data

        Args:
            cache_key: Cache key

        Returns:
            Cached data or None
        """
        if not self.config.ENABLE_CACHING:
            return None

        cache_file = self.config.CACHE_DIR / f"{cache_key}.json"

        if not cache_file.exists():
            return None

        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.logger.info(f"📦 Loaded from cache: {cache_key}")
            return data
        except Exception as e:
            self.logger.warning(f"Failed to load cache {cache_key}: {e}")
            return None

    def save_cache(self, cache_key: str, data: Any):
        """
        Save data to cache

        Args:
            cache_key: Cache key
            data: Data to cache
        """
        if not self.config.ENABLE_CACHING:
            return

        cache_file = self.config.CACHE_DIR / f"{cache_key}.json"

        try:
            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)
            self.logger.debug(f"💾 Cached: {cache_key}")
        except Exception as e:
            self.logger.warning(f"Failed to save cache {cache_key}: {e}")

    @abstractmethod
    def execute(self, input_data: Any) -> Any:
        """
        Execute the agent's main functionality

        Args:
            input_data: Input data

        Returns:
            Processed output
        """
        pass

    def __call__(self, input_data: Any) -> Any:
        """Allow calling agent as a function"""
        return self.execute(input_data)
