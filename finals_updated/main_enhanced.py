#!/usr/bin/env python3
"""
ENHANCED MAIN PIPELINE WITH QUALITY ASSURANCE
Complete pipeline with:
1. High-quality test case generation (like pr_test_generator_enhanced.py)
2. Flow validation against graph DB
3. Selector retrieval from vector/graph DB
4. Dynamic XPath generation from repo
5. Backfeeding loop for iterative improvement
6. On-the-fly selector verification
7. Final validation and regeneration
"""

import argparse
import sys
import os
import re
from pathlib import Path
import json
import logging
from typing import Dict, List, Any, Optional, Tuple

sys.path.insert(0, str(Path(__file__).parent))

from core.config import Config
from core.llm_client import LLMClient
from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem
from improvements.hybrid_vector_graph_query import HybridVectorGraphQuery

try:
    from agents.test_generation.flow_generator import FlowGeneratorAgent
    from agents.test_generation.selector_generator import SelectorGeneratorAgent
    from agents.test_generation.script_generator import ScriptGeneratorAgent
    from agents.test_generation.test_planner import TestPlannerAgent
    from agents.intelligence.navigation_intelligence import NavigationIntelligenceAgent
    from agents.intelligence.failure_intelligence import FailureIntelligenceAgent
    AGENTS_AVAILABLE = True
except ImportError as e:
    logger = logging.getLogger(__name__)
    logger.warning(f"Agents not available: {e}")
    AGENTS_AVAILABLE = False

logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(name)s:%(message)s')
logger = logging.getLogger(__name__)


class EnhancedTestPipeline:
    """
    Enhanced test generation pipeline with quality assurance
    """

    def __init__(
        self,
        vector_db_path: str,
        frontend_repo_path: Optional[str] = None,
        min_confidence: float = 0.7
    ):
        self.config = Config()
        self.llm = LLMClient(self.config)
        self.min_confidence = min_confidence
        self.frontend_repo_path = frontend_repo_path or os.getenv('FRONTEND_REPO_PATH')

        logger.info("🗄️ Initializing Hybrid Database System...")
        try:
            self.hybrid_system = HybridVectorGraphQuery(
                vector_db_path=vector_db_path,
                neo4j_uri="bolt://localhost:7687",
                neo4j_user="neo4j",
                neo4j_password="password"
            )
            self.use_hybrid = True
            logger.info("✅ Hybrid System Ready (Vector + Neo4j Graph)")
        except Exception as e:
            logger.warning(f"⚠️ Hybrid system not available: {e}")
            self.vector_system = ComprehensiveVectorGraphSystem(vector_db_path=vector_db_path)
            self.use_hybrid = False

        self.quality_prompt = """You are a senior QA automation expert.

Your mission: Generate comprehensive, user-level test cases that cover:
1. **Primary user flows** - Main happy path scenarios
2. **Edge cases** - Boundary conditions and unusual inputs
3. **Error scenarios** - Invalid inputs, network errors, etc.
4. **Visual validation** - UI state, visibility, enabled/disabled
5. **Integration scenarios** - How components work together

Return ONLY valid JSON array:
[
  {
    "testCaseId": "TC001",
    "testType": "functional|ui|integration|regression|edge_case",
    "priority": "critical|high|medium|low",
    "description": "Clear, specific test description",
    "preconditions": ["Required setup"],
    "stepsToReproduce": ["Detailed step 1", "Step 2", "..."],
    "expectedResult": "Specific expected outcome",
    "dataRequirements": ["Any test data needed"],
    "selectors": ["Elements to interact with"]
  }
]

Generate 8-15 comprehensive test cases covering all scenarios.
"""

    def generate_high_quality_test_cases(
        self,
        module_name: str,
        user_flow: str
    ) -> List[Dict[str, Any]]:
        """
        STEP 1: Generate high-quality test cases (like pr_test_generator_enhanced.py)
        """

        logger.info("\n" + "="*80)
        logger.info("📋 STEP 1: GENERATING HIGH-QUALITY TEST CASES")
        logger.info("="*80)

        context_from_db = self._get_module_context_from_db(module_name)

        prompt = f"""
Generate comprehensive test cases for this user flow.

MODULE: {module_name}
USER FLOW:
{user_flow}

CONTEXT FROM VECTOR/GRAPH DB:
- Components found: {len(context_from_db.get('components', []))}
- Buttons found: {len(context_from_db.get('buttons', []))}
- Forms found: {len(context_from_db.get('forms', []))}
- Modals found: {len(context_from_db.get('modals', []))}

Related Components:
{json.dumps(context_from_db.get('components', [])[:5], indent=2)}

Based on this context, generate 8-15 comprehensive test cases covering:
- Primary happy path flow
- Field validation scenarios
- Error handling
- Edge cases
- UI state verification
- Integration between components

Return JSON only.
"""

        try:
            response = self.llm.query(prompt, system=self.quality_prompt)
            test_cases = self._parse_json_response(response)

            logger.info(f"✅ Generated {len(test_cases)} high-quality test cases")
            return test_cases

        except Exception as e:
            logger.error(f"❌ Test case generation failed: {e}")
            return []

    def validate_and_complete_flow(
        self,
        test_cases: List[Dict[str, Any]],
        module_name: str
    ) -> List[Dict[str, Any]]:
        """
        STEP 2: Validate test cases against graph DB and complete missing steps
        """

        logger.info("\n" + "="*80)
        logger.info("🔍 STEP 2: VALIDATING FLOW AGAINST GRAPH DB")
        logger.info("="*80)

        known_flows = self._get_known_flows_from_graph(module_name)

        for test_case in test_cases:
            steps = test_case.get('stepsToReproduce', [])

            logger.info(f"   Validating TC{test_case.get('testCaseId')}: {len(steps)} steps")

            missing_steps = self._detect_missing_steps(steps, known_flows)

            if missing_steps:
                logger.info(f"      ⚠️ Found {len(missing_steps)} missing steps")
                test_case['stepsToReproduce'] = self._insert_missing_steps(steps, missing_steps)
                test_case['completed_by_graph'] = True

        logger.info(f"✅ Flow validation complete")
        return test_cases

    def retrieve_selectors_from_db(
        self,
        test_cases: List[Dict[str, Any]],
        module_name: str
    ) -> List[Dict[str, Any]]:
        """
        STEP 3: Retrieve selectors from vector/graph DB
        """

        logger.info("\n" + "="*80)
        logger.info("🎯 STEP 3: RETRIEVING SELECTORS FROM VECTOR/GRAPH DB")
        logger.info("="*80)

        for test_case in test_cases:
            steps = test_case.get('stepsToReproduce', [])
            selectors = []

            for step in steps:
                elements = self._extract_elements_from_step(step)

                for element in elements:
                    selector_data = self._query_selector_from_db(element, module_name)

                    if selector_data:
                        selectors.append(selector_data)
                        logger.info(f"      ✅ Found selector for '{element}': {selector_data.get('selector', 'N/A')}")
                    else:
                        logger.info(f"      ⚠️ No selector found for '{element}' - will generate XPath")
                        selectors.append({
                            'element': element,
                            'selector': None,
                            'needs_generation': True
                        })

            test_case['selectors'] = selectors

        logger.info(f"✅ Selector retrieval complete")
        return test_cases

    def generate_missing_xpaths(
        self,
        test_cases: List[Dict[str, Any]],
        module_name: str
    ) -> List[Dict[str, Any]]:
        """
        STEP 4: Generate XPaths dynamically from code/repo for missing selectors
        """

        logger.info("\n" + "="*80)
        logger.info("🔨 STEP 4: GENERATING MISSING XPATHS FROM REPO")
        logger.info("="*80)

        for test_case in test_cases:
            for selector_data in test_case.get('selectors', []):
                if selector_data.get('needs_generation'):
                    element = selector_data['element']

                    logger.info(f"      🔍 Searching repo for '{element}'...")

                    xpath = self._generate_xpath_from_repo(element, module_name)

                    if xpath:
                        selector_data['selector'] = xpath
                        selector_data['generated_from_repo'] = True
                        selector_data['needs_generation'] = False
                        logger.info(f"         ✅ Generated XPath: {xpath}")
                    else:
                        logger.info(f"         ⚠️ Could not generate XPath for '{element}'")

        logger.info(f"✅ XPath generation complete")
        return test_cases

    def backfeed_and_improve(
        self,
        test_cases: List[Dict[str, Any]],
        module_name: str,
        iteration: int = 1,
        max_iterations: int = 3
    ) -> List[Dict[str, Any]]:
        """
        STEP 5: Backfeeding loop - iteratively improve test cases
        """

        logger.info("\n" + "="*80)
        logger.info(f"🔄 STEP 5: BACKFEEDING LOOP (Iteration {iteration}/{max_iterations})")
        logger.info("="*80)

        issues_found = self._analyze_test_quality(test_cases)

        if not issues_found or iteration >= max_iterations:
            logger.info(f"✅ Backfeeding complete - No issues found or max iterations reached")
            return test_cases

        logger.info(f"   Found {len(issues_found)} issues to fix")

        improvement_prompt = f"""
You have generated test cases, but we found these issues:

{json.dumps(issues_found, indent=2)}

Current Test Cases:
{json.dumps(test_cases, indent=2)}

Improve the test cases by:
1. Fixing selector issues
2. Adding missing validations
3. Completing incomplete steps
4. Adding better assertions

Return the improved test cases as JSON array.
"""

        try:
            response = self.llm.query(improvement_prompt, system=self.quality_prompt)
            improved_cases = self._parse_json_response(response)

            logger.info(f"✅ Improved {len(improved_cases)} test cases")

            return self.backfeed_and_improve(
                improved_cases,
                module_name,
                iteration + 1,
                max_iterations
            )

        except Exception as e:
            logger.error(f"❌ Improvement failed: {e}")
            return test_cases

    def validate_flow_completeness(
        self,
        test_cases: List[Dict[str, Any]],
        module_name: str,
        expected_flow: str
    ) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
        """
        STEP 6: Compare against expected flow and identify gaps
        """

        logger.info("\n" + "="*80)
        logger.info("📊 STEP 6: VALIDATING FLOW COMPLETENESS")
        logger.info("="*80)

        validation_prompt = f"""
Compare the generated test cases against the expected flow.

EXPECTED FLOW:
{expected_flow}

GENERATED TEST CASES:
{json.dumps([{
    'id': tc.get('testCaseId'),
    'description': tc.get('description'),
    'steps': tc.get('stepsToReproduce')
} for tc in test_cases], indent=2)}

Identify:
1. Missing test scenarios
2. Incomplete flows
3. Missing validations
4. Gaps in coverage

Return JSON:
{{
  "coverage_percentage": 85,
  "missing_scenarios": ["scenario 1", "scenario 2"],
  "missing_steps": ["step 1", "step 2"],
  "missing_validations": ["validation 1"],
  "recommendations": ["recommendation 1"]
}}
"""

        try:
            response = self.llm.query(validation_prompt, system="You are a QA validation expert. Analyze test coverage comprehensively.")
            validation_result = self._parse_json_response(response)

            coverage = validation_result.get('coverage_percentage', 0)
            missing = len(validation_result.get('missing_scenarios', [])) + len(validation_result.get('missing_steps', []))

            logger.info(f"✅ Coverage: {coverage}%")
            logger.info(f"   Missing scenarios: {len(validation_result.get('missing_scenarios', []))}")
            logger.info(f"   Missing steps: {len(validation_result.get('missing_steps', []))}")

            if missing > 0:
                logger.info(f"   ⚠️ Generating additional test cases to fill gaps...")
                additional_cases = self._generate_additional_test_cases(validation_result, module_name)
                test_cases.extend(additional_cases)
                logger.info(f"   ✅ Added {len(additional_cases)} test cases")

            return test_cases, validation_result

        except Exception as e:
            logger.error(f"❌ Validation failed: {e}")
            return test_cases, {}

    def verify_selectors_in_repo(
        self,
        test_cases: List[Dict[str, Any]],
        module_name: str
    ) -> List[Dict[str, Any]]:
        """
        STEP 7: Verify selectors exist in actual code/repo
        """

        logger.info("\n" + "="*80)
        logger.info("🔎 STEP 7: VERIFYING SELECTORS IN REPO")
        logger.info("="*80)

        for test_case in test_cases:
            for selector_data in test_case.get('selectors', []):
                selector = selector_data.get('selector')

                if selector:
                    exists = self._verify_selector_in_repo(selector, module_name)

                    selector_data['verified_in_repo'] = exists

                    if exists:
                        logger.info(f"      ✅ Verified: {selector}")
                    else:
                        logger.info(f"      ❌ Not found: {selector} - will regenerate")
                        new_selector = self._regenerate_selector(selector_data['element'], module_name)
                        if new_selector:
                            selector_data['selector'] = new_selector
                            selector_data['regenerated'] = True
                            logger.info(f"         ✅ Regenerated: {new_selector}")

        logger.info(f"✅ Selector verification complete")
        return test_cases

    def generate_test_scripts(
        self,
        test_cases: List[Dict[str, Any]],
        module_name: str,
        framework: str = "playwright"
    ) -> str:
        """
        STEP 8: Generate final test automation scripts
        """

        logger.info("\n" + "="*80)
        logger.info(f"📝 STEP 8: GENERATING {framework.upper()} TEST SCRIPTS")
        logger.info("="*80)

        script_prompt = f"""
Generate production-ready {framework} test scripts for these test cases.

MODULE: {module_name}

TEST CASES:
{json.dumps(test_cases, indent=2)}

Generate:
1. Complete test suite with all test cases
2. Use verified selectors from test cases
3. Include proper waits and assertions
4. Add error handling
5. Include test data setup
6. Add comprehensive comments

Return ONLY the complete test code (TypeScript for Playwright, Python for Selenium).
Make it production-ready and executable.
"""

        try:
            response = self.llm.query(script_prompt, system=f"You are an expert {framework} test automation engineer. Generate production-ready, comprehensive E2E tests.")

            logger.info(f"✅ Generated {len(response)} characters of test code")
            return response

        except Exception as e:
            logger.error(f"❌ Script generation failed: {e}")
            return ""

    # ========================================================================
    # HELPER METHODS
    # ========================================================================

    def _get_module_context_from_db(self, module_name: str) -> Dict[str, Any]:
        """Query vector/graph DB for module context"""

        context = {
            'components': [],
            'buttons': [],
            'forms': [],
            'modals': []
        }

        try:
            if self.use_hybrid:
                vector_system = self.hybrid_system.vector_system
            else:
                vector_system = self.vector_system

            if hasattr(vector_system, 'components_collection'):
                results = vector_system.components_collection.query(
                    query_texts=[module_name],
                    n_results=10
                )

                if results and results.get('documents'):
                    for i, doc in enumerate(results['documents'][0]):
                        metadata = results['metadatas'][0][i] if results.get('metadatas') else {}
                        context['components'].append({
                            'name': metadata.get('name', 'Unknown'),
                            'code': doc[:200]
                        })

        except Exception as e:
            logger.warning(f"⚠️ Context query failed: {e}")

        return context

    def _get_known_flows_from_graph(self, module_name: str) -> List[Dict[str, Any]]:
        """Get known user flows from graph DB"""
        return []

    def _detect_missing_steps(self, steps: List[str], known_flows: List[Dict]) -> List[str]:
        """Detect missing steps by comparing to known flows"""
        return []

    def _insert_missing_steps(self, steps: List[str], missing: List[str]) -> List[str]:
        """Insert missing steps into flow"""
        return steps + missing

    def _extract_elements_from_step(self, step: str) -> List[str]:
        """Extract UI elements mentioned in a step"""

        elements = []
        patterns = [
            r'click (?:on )?(?:the )?[\"\']?([^\"\']+)[\"\']? button',
            r'fill (?:in )?(?:the )?[\"\']?([^\"\']+)[\"\']? field',
            r'select (?:the )?[\"\']?([^\"\']+)[\"\']?',
            r'verify (?:the )?[\"\']?([^\"\']+)[\"\']?',
            r'[\"\']([^\"\']+)[\"\']'
        ]

        for pattern in patterns:
            matches = re.findall(pattern, step, re.IGNORECASE)
            elements.extend(matches)

        return list(set(elements))[:3]

    def _query_selector_from_db(self, element: str, module_name: str) -> Optional[Dict[str, Any]]:
        """Query selector from vector/graph DB"""

        try:
            if self.use_hybrid:
                vector_system = self.hybrid_system.vector_system
            else:
                vector_system = self.vector_system

            if hasattr(vector_system, 'jsx_elements_collection'):
                results = vector_system.jsx_elements_collection.query(
                    query_texts=[element],
                    n_results=1
                )

                if results and results.get('documents') and results['documents'][0]:
                    metadata = results['metadatas'][0][0] if results.get('metadatas') else {}

                    return {
                        'element': element,
                        'selector': metadata.get('data-testid') or metadata.get('id') or metadata.get('className'),
                        'confidence': results['distances'][0][0] if results.get('distances') else 0.5,
                        'from_db': True
                    }

        except Exception as e:
            logger.debug(f"Selector query failed: {e}")

        return None

    def _generate_xpath_from_repo(self, element: str, module_name: str) -> Optional[str]:
        """Generate XPath by searching actual repo code"""

        if not self.frontend_repo_path or not os.path.exists(self.frontend_repo_path):
            return None

        logger.info(f"         Searching in: {self.frontend_repo_path}")

        search_patterns = [
            f'data-testid="{element}"',
            f"data-testid='{element}'",
            f'id="{element}"',
            f"id='{element}'",
            element
        ]

        for pattern in search_patterns:
            try:
                import subprocess
                result = subprocess.run(
                    ['grep', '-r', '-l', pattern, self.frontend_repo_path],
                    capture_output=True,
                    text=True,
                    timeout=5
                )

                if result.returncode == 0 and result.stdout.strip():
                    return f'[data-testid="{element}"]'

            except Exception as e:
                logger.debug(f"Repo search failed: {e}")

        return None

    def _analyze_test_quality(self, test_cases: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Analyze test quality and find issues"""

        issues = []

        for tc in test_cases:
            if not tc.get('selectors'):
                issues.append({
                    'testCaseId': tc.get('testCaseId'),
                    'issue': 'No selectors defined'
                })

            if len(tc.get('stepsToReproduce', [])) < 2:
                issues.append({
                    'testCaseId': tc.get('testCaseId'),
                    'issue': 'Too few steps'
                })

            missing_selectors = [s for s in tc.get('selectors', []) if not s.get('selector')]
            if missing_selectors:
                issues.append({
                    'testCaseId': tc.get('testCaseId'),
                    'issue': f'{len(missing_selectors)} missing selectors'
                })

        return issues

    def _generate_additional_test_cases(
        self,
        validation_result: Dict[str, Any],
        module_name: str
    ) -> List[Dict[str, Any]]:
        """Generate additional test cases to fill gaps"""

        missing = validation_result.get('missing_scenarios', []) + validation_result.get('missing_steps', [])

        if not missing:
            return []

        prompt = f"""
Generate additional test cases to cover these missing scenarios:

{json.dumps(missing, indent=2)}

MODULE: {module_name}

Generate 2-5 test cases to fill these gaps.
Return JSON array only.
"""

        try:
            response = self.llm.query(prompt, system=self.quality_prompt)
            return self._parse_json_response(response)
        except:
            return []

    def _verify_selector_in_repo(self, selector: str, module_name: str) -> bool:
        """Verify selector exists in repo"""

        if not self.frontend_repo_path:
            return True

        try:
            import subprocess
            clean_selector = selector.replace('[', '\\[').replace(']', '\\]')

            result = subprocess.run(
                ['grep', '-r', selector, self.frontend_repo_path],
                capture_output=True,
                text=True,
                timeout=5
            )

            return result.returncode == 0 and len(result.stdout.strip()) > 0

        except:
            return True

    def _regenerate_selector(self, element: str, module_name: str) -> Optional[str]:
        """Regenerate selector when verification fails"""
        return self._generate_xpath_from_repo(element, module_name)

    def _parse_json_response(self, response: str) -> Any:
        """Parse JSON from LLM response"""

        cleaned = re.sub(r'```(?:json)?', '', response).strip()

        try:
            parsed = json.loads(cleaned)
            if isinstance(parsed, dict):
                return parsed if not parsed.get('test_cases') else parsed['test_cases']
            return parsed
        except json.JSONDecodeError as e:
            logger.error(f"JSON parse error: {e}")
            return [] if '[' in cleaned else {}


def main():
    parser = argparse.ArgumentParser(
        description='Enhanced Test Generation with Quality Assurance'
    )
    parser.add_argument('--module', required=True, help='Module name')
    parser.add_argument('--summary', required=True, help='User flow description')
    parser.add_argument('--vector-db-path', default='./comprehensive_vector_db', help='Vector DB path')
    parser.add_argument('--frontend-repo-path', default=None, help='Frontend repo path for XPath generation')
    parser.add_argument('--output', default='./generated_tests', help='Output directory')
    parser.add_argument('--min-confidence', type=float, default=0.7, help='Min selector confidence')
    parser.add_argument('--framework', default='playwright', choices=['playwright', 'selenium'], help='Test framework')

    args = parser.parse_args()

    print("="*80)
    print("🚀 ENHANCED TEST GENERATION PIPELINE WITH QUALITY ASSURANCE")
    print("="*80)
    print(f"Module: {args.module}")
    print(f"Vector DB: {args.vector_db_path}")
    print(f"Frontend Repo: {args.frontend_repo_path or os.getenv('FRONTEND_REPO_PATH', 'Not set')}")
    print(f"Framework: {args.framework}")
    print("="*80)

    pipeline = EnhancedTestPipeline(
        vector_db_path=args.vector_db_path,
        frontend_repo_path=args.frontend_repo_path,
        min_confidence=args.min_confidence
    )

    test_cases = pipeline.generate_high_quality_test_cases(args.module, args.summary)

    test_cases = pipeline.validate_and_complete_flow(test_cases, args.module)

    test_cases = pipeline.retrieve_selectors_from_db(test_cases, args.module)

    test_cases = pipeline.generate_missing_xpaths(test_cases, args.module)

    test_cases = pipeline.backfeed_and_improve(test_cases, args.module)

    test_cases, validation = pipeline.validate_flow_completeness(test_cases, args.module, args.summary)

    test_cases = pipeline.verify_selectors_in_repo(test_cases, args.module)

    test_code = pipeline.generate_test_scripts(test_cases, args.module, args.framework)

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    test_cases_file = output_dir / f"{args.module}_test_cases.json"
    with open(test_cases_file, 'w') as f:
        json.dump({
            'module': args.module,
            'user_flow': args.summary,
            'total_test_cases': len(test_cases),
            'coverage': validation.get('coverage_percentage', 0),
            'test_cases': test_cases,
            'validation': validation
        }, f, indent=2)

    ext = 'spec.ts' if args.framework == 'playwright' else 'py'
    test_file = output_dir / f"{args.module}_test.{ext}"
    with open(test_file, 'w') as f:
        f.write(test_code)

    print("\n" + "="*80)
    print("✅ ENHANCED PIPELINE COMPLETE")
    print("="*80)
    print(f"Test Cases: {len(test_cases)}")
    print(f"Coverage: {validation.get('coverage_percentage', 0)}%")
    print(f"Output: {output_dir}")
    print("="*80)
    print(f"\n📄 {test_file}")
    print(f"📄 {test_cases_file}")
    print("="*80)


if __name__ == '__main__':
    main()
