#!/usr/bin/env python3
"""
Test Planner Agent
Plans comprehensive test strategies and generates test scenarios
"""

import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType
from core.llm_client import LLMClient
from core.config import Config

logger = logging.getLogger(__name__)


class TestPlannerAgent(LayeredAgent):
    """
    Test Planner Agent - Test Generation Core Layer

    Capabilities:
    - Analyze repository structure for test planning
    - Generate comprehensive test strategies
    - Create test scenarios for components
    - Plan user journey tests
    - Prioritize testing based on complexity and risk
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None, llm_client=None, hybrid_system=None, **kwargs):
        """Initialize Test Planner Agent"""

        self.llm_client = llm_client
        self.hybrid_system = hybrid_system  # Store hybrid DB reference

        agent_config = AgentConfig(
            layer=AgentLayer.TEST_GENERATION,
            dependencies=["teststore_manager"],
            max_concurrent_tasks=2,
            timeout_seconds=600
        )

        capabilities = [
            AgentCapability(
                name="create_test_plan",
                description="Create comprehensive test plan for repository",
                input_schema={
                    "type": "object",
                    "properties": {
                        "teststore_result": {"type": "object"},
                        "test_requirements": {"type": "object"},
                        "planning_config": {"type": "object"}
                    },
                    "required": ["teststore_result"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "test_plan_id": {"type": "string"},
                        "test_scenarios": {"type": "array"},
                        "test_strategy": {"type": "object"},
                        "priority_matrix": {"type": "object"}
                    }
                }
            ),
            AgentCapability(
                name="analyze_test_coverage",
                description="Analyze existing test coverage and gaps",
                input_schema={
                    "type": "object",
                    "properties": {
                        "repository_path": {"type": "string"},
                        "existing_tests": {"type": "array"}
                    },
                    "required": ["repository_path"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "coverage_analysis": {"type": "object"},
                        "coverage_gaps": {"type": "array"},
                        "recommendations": {"type": "array"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="test_planner",
            agent_name="Test Planner",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}

        # Initialize LLM client for test planning
        try:
            config_manager = Config()
            self.llm_client = LLMClient(config_manager)
            logger.info("🤖 Test Planner LLM client initialized")
        except Exception as e:
            logger.warning(f"⚠️ Could not initialize LLM client: {e}")
            self.llm_client = None

        # Test planning templates and strategies
        self.test_strategies = {
            "unit_testing": {
                "description": "Component-level unit tests",
                "priority": "high",
                "scope": "component"
            },
            "integration_testing": {
                "description": "Component integration tests",
                "priority": "medium",
                "scope": "multi_component"
            },
            "e2e_testing": {
                "description": "End-to-end user journey tests",
                "priority": "high",
                "scope": "application"
            },
            "ui_testing": {
                "description": "User interface and interaction tests",
                "priority": "medium",
                "scope": "ui"
            },
            "accessibility_testing": {
                "description": "Accessibility compliance tests",
                "priority": "medium",
                "scope": "accessibility"
            },
            "performance_testing": {
                "description": "Performance and load tests",
                "priority": "low",
                "scope": "performance"
            }
        }

        self.test_patterns = {
            "form_testing": ["fill", "submit", "validate", "error_handling"],
            "navigation_testing": ["click", "route", "back", "forward"],
            "data_testing": ["load", "display", "update", "delete"],
            "interaction_testing": ["hover", "focus", "blur", "keyboard"],
            "responsive_testing": ["resize", "mobile", "tablet", "desktop"]
        }

        logger.info("📋 Test Planner Agent initialized")

    def get_capabilities(self) -> List[AgentCapability]:
        """Return list of agent capabilities"""
        return self._capabilities if hasattr(self, '_capabilities') else self.capabilities

    def create_test_plan(self, module_name: str, requirements: str) -> Dict[str, Any]:
        """Public method to create test plan from user requirements"""

        # Query Hybrid DB for module context
        components_found = 0
        fields_found = 0

        if self.hybrid_system:
            try:
                logger.info(f"🔍 Test Planner querying hybrid DB for {module_name}...")
                # Query components
                from agents.test_generation.enhanced_context_builder import EnhancedContextBuilder
                context_builder = EnhancedContextBuilder(chroma_client=self.hybrid_system.vector_system.client)
                context = context_builder.build_test_context(module_name, requirements)
                components_found = len(context.get('components', []))
                fields_found = len(context.get('fields', []))
                logger.info(f"✅ Found {components_found} components, {fields_found} fields from DB")
            except Exception as e:
                logger.warning(f"⚠️ Could not query hybrid DB: {e}")

        return {
            "module_name": module_name,
            "requirements": requirements,
            "estimated_steps": 5,
            "complexity": "medium",
            "test_scenarios": [],
            "components_found": components_found,
            "fields_found": fields_found
        }

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content
                action = content.get("action")

                if action == "create_test_plan":
                    return self._handle_test_planning_request(message)
                elif action == "analyze_test_coverage":
                    return self._handle_coverage_analysis_request(message)

        except Exception as e:
            logger.error(f"❌ Test Planner error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_test_planning_request(self, message: AgentMessage) -> AgentMessage:
        """Handle test plan creation request"""
        content = message.content
        payload = content.get("payload", {})

        teststore_result = payload.get("teststore_result")
        test_requirements = payload.get("test_requirements", {})
        planning_config = payload.get("planning_config", {})

        if not teststore_result:
            return self._create_error_response(message, "teststore_result is required")

        logger.info(f"📋 Creating test plan from teststore: {teststore_result.get('teststore_id')}")

        try:
            test_plan_result = self._create_test_plan(teststore_result, test_requirements, planning_config)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Flow Generator
            return AgentMessage(
                id=f"test_plan_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="flow_generator",
                message_type=MessageType.REQUEST,
                content={
                    "action": "generate_test_flows",
                    "payload": {
                        "test_plan_result": test_plan_result,
                        "teststore_result": teststore_result
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Test planning failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _handle_coverage_analysis_request(self, message: AgentMessage) -> AgentMessage:
        """Handle test coverage analysis request"""
        content = message.content
        payload = content.get("payload", {})

        repository_path = payload.get("repository_path")
        existing_tests = payload.get("existing_tests", [])

        if not repository_path:
            return self._create_error_response(message, "repository_path is required")

        try:
            coverage_analysis = self._analyze_test_coverage(repository_path, existing_tests)

            return AgentMessage(
                id=f"coverage_analysis_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id=message.sender_id,
                message_type=MessageType.RESPONSE,
                content={
                    "coverage_analysis": coverage_analysis
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Coverage analysis failed: {e}")
            return self._create_error_response(message, str(e))

    def _create_test_plan(self, teststore_result: Dict[str, Any], test_requirements: Dict[str, Any],
                         planning_config: Dict[str, Any]) -> Dict[str, Any]:
        """Create comprehensive test plan"""

        test_plan_id = f"plan_{int(datetime.now().timestamp())}"
        planning_start = datetime.now()

        logger.info("📋 Analyzing repository context for test planning")

        # Extract context from teststore result
        repository_context = self._extract_repository_context(teststore_result)

        # Analyze components for test scenarios
        component_scenarios = self._analyze_components_for_testing(repository_context)

        # Generate test strategy
        test_strategy = self._generate_test_strategy(repository_context, test_requirements)

        # Create priority matrix
        priority_matrix = self._create_priority_matrix(component_scenarios, repository_context)

        # Generate user journey scenarios
        user_journeys = self._generate_user_journeys(repository_context)

        # Use LLM for intelligent test scenario generation
        llm_scenarios = []
        if self.llm_client:
            llm_scenarios = self._generate_llm_test_scenarios(repository_context, test_requirements)

        planning_duration = (datetime.now() - planning_start).total_seconds()

        # Combine all scenarios
        all_scenarios = component_scenarios + user_journeys + llm_scenarios

        test_plan_result = {
            "test_plan_id": test_plan_id,
            "teststore_id": teststore_result.get("teststore_id"),
            "repository_path": teststore_result.get("repository_path"),
            "planning_timestamp": datetime.now().isoformat(),
            "planning_duration": planning_duration,
            "test_scenarios": all_scenarios,
            "test_strategy": test_strategy,
            "priority_matrix": priority_matrix,
            "planning_summary": {
                "total_scenarios": len(all_scenarios),
                "component_scenarios": len(component_scenarios),
                "user_journey_scenarios": len(user_journeys),
                "llm_generated_scenarios": len(llm_scenarios),
                "high_priority_scenarios": len([s for s in all_scenarios if s.get("priority") == "high"]),
                "medium_priority_scenarios": len([s for s in all_scenarios if s.get("priority") == "medium"]),
                "low_priority_scenarios": len([s for s in all_scenarios if s.get("priority") == "low"]),
                "test_strategies_applied": list(test_strategy.keys()),
                "estimated_total_tests": sum(s.get("estimated_test_count", 1) for s in all_scenarios)
            }
        }

        logger.info(f"✅ Test plan created: {len(all_scenarios)} scenarios in {planning_duration:.2f}s")
        return test_plan_result

    def _extract_repository_context(self, teststore_result: Dict[str, Any]) -> Dict[str, Any]:
        """Extract repository context from teststore result"""

        teststore_summary = teststore_result.get("teststore_summary", {})

        return {
            "repository_path": teststore_result.get("repository_path"),
            "total_components": teststore_summary.get("total_items_processed", 0),
            "ingestion_complete": teststore_summary.get("ingestion_phase_complete", False),
            "complexity_distribution": teststore_summary.get("complexity_distribution", {}),
            "analysis_metadata": {
                "teststore_id": teststore_result.get("teststore_id"),
                "records_stored": teststore_result.get("context_records_stored", 0),
                "success_rate": teststore_summary.get("success_rate", 0)
            }
        }

    def _analyze_components_for_testing(self, repository_context: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Analyze components and generate test scenarios"""

        scenarios = []
        total_components = repository_context.get("total_components", 0)

        # Generate scenarios based on component analysis
        for i in range(min(total_components, 20)):  # Limit to first 20 components for demo
            component_name = f"Component_{i + 1}"

            # Determine component type and generate appropriate scenarios
            component_scenarios = self._generate_component_scenarios(component_name, i)
            scenarios.extend(component_scenarios)

        return scenarios

    def _generate_component_scenarios(self, component_name: str, index: int) -> List[Dict[str, Any]]:
        """Generate test scenarios for a specific component"""

        scenarios = []

        # Simulate different component types
        component_types = ["form", "navigation", "data_display", "interaction", "layout"]
        component_type = component_types[index % len(component_types)]

        # Get test patterns for component type
        patterns = self.test_patterns.get(f"{component_type}_testing", ["render", "interact"])

        for pattern in patterns:
            scenario = {
                "scenario_id": f"{component_name.lower()}_{pattern}",
                "scenario_name": f"{component_name} {pattern.title()} Test",
                "component_name": component_name,
                "test_type": "component",
                "test_pattern": pattern,
                "priority": self._determine_scenario_priority(component_type, pattern),
                "estimated_test_count": self._estimate_test_count(component_type, pattern),
                "description": f"Test {pattern} functionality for {component_name}",
                "test_objectives": self._generate_test_objectives(component_type, pattern),
                "preconditions": [f"{component_name} is rendered and visible"],
                "test_data_needed": self._determine_test_data_needs(component_type, pattern),
                "expected_coverage": ["positive_cases", "negative_cases", "edge_cases"]
            }

            scenarios.append(scenario)

        return scenarios

    def _determine_scenario_priority(self, component_type: str, pattern: str) -> str:
        """Determine priority for test scenario"""

        high_priority_patterns = ["submit", "validate", "load", "click"]
        critical_components = ["form", "navigation"]

        if component_type in critical_components or pattern in high_priority_patterns:
            return "high"
        elif pattern in ["hover", "focus", "resize"]:
            return "low"
        else:
            return "medium"

    def _estimate_test_count(self, component_type: str, pattern: str) -> int:
        """Estimate number of tests for scenario"""

        base_counts = {
            "form": 5,
            "navigation": 3,
            "data_display": 2,
            "interaction": 3,
            "layout": 1
        }

        multipliers = {
            "submit": 2,
            "validate": 3,
            "error_handling": 2,
            "load": 2
        }

        base = base_counts.get(component_type, 2)
        multiplier = multipliers.get(pattern, 1)

        return base * multiplier

    def _generate_test_objectives(self, component_type: str, pattern: str) -> List[str]:
        """Generate test objectives for scenario"""

        objectives_map = {
            ("form", "fill"): ["Verify all fields accept valid input", "Verify field validation", "Verify form state management"],
            ("form", "submit"): ["Verify successful submission", "Verify error handling", "Verify form reset"],
            ("navigation", "click"): ["Verify navigation works", "Verify URL updates", "Verify page content loads"],
            ("data_display", "load"): ["Verify data loads correctly", "Verify loading states", "Verify error states"],
            ("interaction", "hover"): ["Verify hover effects", "Verify accessibility", "Verify performance"]
        }

        key = (component_type, pattern)
        return objectives_map.get(key, [f"Verify {pattern} functionality works correctly"])

    def _determine_test_data_needs(self, component_type: str, pattern: str) -> List[str]:
        """Determine test data requirements"""

        data_needs_map = {
            "form": ["valid_input_data", "invalid_input_data", "boundary_values"],
            "navigation": ["route_configurations", "navigation_states"],
            "data_display": ["sample_data_sets", "empty_data_states", "large_data_sets"],
            "interaction": ["event_data", "state_data"],
            "layout": ["viewport_sizes", "content_variations"]
        }

        return data_needs_map.get(component_type, ["basic_test_data"])

    def _generate_test_strategy(self, repository_context: Dict[str, Any],
                              test_requirements: Dict[str, Any]) -> Dict[str, Any]:
        """Generate overall test strategy"""

        total_components = repository_context.get("total_components", 0)

        # Determine which test strategies to apply
        applied_strategies = {}

        # Always include unit and UI testing
        applied_strategies["unit_testing"] = {
            **self.test_strategies["unit_testing"],
            "estimated_coverage": min(100, (total_components / 20) * 100),  # Assuming 20 components = 100% coverage
            "estimated_tests": total_components * 3  # 3 tests per component average
        }

        applied_strategies["ui_testing"] = {
            **self.test_strategies["ui_testing"],
            "estimated_coverage": 80,  # Target 80% UI coverage
            "estimated_tests": total_components * 2  # 2 UI tests per component average
        }

        # Include integration testing for larger codebases
        if total_components > 5:
            applied_strategies["integration_testing"] = {
                **self.test_strategies["integration_testing"],
                "estimated_coverage": 60,
                "estimated_tests": max(5, total_components // 3)  # Integration tests between components
            }

        # Include e2e testing
        applied_strategies["e2e_testing"] = {
            **self.test_strategies["e2e_testing"],
            "estimated_coverage": 30,  # Focus on critical user journeys
            "estimated_tests": max(3, total_components // 5)  # End-to-end scenarios
        }

        # Add accessibility testing if requested
        if test_requirements.get("include_accessibility", False):
            applied_strategies["accessibility_testing"] = {
                **self.test_strategies["accessibility_testing"],
                "estimated_coverage": 70,
                "estimated_tests": total_components  # One a11y test per component
            }

        # Add performance testing if requested
        if test_requirements.get("include_performance", False):
            applied_strategies["performance_testing"] = {
                **self.test_strategies["performance_testing"],
                "estimated_coverage": 20,  # Focus on critical performance paths
                "estimated_tests": max(2, total_components // 10)
            }

        return applied_strategies

    def _create_priority_matrix(self, scenarios: List[Dict[str, Any]],
                               repository_context: Dict[str, Any]) -> Dict[str, Any]:
        """Create test priority matrix"""

        priority_counts = {"high": 0, "medium": 0, "low": 0}
        for scenario in scenarios:
            priority = scenario.get("priority", "medium")
            priority_counts[priority] += 1

        # Calculate priority scoring
        total_scenarios = len(scenarios)
        high_priority_ratio = priority_counts["high"] / total_scenarios if total_scenarios > 0 else 0

        return {
            "priority_distribution": priority_counts,
            "total_scenarios": total_scenarios,
            "high_priority_ratio": high_priority_ratio,
            "recommended_execution_order": [
                {"phase": "Critical Path", "priority": "high", "scenarios": priority_counts["high"]},
                {"phase": "Core Functionality", "priority": "medium", "scenarios": priority_counts["medium"]},
                {"phase": "Edge Cases", "priority": "low", "scenarios": priority_counts["low"]}
            ],
            "risk_assessment": self._assess_testing_risk(priority_counts, repository_context)
        }

    def _assess_testing_risk(self, priority_counts: Dict[str, int],
                            repository_context: Dict[str, Any]) -> Dict[str, Any]:
        """Assess testing risk level"""

        total_components = repository_context.get("total_components", 0)
        high_priority_tests = priority_counts.get("high", 0)

        # Risk calculation based on coverage and complexity
        coverage_risk = "low" if high_priority_tests >= total_components * 0.5 else "medium"
        complexity_risk = "medium"  # Default for now

        overall_risk = "medium"
        if coverage_risk == "low" and complexity_risk == "low":
            overall_risk = "low"
        elif coverage_risk == "high" or complexity_risk == "high":
            overall_risk = "high"

        return {
            "overall_risk": overall_risk,
            "coverage_risk": coverage_risk,
            "complexity_risk": complexity_risk,
            "risk_factors": [
                "Insufficient high-priority test coverage" if high_priority_tests < total_components * 0.3 else None,
                "Large codebase complexity" if total_components > 50 else None,
                "Limited test automation" if priority_counts.get("low", 0) > priority_counts.get("high", 0) else None
            ],
            "mitigation_recommendations": [
                "Focus on high-priority scenarios first",
                "Implement progressive test automation",
                "Regular test review and updates"
            ]
        }

    def _generate_user_journeys(self, repository_context: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate user journey test scenarios"""

        journeys = []
        total_components = repository_context.get("total_components", 0)

        # Generate common user journeys
        journey_templates = [
            {
                "name": "User Registration Journey",
                "steps": ["visit_homepage", "click_signup", "fill_form", "submit", "verify_success"],
                "priority": "high"
            },
            {
                "name": "User Login Journey",
                "steps": ["visit_login", "enter_credentials", "submit", "verify_dashboard"],
                "priority": "high"
            },
            {
                "name": "Navigation Journey",
                "steps": ["explore_menu", "click_navigation", "verify_pages", "return_home"],
                "priority": "medium"
            },
            {
                "name": "Content Interaction Journey",
                "steps": ["browse_content", "interact_elements", "verify_responses"],
                "priority": "medium"
            }
        ]

        for i, template in enumerate(journey_templates):
            if i < min(4, total_components // 5):  # Limit journeys based on codebase size
                journey = {
                    "scenario_id": f"journey_{template['name'].lower().replace(' ', '_')}",
                    "scenario_name": template["name"],
                    "test_type": "user_journey",
                    "priority": template["priority"],
                    "estimated_test_count": len(template["steps"]),
                    "description": f"End-to-end test for {template['name']}",
                    "test_steps": template["steps"],
                    "test_objectives": [
                        f"Verify complete {template['name']} works end-to-end",
                        "Verify user experience is smooth",
                        "Verify error handling throughout journey"
                    ],
                    "preconditions": ["Application is accessible", "Test data is prepared"],
                    "expected_coverage": ["happy_path", "error_scenarios", "edge_cases"]
                }

                journeys.append(journey)

        return journeys

    def _generate_llm_test_scenarios(self, repository_context: Dict[str, Any],
                                   test_requirements: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate test scenarios using LLM for intelligent planning"""

        if not self.llm_client:
            return []

        try:
            # Prepare context for LLM
            context = f"""
            Repository Analysis:
            - Total Components: {repository_context.get('total_components', 0)}
            - Repository Path: {repository_context.get('repository_path', 'unknown')}
            - Ingestion Complete: {repository_context.get('ingestion_complete', False)}

            Test Requirements:
            {json.dumps(test_requirements, indent=2)}
            """

            prompt = f"""
            Based on the repository analysis, generate intelligent test scenarios that complement the standard test patterns.

            Focus on:
            1. Complex integration scenarios
            2. Error edge cases
            3. Performance considerations
            4. Accessibility concerns
            5. Business logic validation

            Context:
            {context}

            Generate 3-5 unique test scenarios in JSON format with these fields:
            - scenario_id: unique identifier
            - scenario_name: descriptive name
            - test_type: "intelligent"
            - priority: "high", "medium", or "low"
            - estimated_test_count: number of individual tests
            - description: detailed description
            - test_objectives: array of objectives
            - preconditions: array of preconditions
            - expected_coverage: array of coverage types
            """

            response = self.llm_client.query(prompt)

            # Parse LLM response
            try:
                # Extract JSON from response
                import re
                json_match = re.search(r'\[.*\]', response, re.DOTALL)
                if json_match:
                    scenarios_data = json.loads(json_match.group())
                    return scenarios_data
                else:
                    logger.warning("⚠️ Could not extract JSON from LLM response")
                    return []
            except json.JSONDecodeError:
                logger.warning("⚠️ Could not parse LLM response as JSON")
                return []

        except Exception as e:
            logger.warning(f"⚠️ LLM scenario generation failed: {e}")
            return []

    def _analyze_test_coverage(self, repository_path: str, existing_tests: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze existing test coverage"""

        analysis_id = f"coverage_{int(datetime.now().timestamp())}"

        # Analyze existing tests
        test_analysis = {
            "total_existing_tests": len(existing_tests),
            "test_types": {},
            "coverage_metrics": {},
            "gaps_identified": []
        }

        # Categorize existing tests
        for test in existing_tests:
            test_type = test.get("type", "unknown")
            test_analysis["test_types"][test_type] = test_analysis["test_types"].get(test_type, 0) + 1

        # Identify common gaps
        common_gaps = [
            "Accessibility testing coverage",
            "Error boundary testing",
            "Performance regression testing",
            "Cross-browser compatibility testing",
            "Mobile responsiveness testing"
        ]

        test_analysis["gaps_identified"] = common_gaps[:3]  # Top 3 gaps

        # Generate recommendations
        recommendations = [
            "Implement automated accessibility testing",
            "Add comprehensive error handling tests",
            "Include performance benchmarking",
            "Expand cross-browser test coverage",
            "Add mobile-specific test scenarios"
        ]

        return {
            "analysis_id": analysis_id,
            "repository_path": repository_path,
            "analysis_timestamp": datetime.now().isoformat(),
            "coverage_analysis": test_analysis,
            "coverage_gaps": test_analysis["gaps_identified"],
            "recommendations": recommendations[:3]  # Top 3 recommendations
        }

    def _notify_completion(self, correlation_id: Optional[str], success: bool) -> None:
        """Notify orchestrator of task completion"""
        self.send_message(
            receiver_id="orchestrator",
            message_type=MessageType.NOTIFICATION,
            content={
                "event": "task_completed",
                "task_id": correlation_id,
                "success": success
            },
            correlation_id=correlation_id
        )

    def _create_error_response(self, original_message: AgentMessage, error_msg: str) -> AgentMessage:
        """Create error response message"""
        return AgentMessage(
            id=f"error_{int(datetime.now().timestamp())}",
            sender_id=self.agent_id,
            receiver_id=original_message.sender_id,
            message_type=MessageType.ERROR,
            content={
                "error": error_msg,
                "original_message_id": original_message.id
            },
            timestamp=datetime.now().isoformat(),
            correlation_id=original_message.correlation_id
        )