#!/usr/bin/env python3
"""
Enhanced PR-Based Test Generator
High-quality test generation matching the original pr_test_generator.py
"""

import argparse
import sys
import json
import logging
import os
import re
from pathlib import Path
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent))

from core.config import Config
from core.llm_client import LLMClient
from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem
from integrations.pr_ingestion_simple import create_simple_pr_client, SimpleModuleChanges

load_dotenv()

logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(name)s:%(message)s')
logger = logging.getLogger(__name__)


class EnhancedPRTestGenerator:
    """
    Enhanced PR test generator with high-quality test case generation
    """

    def __init__(
        self,
        bitbucket_config: Dict[str, str],
        vector_db_path: str = "./comprehensive_vector_db",
        llm_client: Optional[LLMClient] = None
    ):
        logger.info("🚀 Initializing Enhanced PR Test Generator...")

        self.pr_client = create_simple_pr_client(
            base_url=bitbucket_config["base_url"],
            project_key=bitbucket_config["project_key"],
            repo_slug=bitbucket_config["repo_slug"],
            username=bitbucket_config["username"],
            token=bitbucket_config["token"]
        )

        self.vector_system = ComprehensiveVectorGraphSystem(vector_db_path=vector_db_path)
        logger.info(f"✅ Vector DB loaded from {vector_db_path}")

        if llm_client is None:
            config = Config()
            llm_client = LLMClient(config)

        self.llm_client = llm_client

        self.USER_FOCUSED_SYSTEM_PROMPT = """
You are a senior QA automation expert specializing in user-level test case generation.

Your mission: Generate ONLY user-level test cases — tests based on what the end user would see or interact with.

Key Principles:
1. **User-Centric**: Focus on observable user outcomes, not internal implementation
2. **Context-Aware**: Use parent/child component relationships to understand real UI usage
3. **Change-Specific**: Test only what changed, not the entire component
4. **Actionable**: Every test case must be clear, specific, and executable

Change Type Guidelines:
- **ADDED**: Cover all new user interactions and visible behavior
- **MODIFIED**: Focus ONLY on user-visible changes from the diff
- **DELETED**: Only test if deletion breaks user flows

Output Format:
Return ONLY valid JSON array (no markdown, no explanations):
[
  {
    "testCaseId": "TC001",
    "testType": "functional|ui|integration|regression",
    "priority": "critical|high|medium|low",
    "description": "Clear, specific description of what user behavior is being tested",
    "preconditions": ["Any required setup or state"],
    "stepsToReproduce": ["Detailed step 1", "Detailed step 2", "..."],
    "expectedResult": "Specific expected user-visible outcome",
    "impactArea": "Which UI area/flow is affected"
  }
]

Generate 3-8 comprehensive test cases per function/component.
"""
        logger.info("✅ Enhanced PR Test Generator initialized")

    def generate_tests_for_pr(
        self,
        pr_id: str,
        output_dir: str = "./generated_tests"
    ) -> Dict[str, Any]:
        """Generate tests for a PR"""

        logger.info(f"\n{'='*80}")
        logger.info(f"🔍 GENERATING TESTS FOR PR #{pr_id}")
        logger.info(f"{'='*80}\n")

        logger.info("📥 STEP 1: Fetching PR metadata and changes...")
        pr_metadata, module_changes = self.pr_client.fetch_pr_changes(pr_id)
        logger.info(f"✅ PR: {pr_metadata['title']}")
        logger.info(f"   Branch: {pr_metadata['source_branch']} -> {pr_metadata['target_branch']}")
        logger.info(f"   Files changed: {len(module_changes)}")

        logger.info("\n🔍 STEP 2: Fetching detailed diffs...")
        file_diffs = self.pr_client.get_pr_diff_details(pr_id)

        logger.info("\n🧠 STEP 3: Analyzing changes and generating tests...")
        all_test_suites = []
        total_test_cases = 0

        for module_change in module_changes:
            logger.info(f"\n   📦 Analyzing {module_change.moduleName}...")

            test_suite = self._analyze_and_generate_tests(
                module_change,
                file_diffs.get(module_change.file_path, [])
            )

            if test_suite and test_suite["test_cases"]:
                all_test_suites.append(test_suite)
                total_test_cases += len(test_suite["test_cases"])
                logger.info(f"      ✅ Generated {len(test_suite['test_cases'])} test cases")

        logger.info(f"\n✅ Total: {total_test_cases} test cases across {len(all_test_suites)} modules")

        logger.info("\n💾 STEP 4: Saving outputs...")
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        test_plan = {
            "pr_id": pr_id,
            "pr_metadata": pr_metadata,
            "total_modules": len(all_test_suites),
            "total_test_cases": total_test_cases,
            "module_test_suites": all_test_suites
        }

        test_plan_file = output_path / f"PR_{pr_id}_test_plan.json"
        with open(test_plan_file, 'w') as f:
            json.dump(test_plan, f, indent=2)
        logger.info(f"✅ Saved: {test_plan_file}")

        for test_suite in all_test_suites:
            module_name = test_suite["module_name"]
            test_file = output_path / f"PR_{pr_id}_{module_name}_tests.json"
            with open(test_file, 'w') as f:
                json.dump(test_suite, f, indent=2)
            logger.info(f"✅ Saved: {test_file}")

        summary = {
            "pr_id": pr_id,
            "pr_metadata": pr_metadata,
            "total_modules_changed": len(module_changes),
            "total_test_cases_generated": total_test_cases,
            "output_file": str(test_plan_file)
        }

        summary_file = output_path / f"PR_{pr_id}_summary.json"
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        logger.info(f"✅ Saved: {summary_file}")

        logger.info(f"\n{'='*80}")
        logger.info(f"✅ TEST GENERATION COMPLETE FOR PR #{pr_id}")
        logger.info(f"{'='*80}")
        logger.info(f"Test Cases: {total_test_cases}")
        logger.info(f"Modules: {len(all_test_suites)}")
        logger.info(f"Output: {output_path}")
        logger.info(f"{'='*80}\n")

        return summary

    def _analyze_and_generate_tests(
        self,
        module_change: SimpleModuleChanges,
        diff_changes: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Analyze a module and generate comprehensive tests"""

        module_name = os.path.basename(module_change.moduleName).split('.')[0]

        test_suite = {
            "module_name": module_name,
            "file_path": module_change.file_path,
            "test_cases": [],
            "metadata": {
                "total_changes": len(diff_changes),
                "affected_components": [],
                "affected_flows": []
            }
        }

        function_changes = self._extract_function_changes(diff_changes)

        for func_change in function_changes:
            logger.info(f"         Analyzing function: {func_change['function_name']} ({func_change['change_type']})")

            test_cases = self._generate_test_cases_for_function(
                module_name=module_name,
                file_path=module_change.file_path,
                function_change=func_change
            )

            test_suite["test_cases"].extend(test_cases)

        return test_suite

    def _extract_function_changes(self, diff_changes: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Extract function-level changes from diff"""

        added_lines = []
        removed_lines = []

        for change in diff_changes:
            line = change.get("line", "")
            if change.get("type") == "ADDED":
                added_lines.append(line)
            elif change.get("type") == "REMOVED":
                removed_lines.append(line)

        added_code = "\n".join(added_lines)
        removed_code = "\n".join(removed_lines)

        functions = self._detect_functions_in_code(added_code, removed_code)

        if not functions:
            return [{
                "function_name": "module_level_changes",
                "change_type": self._determine_change_type(added_lines, removed_lines),
                "old_code": removed_code,
                "new_code": added_code,
                "git_diff": self._format_git_diff(added_lines, removed_lines)
            }]

        return functions

    def _detect_functions_in_code(self, added_code: str, removed_code: str) -> List[Dict[str, Any]]:
        """Detect functions/components in code changes"""

        functions = []

        const_pattern = r'const\s+(\w+)\s*=\s*(?:function|async\s+function|\(|async\s+\()'
        function_pattern = r'function\s+(\w+)\s*\('

        added_functions = set(re.findall(const_pattern, added_code) + re.findall(function_pattern, added_code))
        removed_functions = set(re.findall(const_pattern, removed_code) + re.findall(function_pattern, removed_code))

        for func_name in added_functions:
            if func_name in removed_functions:
                change_type = "MODIFIED"
            else:
                change_type = "ADDED"

            functions.append({
                "function_name": func_name,
                "change_type": change_type,
                "old_code": removed_code if change_type == "MODIFIED" else "",
                "new_code": added_code,
                "git_diff": self._format_git_diff(added_code.split('\n'), removed_code.split('\n') if change_type == "MODIFIED" else [])
            })

        for func_name in removed_functions:
            if func_name not in added_functions:
                functions.append({
                    "function_name": func_name,
                    "change_type": "DELETED",
                    "old_code": removed_code,
                    "new_code": "",
                    "git_diff": self._format_git_diff([], removed_code.split('\n'))
                })

        return functions

    def _determine_change_type(self, added_lines: List[str], removed_lines: List[str]) -> str:
        """Determine change type"""
        if added_lines and removed_lines:
            return "MODIFIED"
        elif added_lines:
            return "ADDED"
        elif removed_lines:
            return "DELETED"
        return "UNKNOWN"

    def _format_git_diff(self, added_lines: List[str], removed_lines: List[str]) -> str:
        """Format git diff style output"""
        diff_lines = []

        for line in removed_lines:
            diff_lines.append(f"- {line}")

        for line in added_lines:
            diff_lines.append(f"+ {line}")

        return "\n".join(diff_lines)

    def _generate_test_cases_for_function(
        self,
        module_name: str,
        file_path: str,
        function_change: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Generate high-quality test cases for a function change"""

        function_name = function_change["function_name"]
        change_type = function_change["change_type"]

        component_context = self._query_vector_db_for_context(
            module_name,
            function_name,
            function_change["new_code"] or function_change["old_code"]
        )

        prompt = self._build_comprehensive_prompt(
            module_name=module_name,
            file_path=file_path,
            function_change=function_change,
            component_context=component_context
        )

        try:
            response = self.llm_client.query(prompt, system=self.USER_FOCUSED_SYSTEM_PROMPT)

            test_cases = self._parse_test_cases(response)

            for tc in test_cases:
                tc["function_name"] = function_name
                tc["change_type"] = change_type
                tc["module_name"] = module_name
                tc["file_path"] = file_path

            return test_cases

        except Exception as e:
            logger.error(f"❌ Test generation failed for {function_name}: {e}")
            return []

    def _query_vector_db_for_context(
        self,
        module_name: str,
        function_name: str,
        code_sample: str
    ) -> Dict[str, Any]:
        """Query vector DB for parent/child component context"""

        context = {
            "parent_components": [],
            "child_components": [],
            "related_components": []
        }

        try:
            if hasattr(self.vector_system, 'components_collection'):
                results = self.vector_system.components_collection.query(
                    query_texts=[code_sample[:500]],
                    n_results=5
                )

                if results and results.get('documents'):
                    for i, doc in enumerate(results['documents'][0]):
                        metadata = results['metadatas'][0][i] if results.get('metadatas') else {}

                        context["related_components"].append({
                            "name": metadata.get("name", "Unknown"),
                            "code": doc[:200],
                            "metadata": metadata
                        })
        except Exception as e:
            logger.warning(f"⚠️ Vector DB query failed: {e}")

        return context

    def _build_comprehensive_prompt(
        self,
        module_name: str,
        file_path: str,
        function_change: Dict[str, Any],
        component_context: Dict[str, Any]
    ) -> str:
        """Build comprehensive test generation prompt"""

        function_name = function_change["function_name"]
        change_type = function_change["change_type"]

        parent_components_text = self._format_components(component_context.get("parent_components", []))
        child_components_text = self._format_components(component_context.get("child_components", []))
        related_components_text = self._format_components(component_context.get("related_components", []))

        prompt = f"""
You are analyzing a code change in a pull request.

FILE: {file_path}
MODULE: {module_name}
FUNCTION/COMPONENT: {function_name}
CHANGE TYPE: {change_type}

CODE CHANGE:
{function_change['git_diff'][:1000]}

FULL NEW CODE (if applicable):
{function_change['new_code'][:500] if function_change['new_code'] else 'N/A'}

RELATED COMPONENTS FROM VECTOR DB:
{related_components_text}

PARENT COMPONENTS (that use this component):
{parent_components_text}

CHILD COMPONENTS (used within this component):
{child_components_text}

Generate comprehensive user-level test cases for this {change_type} change.

Focus on:
1. **What the user sees/interacts with** - Not internal implementation
2. **How this change affects user flows** - Consider parent component usage
3. **New user-facing behavior** (for ADDED/MODIFIED)
4. **Potential broken flows** (for DELETED/MODIFIED)
5. **Integration with child components** - How they're used together

Generate 3-8 detailed test cases covering:
- Primary user interactions
- Edge cases and validation
- Integration scenarios
- Visual/UI changes (if applicable)
- Regression scenarios

Return ONLY valid JSON array, no markdown.
"""

        return prompt

    def _format_components(self, components: List[Dict[str, Any]]) -> str:
        """Format component list for prompt"""

        if not components:
            return "No components found"

        formatted = []
        for comp in components[:3]:
            name = comp.get("name", "Unknown")
            code = comp.get("code", "N/A")[:150]
            formatted.append(f"- {name}:\n  {code}")

        return "\n".join(formatted)

    def _parse_test_cases(self, response: str) -> List[Dict[str, Any]]:
        """Parse test cases from LLM response"""

        cleaned = re.sub(r"```(?:json)?", "", response).strip()

        try:
            parsed = json.loads(cleaned)
            if isinstance(parsed, list):
                return parsed
            elif isinstance(parsed, dict):
                return [parsed]
            else:
                return []
        except json.JSONDecodeError as e:
            logger.error(f"❌ Failed to parse JSON: {e}")
            return []


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Generate high-quality tests from BitBucket PR')

    parser.add_argument('--pr-id', required=True, help='Pull Request ID')
    parser.add_argument('--base-url', default='https://bitbucket.juspay.net/rest', help='BitBucket base URL')
    parser.add_argument('--project-key', default='JBIZ', help='Project key')
    parser.add_argument('--repo-slug', default='rescript-euler-dashboard', help='Repository slug')
    parser.add_argument('--username', default=None, help='BitBucket username (default: from BITBUCKET_USERNAME env)')
    parser.add_argument('--token', default=None, help='BitBucket token (default: from BITBUCKET_TOKEN env)')
    parser.add_argument('--vector-db-path', default='./comprehensive_vector_db', help='Vector DB path')
    parser.add_argument('--output', default='./generated_tests', help='Output directory')

    args = parser.parse_args()

    username = args.username or os.getenv('BITBUCKET_USERNAME')
    token = args.token or os.getenv('BITBUCKET_TOKEN')

    if not username:
        logger.error("❌ BitBucket username not provided. Set BITBUCKET_USERNAME env variable or use --username")
        sys.exit(1)

    if not token:
        logger.error("❌ BitBucket token not provided. Set BITBUCKET_TOKEN env variable or use --token")
        sys.exit(1)

    bitbucket_config = {
        "base_url": args.base_url,
        "project_key": args.project_key,
        "repo_slug": args.repo_slug,
        "username": username,
        "token": token
    }

    generator = EnhancedPRTestGenerator(
        bitbucket_config=bitbucket_config,
        vector_db_path=args.vector_db_path
    )

    summary = generator.generate_tests_for_pr(
        pr_id=args.pr_id,
        output_dir=args.output
    )

    print("\n📊 Generation Summary:")
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
