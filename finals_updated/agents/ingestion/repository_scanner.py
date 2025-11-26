#!/usr/bin/env python3
"""
Repository Scanner Agent
Scans repository structure and identifies components for analysis
"""

import os
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
import hashlib

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class RepositoryScannerAgent(LayeredAgent):
    """
    Repository Scanner Agent - Ingestion Layer

    Capabilities:
    - Scan repository directory structure
    - Identify ReScript/React files
    - Filter relevant components
    - Generate file metadata
    - Detect changes since last scan
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Repository Scanner Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.INGESTION,
            max_concurrent_tasks=3,
            timeout_seconds=120
        )

        capabilities = [
            AgentCapability(
                name="scan_repository",
                description="Scan repository and identify component files",
                input_schema={
                    "type": "object",
                    "properties": {
                        "repository_path": {"type": "string"},
                        "include_patterns": {"type": "array", "items": {"type": "string"}},
                        "exclude_patterns": {"type": "array", "items": {"type": "string"}},
                        "force_rescan": {"type": "boolean", "default": False}
                    },
                    "required": ["repository_path"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "scan_id": {"type": "string"},
                        "files_found": {"type": "array"},
                        "scan_summary": {"type": "object"},
                        "changes_detected": {"type": "array"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="repository_scanner",
            agent_name="Repository Scanner",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}
        self.last_scan_cache: Dict[str, Dict] = {}
        self.supported_extensions = {'.res', '.resi', '.jsx', '.tsx', '.ts', '.js'}

        logger.info("📁 Repository Scanner Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "scan_repository":
                    return self._handle_scan_request(message)

        except Exception as e:
            logger.error(f"❌ Repository Scanner error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_scan_request(self, message: AgentMessage) -> AgentMessage:
        """Handle repository scan request"""
        content = message.content
        payload = content.get("payload", {})

        repository_path = payload.get("repository_path")
        if not repository_path:
            return self._create_error_response(message, "repository_path is required")

        include_patterns = payload.get("include_patterns", ["**/*.res", "**/*.resi", "**/*.jsx", "**/*.tsx"])
        exclude_patterns = payload.get("exclude_patterns", ["**/node_modules/**", "**/build/**", "**/.git/**"])
        force_rescan = payload.get("force_rescan", False)

        logger.info(f"🔍 Starting repository scan: {repository_path}")

        try:
            scan_result = self._scan_repository(
                repository_path,
                include_patterns,
                exclude_patterns,
                force_rescan
            )

            # Notify completion and send to next agent
            self._notify_completion(message.correlation_id, True)

            # Send results to Component Analyzer
            return AgentMessage(
                id=f"scan_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="component_analyzer",
                message_type=MessageType.REQUEST,
                content={
                    "action": "analyze_components",
                    "payload": {
                        "scan_result": scan_result,
                        "repository_path": repository_path
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Scan failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _scan_repository(self, repository_path: str, include_patterns: List[str],
                        exclude_patterns: List[str], force_rescan: bool) -> Dict[str, Any]:
        """Perform repository scan"""

        repo_path = Path(repository_path)
        if not repo_path.exists():
            raise ValueError(f"Repository path does not exist: {repository_path}")

        scan_id = f"scan_{int(datetime.now().timestamp())}"
        scan_start = datetime.now()

        # Check cache if not forcing rescan
        cache_key = str(repo_path.absolute())
        if not force_rescan and cache_key in self.last_scan_cache:
            cached_scan = self.last_scan_cache[cache_key]
            if self._is_cache_valid(cached_scan, repo_path):
                logger.info("📋 Using cached scan results")
                return cached_scan

        logger.info(f"🔍 Scanning repository: {repo_path}")

        # Find all relevant files
        files_found = []
        total_files_scanned = 0

        for file_path in repo_path.rglob("*"):
            if file_path.is_file():
                total_files_scanned += 1

                # Check if file matches patterns
                if self._matches_patterns(file_path, include_patterns, exclude_patterns):
                    file_info = self._analyze_file(file_path, repo_path)
                    if file_info:
                        files_found.append(file_info)

        # Detect changes since last scan
        changes_detected = []
        if cache_key in self.last_scan_cache:
            changes_detected = self._detect_changes(
                self.last_scan_cache[cache_key].get("files_found", []),
                files_found
            )

        scan_duration = (datetime.now() - scan_start).total_seconds()

        scan_result = {
            "scan_id": scan_id,
            "repository_path": str(repo_path.absolute()),
            "scan_timestamp": datetime.now().isoformat(),
            "scan_duration": scan_duration,
            "files_found": files_found,
            "scan_summary": {
                "total_files_scanned": total_files_scanned,
                "relevant_files_found": len(files_found),
                "include_patterns": include_patterns,
                "exclude_patterns": exclude_patterns,
                "file_types": self._get_file_type_summary(files_found),
                "directory_structure": self._get_directory_summary(files_found)
            },
            "changes_detected": changes_detected
        }

        # Cache the results
        self.last_scan_cache[cache_key] = scan_result

        logger.info(f"✅ Scan completed: {len(files_found)} files found in {scan_duration:.2f}s")
        return scan_result

    def _matches_patterns(self, file_path: Path, include_patterns: List[str],
                         exclude_patterns: List[str]) -> bool:
        """Check if file matches include/exclude patterns"""

        # Check extension
        if file_path.suffix not in self.supported_extensions:
            return False

        # Check exclude patterns first
        relative_path = file_path.relative_to(file_path.parents[len(file_path.parents) - 1])
        path_str = str(relative_path).replace("\\", "/")  # Normalize path separators

        for pattern in exclude_patterns:
            if self._matches_glob_pattern(path_str, pattern):
                return False

        # Check include patterns
        for pattern in include_patterns:
            if self._matches_glob_pattern(path_str, pattern):
                return True

        return False

    def _matches_glob_pattern(self, path: str, pattern: str) -> bool:
        """Simple glob pattern matching"""
        import fnmatch

        # Convert glob pattern to regex-friendly format
        if "**" in pattern:
            # Handle recursive patterns
            parts = pattern.split("**")
            if len(parts) == 2:
                prefix, suffix = parts
                if prefix and not path.startswith(prefix.rstrip("/")):
                    return False
                if suffix and not fnmatch.fnmatch(path, f"*{suffix}"):
                    return False
                return True

        return fnmatch.fnmatch(path, pattern)

    def _analyze_file(self, file_path: Path, repo_root: Path) -> Optional[Dict[str, Any]]:
        """Analyze a single file"""
        try:
            # Calculate relative path
            relative_path = file_path.relative_to(repo_root)

            # Get file stats
            stat = file_path.stat()

            # Calculate file hash for change detection
            with open(file_path, 'rb') as f:
                content_hash = hashlib.md5(f.read()).hexdigest()

            # Try to read file content for basic analysis
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    line_count = len(content.splitlines())
                    char_count = len(content)
            except (UnicodeDecodeError, PermissionError):
                content = ""
                line_count = 0
                char_count = 0

            return {
                "file_path": str(relative_path),
                "absolute_path": str(file_path),
                "file_name": file_path.name,
                "file_extension": file_path.suffix,
                "file_size": stat.st_size,
                "modified_time": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "content_hash": content_hash,
                "line_count": line_count,
                "char_count": char_count,
                "directory": str(relative_path.parent),
                "is_component": self._is_likely_component(file_path, content),
                "language": self._detect_language(file_path),
                "complexity_estimate": self._estimate_complexity(content)
            }

        except Exception as e:
            logger.warning(f"⚠️ Could not analyze file {file_path}: {e}")
            return None

    def _is_likely_component(self, file_path: Path, content: str) -> bool:
        """Determine if file is likely a React/ReScript component"""

        # Check filename patterns
        name = file_path.name
        if any(pattern in name.lower() for pattern in ['component', 'page', 'screen', 'view']):
            return True

        # Check content for component patterns
        if not content:
            return False

        component_indicators = [
            'export default',
            'export const',
            'function ',
            '=>',
            'React.',
            'useState',
            'useEffect',
            'JSX.element',
            'React.component',
            '@react.component'
        ]

        return any(indicator in content for indicator in component_indicators)

    def _detect_language(self, file_path: Path) -> str:
        """Detect programming language from file extension"""
        extension_map = {
            '.res': 'rescript',
            '.resi': 'rescript_interface',
            '.jsx': 'javascript_jsx',
            '.tsx': 'typescript_jsx',
            '.ts': 'typescript',
            '.js': 'javascript'
        }

        return extension_map.get(file_path.suffix, 'unknown')

    def _estimate_complexity(self, content: str) -> str:
        """Estimate file complexity based on content"""
        if not content:
            return "unknown"

        lines = len(content.splitlines())

        if lines < 50:
            return "low"
        elif lines < 150:
            return "medium"
        elif lines < 300:
            return "high"
        else:
            return "very_high"

    def _is_cache_valid(self, cached_scan: Dict, repo_path: Path) -> bool:
        """Check if cached scan is still valid"""

        # Cache is valid for 1 hour
        scan_time = datetime.fromisoformat(cached_scan["scan_timestamp"])
        if (datetime.now() - scan_time).total_seconds() > 3600:
            return False

        # Quick check: verify a few files haven't changed
        files_sample = cached_scan.get("files_found", [])[:10]  # Check first 10 files

        for file_info in files_sample:
            file_path = Path(file_info["absolute_path"])
            if not file_path.exists():
                return False

            # Check modification time
            current_mtime = datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
            if current_mtime != file_info["modified_time"]:
                return False

        return True

    def _detect_changes(self, previous_files: List[Dict], current_files: List[Dict]) -> List[Dict]:
        """Detect changes between scan results"""
        changes = []

        # Create lookup maps
        previous_map = {f["file_path"]: f for f in previous_files}
        current_map = {f["file_path"]: f for f in current_files}

        # Find new files
        for file_path, file_info in current_map.items():
            if file_path not in previous_map:
                changes.append({
                    "type": "added",
                    "file_path": file_path,
                    "details": file_info
                })

        # Find deleted files
        for file_path, file_info in previous_map.items():
            if file_path not in current_map:
                changes.append({
                    "type": "deleted",
                    "file_path": file_path,
                    "details": file_info
                })

        # Find modified files
        for file_path in set(previous_map.keys()) & set(current_map.keys()):
            prev_file = previous_map[file_path]
            curr_file = current_map[file_path]

            if prev_file["content_hash"] != curr_file["content_hash"]:
                changes.append({
                    "type": "modified",
                    "file_path": file_path,
                    "previous": prev_file,
                    "current": curr_file
                })

        return changes

    def _get_file_type_summary(self, files: List[Dict]) -> Dict[str, int]:
        """Get summary of file types found"""
        type_counts = {}

        for file_info in files:
            lang = file_info.get("language", "unknown")
            type_counts[lang] = type_counts.get(lang, 0) + 1

        return type_counts

    def _get_directory_summary(self, files: List[Dict]) -> Dict[str, int]:
        """Get summary of directory structure"""
        dir_counts = {}

        for file_info in files:
            directory = file_info.get("directory", ".")
            dir_counts[directory] = dir_counts.get(directory, 0) + 1

        return dict(sorted(dir_counts.items()))

    def _notify_completion(self, correlation_id: Optional[str], success: bool) -> None:
        """Notify orchestrator of task completion"""
        self.send_message(
            receiver_id="orchestrator",
            message_type=MessageType.NOTIFICATION,
            content={
                "event": "task_completed",
                "task_id": correlation_id,
                "success": success
            },
            correlation_id=correlation_id
        )

    def _create_error_response(self, original_message: AgentMessage, error_msg: str) -> AgentMessage:
        """Create error response message"""
        return AgentMessage(
            id=f"error_{int(datetime.now().timestamp())}",
            sender_id=self.agent_id,
            receiver_id=original_message.sender_id,
            message_type=MessageType.ERROR,
            content={
                "error": error_msg,
                "original_message_id": original_message.id
            },
            timestamp=datetime.now().isoformat(),
            correlation_id=original_message.correlation_id
        )

    def get_scan_history(self) -> Dict[str, Any]:
        """Get scan history and statistics"""
        return {
            "cached_scans": list(self.last_scan_cache.keys()),
            "total_scans": len(self.last_scan_cache),
            "cache_size": sum(len(str(scan)) for scan in self.last_scan_cache.values())
        }