#!/usr/bin/env python3
"""
LLM-Based Pattern & Relationship Extractor using Anthropic API

Phase 1 of 2-phase ingestion system:
1. LLM reads each ReScript file and extracts patterns + relationships
2. Saves to JSON file with unique IDs

Uses the existing LLMClient (Anthropic API via Juspay Grid)

Relationship Types:
- NAVIGATES_TO, IMPORTS, CONTAINS, TRIGGERS, VALIDATES, RENDERS, FETCHES, USES
- WAITS_FOR, OPENS_MODAL, CLOSES_MODAL, DISABLES_BUTTON, ENABLES_BUTTON
- REQUIRES_FIELD, SUBMITS_FORM, SELECTOR, SHOWS_NOTIFICATION

Usage:
    python llm_pattern_extractor_anthropic.py --repo /path/to/repo --output patterns.json
"""

import os
import re
import json
import hashlib
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from core.config import Config
from core.llm_client import LLMClient

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

GRAPH_RELATIONSHIP_TYPES = [
    "NAVIGATES_TO",
    "IMPORTS",
    "CONTAINS",
    "TRIGGERS",
    "VALIDATES",
    "RENDERS",
    "FETCHES",
    "USES",
    "WAITS_FOR",
    "OPENS_MODAL",
    "CLOSES_MODAL",
    "DISABLES_BUTTON",
    "ENABLES_BUTTON",
    "REQUIRES_FIELD",
    "SUBMITS_FORM",
    "SELECTOR",
    "SHOWS_NOTIFICATION"
]


class LLMPatternRelationshipExtractor:
    """
    Extracts patterns and relationships from ReScript files using Anthropic LLM
    """

    def __init__(self,
                 output_json: str = "./patterns_and_relationships.json"):
        """
        Initialize extractor with LLM client

        Args:
            output_json: Path to output JSON file
        """
        self.output_json = Path(output_json)

        # Initialize LLM client
        try:
            config = Config()
            self.llm_client = LLMClient(config)
            logger.info(f"✅ LLM Client initialized: {self.llm_client}")
        except Exception as e:
            logger.error(f"❌ Failed to initialize LLM client: {e}")
            self.llm_client = None

        # Load existing JSON if it exists
        self.data = self._load_existing_data()

    def _load_existing_data(self) -> Dict[str, Any]:
        """Load existing JSON data or create new structure"""
        if self.output_json.exists():
            try:
                with open(self.output_json, 'r') as f:
                    data = json.load(f)
                logger.info(f"📂 Loaded existing data from {self.output_json}")
                return data
            except Exception as e:
                logger.error(f"Error loading existing data: {e}")

        return {
            "metadata": {
                "version": "1.0",
                "created_at": datetime.now().isoformat(),
                "relationship_types": GRAPH_RELATIONSHIP_TYPES,
                "total_files_processed": 0,
                "total_patterns": 0,
                "total_relationships": 0,
                "total_selectors": 0
            },
            "patterns": {},
            "relationships": {},
            "selectors": {},
            "files_processed": [],
            "cross_file_relationships": []
        }

    def _generate_unique_id(self, prefix: str, content: str) -> str:
        """Generate unique ID from content hash"""
        content_hash = hashlib.md5(content.encode()).hexdigest()[:12]
        return f"{prefix}_{content_hash}"

    def extract_from_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Extract patterns and relationships from a single file

        Args:
            file_path: Path to ReScript file

        Returns:
            Extraction results
        """
        if not self.llm_client:
            logger.warning(f"⚠️  Skipping {file_path} - no LLM client")
            return {"skipped": True, "reason": "no_llm_client"}

        logger.info(f"🔍 Extracting from: {file_path}")

        # Read file content
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception as e:
            logger.error(f"Error reading {file_path}: {e}")
            return {"error": str(e)}

        # Skip if already processed
        if str(file_path) in self.data["files_processed"]:
            logger.info(f"⏭️  Skipping already processed: {file_path}")
            return {"skipped": True, "reason": "already_processed"}

        # Prepare prompt
        prompt = self._create_extraction_prompt(content, str(file_path))

        try:
            # Call LLM using Anthropic
            logger.info(f"🤖 Calling LLM for {file_path.name}...")
            llm_response = self.llm_client.query(
                prompt=prompt,
                system="You are an expert ReScript/React code analyzer for automated test generation."
            )

            # Parse JSON response
            extracted_data = self._parse_llm_response(llm_response, str(file_path))

            # Process and integrate extracted data
            result = self._process_extracted_data(extracted_data, str(file_path), content)

            # Mark file as processed
            self.data["files_processed"].append(str(file_path))
            self.data["metadata"]["total_files_processed"] += 1

            # Save updated JSON
            self._save_data()

            return result

        except Exception as e:
            logger.error(f"Error processing {file_path} with LLM: {e}")
            return {"error": str(e)}

    def _create_extraction_prompt(self, content: str, file_path: str) -> str:
        """Create the LLM extraction prompt"""
        rel_types = "\n".join(f"  - {rt}" for rt in GRAPH_RELATIONSHIP_TYPES)

        return f"""Analyze this ReScript file and extract patterns and relationships for test generation.

## FILE: {file_path}

## PREDEFINED RELATIONSHIP TYPES (USE ONLY THESE):
{rel_types}

## CODE:
```
{content[:10000]}
```

## REQUIRED OUTPUT (JSON):
Return a JSON object with these fields:

{{
  "patterns": [
    {{
      "pattern_id": "pattern_<unique_hash>",
      "regex_pattern": "regex to find this pattern",
      "description": "What this pattern does",
      "category": "form|navigation|modal|api|validation|state|ui|custom",
      "importance": "HIGH|MEDIUM|LOW",
      "examples": ["example from code"],
      "file_path": "{file_path}",
      "line_number": <line number>
    }}
  ],
  "relationships": [
    {{
      "relationship_id": "rel_<unique_hash>",
      "type": "RELATIONSHIP_TYPE (from predefined list)",
      "source_pattern_id": "pattern_<hash>",
      "target_pattern_id": "pattern_<hash> or element_id",
      "condition": "When this relationship applies",
      "cross_file": false,
      "source_file": "{file_path}",
      "target_file": "{file_path}",
      "description": "Test implication"
    }}
  ],
  "selectors": [
    {{
      "selector_id": "sel_<unique_hash>",
      "pattern_id": "pattern_<hash>",
      "selector_type": "CSS|XPath|data-attribute",
      "selector_value": "actual selector",
      "element_type": "button|input|form|modal|link|div|etc",
      "text_content": "Text content if applicable",
      "file_path": "{file_path}",
      "line_number": <line number>
    }}
  ]
}}

IMPORTANT:
- Use ONLY the predefined relationship types
- Generate unique IDs using hashes
- Extract relationships critical for test generation
- Focus on actionable relationships (click, wait, dependencies)
- If code is truncated, extract what you can see

"""

    def _parse_llm_response(self, llm_response: str, file_path: str) -> Dict[str, Any]:
        """Parse LLM response to extract JSON"""
        try:
            # Try to extract JSON from response
            json_match = re.search(r'\{[\s\S]*\}', llm_response)
            if json_match:
                extracted_data = json.loads(json_match.group())
            else:
                extracted_data = json.loads(llm_response)
            return extracted_data
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse LLM response for {file_path}: {e}")
            logger.debug(f"Response was: {llm_response[:500]}")
            return {"patterns": {}, "relationships": {}, "selectors": {}}

    def _process_extracted_data(self,
                                extracted_data: Dict[str, Any],
                                file_path: str,
                                content: str) -> Dict[str, Any]:
        """Process extracted data and integrate into main data structure"""
        stats = {
            "patterns_added": 0,
            "relationships_added": 0,
            "selectors_added": 0,
            "cross_file_relationships": 0
        }

        # Process patterns
        for pattern_data in extracted_data.get("patterns", []):
            pattern_id = pattern_data.get("pattern_id") or self._generate_unique_id(
                "pattern", f"{pattern_data.get('regex_pattern', '')}{file_path}")

            if pattern_id not in self.data["patterns"]:
                pattern_data["occurrence_count"] = 1
                pattern_data["files_found"] = [file_path]
                pattern_data["first_found_at"] = datetime.now().isoformat()
                self.data["patterns"][pattern_id] = pattern_data
                self.data["metadata"]["total_patterns"] += 1
                stats["patterns_added"] += 1
            else:
                existing = self.data["patterns"][pattern_id]
                if "occurrence_count" not in existing:
                    existing["occurrence_count"] = 1
                existing["occurrence_count"] += 1
                if file_path not in existing.get("files_found", []):
                    existing.setdefault("files_found", []).append(file_path)

        # Process relationships
        for rel_data in extracted_data.get("relationships", []):
            rel_type = rel_data.get("type", "")
            if rel_type not in GRAPH_RELATIONSHIP_TYPES:
                logger.warning(f"⚠️  Unknown relationship type: {rel_type}")
                continue

            rel_id = rel_data.get("relationship_id") or self._generate_unique_id(
                "rel", f"{rel_type}{rel_data.get('source_pattern_id', '')}{file_path}")

            if rel_data.get("cross_file", False):
                self.data["cross_file_relationships"].append({
                    "relationship_id": rel_id,
                    **rel_data
                })
                stats["cross_file_relationships"] += 1

            rel_data["discovered_at"] = datetime.now().isoformat()
            self.data["relationships"][rel_id] = rel_data
            self.data["metadata"]["total_relationships"] += 1
            stats["relationships_added"] += 1

        # Process selectors
        for sel_data in extracted_data.get("selectors", []):
            sel_id = sel_data.get("selector_id") or self._generate_unique_id(
                "sel", f"{sel_data.get('selector_value', '')}{file_path}")

            sel_data["discovered_at"] = datetime.now().isoformat()
            self.data["selectors"][sel_id] = sel_data
            self.data["metadata"]["total_selectors"] += 1
            stats["selectors_added"] += 1

        logger.info(f"✅ Processed {file_path}: +{stats['patterns_added']} patterns, "
                   f"+{stats['relationships_added']} relationships, "
                   f"+{stats['selectors_added']} selectors")

        return stats

    def _save_data(self):
        """Save updated data to JSON file"""
        self.data["metadata"]["last_updated"] = datetime.now().isoformat()

        with open(self.output_json, 'w') as f:
            json.dump(self.data, f, indent=2)

    def extract_from_repository(self,
                                repo_path: str,
                                target_modules: Optional[List[str]] = None,
                                max_files: int = None) -> Dict[str, Any]:
        """
        Extract patterns and relationships from repository

        Args:
            repo_path: Path to ReScript repository
            target_modules: Optional list of modules to process
            max_files: Maximum number of files to process (for testing)

        Returns:
            Summary statistics
        """
        repo_path = Path(repo_path)

        if not repo_path.exists():
            logger.error(f"Repository path does not exist: {repo_path}")
            return {"error": "repo_not_found"}

        logger.info("=" * 80)
        logger.info("🧠 LLM-BASED PATTERN EXTRACTION")
        logger.info("=" * 80)
        logger.info(f"Repository: {repo_path}")
        logger.info(f"Target modules: {target_modules or 'ALL'}")
        logger.info(f"Max files: {max_files or 'ALL'}")
        logger.info(f"Output: {self.output_json}")
        logger.info("=" * 80)

        start_time = datetime.now()

        # Find all ReScript files
        rescript_files = []
        for root, dirs, files in os.walk(repo_path):
            for file in files:
                if file.endswith(('.res', '.resi')):
                    full_path = Path(root) / file
                    if not any(skip in str(full_path) for skip in ['node_modules', '.git', 'build', 'dist']):
                        if target_modules:
                            if any(module in str(full_path) for module in target_modules):
                                rescript_files.append(full_path)
                        else:
                            rescript_files.append(full_path)

        # Limit files if specified
        if max_files:
            rescript_files = rescript_files[:max_files]
            logger.info(f"⚠️  Limited to {max_files} files for testing")

        logger.info(f"📁 Processing {len(rescript_files)} ReScript files")

        total_stats = {
            "files_processed": 0,
            "patterns_added": 0,
            "relationships_added": 0,
            "selectors_added": 0,
            "cross_file_relationships": 0,
            "errors": []
        }

        for i, file_path in enumerate(rescript_files):
            try:
                logger.info(f"\n[{i+1}/{len(rescript_files)}] Processing: {file_path.name}")
                result = self.extract_from_file(file_path)

                if "error" in result:
                    total_stats["errors"].append({
                        "file": str(file_path),
                        "error": result["error"]
                    })
                elif not result.get("skipped"):
                    total_stats["files_processed"] += 1
                    total_stats["patterns_added"] += result.get("patterns_added", 0)
                    total_stats["relationships_added"] += result.get("relationships_added", 0)
                    total_stats["selectors_added"] += result.get("selectors_added", 0)
                    total_stats["cross_file_relationships"] += result.get("cross_file_relationships", 0)

            except Exception as e:
                logger.error(f"Error processing {file_path}: {e}")
                total_stats["errors"].append({
                    "file": str(file_path),
                    "error": str(e)
                })

        duration = (datetime.now() - start_time).total_seconds()

        logger.info("\n" + "=" * 80)
        logger.info("✅ EXTRACTION COMPLETE")
        logger.info("=" * 80)
        logger.info(f"⏱️  Duration: {duration:.2f}s")
        logger.info(f"📁 Files processed: {total_stats['files_processed']}")
        logger.info(f"🎯 Patterns: {self.data['metadata']['total_patterns']}")
        logger.info(f"🔗 Relationships: {self.data['metadata']['total_relationships']}")
        logger.info(f"📍 Selectors: {self.data['metadata']['total_selectors']}")
        logger.info(f"🌐 Cross-file: {len(self.data['cross_file_relationships'])}")
        logger.info(f"❌ Errors: {len(total_stats['errors'])}")
        logger.info(f"💾 Output: {self.output_json}")
        logger.info("=" * 80)

        total_stats["duration_seconds"] = duration
        total_stats["output_file"] = str(self.output_json)
        total_stats["metadata"] = self.data["metadata"]

        return total_stats


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='LLM Pattern Extraction (Anthropic)')

    parser.add_argument('--repo', type=str, required=True, help='Path to ReScript repository')
    parser.add_argument('--modules', type=str, nargs='+', help='Target modules')
    parser.add_argument('--output', type=str, default='./patterns_and_relationships.json', help='Output JSON file')
    parser.add_argument('--max-files', type=int, help='Maximum files to process (for testing)')

    args = parser.parse_args()

    extractor = LLMPatternRelationshipExtractor(output_json=args.output)

    results = extractor.extract_from_repository(
        repo_path=args.repo,
        target_modules=args.modules,
        max_files=args.max_files
    )

    print(f"\n✅ Extraction completed. Results: {json.dumps(results, indent=2)}")