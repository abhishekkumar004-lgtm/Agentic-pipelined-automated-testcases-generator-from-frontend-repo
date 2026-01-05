#!/usr/bin/env python3
"""
LLM-Based Pattern & Relationship Extractor

Phase 1 of 2-phase ingestion system:
1. LLM reads each ReScript file and extracts patterns + relationships
2. Saves to JSON file with unique IDs
3. Appends to JSON as files are processed

Relationship Types (aligned with existing Graph DB):
- NAVIGATES_TO: Component navigation flows
- IMPORTS: Module imports
- CONTAINS: Parent-child (component contains elements)
- TRIGGERS: Event handlers
- VALIDATES: Field validation
- RENDERS: Component rendering
- FETCHES: API calls
- USES: Component usage
- WAITS_FOR: Element becomes available
- OPENS_MODAL: Button click opens modal
- CLOSES_MODAL: Button/action closes modal
- DISABLES_BUTTON: Validation fails disables button
- ENABLES_BUTTON: Validation passes enables button
- REQUIRES_FIELD: Button activation depends on field
- SUBMITS_FORM: Form submission
- SELECTOR: CSS/XPath targeting
- SHOWS_NOTIFICATION: User notifications

Usage:
    python llm_pattern_relationship_extractor.py --repo /path/to/repo --output patterns.json
"""

import os
import re
import json
import hashlib
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
import openai

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Existing Graph DB relationship types
GRAPH_RELATIONSHIP_TYPES = [
    "NAVIGATES_TO",
    "IMPORTS",
    "CONTAINS",
    "TRIGGERS",
    "VALIDATES",
    "RENDERS",
    "FETCHES",
    "USES",
    # Additional test-specific relationships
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
    Extracts patterns and relationships from ReScript files using LLM

    Process:
    1. Read each .res file
    2. Send to LLM with structured prompt
    3. LLM returns patterns + relationships
    4. Append to JSON file with unique IDs
    5. Track cross-file relationships
    """

    def __init__(self,
                 output_json: str = "./patterns_and_relationships.json",
                 llm_api_key: Optional[str] = None):
        """
        Initialize extractor

        Args:
            output_json: Path to output JSON file
            llm_api_key: OpenAI API key (or set OPENAI_API_KEY env var)
        """
        self.output_json = Path(output_json)
        self.llm_api_key = llm_api_key or os.getenv("OPENAI_API_KEY")

        if self.llm_api_key:
            openai.api_key = self.llm_api_key
            logger.info("✅ OpenAI API key configured")
        else:
            logger.warning("⚠️  No OpenAI API key found - LLM extraction will be skipped")

        # Load existing JSON if it exists
        self.data = self._load_existing_data()

        # LLM prompt template
        self.extraction_prompt = """
You are an expert ReScript/React code analyzer specializing in automated test generation.

Analyze this ReScript file and extract:
1. ALL patterns (regex patterns for detecting similar code)
2. ALL relationships between elements (using only the predefined relationship types)
3. ALL selectors (CSS/XPath for element targeting)

## PREDEFINED RELATIONSHIP TYPES (USE ONLY THESE):
{relationship_types}

For EACH pattern found, provide:
- pattern_id: Unique identifier (auto-generate)
- regex_pattern: Regex to find this pattern in other files
- description: What this pattern does
- category: (form|navigation|modal|api|validation|state|ui|custom)
- importance: (HIGH|MEDIUM|LOW) for test generation
- examples: 2-3 code examples from this file
- file_path: Current file path
- line_number: Line number where found

For EACH relationship found, provide:
- relationship_id: Unique identifier (auto-generate)
- type: MUST be one of the predefined types above
- source_pattern_id: ID of source pattern
- target_pattern_id: ID of target pattern (or element identifier)
- condition: When this relationship applies
- cross_file: true if spans multiple files, false if same file
- source_file: File where source is located
- target_file: File where target is located
- description: What this relationship means for testing

For EACH selector found, provide:
- selector_id: Unique identifier
- pattern_id: Associated pattern ID
- selector_type: (CSS|XPath|data-attribute)
- selector_value: The actual selector
- element_type: (button|input|form|modal|link|div|etc)
- text_content: Text content if applicable
- file_path: Current file path
- line_number: Line number

Respond in JSON format:
{
  "patterns": [
    {
      "pattern_id": "pattern_<hash>",
      "regex_pattern": "regex",
      "description": "description",
      "category": "category",
      "importance": "HIGH|MEDIUM|LOW",
      "examples": ["example1", "example2"],
      "file_path": "current_file.res",
      "line_number": 123
    }
  ],
  "relationships": [
    {
      "relationship_id": "rel_<hash>",
      "type": "RELATIONSHIP_TYPE",
      "source_pattern_id": "pattern_<hash>",
      "target_pattern_id": "pattern_<hash> or element_id",
      "condition": "condition description",
      "cross_file": false,
      "source_file": "current_file.res",
      "target_file": "current_file.res",
      "description": "test implication"
    }
  ],
  "selectors": [
    {
      "selector_id": "sel_<hash>",
      "pattern_id": "pattern_<hash>",
      "selector_type": "CSS|XPath|data-attribute",
      "selector_value": "button[data-testid='submit']",
      "element_type": "button",
      "text_content": "Submit",
      "file_path": "current_file.res",
      "line_number": 123
    }
  ],
  "file_summary": {
    "file_path": "current_file.res",
    "patterns_found": 5,
    "relationships_found": 8,
    "selectors_found": 12,
    "primary_function": "What this file does",
    "complexity": "simple|medium|complex"
  }
}

IMPORTANT:
- Use ONLY the predefined relationship types
- Generate unique IDs using pattern_<hash>, rel_<hash>, sel_<hash>
- Extract relationships that are critical for test generation
- Focus on actionable relationships (when to click, what to wait for, dependencies)
- Identify cross-file relationships (e.g., validation logic in separate file)
"""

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

        # Create new structure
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
        if not self.llm_api_key:
            logger.warning(f"⚠️  Skipping {file_path} - no LLM API key")
            return {"skipped": True, "reason": "no_api_key"}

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
        formatted_prompt = self.extraction_prompt.format(
            relationship_types="\n".join(f"  - {rt}" for rt in GRAPH_RELATIONSHIP_TYPES)
        )

        full_prompt = f"{formatted_prompt}\n\nFile: {file_path}\n\nContent:\n```\n{content[:15000]}\n```"

        try:
            # Call LLM
            response = openai.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert ReScript/React code analyzer for automated test generation."},
                    {"role": "user", "content": full_prompt}
                ],
                temperature=0.3,
                max_tokens=3000
            )

            llm_response = response.choices[0].message.content

            # Parse JSON response
            try:
                # Try to extract JSON from response
                json_match = re.search(r'\{[\s\S]*\}', llm_response)
                if json_match:
                    extracted_data = json.loads(json_match.group())
                else:
                    extracted_data = json.loads(llm_response)
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse LLM response for {file_path}: {e}")
                logger.debug(f"Response was: {llm_response[:500]}")
                return {"error": "json_parse_error"}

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

    def _process_extracted_data(self,
                                extracted_data: Dict[str, Any],
                                file_path: str,
                                content: str) -> Dict[str, Any]:
        """
        Process extracted data and integrate into main data structure

        Args:
            extracted_data: Data from LLM
            file_path: Current file path
            content: File content

        Returns:
            Processing result
        """
        stats = {
            "patterns_added": 0,
            "relationships_added": 0,
            "selectors_added": 0,
            "cross_file_relationships": 0
        }

        # Process patterns
        for pattern_data in extracted_data.get("patterns", []):
            # Generate unique ID if not provided
            if "pattern_id" not in pattern_data or not pattern_data["pattern_id"]:
                pattern_id = self._generate_unique_id("pattern",
                    f"{pattern_data.get('regex_pattern', '')}{file_path}")
            else:
                pattern_id = pattern_data["pattern_id"]

            # Check if pattern already exists
            if pattern_id in self.data["patterns"]:
                # Update existing pattern
                existing = self.data["patterns"][pattern_id]
                if "occurrence_count" not in existing:
                    existing["occurrence_count"] = 1
                existing["occurrence_count"] += 1

                # Add new file to files list
                if file_path not in existing.get("files_found", []):
                    if "files_found" not in existing:
                        existing["files_found"] = []
                    existing["files_found"].append(file_path)
            else:
                # Create new pattern
                pattern_data["occurrence_count"] = 1
                pattern_data["files_found"] = [file_path]
                pattern_data["first_found_at"] = datetime.now().isoformat()
                self.data["patterns"][pattern_id] = pattern_data
                self.data["metadata"]["total_patterns"] += 1
                stats["patterns_added"] += 1

        # Process relationships
        for rel_data in extracted_data.get("relationships", []):
            # Generate unique ID if not provided
            if "relationship_id" not in rel_data or not rel_data["relationship_id"]:
                rel_id = self._generate_unique_id("rel",
                    f"{rel_data.get('type', '')}{rel_data.get('source_pattern_id', '')}{file_path}")
            else:
                rel_id = rel_data["relationship_id"]

            # Validate relationship type
            rel_type = rel_data.get("type", "")
            if rel_type not in GRAPH_RELATIONSHIP_TYPES:
                logger.warning(f"⚠️  Unknown relationship type: {rel_type}")
                continue

            # Track cross-file relationships
            if rel_data.get("cross_file", False):
                self.data["cross_file_relationships"].append({
                    "relationship_id": rel_id,
                    **rel_data
                })
                stats["cross_file_relationships"] += 1

            # Add to relationships
            rel_data["discovered_at"] = datetime.now().isoformat()
            self.data["relationships"][rel_id] = rel_data
            self.data["metadata"]["total_relationships"] += 1
            stats["relationships_added"] += 1

        # Process selectors
        for sel_data in extracted_data.get("selectors", []):
            # Generate unique ID if not provided
            if "selector_id" not in sel_data or not sel_data["selector_id"]:
                sel_id = self._generate_unique_id("sel",
                    f"{sel_data.get('selector_value', '')}{file_path}")
            else:
                sel_id = sel_data["selector_id"]

            # Add to selectors
            sel_data["discovered_at"] = datetime.now().isoformat()
            self.data["selectors"][sel_id] = sel_data
            self.data["metadata"]["total_selectors"] += 1
            stats["selectors_added"] += 1

        # Add file summary if provided
        if "file_summary" in extracted_data:
            self.data["files_processed"].append(str(file_path))

        logger.info(f"✅ Processed {file_path}: +{stats['patterns_added']} patterns, "
                   f"+{stats['relationships_added']} relationships, "
                   f"+{stats['selectors_added']} selectors, "
                   f"+{stats['cross_file_relationships']} cross-file")

        return stats

    def _save_data(self):
        """Save updated data to JSON file"""
        self.data["metadata"]["last_updated"] = datetime.now().isoformat()

        with open(self.output_json, 'w') as f:
            json.dump(self.data, f, indent=2)

        logger.debug(f"💾 Saved data to {self.output_json}")

    def extract_from_repository(self,
                                repo_path: str,
                                target_modules: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Extract patterns and relationships from entire repository

        Args:
            repo_path: Path to ReScript repository
            target_modules: Optional list of modules to process

        Returns:
            Summary statistics
        """
        repo_path = Path(repo_path)

        if not repo_path.exists():
            logger.error(f"Repository path does not exist: {repo_path}")
            return {"error": "repo_not_found"}

        logger.info("=" * 80)
        logger.info("🚀 LLM-BASED PATTERN & RELATIONSHIP EXTRACTION")
        logger.info("=" * 80)
        logger.info(f"📁 Repository: {repo_path}")
        logger.info(f"🎯 Target modules: {target_modules or 'ALL'}")
        logger.info(f"💾 Output: {self.output_json}")
        logger.info(f"🔗 Relationship types: {len(GRAPH_RELATIONSHIP_TYPES)}")
        logger.info("=" * 80)

        start_time = datetime.now()

        # Find all ReScript files
        rescript_files = []
        for root, dirs, files in os.walk(repo_path):
            for file in files:
                if file.endswith(('.res', '.resi')):
                    full_path = Path(root) / file
                    # Skip non-source directories
                    if not any(skip in str(full_path) for skip in ['node_modules', '.git', 'build', 'dist']):
                        rescript_files.append(full_path)

        # Filter by target modules if specified
        if target_modules:
            rescript_files = [
                f for f in rescript_files
                if any(module in str(f) for module in target_modules)
            ]

        logger.info(f"📊 Found {len(rescript_files)} ReScript files to process")

        # Process each file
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
                if i % 10 == 0:
                    logger.info(f"Progress: {i+1}/{len(rescript_files)} files")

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

        # Final summary
        logger.info("\n" + "=" * 80)
        logger.info("✅ EXTRACTION COMPLETE")
        logger.info("=" * 80)
        logger.info(f"⏱️  Duration: {duration:.2f}s")
        logger.info(f"📁 Files processed: {total_stats['files_processed']}")
        logger.info(f"🎯 Patterns: {self.data['metadata']['total_patterns']}")
        logger.info(f"🔗 Relationships: {self.data['metadata']['total_relationships']}")
        logger.info(f"📍 Selectors: {self.data['metadata']['total_selectors']}")
        logger.info(f"🌐 Cross-file relationships: {len(self.data['cross_file_relationships'])}")
        logger.info(f"❌ Errors: {len(total_stats['errors'])}")
        logger.info(f"💾 Output saved to: {self.output_json}")
        logger.info("=" * 80)

        # Save final data
        self._save_data()

        return {
            **total_stats,
            "duration_seconds": duration,
            "output_file": str(self.output_json),
            "metadata": self.data["metadata"]
        }

    def get_summary(self) -> Dict[str, Any]:
        """Get summary of extracted data"""
        if not self.output_json.exists():
            return {"error": "no_data_file"}

        # Count by relationship type
        rel_type_counts = {}
        for rel_id, rel_data in self.data["relationships"].items():
            rel_type = rel_data.get("type", "unknown")
            rel_type_counts[rel_type] = rel_type_counts.get(rel_type, 0) + 1

        # Count patterns by category
        pattern_category_counts = {}
        for pattern_id, pattern_data in self.data["patterns"].items():
            category = pattern_data.get("category", "unknown")
            pattern_category_counts[category] = pattern_category_counts.get(category, 0) + 1

        return {
            "metadata": self.data["metadata"],
            "relationship_type_counts": rel_type_counts,
            "pattern_category_counts": pattern_category_counts,
            "cross_file_relationships": len(self.data["cross_file_relationships"]),
            "total_unique_patterns": len(self.data["patterns"]),
            "total_unique_relationships": len(self.data["relationships"]),
            "total_unique_selectors": len(self.data["selectors"])
        }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description='LLM-based Pattern & Relationship Extractor',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Extract from entire repository
  python llm_pattern_relationship_extractor.py --repo /path/to/repo

  # Extract specific modules
  python llm_pattern_relationship_extractor.py --repo /path/to/repo --modules PaymentLinks Merchants

  # Custom output file
  python llm_pattern_relationship_extractor.py --repo /path/to/repo --output my_patterns.json

  # Show summary
  python llm_pattern_relationship_extractor.py --summary --output patterns.json
        """
    )

    parser.add_argument('--repo', type=str, help='Path to ReScript repository')
    parser.add_argument('--modules', type=str, nargs='+', help='Target modules')
    parser.add_argument('--output', type=str, default='./patterns_and_relationships.json',
                       help='Output JSON file')
    parser.add_argument('--api-key', type=str, help='OpenAI API key')
    parser.add_argument('--summary', action='store_true', help='Show summary of existing extraction')

    args = parser.parse_args()

    if args.api_key:
        os.environ['OPENAI_API_KEY'] = args.api_key

    extractor = LLMPatternRelationshipExtractor(output_json=args.output)

    if args.summary:
        # Show summary
        summary = extractor.get_summary()
        print("\n📊 EXTRACTION SUMMARY:")
        print(json.dumps(summary, indent=2))
    elif args.repo:
        # Run extraction
        results = extractor.extract_from_repository(args.repo, args.modules)
        print(f"\n✅ Extraction completed. Results saved to: {args.output}")
    else:
        parser.print_help()