#!/usr/bin/env python3
"""
Simplified PR Ingestion Module
Uses BitBucket API directly without rescript_ast_diff
"""

import json
import logging
import re
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from pydantic import BaseModel

from integrations.bitbucket_client import BitBucketClient

logger = logging.getLogger(__name__)


class SimpleModuleChanges(BaseModel):
    """Simplified module changes model"""
    moduleName: str
    file_path: str
    changes: List[Dict[str, Any]] = []
    added_lines: int = 0
    deleted_lines: int = 0
    modified_lines: int = 0


class SimplePRIngestion:
    """
    Simplified PR ingestion using direct BitBucket API
    """

    def __init__(
        self,
        base_url: str,
        project_key: str,
        repo_slug: str,
        auth: Tuple[str, str],
        headers: Dict[str, str]
    ):
        self.client = BitBucketClient(
            base_url=base_url,
            project_key=project_key,
            repo_slug=repo_slug,
            auth=auth,
            headers=headers
        )
        logger.info(f"✅ SimplePRIngestion initialized for {project_key}/{repo_slug}")

    def fetch_pr_changes(self, pr_id: str) -> Tuple[Dict[str, Any], List[SimpleModuleChanges]]:
        """
        Fetch PR changes from BitBucket

        Args:
            pr_id: Pull request ID

        Returns:
            Tuple of (pr_metadata, module_changes)
        """
        logger.info(f"🔍 Fetching PR #{pr_id}...")

        pr_data = self.client.get_pr(pr_id)
        pr_changes = self.client.get_pr_changes(pr_id)

        pr_metadata = {
            "pr_id": pr_id,
            "title": pr_data.get("title", ""),
            "description": pr_data.get("description", ""),
            "author": pr_data.get("author", {}).get("user", {}).get("displayName", ""),
            "source_branch": pr_data.get("fromRef", {}).get("displayId", ""),
            "target_branch": pr_data.get("toRef", {}).get("displayId", ""),
            "latest_commit": pr_data.get("fromRef", {}).get("latestCommit", ""),
            "old_commit": pr_data.get("toRef", {}).get("latestCommit", ""),
            "state": pr_data.get("state", ""),
        }

        module_changes = self._parse_changes(pr_changes)

        logger.info(f"✅ Fetched PR #{pr_id}: {len(module_changes)} files changed")

        return pr_metadata, module_changes

    def _parse_changes(self, pr_changes: Dict[str, Any]) -> List[SimpleModuleChanges]:
        """Parse PR changes into module changes"""
        module_changes = []

        for value in pr_changes.get("values", []):
            path = value.get("path", {})
            file_path = path.get("toString", "")

            if not file_path:
                continue

            change_type = value.get("type", "MODIFY")

            module_change = SimpleModuleChanges(
                moduleName=Path(file_path).stem,
                file_path=file_path,
                changes=[{
                    "type": change_type,
                    "path": file_path
                }]
            )

            module_changes.append(module_change)

        return module_changes

    def get_pr_diff_details(self, pr_id: str) -> Dict[str, List[Dict[str, Any]]]:
        """
        Get detailed diff for PR

        Args:
            pr_id: Pull request ID

        Returns:
            Dict mapping file_path -> list of change dicts
        """
        logger.info(f"🔍 Fetching diff for PR #{pr_id}...")

        pr_diff = self.client.get_pr_diff(pr_id)
        file_diffs = {}

        for diff in pr_diff.get("diffs", []):
            source = diff.get("source")
            if not source:
                continue

            file_path = source.get("toString", "")
            if not file_path:
                continue

            changes = []

            for hunk in diff.get("hunks", []):
                for segment in hunk.get("segments", []):
                    seg_type = segment.get("type", "CONTEXT")

                    for line in segment.get("lines", []):
                        changes.append({
                            "type": seg_type,
                            "line": line.get("line", ""),
                            "source_line": line.get("source", 0),
                            "destination_line": line.get("destination", 0)
                        })

            file_diffs[file_path] = changes

        logger.info(f"✅ Fetched diff for {len(file_diffs)} files")

        return file_diffs


def create_simple_pr_client(
    base_url: str,
    project_key: str,
    repo_slug: str,
    username: str,
    token: str
) -> SimplePRIngestion:
    """Factory function to create simple PR client"""
    return SimplePRIngestion(
        base_url=base_url,
        project_key=project_key,
        repo_slug=repo_slug,
        auth=(username, token),
        headers={"Accept": "application/json"}
    )
