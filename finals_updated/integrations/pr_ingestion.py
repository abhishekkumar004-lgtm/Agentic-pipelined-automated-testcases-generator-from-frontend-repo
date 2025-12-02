#!/usr/bin/env python3
"""
PR Ingestion Module
Fetches PR changes from BitBucket and prepares them for test generation
"""

import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from pydantic import BaseModel

logger = logging.getLogger(__name__)


class FunctionChange(BaseModel):
    name: str
    code: str


class ModifiedFunctionChange(BaseModel):
    name: str
    old_code: str
    new_code: str
    metadata: Dict[str, Any]


class ModuleChanges(BaseModel):
    moduleName: str
    addedFunctions: List[Tuple[str, str]] = []
    modifiedFunctions: List[Tuple[str, str, str, Dict]] = []
    deletedFunctions: List[Tuple[str, str]] = []
    addedTypes: List[Any] = []
    modifiedTypes: List[Any] = []
    deletedTypes: List[Any] = []
    addedExternals: List[Any] = []
    modifiedExternals: List[Any] = []
    deletedExternals: List[Any] = []
    testCases: Optional[List] = []


class PRIngestionModule:
    """
    Handles BitBucket PR ingestion and change extraction
    """

    def __init__(
        self,
        base_url: str,
        project_key: str,
        repo_slug: str,
        auth: Tuple[str, str],
        headers: Dict[str, str]
    ):
        """
        Initialize PR Ingestion Module

        Args:
            base_url: BitBucket base URL
            project_key: Project key
            repo_slug: Repository slug
            auth: Authentication tuple (username, token)
            headers: Request headers
        """
        self.base_url = base_url
        self.project_key = project_key
        self.repo_slug = repo_slug
        self.auth = auth
        self.headers = headers
        self.bitbucket = None

        try:
            from rescript_ast_diff.bitbucket import BitBucket
            self.bitbucket = BitBucket(
                base_url=base_url,
                project_key=project_key,
                repo_slug=repo_slug,
                auth=auth,
                headers=headers
            )
            logger.info(f"✅ BitBucket client initialized for {project_key}/{repo_slug}")
        except ImportError as e:
            logger.error(f"❌ rescript_ast_diff not available: {e}")
            raise

    def fetch_pr_changes(self, pr_id: str, quiet: bool = True) -> List[ModuleChanges]:
        """
        Fetch PR changes using rescript_ast_diff

        Args:
            pr_id: Pull request ID
            quiet: Suppress verbose output

        Returns:
            List of ModuleChanges objects
        """
        try:
            from rescript_ast_diff import generate_pr_changes_bitbucket

            logger.info(f"🔍 Fetching PR #{pr_id} changes...")
            generate_pr_changes_bitbucket(pr_id, self.bitbucket, quiet=quiet)

            detailed_changes_path = Path('./detailed_changes.json')
            if not detailed_changes_path.exists():
                raise FileNotFoundError("detailed_changes.json not generated")

            with open(detailed_changes_path, 'r') as f:
                data = json.load(f)

            module_changes = [ModuleChanges.model_validate(d) for d in data]
            logger.info(f"✅ Extracted changes from {len(module_changes)} modules")

            return module_changes

        except Exception as e:
            logger.error(f"❌ Failed to fetch PR changes: {e}")
            raise

    def get_pr_metadata(self, pr_id: str) -> Dict[str, Any]:
        """
        Get PR metadata including commits

        Args:
            pr_id: Pull request ID

        Returns:
            PR metadata dict
        """
        try:
            pull_request = self.bitbucket.get_pr_bitbucket(pr_id)
            latest_commit = pull_request["fromRef"]["latestCommit"]
            old_commit = pull_request["toRef"]["latestCommit"]

            logger.info(f"✅ PR metadata: {latest_commit[:8]} -> {old_commit[:8]}")

            return {
                "pr_id": pr_id,
                "latest_commit": latest_commit,
                "old_commit": old_commit,
                "source_branch": pull_request["fromRef"]["displayId"],
                "target_branch": pull_request["toRef"]["displayId"],
                "title": pull_request.get("title", ""),
                "description": pull_request.get("description", ""),
                "author": pull_request.get("author", {}).get("user", {}).get("name", ""),
            }

        except Exception as e:
            logger.error(f"❌ Failed to get PR metadata: {e}")
            raise

    def get_changed_code_blocks(
        self,
        pr_id: str,
        module_changes: List[ModuleChanges]
    ) -> Dict[str, List[Tuple[int, str]]]:
        """
        Extract changed code blocks (git diff added lines) per file

        Args:
            pr_id: Pull request ID
            module_changes: List of module changes

        Returns:
            Dict mapping filename -> list of (line_number, code) tuples
        """
        try:
            pr_metadata = self.get_pr_metadata(pr_id)
            latest_commit = pr_metadata["latest_commit"]
            old_commit = pr_metadata["old_commit"]

            response = self.bitbucket.get_changed_files_from_commits_raw(
                from_commit=latest_commit,
                to_commit=old_commit
            )

            result = json.loads(response)
            changes = {}

            for file_diff in result.get('diffs', []):
                if file_diff.get('source') is None:
                    continue

                filename = file_diff['source']['components'][-1]

                for hunk in file_diff.get('hunks', []):
                    for segment in hunk.get('segments', []):
                        if segment['type'] == 'ADDED':
                            code_block = self._extract_code_block(segment['lines'])

                            if filename not in changes:
                                changes[filename] = []

                            changes[filename].append(code_block)

            logger.info(f"✅ Extracted code blocks from {len(changes)} files")
            return changes

        except Exception as e:
            logger.error(f"❌ Failed to extract changed code blocks: {e}")
            return {}

    def _extract_code_block(self, lines: List[Dict]) -> Tuple[int, str]:
        """
        Extract code block from diff lines

        Args:
            lines: List of line dicts from BitBucket diff

        Returns:
            Tuple of (end_line_number, code_string)
        """
        end = 0
        code = ""

        for line in lines:
            end = line['destination']
            code += line['line']

        return (end, code)

    def enrich_changes_with_diffs(
        self,
        module_changes: List[ModuleChanges],
        code_blocks: Dict[str, List[Tuple[int, str]]]
    ) -> List[ModuleChanges]:
        """
        Enrich module changes with actual diff code blocks

        Args:
            module_changes: Module changes from AST diff
            code_blocks: Changed code blocks from git diff

        Returns:
            Enriched module changes with diff data
        """
        import os

        for module in module_changes:
            filename = os.path.basename(module.moduleName)

            if filename not in code_blocks:
                continue

            file_changes = code_blocks[filename]

            for i, (name, old_code, new_code, metadata) in enumerate(module.modifiedFunctions):
                start = metadata.get('new_start', [None])[0]
                end = metadata.get('new_end', [None])[0]

                if start is None or end is None:
                    continue

                added_code = ""
                for (pos, code) in file_changes:
                    if pos >= start and pos <= end:
                        added_code += code

                if added_code:
                    metadata['git_diff'] = added_code

        logger.info("✅ Enriched module changes with git diffs")
        return module_changes


def create_pr_ingestion_client(
    base_url: str,
    project_key: str,
    repo_slug: str,
    username: str,
    token: str
) -> PRIngestionModule:
    """
    Factory function to create PR ingestion client

    Args:
        base_url: BitBucket base URL
        project_key: Project key
        repo_slug: Repository slug
        username: BitBucket username
        token: BitBucket token

    Returns:
        PRIngestionModule instance
    """
    return PRIngestionModule(
        base_url=base_url,
        project_key=project_key,
        repo_slug=repo_slug,
        auth=(username, token),
        headers={"Accept": "application/json"}
    )
