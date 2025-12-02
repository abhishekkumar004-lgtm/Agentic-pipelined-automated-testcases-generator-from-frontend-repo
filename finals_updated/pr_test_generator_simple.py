#!/usr/bin/env python3
"""
Simplified PR-Based Test Generator
Works without rescript_ast_diff dependency
"""

import argparse
import sys
import json
import logging
import os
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


class SimplePRTestGenerator:
    """
    Simplified PR test generator using direct BitBucket API
    """

    def __init__(
        self,
        bitbucket_config: Dict[str, str],
        vector_db_path: str = "./comprehensive_vector_db",
        llm_client: Optional[LLMClient] = None
    ):
        logger.info("🚀 Initializing Simple PR Test Generator...")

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
        logger.info("✅ Simple PR Test Generator initialized")

    def generate_tests_for_pr(
        self,
        pr_id: str,
        output_dir: str = "./generated_tests"
    ) -> Dict[str, Any]:
        """
        Generate tests for a PR

        Args:
            pr_id: Pull request ID
            output_dir: Output directory

        Returns:
            Summary dict
        """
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

        logger.info("\n🧠 STEP 3: Analyzing changes with vector DB...")
        test_cases = []

        for module_change in module_changes:
            logger.info(f"   Analyzing {module_change.moduleName}...")

            module_test_cases = self._analyze_module(
                module_change,
                file_diffs.get(module_change.file_path, [])
            )

            test_cases.extend(module_test_cases)

        logger.info(f"\n✅ Generated {len(test_cases)} test cases")

        logger.info("\n💾 STEP 4: Saving outputs...")
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        test_plan_file = output_path / f"PR_{pr_id}_test_cases.json"
        with open(test_plan_file, 'w') as f:
            json.dump({
                "pr_id": pr_id,
                "pr_metadata": pr_metadata,
                "total_test_cases": len(test_cases),
                "test_cases": test_cases
            }, f, indent=2)
        logger.info(f"✅ Saved: {test_plan_file}")

        summary = {
            "pr_id": pr_id,
            "pr_metadata": pr_metadata,
            "total_files_changed": len(module_changes),
            "total_test_cases": len(test_cases),
            "output_file": str(test_plan_file)
        }

        summary_file = output_path / f"PR_{pr_id}_summary.json"
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        logger.info(f"✅ Saved: {summary_file}")

        logger.info(f"\n{'='*80}")
        logger.info(f"✅ TEST GENERATION COMPLETE FOR PR #{pr_id}")
        logger.info(f"{'='*80}")
        logger.info(f"Test Cases: {len(test_cases)}")
        logger.info(f"Files: {len(module_changes)}")
        logger.info(f"Output: {output_path}")
        logger.info(f"{'='*80}\n")

        return summary

    def _analyze_module(
        self,
        module_change: SimpleModuleChanges,
        diff_changes: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Analyze a single module and generate test cases"""

        module_name = module_change.moduleName
        file_path = module_change.file_path

        if not diff_changes:
            logger.info(f"   No changes in {module_name}, skipping...")
            return []

        change_details = self._extract_change_details(diff_changes)

        if not change_details["added_lines"] and not change_details["removed_lines"]:
            logger.info(f"   No significant changes in {module_name}, skipping...")
            return []

        total_changes = len(change_details['added_lines']) + len(change_details['removed_lines'])
        logger.info(f"   Found {len(change_details['added_lines'])} additions, {len(change_details['removed_lines'])} deletions (total: {total_changes} lines)")

        if total_changes > 50:
            logger.info(f"   ⚡ Large change detected - using comprehensive analysis")
            return self._analyze_large_change(
                module_name=module_name,
                file_path=file_path,
                change_details=change_details,
                diff_changes=diff_changes
            )
        else:
            logger.info(f"   📝 Small change detected - using targeted analysis")
            return self._analyze_small_change(
                module_name=module_name,
                file_path=file_path,
                change_details=change_details
            )

    def _analyze_small_change(
        self,
        module_name: str,
        file_path: str,
        change_details: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Handle small changes (< 50 lines) - targeted analysis"""

        file_context = self._get_file_context(file_path, change_details)

        usage_analysis = self._analyze_change_usage(
            file_context=file_context,
            change_details=change_details,
            module_name=module_name
        )

        vector_context = self._query_vector_db(module_name, change_details["added_code"] or change_details["removed_code"])

        test_cases = self._generate_test_cases_with_llm(
            module_name=module_name,
            file_path=file_path,
            change_details=change_details,
            usage_analysis=usage_analysis,
            vector_context=vector_context,
            is_large_change=False
        )

        return test_cases

    def _analyze_large_change(
        self,
        module_name: str,
        file_path: str,
        change_details: Dict[str, Any],
        diff_changes: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Handle large changes (50+ lines) - comprehensive feature analysis"""

        logger.info(f"      Step 1: Detecting feature additions/modifications...")
        feature_analysis = self._detect_features_in_large_change(change_details)

        logger.info(f"      Step 2: Identifying new components/functions...")
        code_structure = self._analyze_code_structure(change_details)

        logger.info(f"      Step 3: Detecting UI changes...")
        ui_changes = self._detect_ui_changes(change_details)

        logger.info(f"      Step 4: Analyzing business logic changes...")
        logic_changes = self._detect_logic_changes(change_details)

        logger.info(f"      Step 5: Querying vector DB for similar patterns...")
        vector_context = self._query_vector_db_comprehensive(
            module_name=module_name,
            change_details=change_details,
            code_structure=code_structure
        )

        logger.info(f"      Step 6: Generating comprehensive test suite...")
        test_cases = self._generate_test_cases_for_large_change(
            module_name=module_name,
            file_path=file_path,
            change_details=change_details,
            feature_analysis=feature_analysis,
            code_structure=code_structure,
            ui_changes=ui_changes,
            logic_changes=logic_changes,
            vector_context=vector_context
        )

        logger.info(f"      ✅ Generated {len(test_cases)} test cases for large change")
        return test_cases

    def _detect_features_in_large_change(self, change_details: Dict[str, Any]) -> Dict[str, Any]:
        """Detect what features are being added/modified in large changes"""

        added_code = change_details["added_code"].lower()
        removed_code = change_details["removed_code"].lower()

        features = {
            "new_components": [],
            "new_functions": [],
            "new_api_calls": [],
            "new_state_management": [],
            "new_event_handlers": [],
            "ui_additions": [],
            "feature_type": "unknown"
        }

        if "const" in added_code or "function" in added_code or "let" in added_code:
            import re
            const_matches = re.findall(r'const\s+(\w+)\s*=', change_details["added_code"])
            function_matches = re.findall(r'function\s+(\w+)\s*\(', change_details["added_code"])
            features["new_functions"] = list(set(const_matches + function_matches))[:10]

        if "usestate" in added_code or "usereducer" in added_code:
            features["new_state_management"].append("React hooks detected")

        if "fetch" in added_code or "axios" in added_code or "api" in added_code:
            features["new_api_calls"].append("API integration detected")

        if "onclick" in added_code or "onchange" in added_code or "onsubmit" in added_code:
            features["new_event_handlers"].append("Event handlers detected")

        if "<" in added_code and ">" in added_code:
            features["ui_additions"].append("JSX/UI elements detected")

        if len(change_details["added_lines"]) > 100 and not change_details["removed_lines"]:
            features["feature_type"] = "new_feature"
        elif len(change_details["added_lines"]) > 50 and len(change_details["removed_lines"]) > 50:
            features["feature_type"] = "refactor_or_enhancement"
        elif len(change_details["removed_lines"]) > 100:
            features["feature_type"] = "feature_removal_or_cleanup"
        else:
            features["feature_type"] = "major_modification"

        return features

    def _analyze_code_structure(self, change_details: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze the structure of code in large changes"""

        added_code = change_details["added_code"]

        structure = {
            "has_components": False,
            "has_functions": False,
            "has_conditionals": False,
            "has_loops": False,
            "has_async_code": False,
            "complexity": "low"
        }

        if "function" in added_code.lower() or "const" in added_code.lower():
            structure["has_functions"] = True

        if "if" in added_code.lower() or "switch" in added_code.lower() or "?" in added_code:
            structure["has_conditionals"] = True

        if "for" in added_code.lower() or "while" in added_code.lower() or ".map(" in added_code:
            structure["has_loops"] = True

        if "async" in added_code.lower() or "await" in added_code.lower() or "promise" in added_code.lower():
            structure["has_async_code"] = True

        complexity_score = sum([
            structure["has_functions"],
            structure["has_conditionals"],
            structure["has_loops"],
            structure["has_async_code"]
        ])

        if complexity_score >= 3:
            structure["complexity"] = "high"
        elif complexity_score >= 2:
            structure["complexity"] = "medium"

        return structure

    def _detect_ui_changes(self, change_details: Dict[str, Any]) -> Dict[str, Any]:
        """Detect UI-specific changes"""

        added_code = change_details["added_code"]

        ui_changes = {
            "has_new_buttons": "button" in added_code.lower() or "btn" in added_code.lower(),
            "has_new_forms": "form" in added_code.lower() or "input" in added_code.lower(),
            "has_new_modals": "modal" in added_code.lower() or "dialog" in added_code.lower(),
            "has_new_tables": "table" in added_code.lower() or "grid" in added_code.lower(),
            "has_styling_changes": "classname" in added_code.lower() or "style" in added_code.lower(),
            "has_data_attributes": "data-" in added_code
        }

        return ui_changes

    def _detect_logic_changes(self, change_details: Dict[str, Any]) -> Dict[str, Any]:
        """Detect business logic changes"""

        added_code = change_details["added_code"].lower()

        logic_changes = {
            "has_validation": "validate" in added_code or "valid" in added_code,
            "has_calculations": any(op in added_code for op in ["+", "-", "*", "/", "math."]),
            "has_api_integration": "fetch" in added_code or "api" in added_code or "axios" in added_code,
            "has_state_updates": "setstate" in added_code or "dispatch" in added_code,
            "has_error_handling": "try" in added_code or "catch" in added_code or "error" in added_code
        }

        return logic_changes

    def _query_vector_db_comprehensive(
        self,
        module_name: str,
        change_details: Dict[str, Any],
        code_structure: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Comprehensive vector DB query for large changes"""

        context = {
            "similar_components": [],
            "similar_patterns": [],
            "related_tests": []
        }

        try:
            code_sample = change_details["added_code"][:1000]

            if hasattr(self.vector_system, 'components_collection'):
                results = self.vector_system.components_collection.query(
                    query_texts=[code_sample],
                    n_results=5
                )

                if results and results.get('documents'):
                    for i, doc in enumerate(results['documents'][0]):
                        metadata = results['metadatas'][0][i] if results.get('metadatas') else {}
                        context["similar_components"].append({
                            "content": doc[:300],
                            "metadata": metadata
                        })
        except Exception as e:
            logger.warning(f"⚠️ Vector DB query failed: {e}")

        return context

    def _extract_change_details(self, diff_changes: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Extract detailed information about what changed"""

        added_lines = []
        removed_lines = []
        line_numbers = {"added": [], "removed": []}

        for change in diff_changes:
            line_content = change.get("line", "")
            change_type = change.get("type", "")

            if change_type == "ADDED":
                added_lines.append(line_content)
                if "source" in change:
                    line_numbers["added"].append(change["source"])
            elif change_type == "REMOVED":
                removed_lines.append(line_content)
                if "destination" in change:
                    line_numbers["removed"].append(change["destination"])

        return {
            "added_lines": added_lines,
            "removed_lines": removed_lines,
            "added_code": "\n".join(added_lines),
            "removed_code": "\n".join(removed_lines),
            "line_numbers": line_numbers,
            "change_type": self._classify_change_type(added_lines, removed_lines)
        }

    def _classify_change_type(self, added_lines: List[str], removed_lines: List[str]) -> str:
        """Classify what type of change this is"""

        added_text = "\n".join(added_lines).lower()
        removed_text = "\n".join(removed_lines).lower()

        if "data-" in added_text or "data-" in removed_text:
            return "data_attribute_change"
        elif "onclick" in added_text or "onclick" in removed_text:
            return "event_handler_change"
        elif "classname" in added_text or "classname" in removed_text:
            return "styling_change"
        elif "<" in added_text and ">" in added_text:
            return "component_structure_change"
        elif "function" in added_text or "const" in added_text:
            return "logic_change"
        else:
            return "general_change"

    def _get_file_context(self, file_path: str, change_details: Dict[str, Any]) -> Dict[str, Any]:
        """Get surrounding context from the actual file"""

        try:
            line_numbers = change_details["line_numbers"]
            all_lines = line_numbers["added"] + line_numbers["removed"]

            if not all_lines:
                return {"file_content": "", "surrounding_context": "", "function_context": ""}

            min_line = min(all_lines) if all_lines else 0
            max_line = max(all_lines) if all_lines else 0

            context_start = max(1, min_line - 20)
            context_end = max_line + 20

            return {
                "change_location": {"start": min_line, "end": max_line},
                "context_window": {"start": context_start, "end": context_end},
                "note": "File reading would happen here in production"
            }

        except Exception as e:
            logger.warning(f"⚠️ Could not get file context: {e}")
            return {"file_content": "", "surrounding_context": "", "function_context": ""}

    def _analyze_change_usage(
        self,
        file_context: Dict[str, Any],
        change_details: Dict[str, Any],
        module_name: str
    ) -> Dict[str, Any]:
        """Analyze how the changed code is used in the file"""

        change_type = change_details["change_type"]
        added_code = change_details["added_code"]
        removed_code = change_details["removed_code"]

        analysis = {
            "change_type": change_type,
            "impact_areas": [],
            "test_focus": []
        }

        if change_type == "data_attribute_change":
            analysis["impact_areas"] = ["Element identification", "Test automation selectors", "Analytics tracking"]
            analysis["test_focus"] = [
                "Verify element can be located with new data attribute",
                "Check if old data attribute references are updated",
                "Validate analytics events still fire correctly"
            ]
        elif change_type == "event_handler_change":
            analysis["impact_areas"] = ["User interactions", "Click handlers", "Event flow"]
            analysis["test_focus"] = [
                "Test the new event handler functionality",
                "Verify user interaction still works as expected",
                "Check for any side effects of handler change"
            ]
        elif change_type == "styling_change":
            analysis["impact_areas"] = ["Visual appearance", "Layout", "Responsive design"]
            analysis["test_focus"] = [
                "Verify visual changes appear correctly",
                "Test across different screen sizes",
                "Check for layout breaks"
            ]
        elif change_type == "component_structure_change":
            analysis["impact_areas"] = ["Component hierarchy", "Data flow", "Props", "State"]
            analysis["test_focus"] = [
                "Test component renders correctly with new structure",
                "Verify data flows properly through component",
                "Check for regression in child components"
            ]
        elif change_type == "logic_change":
            analysis["impact_areas"] = ["Business logic", "Data processing", "Conditionals"]
            analysis["test_focus"] = [
                "Test all code paths with new logic",
                "Verify edge cases are handled",
                "Check for breaking changes in behavior"
            ]
        else:
            analysis["impact_areas"] = ["General functionality"]
            analysis["test_focus"] = ["Verify module still functions correctly"]

        return analysis

    def _query_vector_db(self, module_name: str, code_sample: str) -> Dict[str, Any]:
        """Query vector DB for context"""

        context = {
            "components": [],
            "jsx_elements": [],
            "buttons": []
        }

        try:
            if hasattr(self.vector_system, 'components_collection'):
                results = self.vector_system.components_collection.query(
                    query_texts=[code_sample],
                    n_results=3
                )

                if results and results.get('documents'):
                    for i, doc in enumerate(results['documents'][0]):
                        metadata = results['metadatas'][0][i] if results.get('metadatas') else {}
                        context["components"].append({
                            "content": doc[:200],
                            "metadata": metadata
                        })
        except Exception as e:
            logger.warning(f"⚠️ Vector DB query failed: {e}")

        return context

    def _generate_test_cases_for_large_change(
        self,
        module_name: str,
        file_path: str,
        change_details: Dict[str, Any],
        feature_analysis: Dict[str, Any],
        code_structure: Dict[str, Any],
        ui_changes: Dict[str, Any],
        logic_changes: Dict[str, Any],
        vector_context: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Generate comprehensive test cases for large changes (new features)"""

        prompt = f"""
You are a senior QA automation expert analyzing a MAJOR CODE CHANGE (new feature or large modification).

FILE: {file_path}
MODULE: {module_name}
CHANGE SIZE: {len(change_details['added_lines'])} lines added, {len(change_details['removed_lines'])} lines removed

FEATURE ANALYSIS:
- Feature Type: {feature_analysis['feature_type']}
- New Functions: {', '.join(feature_analysis['new_functions'][:5]) if feature_analysis['new_functions'] else 'None'}
- State Management: {', '.join(feature_analysis['new_state_management']) if feature_analysis['new_state_management'] else 'None'}
- API Integration: {', '.join(feature_analysis['new_api_calls']) if feature_analysis['new_api_calls'] else 'None'}

CODE STRUCTURE:
- Complexity: {code_structure['complexity']}
- Has Functions: {code_structure['has_functions']}
- Has Conditionals: {code_structure['has_conditionals']}
- Has Async Code: {code_structure['has_async_code']}

UI CHANGES:
- New Buttons: {ui_changes['has_new_buttons']}
- New Forms: {ui_changes['has_new_forms']}
- New Modals: {ui_changes['has_new_modals']}
- New Tables: {ui_changes['has_new_tables']}

LOGIC CHANGES:
- Validation: {logic_changes['has_validation']}
- API Integration: {logic_changes['has_api_integration']}
- Error Handling: {logic_changes['has_error_handling']}

CODE SNIPPET (first 50 lines):
{chr(10).join(change_details['added_lines'][:50])}

GENERATE A COMPREHENSIVE TEST SUITE:

You MUST generate 10-20 test cases covering:

1. **Functional Tests** (5-8 cases):
   - Test each new function/component
   - Test main user flows
   - Test feature integration

2. **UI Tests** (2-4 cases):
   - Visual verification
   - Responsive behavior
   - User interactions

3. **Integration Tests** (2-3 cases):
   - API integration
   - State management
   - Component interaction

4. **Edge Cases** (2-3 cases):
   - Boundary conditions
   - Error scenarios
   - Invalid inputs

5. **Regression Tests** (1-2 cases):
   - Ensure existing functionality not broken
   - Verify backward compatibility

Return ONLY valid JSON array:
[
  {{
    "testCaseId": "TC001",
    "testType": "functional|ui|integration|edge_case|regression",
    "priority": "critical|high|medium|low",
    "description": "Detailed description",
    "preconditions": ["Setup steps"],
    "stepsToReproduce": ["Step 1", "Step 2", "..."],
    "expectedResult": "Expected outcome",
    "impactArea": "Affected area"
  }}
]

Generate 10-20 comprehensive test cases. Return JSON only.
"""

        try:
            response = self.llm_client.query(prompt, system="You are a senior QA expert. Generate 10-20 comprehensive test cases. Return only valid JSON.")

            import re
            cleaned = re.sub(r"```(?:json)?", "", response).strip()
            test_cases = json.loads(cleaned)

            if isinstance(test_cases, list):
                for tc in test_cases:
                    tc["module_name"] = module_name
                    tc["file_path"] = file_path
                    tc["change_size"] = "large"
                    tc["feature_type"] = feature_analysis["feature_type"]
                return test_cases
            else:
                return []

        except Exception as e:
            logger.error(f"❌ LLM test generation failed: {e}")
            return self._generate_fallback_tests_for_large_change(module_name, file_path, feature_analysis)

    def _generate_fallback_tests_for_large_change(
        self,
        module_name: str,
        file_path: str,
        feature_analysis: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Generate basic test cases when LLM fails for large changes"""

        return [
            {
                "testCaseId": "TC001",
                "testType": "functional",
                "priority": "critical",
                "module_name": module_name,
                "file_path": file_path,
                "description": f"Test new feature in {module_name}",
                "stepsToReproduce": ["Navigate to module", "Test new functionality"],
                "expectedResult": "New feature works correctly"
            },
            {
                "testCaseId": "TC002",
                "testType": "regression",
                "priority": "high",
                "module_name": module_name,
                "file_path": file_path,
                "description": f"Verify existing functionality not broken in {module_name}",
                "stepsToReproduce": ["Test existing features", "Verify no regression"],
                "expectedResult": "Existing functionality intact"
            }
        ]

    def _generate_test_cases_with_llm(
        self,
        module_name: str,
        file_path: str,
        change_details: Dict[str, Any],
        usage_analysis: Dict[str, Any],
        vector_context: Dict[str, Any],
        is_large_change: bool = False
    ) -> List[Dict[str, Any]]:
        """Generate test cases using LLM with comprehensive context"""

        prompt = f"""
You are a QA automation expert analyzing a pull request change.

FILE: {file_path}
MODULE: {module_name}

CHANGE TYPE: {change_details['change_type']}

WHAT CHANGED:
{self._format_change_diff(change_details)}

IMPACT ANALYSIS:
Affected Areas: {', '.join(usage_analysis['impact_areas'])}

TEST FOCUS AREAS:
{chr(10).join(f'- {focus}' for focus in usage_analysis['test_focus'])}

RELATED COMPONENTS FROM VECTOR DB:
{json.dumps(vector_context.get('components', []), indent=2)[:500]}

GENERATE COMPREHENSIVE TEST CASES:

For this change, generate AS MANY test cases as needed to cover:
1. Direct functionality impact (what changed)
2. User-facing behavior (what users will experience)
3. Edge cases and boundary conditions
4. Regression scenarios (ensure nothing broke)
5. Integration with other components

Return ONLY a valid JSON array with detailed test cases:
[
  {{
    "testCaseId": "TC001",
    "testType": "functional|regression|integration|visual",
    "priority": "high|medium|low",
    "description": "Clear description of what is being tested",
    "preconditions": ["Any setup needed"],
    "stepsToReproduce": ["Detailed step 1", "Detailed step 2", "..."],
    "expectedResult": "Expected behavior",
    "impactArea": "Which part of the app is affected"
  }}
]

Generate at least 3-5 test cases. Return JSON only, no markdown.
"""

        try:
            response = self.llm_client.query(prompt, system="You are a QA expert. Return only valid JSON. Generate comprehensive test cases.")

            import re
            cleaned = re.sub(r"```(?:json)?", "", response).strip()
            test_cases = json.loads(cleaned)

            if isinstance(test_cases, list):
                for tc in test_cases:
                    tc["module_name"] = module_name
                    tc["file_path"] = file_path
                    tc["change_type"] = change_details["change_type"]
                return test_cases
            else:
                return []

        except Exception as e:
            logger.error(f"❌ LLM test generation failed: {e}")
            return [{
                "testCaseId": "TC001",
                "module_name": module_name,
                "file_path": file_path,
                "testType": "functional",
                "priority": "high",
                "description": f"Test changes in {module_name}",
                "stepsToReproduce": ["Navigate to module", "Verify changes"],
                "expectedResult": "Changes work correctly"
            }]

    def _format_change_diff(self, change_details: Dict[str, Any]) -> str:
        """Format the change details for better LLM understanding"""

        output = []

        if change_details["removed_code"]:
            output.append("REMOVED (OLD):")
            for i, line in enumerate(change_details["removed_lines"], 1):
                output.append(f"  - {line}")
            output.append("")

        if change_details["added_code"]:
            output.append("ADDED (NEW):")
            for i, line in enumerate(change_details["added_lines"], 1):
                output.append(f"  + {line}")

        return "\n".join(output)


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Generate tests from BitBucket PR (simplified)')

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

    generator = SimplePRTestGenerator(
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
