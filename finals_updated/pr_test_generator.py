#!/usr/bin/env python3
"""
PR-Based Test Generator
Orchestrates PR ingestion, analysis, and test generation
"""

import argparse
import sys
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional

sys.path.insert(0, str(Path(__file__).parent))

from core.config import Config
from core.llm_client import LLMClient
from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem

from integrations.pr_ingestion import create_pr_ingestion_client
from integrations.pr_change_analyzer import PRChangeAnalyzer
from integrations.pr_test_adapter import PRTestAdapter

logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(name)s:%(message)s')
logger = logging.getLogger(__name__)


class PRTestGenerator:
    """
    Main orchestrator for PR-based test generation
    """

    def __init__(
        self,
        bitbucket_config: Dict[str, str],
        vector_db_path: str = "./comprehensive_vector_db",
        graph_path: Optional[str] = None,
        llm_client: Optional[LLMClient] = None
    ):
        """
        Initialize PR Test Generator

        Args:
            bitbucket_config: BitBucket configuration
            vector_db_path: Path to vector DB
            graph_path: Optional path to code graph
            llm_client: Optional LLM client
        """
        self.bitbucket_config = bitbucket_config

        logger.info("🚀 Initializing PR Test Generator...")

        self.pr_client = create_pr_ingestion_client(
            base_url=bitbucket_config["base_url"],
            project_key=bitbucket_config["project_key"],
            repo_slug=bitbucket_config["repo_slug"],
            username=bitbucket_config["username"],
            token=bitbucket_config["token"]
        )
        logger.info("✅ PR ingestion client initialized")

        self.vector_system = ComprehensiveVectorGraphSystem(vector_db_path=vector_db_path)
        logger.info(f"✅ Vector DB loaded from {vector_db_path}")

        self.analyzer = PRChangeAnalyzer(
            vector_system=self.vector_system,
            graph_path=graph_path
        )
        logger.info("✅ PR change analyzer initialized")

        if llm_client is None:
            config = Config()
            llm_client = LLMClient(config)

        self.adapter = PRTestAdapter(llm_client=llm_client)
        logger.info("✅ PR test adapter initialized")

    def generate_tests_for_pr(
        self,
        pr_id: str,
        output_dir: str = "./generated_tests",
        use_llm: bool = True,
        include_graph_context: bool = True
    ) -> Dict[str, Any]:
        """
        Generate tests for a PR

        Args:
            pr_id: Pull request ID
            output_dir: Output directory for test files
            use_llm: Whether to use LLM for test generation
            include_graph_context: Include graph-based context

        Returns:
            Generation result summary
        """
        logger.info(f"\n{'='*80}")
        logger.info(f"🔍 GENERATING TESTS FOR PR #{pr_id}")
        logger.info(f"{'='*80}\n")

        logger.info("📥 STEP 1: Fetching PR changes from BitBucket...")
        module_changes = self.pr_client.fetch_pr_changes(pr_id, quiet=True)
        pr_metadata = self.pr_client.get_pr_metadata(pr_id)
        logger.info(f"✅ Fetched {len(module_changes)} module changes")
        logger.info(f"   PR: {pr_metadata['title']}")
        logger.info(f"   Branch: {pr_metadata['source_branch']} -> {pr_metadata['target_branch']}")

        logger.info("\n🔍 STEP 2: Extracting git diff code blocks...")
        code_blocks = self.pr_client.get_changed_code_blocks(pr_id, module_changes)
        module_changes = self.pr_client.enrich_changes_with_diffs(module_changes, code_blocks)
        logger.info(f"✅ Enriched changes with diffs from {len(code_blocks)} files")

        logger.info("\n🧠 STEP 3: Analyzing changes against vector DB and graph...")
        pr_analysis = self.analyzer.analyze_all_modules(module_changes, include_graph_context=include_graph_context)
        logger.info(f"✅ Analysis complete:")
        logger.info(f"   Functions changed: {pr_analysis['summary']['total_functions_changed']}")
        logger.info(f"   Components affected: {len(pr_analysis['summary']['total_components_affected'])}")
        logger.info(f"   Flows affected: {len(pr_analysis['summary']['total_flows_affected'])}")

        logger.info("\n🤖 STEP 4: Generating test cases using LLM...")
        test_plan = self.adapter.adapt_pr_analysis_to_test_plan(pr_analysis, use_llm=use_llm)
        logger.info(f"✅ Test plan generated:")
        logger.info(f"   Total test cases: {test_plan['total_test_cases']}")
        logger.info(f"   Modules covered: {test_plan['total_modules']}")

        logger.info("\n💾 STEP 5: Saving outputs...")
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        analysis_file = output_path / f"PR_{pr_id}_analysis.json"
        with open(analysis_file, 'w') as f:
            json.dump(pr_analysis, f, indent=2, default=str)
        logger.info(f"✅ Saved: {analysis_file}")

        test_plan_file = output_path / f"PR_{pr_id}_test_plan.json"
        with open(test_plan_file, 'w') as f:
            json.dump(test_plan, f, indent=2, default=str)
        logger.info(f"✅ Saved: {test_plan_file}")

        for test_suite in test_plan["module_test_suites"]:
            module_name = test_suite["module_name"]
            test_file = output_path / f"PR_{pr_id}_{module_name}_tests.json"
            with open(test_file, 'w') as f:
                json.dump(test_suite, f, indent=2, default=str)
            logger.info(f"✅ Saved: {test_file}")

        summary_file = output_path / f"PR_{pr_id}_summary.json"
        summary = {
            "pr_id": pr_id,
            "pr_metadata": pr_metadata,
            "total_modules_changed": len(module_changes),
            "total_functions_changed": pr_analysis['summary']['total_functions_changed'],
            "total_components_affected": pr_analysis['summary']['total_components_affected'],
            "total_flows_affected": pr_analysis['summary']['total_flows_affected'],
            "total_test_cases_generated": test_plan['total_test_cases'],
            "output_files": {
                "analysis": str(analysis_file),
                "test_plan": str(test_plan_file),
                "test_suites": [str(output_path / f"PR_{pr_id}_{ts['module_name']}_tests.json")
                               for ts in test_plan["module_test_suites"]]
            }
        }

        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2, default=str)
        logger.info(f"✅ Saved: {summary_file}")

        logger.info(f"\n{'='*80}")
        logger.info(f"✅ TEST GENERATION COMPLETE FOR PR #{pr_id}")
        logger.info(f"{'='*80}")
        logger.info(f"Test Cases Generated: {test_plan['total_test_cases']}")
        logger.info(f"Modules Covered: {test_plan['total_modules']}")
        logger.info(f"Components Affected: {len(pr_analysis['summary']['total_components_affected'])}")
        logger.info(f"Flows Affected: {len(pr_analysis['summary']['total_flows_affected'])}")
        logger.info(f"\nOutput Directory: {output_path}")
        logger.info(f"{'='*80}\n")

        return summary


def main():
    """
    Main entry point for PR test generation
    """
    parser = argparse.ArgumentParser(
        description='Generate test cases from BitBucket PR changes'
    )

    parser.add_argument('--pr-id', required=True, help='Pull Request ID')
    parser.add_argument('--base-url', default='https://bitbucket.juspay.net/rest', help='BitBucket base URL')
    parser.add_argument('--project-key', default='JBIZ', help='BitBucket project key')
    parser.add_argument('--repo-slug', default='rescript-euler-dashboard', help='BitBucket repository slug')
    parser.add_argument('--username', required=True, help='BitBucket username')
    parser.add_argument('--token', required=True, help='BitBucket token')
    parser.add_argument('--vector-db-path', default='./comprehensive_vector_db', help='Vector DB path')
    parser.add_argument('--graph-path', default=None, help='Code graph path (optional)')
    parser.add_argument('--output', default='./generated_tests', help='Output directory')
    parser.add_argument('--no-llm', action='store_true', help='Disable LLM (use stub generation)')
    parser.add_argument('--no-graph', action='store_true', help='Disable graph context')

    args = parser.parse_args()

    bitbucket_config = {
        "base_url": args.base_url,
        "project_key": args.project_key,
        "repo_slug": args.repo_slug,
        "username": args.username,
        "token": args.token
    }

    generator = PRTestGenerator(
        bitbucket_config=bitbucket_config,
        vector_db_path=args.vector_db_path,
        graph_path=args.graph_path
    )

    summary = generator.generate_tests_for_pr(
        pr_id=args.pr_id,
        output_dir=args.output,
        use_llm=not args.no_llm,
        include_graph_context=not args.no_graph
    )

    print("\n📊 Generation Summary:")
    print(json.dumps(summary, indent=2, default=str))


if __name__ == '__main__':
    main()
