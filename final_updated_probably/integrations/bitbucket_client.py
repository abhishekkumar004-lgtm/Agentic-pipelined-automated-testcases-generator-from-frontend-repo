#!/usr/bin/env python3
"""
BitBucket Client
Direct BitBucket API client without rescript_ast_diff dependency
"""

import json
import requests
import logging
from typing import Dict, List, Any, Tuple

logger = logging.getLogger(__name__)


class BitBucketClient:
    """
    Direct BitBucket REST API client
    """

    def __init__(
        self,
        base_url: str,
        project_key: str,
        repo_slug: str,
        auth: Tuple[str, str],
        headers: Dict[str, str]
    ):
        self.base_url = base_url
        self.project_key = project_key
        self.repo_slug = repo_slug
        self.auth = auth
        self.headers = headers

    def get_pr(self, pr_id: str) -> Dict[str, Any]:
        """Get PR details"""
        url = f"{self.base_url}/api/1.0/projects/{self.project_key}/repos/{self.repo_slug}/pull-requests/{pr_id}"
        response = requests.get(url, auth=self.auth, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_pr_changes(self, pr_id: str) -> Dict[str, Any]:
        """Get PR file changes"""
        url = f"{self.base_url}/api/1.0/projects/{self.project_key}/repos/{self.repo_slug}/pull-requests/{pr_id}/changes"
        response = requests.get(url, auth=self.auth, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_pr_diff(self, pr_id: str) -> Dict[str, Any]:
        """Get PR diff"""
        url = f"{self.base_url}/api/1.0/projects/{self.project_key}/repos/{self.repo_slug}/pull-requests/{pr_id}/diff"
        response = requests.get(url, auth=self.auth, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_commit_diff(self, from_commit: str, to_commit: str) -> str:
        """Get diff between commits (raw)"""
        url = f"{self.base_url}/api/1.0/projects/{self.project_key}/repos/{self.repo_slug}/commits/{to_commit}/diff/{from_commit}"
        response = requests.get(url, auth=self.auth, headers=self.headers)
        response.raise_for_status()
        return response.text
