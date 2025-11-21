"""
Agent 1: Prompt Elaborator
Takes a brief testcase summary and elaborates it into detailed test scenario
"""

from typing import Dict, Any
import sys
import json
from ..core.base_agent import BaseAgent
from ..core.llm_client import LLMClient


class PromptElaborator(BaseAgent):
    """
    Agent 1: Elaborates brief test summaries into detailed test scenarios
    """

    def __init__(self, config):
        super().__init__(config, "Agent1_PromptElaborator")
        self.llm = LLMClient(config)

        # Initialize Domain Expert if enabled
        self.domain_expert = None
        if config.ENABLE_DOMAIN_EXPERT:
            try:
                from .domain_expert_agent import DomainExpertAgent
                self.domain_expert = DomainExpertAgent(config)
                self.logger.info("🧠 Domain Expert enabled for Agent 1")
            except Exception as e:
                self.logger.warning(f"⚠️  Could not load Domain Expert: {e}")

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Elaborate the test case summary

        Args:
            input_data: {
                'module': str,  # Module name (e.g., 'UserManagement')
                'summary': str  # Brief test summary (e.g., 'login click create check')
            }

        Returns:
            {
                'module': str,
                'original_summary': str,
                'elaborated_scenario': str
            }
        """
        module = input_data.get('module', '')
        summary = input_data.get('summary', '')

        self.logger.info(f"🚀 Starting elaboration for module: {module}")
        print(f"\n{'='*80}")
        print(f"AGENT 1: PROMPT ELABORATOR")
        print(f"{'='*80}")
        print(f"📋 Module: {module}")
        print(f"📝 Summary: {summary}")
        print(f"\n⚙️  Elaborating test scenario...", flush=True)

        # Build prompt
        prompt = self._build_prompt(module, summary)

        # Call AI
        try:
            elaborated_scenario = self.llm.create_message(
                messages=[{"role": "user", "content": prompt}],
                system=self._get_system_prompt()
            ).strip()

            # Display output
            print(f"\n✅ Elaboration Complete!")
            print(f"\n{'─'*80}")
            print("ELABORATED SCENARIO:")
            print(f"{'─'*80}")
            print(elaborated_scenario)
            print(f"{'─'*80}\n", flush=True)

            result = {
                'module': module,
                'original_summary': summary,
                'elaborated_scenario': elaborated_scenario
            }

            # 🧠 CONSULT DOMAIN EXPERT for flow validation (if enabled)
            if self.domain_expert and self.config.DOMAIN_EXPERT_CONSULTATION_LEVEL in ['medium', 'high']:
                print(f"\n🧠 Consulting Domain Expert for flow validation...", flush=True)
                validation_result = self._validate_with_domain_expert(module, elaborated_scenario)
                result['domain_expert_validation'] = validation_result

                if not validation_result.get('is_valid', True):
                    print(f"⚠️  Domain Expert found issues:", flush=True)
                    for issue in validation_result.get('issues', []):
                        print(f"   • {issue.get('issue', 'Unknown issue')}", flush=True)

                if validation_result.get('recommendations'):
                    print(f"\n💡 Domain Expert Recommendations:", flush=True)
                    for rec in validation_result.get('recommendations', [])[:3]:
                        print(f"   • {rec}", flush=True)

            # Save output
            self.save_output(result, f"agent1_elaborated_{module.lower()}.json")

            self.logger.info("✅ Elaboration completed successfully")
            return result

        except Exception as e:
            self.logger.error(f"❌ Elaboration failed: {e}")
            print(f"\n❌ Error: {e}\n", flush=True)
            raise

    def _get_system_prompt(self) -> str:
        """Get system prompt for the AI"""
        return f"""You are an expert QA test scenario writer working on the {self.config.APP_NAME}.

Application URL: {self.config.APP_DASHBOARD_URL}
Application Description: {self.config.APP_DESCRIPTION}
Frontend Repository: {self.config.FRONTEND_REPO_PATH}

IMPORTANT: You are testing a REAL application with an actual codebase. Only create test scenarios for features that actually exist.
To verify what's possible:
1. The application is built using ReScript and located at {self.config.FRONTEND_REPO_PATH}
2. Check the dashboard at {self.config.APP_DASHBOARD_URL}
3. Only suggest actions that are realistic for a {self.config.APP_DESCRIPTION}
4. Base your scenarios on actual UI patterns (navigation, forms, buttons, filters, etc.)

Your elaborated scenarios should:
1. Expand the brief keywords into full, clear test steps (based on real features)
2. Include expected behaviors and validations (that actually exist)
3. Cover edge cases and error scenarios where applicable
4. Use clear, professional language
5. Be structured and easy to understand
6. Include realistic pre-conditions and post-conditions
7. Specify what should be tested and verified

Format your response as a detailed test scenario description, not as numbered steps yet (that comes later).
Be thorough but concise. DO NOT hallucinate features that don't exist. Keep scenarios grounded in reality."""

    def _build_prompt(self, module: str, summary: str) -> str:
        """
        Build the prompt for elaboration

        Args:
            module: Module name
            summary: Test summary

        Returns:
            Formatted prompt
        """
        return f"""Application: {self.config.APP_NAME}
Dashboard URL: {self.config.APP_DASHBOARD_URL}
Frontend Repository: {self.config.FRONTEND_REPO_PATH}
Module: {module}
Brief Test Summary: {summary}

IMPORTANT GUIDELINES:
1. The frontend code is a ReScript application located at: {self.config.FRONTEND_REPO_PATH}
2. You can explore the dashboard at {self.config.APP_DASHBOARD_URL} to understand what features exist
3. Only create test scenarios for features and UI elements that actually exist in the application
4. Use realistic navigation paths based on standard dashboard patterns
5. Don't invent features or assume complex workflows without evidence
6. Keep test scenarios practical and implementable

Please elaborate this brief test summary into a detailed test scenario. Explain:
- What the test is trying to accomplish (based on real features)
- What user actions should be performed (that are actually possible)
- What should be verified at each step (real validations)
- Any important edge cases or validations (that make sense for this application)

Provide a comprehensive test scenario description that a test engineer can use to understand the complete test flow."""

    def _validate_with_domain_expert(self, module: str, elaborated_scenario: str) -> Dict[str, Any]:
        """
        Consult Domain Expert to validate the elaborated scenario

        Args:
            module: Module name
            elaborated_scenario: The elaborated test scenario

        Returns:
            Validation result from Domain Expert
        """
        try:
            # Extract test steps from elaborated scenario for validation
            # For now, we'll pass the scenario text and let the expert analyze it
            test_steps = self._extract_steps_from_scenario(elaborated_scenario)

            validation = self.domain_expert.execute({
                'query_type': 'validate_flow',
                'module': module,
                'test_steps': test_steps
            })

            self.logger.info(f"🧠 Domain Expert validation: {validation.get('is_valid', 'unknown')}")
            return validation

        except Exception as e:
            self.logger.warning(f"⚠️  Domain Expert validation failed: {e}")
            return {'is_valid': True, 'confidence': 'unknown', 'issues': [], 'recommendations': []}

    def _extract_steps_from_scenario(self, scenario: str) -> list:
        """
        Extract high-level steps from the elaborated scenario

        Args:
            scenario: Elaborated test scenario text

        Returns:
            List of test step dictionaries
        """
        # Simple extraction - split by newlines and number key phrases
        lines = [line.strip() for line in scenario.split('\n') if line.strip()]

        steps = []
        step_num = 1
        for line in lines:
            # Look for action-oriented phrases
            action_keywords = ['login', 'navigate', 'click', 'enter', 'fill', 'select',
                             'verify', 'check', 'validate', 'create', 'update', 'delete',
                             'open', 'close', 'submit', 'cancel', 'search', 'filter']

            lower_line = line.lower()
            if any(keyword in lower_line for keyword in action_keywords):
                steps.append({
                    'step': step_num,
                    'action': line[:200]  # Limit length
                })
                step_num += 1

        # If no steps extracted, create a general step
        if not steps:
            steps = [{'step': 1, 'action': scenario[:200]}]

        return steps
