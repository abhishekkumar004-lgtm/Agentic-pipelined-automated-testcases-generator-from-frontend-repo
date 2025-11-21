"""
Agent 3: Testcase Enhancer
Validates and enhances test cases using repository structure
Implements self-loop for iterative improvement
"""

from typing import Dict, Any, List
import json
import re
from ..core.base_agent import BaseAgent
from ..core.llm_client import LLMClient


class TestcaseEnhancer(BaseAgent):
    """
    Agent 3: Validates and enhances test cases with repository context
    Implements self-loop for 2 iterations of improvement
    """

    def __init__(self, config):
        super().__init__(config, "Agent3_TestcaseEnhancer")
        self.llm = LLMClient(config)
        self.max_iterations = config.AGENT3_SELF_LOOP_ITERATIONS

        # Initialize Domain Expert if enabled
        self.domain_expert = None
        if config.ENABLE_DOMAIN_EXPERT:
            try:
                from .domain_expert_agent import DomainExpertAgent
                self.domain_expert = DomainExpertAgent(config)
                self.logger.info("🧠 Domain Expert enabled for Agent 3")
            except Exception as e:
                self.logger.warning(f"⚠️  Could not load Domain Expert: {e}")

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enhance test cases with repository context

        Args:
            input_data: {
                'module': str,
                'testcases': List[Dict],
                'repo_structure': Dict  # Output from RepoStructureAnalyzer
            }

        Returns:
            {
                'module': str,
                'enhanced_testcases': List[Dict],
                'iterations': List[Dict]  # History of each iteration
            }
        """
        module = input_data.get('module', '')
        testcases = input_data.get('testcases', [])
        repo_structure = input_data.get('repo_structure', {})

        self.logger.info(f"🚀 Starting testcase enhancement for module: {module}")
        print(f"\n{'='*80}")
        print(f"AGENT 3: TESTCASE ENHANCER (with Self-Loop)")
        print(f"{'='*80}")
        print(f"📋 Module: {module}")
        print(f"🔢 Testcases to enhance: {len(testcases)}")
        print(f"🔄 Max iterations: {self.max_iterations}")
        print(f"{'─'*80}\n", flush=True)

        current_testcases = testcases
        iteration_history = []

        # Self-loop for iterative improvement
        for iteration in range(1, self.max_iterations + 1):
            print(f"{'='*80}")
            print(f"ITERATION {iteration}/{self.max_iterations}")
            print(f"{'='*80}\n", flush=True)

            enhanced = self._enhance_iteration(
                module=module,
                testcases=current_testcases,
                repo_structure=repo_structure,
                iteration=iteration,
                previous_feedback=iteration_history[-1].get('feedback', '') if iteration_history else ''
            )

            iteration_history.append({
                'iteration': iteration,
                'testcases': enhanced['testcases'],
                'feedback': enhanced.get('feedback', ''),
                'improvements_made': enhanced.get('improvements_made', [])
            })

            current_testcases = enhanced['testcases']

            # Display iteration results
            print(f"\n✅ Iteration {iteration} Complete")
            print(f"   Improvements: {len(enhanced.get('improvements_made', []))}")
            if enhanced.get('improvements_made'):
                for imp in enhanced.get('improvements_made', [])[:3]:
                    print(f"   • {imp}")
            print(f"{'─'*80}\n", flush=True)

        # 🧠 CONSULT DOMAIN EXPERT for completeness check (if enabled)
        if self.domain_expert and self.config.DOMAIN_EXPERT_CONSULTATION_LEVEL in ['medium', 'high']:
            print(f"\n🧠 Consulting Domain Expert for completeness check...", flush=True)
            completeness_result = self._check_completeness_with_domain_expert(
                module, current_testcases
            )

            if completeness_result.get('completeness_score', 100) < 90:
                print(f"⚠️  Completeness Score: {completeness_result.get('completeness_score', 0)}/100", flush=True)
                print(f"📊 Coverage Analysis:", flush=True)
                coverage = completeness_result.get('coverage_analysis', {})
                print(f"   • Happy Path: {'✓' if coverage.get('happy_path') else '✗'}", flush=True)
                print(f"   • Error Cases: {'✓' if coverage.get('error_cases') else '✗'}", flush=True)
                print(f"   • Edge Cases: {'✓' if coverage.get('edge_cases') else '✗'}", flush=True)

                if completeness_result.get('missing_scenarios'):
                    print(f"\n💡 Missing Scenarios (consider adding):", flush=True)
                    for scenario in completeness_result.get('missing_scenarios', [])[:3]:
                        print(f"   • {scenario}", flush=True)
            else:
                print(f"✅ Completeness Score: {completeness_result.get('completeness_score', 100)}/100", flush=True)

        # Final result
        result = {
            'module': module,
            'enhanced_testcases': current_testcases,
            'iterations': iteration_history,
            'total_iterations': self.max_iterations
        }

        if self.domain_expert:
            result['domain_expert_completeness'] = completeness_result

        # Display final summary
        print(f"\n{'='*80}")
        print(f"ENHANCEMENT COMPLETE")
        print(f"{'='*80}")
        print(f"✅ Enhanced {len(current_testcases)} test cases")
        print(f"🔄 Completed {self.max_iterations} iterations")
        print(f"\n📋 Final Test Cases:")
        for i, tc in enumerate(current_testcases, 1):
            print(f"\n{i}. {tc['testcase_name']} ({tc['testcase_id']})")
            print(f"   Priority: {tc['priority']}")
            print(f"   Enhanced: {tc.get('enhanced', False)}")
        print(f"{'─'*80}\n", flush=True)

        # Save output
        self.save_output(result, f"agent3_enhanced_{module.lower()}.json")

        self.logger.info(f"✅ Enhancement completed with {self.max_iterations} iterations")
        return result

    def _enhance_iteration(
        self,
        module: str,
        testcases: List[Dict],
        repo_structure: Dict,
        iteration: int,
        previous_feedback: str
    ) -> Dict[str, Any]:
        """
        Perform one iteration of enhancement

        Args:
            module: Module name
            testcases: Current testcases
            repo_structure: Repository structure
            iteration: Current iteration number
            previous_feedback: Feedback from previous iteration

        Returns:
            Enhanced testcases with feedback
        """
        print(f"⚙️  Analyzing and enhancing test cases...", flush=True)

        # Build prompt
        prompt = self._build_enhancement_prompt(
            module=module,
            testcases=testcases,
            repo_structure=repo_structure,
            iteration=iteration,
            previous_feedback=previous_feedback
        )

        # Call AI
        try:
            response_text = self.llm.create_message(
                messages=[{"role": "user", "content": prompt}],
                system=self._get_system_prompt()
            ).strip()

            # Parse enhanced testcases
            enhanced_data = self._parse_enhanced_response(response_text, testcases)

            return enhanced_data

        except Exception as e:
            self.logger.error(f"❌ Enhancement iteration {iteration} failed: {e}")
            print(f"\n❌ Error in iteration {iteration}: {e}\n", flush=True)

            # Return original testcases on error
            return {
                'testcases': testcases,
                'feedback': str(e),
                'improvements_made': []
            }

    def _get_system_prompt(self) -> str:
        """Get system prompt for the AI"""
        return f"""You are an expert QA test case enhancer working on the {self.config.APP_NAME}.

Application URL: {self.config.APP_DASHBOARD_URL}
Application Description: {self.config.APP_DESCRIPTION}

CRITICAL: You are enhancing test cases for a REAL production application.
- Reference the dashboard at {self.config.APP_DASHBOARD_URL} to verify features exist
- Only enhance test cases based on what actually exists in the repository and application
- Don't add hallucinated features, workflows, or UI elements
- Keep enhancements practical, realistic, and executable

Your job is to validate and enhance test cases using repository structure and module information.

For each test case, you should:
1. Validate that it aligns with the module's actual structure and components
2. Add specific details based on repository context (file paths, component names, data attributes)
3. Ensure test steps are technically accurate and executable
4. Add or refine validations based on what actually exists in the code
5. Identify and fix any inconsistencies or missing information
6. Enhance descriptions with specific technical details
7. REMOVE or FLAG any steps that reference non-existent features

On subsequent iterations:
- Review previous feedback
- Make incremental improvements
- Add more specific details
- Refine steps for better clarity
- Ensure all edge cases are covered
- Verify all enhancements are grounded in reality

Output format:
{{
  "testcases": [
    {{
      "testcase_id": "TC001",
      "testcase_name": "Enhanced name",
      "description": "Enhanced description with specific details",
      "priority": "High/Medium/Low",
      "test_flow": "Enhanced detailed flow with specific selectors, paths, validations",
      "enhanced": true,
      "repository_context": {{
        "related_components": ["component paths"],
        "data_attributes": ["data-testid values"],
        "file_paths": ["relevant file paths"]
      }}
    }}
  ],
  "improvements_made": ["List of improvements made in this iteration"],
  "feedback": "Feedback for next iteration"
}}"""

    def _build_enhancement_prompt(
        self,
        module: str,
        testcases: List[Dict],
        repo_structure: Dict,
        iteration: int,
        previous_feedback: str
    ) -> str:
        """Build prompt for enhancement"""

        # Extract module-specific info
        module_info = repo_structure.get('modules', {}).get(module, {})
        global_components = repo_structure.get('global_components', [])

        prompt = f"""Application: {self.config.APP_NAME}
Dashboard URL: {self.config.APP_DASHBOARD_URL}
Module: {module}
Iteration: {iteration}

IMPORTANT: Ensure all enhancements are based on REAL features from {self.config.APP_DASHBOARD_URL}

Repository Structure for {module}:
"""

        if module_info:
            prompt += f"""
- Path: {module_info.get('path', 'N/A')}
- Components: {len(module_info.get('components', []))}
- Available Data Attributes: {', '.join(module_info.get('data_attributes', [])[:20])}
"""
            if module_info.get('components'):
                prompt += f"\nKey Components:\n"
                for comp in module_info.get('components', [])[:10]:
                    prompt += f"  - {comp}\n"

        prompt += f"""
Global Components Available:
{', '.join(global_components[:15])}

Test Cases to Enhance:
{json.dumps(testcases, indent=2)}
"""

        if previous_feedback:
            prompt += f"""
Previous Iteration Feedback:
{previous_feedback}
"""

        prompt += f"""
CRITICAL ENHANCEMENT GUIDELINES:
1. Reference {self.config.APP_DASHBOARD_URL} to verify features exist
2. Only add details for components that are actually in the repository
3. Remove or flag test steps that reference non-existent features
4. Keep all enhancements realistic and executable

Please enhance these test cases by:
1. Adding specific repository context (component paths, data attributes) - ONLY if they exist
2. Making test steps more technically accurate - based on real code
3. Adding specific validation points based on actual code structure
4. Ensuring consistency with the module's architecture
5. Refining descriptions and flows for clarity
6. Removing hallucinated features or impossible workflows

Return the enhanced test cases in the specified JSON format."""

        return prompt

    def _parse_enhanced_response(self, response_text: str, original_testcases: List[Dict]) -> Dict[str, Any]:
        """
        Parse enhanced testcases from AI response

        Args:
            response_text: Raw AI response
            original_testcases: Original testcases (fallback)

        Returns:
            Enhanced testcases data
        """
        try:
            # Try to extract JSON from the response
            json_match = re.search(r'\{[\s\S]*\}', response_text)
            if json_match:
                json_str = json_match.group(0)
                enhanced_data = json.loads(json_str)

                # Validate structure
                if 'testcases' not in enhanced_data:
                    raise ValueError("No testcases in response")

                # Ensure all testcases have required fields
                for tc in enhanced_data['testcases']:
                    tc.setdefault('enhanced', True)
                    tc.setdefault('repository_context', {})

                return {
                    'testcases': enhanced_data['testcases'],
                    'improvements_made': enhanced_data.get('improvements_made', []),
                    'feedback': enhanced_data.get('feedback', '')
                }
            else:
                # Try direct JSON parse
                enhanced_data = json.loads(response_text)
                return {
                    'testcases': enhanced_data.get('testcases', original_testcases),
                    'improvements_made': enhanced_data.get('improvements_made', []),
                    'feedback': enhanced_data.get('feedback', '')
                }

        except Exception as e:
            self.logger.warning(f"Failed to parse enhanced response: {e}")

            # Return original testcases with enhancement flag
            return {
                'testcases': [
                    {**tc, 'enhanced': False} for tc in original_testcases
                ],
                'improvements_made': [],
                'feedback': f'Parsing failed: {str(e)}'
            }

    def _check_completeness_with_domain_expert(self, module: str, testcases: List[Dict]) -> Dict[str, Any]:
        """
        Consult Domain Expert to check test completeness

        Args:
            module: Module name
            testcases: List of enhanced testcases

        Returns:
            Completeness analysis from Domain Expert
        """
        try:
            completeness = self.domain_expert.execute({
                'query_type': 'check_completeness',
                'module': module,
                'test_scenario': f'{module} Module Testing',
                'test_cases': testcases
            })

            self.logger.info(f"🧠 Domain Expert completeness score: {completeness.get('completeness_score', 0)}/100")
            return completeness

        except Exception as e:
            self.logger.warning(f"⚠️  Domain Expert completeness check failed: {e}")
            return {
                'completeness_score': 100,
                'coverage_analysis': {},
                'missing_scenarios': [],
                'recommended_additions': []
            }
