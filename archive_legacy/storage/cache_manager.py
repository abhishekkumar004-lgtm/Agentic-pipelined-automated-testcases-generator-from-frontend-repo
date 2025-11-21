"""
Cache Manager for intermediate results
"""

import json
import time
from pathlib import Path
from typing import Dict, Any, Optional


class CacheManager:
    """
    Manages caching of intermediate results for faster processing
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize cache manager

        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.cache_dir = Path(config.get('cache', {}).get('directory', './cache'))
        self.ttl = config.get('cache', {}).get('ttl', 3600)  # 1 hour default

        # Create cache directory
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def get(self, key: str) -> Optional[Any]:
        """
        Get cached data

        Args:
            key: Cache key

        Returns:
            Cached data or None if not found/expired
        """
        cache_file = self.cache_dir / f"{key}.json"

        if not cache_file.exists():
            return None

        try:
            with open(cache_file, 'r') as f:
                cache_data = json.load(f)

            # Check if expired
            timestamp = cache_data.get('timestamp', 0)
            if time.time() - timestamp > self.ttl:
                # Expired, remove cache
                cache_file.unlink()
                return None

            return cache_data.get('data')

        except Exception as e:
            print(f"Error reading cache: {e}")
            return None

    def set(self, key: str, data: Any) -> bool:
        """
        Set cache data

        Args:
            key: Cache key
            data: Data to cache

        Returns:
            True if successful
        """
        cache_file = self.cache_dir / f"{key}.json"

        try:
            cache_data = {
                'timestamp': time.time(),
                'data': data
            }

            with open(cache_file, 'w') as f:
                json.dump(cache_data, f, indent=2)

            return True

        except Exception as e:
            print(f"Error writing cache: {e}")
            return False

    def clear(self, key: Optional[str] = None):
        """
        Clear cache

        Args:
            key: Optional specific key to clear, otherwise clears all
        """
        if key:
            cache_file = self.cache_dir / f"{key}.json"
            if cache_file.exists():
                cache_file.unlink()
        else:
            # Clear all cache
            for cache_file in self.cache_dir.glob("*.json"):
                cache_file.unlink()

    def exists(self, key: str) -> bool:
        """
        Check if cache exists and is valid

        Args:
            key: Cache key

        Returns:
            True if exists and valid
        """
        return self.get(key) is not None
