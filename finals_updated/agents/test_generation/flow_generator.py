#!/usr/bin/env python3
"""
Flow Generator Agent
Generates detailed test flows and step sequences
"""

import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class FlowGeneratorAgent(LayeredAgent):
    """
    Flow Generator Agent - Test Generation Core Layer

    Capabilities:
    - Generate detailed test flows from scenarios
    - Create step-by-step test sequences
    - Map user actions to component interactions
    - Generate data flow patterns
    - Create conditional test paths
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Flow Generator Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.TEST_GENERATION,
            dependencies=["test_planner"],
            max_concurrent_tasks=2,
            timeout_seconds=480
        )

        capabilities = [
            AgentCapability(
                name="generate_test_flows",
                description="Generate detailed test flows from test scenarios",
                input_schema={
                    "type": "object",
                    "properties": {
                        "test_plan_result": {"type": "object"},
                        "teststore_result": {"type": "object"}
                    },
                    "required": ["test_plan_result", "teststore_result"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "flow_generation_id": {"type": "string"},
                        "test_flows": {"type": "array"},
                        "flow_summary": {"type": "object"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="flow_generator",
            agent_name="Flow Generator",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}

        # Flow generation patterns
        self.flow_patterns = {
            "linear": {"description": "Sequential step execution", "complexity": "low"},
            "conditional": {"description": "Branching based on conditions", "complexity": "medium"},
            "loop": {"description": "Repetitive actions", "complexity": "medium"},
            "parallel": {"description": "Concurrent actions", "complexity": "high"},
            "state_driven": {"description": "State-based navigation", "complexity": "high"}
        }

        # Action templates
        self.action_templates = {
            "navigate": {"type": "navigation", "required_params": ["target_url", "wait_condition"]},
            "click": {"type": "interaction", "required_params": ["selector", "wait_after"]},
            "type": {"type": "input", "required_params": ["selector", "text", "clear_first"]},
            "select": {"type": "input", "required_params": ["selector", "option"]},
            "wait": {"type": "synchronization", "required_params": ["condition", "timeout"]},
            "verify": {"type": "assertion", "required_params": ["selector", "expected_state"]},
            "extract": {"type": "data", "required_params": ["selector", "attribute"]}
        }

        logger.info("🔄 Flow Generator Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "generate_test_flows":
                    return self._handle_flow_generation_request(message)

        except Exception as e:
            logger.error(f"❌ Flow Generator error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_flow_generation_request(self, message: AgentMessage) -> AgentMessage:
        """Handle test flow generation request"""
        content = message.content
        payload = content.get("payload", {})

        test_plan_result = payload.get("test_plan_result")
        teststore_result = payload.get("teststore_result")

        if not test_plan_result or not teststore_result:
            return self._create_error_response(message, "test_plan_result and teststore_result are required")

        logger.info(f"🔄 Generating test flows from plan: {test_plan_result.get('test_plan_id')}")

        try:
            flow_result = self._generate_test_flows(test_plan_result, teststore_result)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Selector Generator
            return AgentMessage(
                id=f"flow_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="selector_generator",
                message_type=MessageType.REQUEST,
                content={
                    "action": "generate_selectors",
                    "payload": {
                        "flow_result": flow_result,
                        "test_plan_result": test_plan_result,
                        "teststore_result": teststore_result
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Flow generation failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _generate_test_flows(self, test_plan_result: Dict[str, Any], teststore_result: Dict[str, Any]) -> Dict[str, Any]:
        """Generate detailed test flows from test scenarios"""

        flow_generation_id = f"flows_{int(datetime.now().timestamp())}"
        generation_start = datetime.now()

        test_scenarios = test_plan_result.get("test_scenarios", [])
        test_flows = []

        logger.info(f"🔄 Processing {len(test_scenarios)} test scenarios for flow generation")

        for scenario in test_scenarios:
            try:
                flows = self._generate_scenario_flows(scenario, teststore_result)
                test_flows.extend(flows)
                logger.debug(f"✅ Generated {len(flows)} flows for scenario: {scenario.get('scenario_name')}")
            except Exception as e:
                logger.warning(f"⚠️ Could not generate flows for scenario {scenario.get('scenario_id', 'unknown')}: {e}")

        generation_duration = (datetime.now() - generation_start).total_seconds()

        # Analyze generated flows
        flow_analysis = self._analyze_generated_flows(test_flows)

        flow_result = {
            "flow_generation_id": flow_generation_id,
            "test_plan_id": test_plan_result.get("test_plan_id"),
            "generation_timestamp": datetime.now().isoformat(),
            "generation_duration": generation_duration,
            "test_flows": test_flows,
            "flow_summary": {
                "total_flows": len(test_flows),
                "scenarios_processed": len(test_scenarios),
                "flow_types": flow_analysis.get("flow_types", {}),
                "complexity_distribution": flow_analysis.get("complexity_distribution", {}),
                "total_steps": sum(len(flow.get("steps", [])) for flow in test_flows),
                "average_steps_per_flow": (sum(len(flow.get("steps", [])) for flow in test_flows) / len(test_flows)) if test_flows else 0,
                "estimated_execution_time": sum(flow.get("estimated_duration", 30) for flow in test_flows)
            }
        }

        logger.info(f"✅ Flow generation completed: {len(test_flows)} flows in {generation_duration:.2f}s")
        return flow_result

    def _generate_scenario_flows(self, scenario: Dict[str, Any], teststore_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate flows for a specific test scenario"""

        scenario_id = scenario.get("scenario_id", "unknown")
        scenario_type = scenario.get("test_type", "component")
        test_pattern = scenario.get("test_pattern", "basic")

        flows = []

        if scenario_type == "component":
            flows.extend(self._generate_component_flows(scenario, teststore_result))
        elif scenario_type == "user_journey":
            flows.extend(self._generate_journey_flows(scenario, teststore_result))
        elif scenario_type == "intelligent":
            flows.extend(self._generate_intelligent_flows(scenario, teststore_result))
        else:
            # Default flow generation
            flows.append(self._generate_default_flow(scenario, teststore_result))

        return flows

    def _generate_component_flows(self, scenario: Dict[str, Any], teststore_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate flows for component testing"""

        component_name = scenario.get("component_name", "UnknownComponent")
        test_pattern = scenario.get("test_pattern", "basic")

        flows = []

        # Generate main flow
        main_flow = self._create_component_main_flow(scenario, component_name, test_pattern)
        flows.append(main_flow)

        # Generate error handling flow
        error_flow = self._create_component_error_flow(scenario, component_name, test_pattern)
        flows.append(error_flow)

        # Generate edge case flow if high priority
        if scenario.get("priority") == "high":
            edge_flow = self._create_component_edge_flow(scenario, component_name, test_pattern)
            flows.append(edge_flow)

        return flows

    def _create_component_main_flow(self, scenario: Dict[str, Any], component_name: str, test_pattern: str) -> Dict[str, Any]:
        """Create main test flow for component"""

        flow_id = f"{scenario.get('scenario_id', 'unknown')}_main"

        steps = []

        # Setup steps
        steps.append(self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"}))
        steps.append(self._create_step("wait", {"condition": f"{component_name}_visible", "timeout": 5000}))

        # Pattern-specific steps
        if test_pattern == "fill":
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}-input']", "wait_after": 100}),
                self._create_step("type", {"selector": f"[data-testid='{component_name.lower()}-input']", "text": "test input", "clear_first": True}),
                self._create_step("verify", {"selector": f"[data-testid='{component_name.lower()}-input']", "expected_state": "has_value"})
            ])
        elif test_pattern == "click":
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}-button']", "wait_after": 200}),
                self._create_step("verify", {"selector": f"[data-testid='{component_name.lower()}-result']", "expected_state": "visible"})
            ])
        elif test_pattern == "submit":
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}-submit']", "wait_after": 300}),
                self._create_step("wait", {"condition": "submission_complete", "timeout": 10000}),
                self._create_step("verify", {"selector": "[data-testid='success-message']", "expected_state": "visible"})
            ])
        else:
            # Default interaction
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}']", "wait_after": 100}),
                self._create_step("verify", {"selector": f"[data-testid='{component_name.lower()}']", "expected_state": "active"})
            ])

        return {
            "flow_id": flow_id,
            "flow_name": f"{component_name} {test_pattern.title()} - Main Flow",
            "scenario_id": scenario.get("scenario_id"),
            "flow_type": "linear",
            "priority": scenario.get("priority", "medium"),
            "test_case_type": "positive",
            "estimated_duration": len(steps) * 2,  # 2 seconds per step estimate
            "steps": steps,
            "preconditions": scenario.get("preconditions", []),
            "expected_results": [f"{component_name} {test_pattern} functionality works correctly"],
            "cleanup_steps": [
                self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"})
            ]
        }

    def _create_component_error_flow(self, scenario: Dict[str, Any], component_name: str, test_pattern: str) -> Dict[str, Any]:
        """Create error handling flow for component"""

        flow_id = f"{scenario.get('scenario_id', 'unknown')}_error"

        steps = []

        # Setup steps
        steps.append(self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"}))
        steps.append(self._create_step("wait", {"condition": f"{component_name}_visible", "timeout": 5000}))

        # Error-inducing steps
        if test_pattern == "fill":
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}-input']", "wait_after": 100}),
                self._create_step("type", {"selector": f"[data-testid='{component_name.lower()}-input']", "text": "invalid_data_12345!@#$%", "clear_first": True}),
                self._create_step("verify", {"selector": "[data-testid='error-message']", "expected_state": "visible"})
            ])
        elif test_pattern == "submit":
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}-submit']", "wait_after": 300}),
                self._create_step("verify", {"selector": "[data-testid='validation-error']", "expected_state": "visible"})
            ])
        else:
            # Default error case
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='invalid-{component_name.lower()}']", "wait_after": 100}),
                self._create_step("verify", {"selector": "[data-testid='error-state']", "expected_state": "visible"})
            ])

        return {
            "flow_id": flow_id,
            "flow_name": f"{component_name} {test_pattern.title()} - Error Flow",
            "scenario_id": scenario.get("scenario_id"),
            "flow_type": "conditional",
            "priority": "medium",
            "test_case_type": "negative",
            "estimated_duration": len(steps) * 2,
            "steps": steps,
            "preconditions": scenario.get("preconditions", []),
            "expected_results": [f"Error handling for {component_name} works correctly"],
            "cleanup_steps": [
                self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"})
            ]
        }

    def _create_component_edge_flow(self, scenario: Dict[str, Any], component_name: str, test_pattern: str) -> Dict[str, Any]:
        """Create edge case flow for component"""

        flow_id = f"{scenario.get('scenario_id', 'unknown')}_edge"

        steps = []

        # Setup steps
        steps.append(self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"}))
        steps.append(self._create_step("wait", {"condition": f"{component_name}_visible", "timeout": 5000}))

        # Edge case steps
        if test_pattern == "fill":
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}-input']", "wait_after": 100}),
                self._create_step("type", {"selector": f"[data-testid='{component_name.lower()}-input']", "text": "", "clear_first": True}),  # Empty input
                self._create_step("click", {"selector": "body", "wait_after": 100}),  # Click away
                self._create_step("verify", {"selector": f"[data-testid='{component_name.lower()}-input']", "expected_state": "empty"})
            ])
        else:
            # Default edge case
            steps.extend([
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}']", "wait_after": 100}),
                self._create_step("click", {"selector": f"[data-testid='{component_name.lower()}']", "wait_after": 50}),  # Double click
                self._create_step("verify", {"selector": f"[data-testid='{component_name.lower()}']", "expected_state": "stable"})
            ])

        return {
            "flow_id": flow_id,
            "flow_name": f"{component_name} {test_pattern.title()} - Edge Case Flow",
            "scenario_id": scenario.get("scenario_id"),
            "flow_type": "conditional",
            "priority": "low",
            "test_case_type": "edge",
            "estimated_duration": len(steps) * 2,
            "steps": steps,
            "preconditions": scenario.get("preconditions", []),
            "expected_results": [f"Edge cases for {component_name} are handled correctly"],
            "cleanup_steps": [
                self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"})
            ]
        }

    def _generate_journey_flows(self, scenario: Dict[str, Any], teststore_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate flows for user journey testing"""

        journey_steps = scenario.get("test_steps", [])
        scenario_id = scenario.get("scenario_id", "unknown")

        # Convert high-level journey steps into detailed flows
        flow_steps = []

        for i, journey_step in enumerate(journey_steps):
            detailed_steps = self._expand_journey_step(journey_step, i)
            flow_steps.extend(detailed_steps)

        flow = {
            "flow_id": f"{scenario_id}_journey",
            "flow_name": scenario.get("scenario_name", "User Journey"),
            "scenario_id": scenario_id,
            "flow_type": "state_driven",
            "priority": scenario.get("priority", "medium"),
            "test_case_type": "integration",
            "estimated_duration": len(flow_steps) * 3,  # 3 seconds per step for journeys
            "steps": flow_steps,
            "preconditions": scenario.get("preconditions", []),
            "expected_results": scenario.get("test_objectives", []),
            "cleanup_steps": [
                self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"})
            ]
        }

        return [flow]

    def _expand_journey_step(self, journey_step: str, step_index: int) -> List[Dict[str, Any]]:
        """Expand a high-level journey step into detailed test steps"""

        step_expansions = {
            "visit_homepage": [
                self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"}),
                self._create_step("verify", {"selector": "[data-testid='homepage']", "expected_state": "visible"})
            ],
            "click_signup": [
                self._create_step("click", {"selector": "[data-testid='signup-button']", "wait_after": 200}),
                self._create_step("verify", {"selector": "[data-testid='signup-form']", "expected_state": "visible"})
            ],
            "fill_form": [
                self._create_step("type", {"selector": "[data-testid='email-input']", "text": f"user{step_index}@test.com", "clear_first": True}),
                self._create_step("type", {"selector": "[data-testid='password-input']", "text": "testpass123", "clear_first": True}),
                self._create_step("type", {"selector": "[data-testid='confirm-password-input']", "text": "testpass123", "clear_first": True})
            ],
            "submit": [
                self._create_step("click", {"selector": "[data-testid='submit-button']", "wait_after": 500}),
                self._create_step("wait", {"condition": "form_submitted", "timeout": 10000})
            ],
            "verify_success": [
                self._create_step("verify", {"selector": "[data-testid='success-message']", "expected_state": "visible"}),
                self._create_step("verify", {"selector": "[data-testid='dashboard']", "expected_state": "visible"})
            ]
        }

        return step_expansions.get(journey_step, [
            self._create_step("click", {"selector": f"[data-testid='{journey_step.replace('_', '-')}']", "wait_after": 200})
        ])

    def _generate_intelligent_flows(self, scenario: Dict[str, Any], teststore_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate flows for intelligent test scenarios"""

        # For intelligent scenarios, create more complex flows
        scenario_id = scenario.get("scenario_id", "unknown")
        description = scenario.get("description", "")

        # Generate adaptive flow based on scenario description
        flow_steps = []

        # Add setup steps
        flow_steps.extend([
            self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"}),
            self._create_step("wait", {"condition": "app_ready", "timeout": 5000})
        ])

        # Add scenario-specific steps based on keywords in description
        if "integration" in description.lower():
            flow_steps.extend(self._generate_integration_steps())
        elif "error" in description.lower():
            flow_steps.extend(self._generate_error_testing_steps())
        elif "performance" in description.lower():
            flow_steps.extend(self._generate_performance_testing_steps())
        else:
            # Default intelligent steps
            flow_steps.extend(self._generate_generic_intelligent_steps())

        flow = {
            "flow_id": f"{scenario_id}_intelligent",
            "flow_name": scenario.get("scenario_name", "Intelligent Test Flow"),
            "scenario_id": scenario_id,
            "flow_type": "parallel",
            "priority": scenario.get("priority", "medium"),
            "test_case_type": "intelligent",
            "estimated_duration": len(flow_steps) * 4,  # 4 seconds per step for complex flows
            "steps": flow_steps,
            "preconditions": scenario.get("preconditions", []),
            "expected_results": scenario.get("test_objectives", []),
            "cleanup_steps": [
                self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"})
            ]
        }

        return [flow]

    def _generate_integration_steps(self) -> List[Dict[str, Any]]:
        """Generate steps for integration testing"""
        return [
            self._create_step("click", {"selector": "[data-testid='component-1']", "wait_after": 200}),
            self._create_step("verify", {"selector": "[data-testid='component-2']", "expected_state": "updated"}),
            self._create_step("click", {"selector": "[data-testid='component-2']", "wait_after": 200}),
            self._create_step("verify", {"selector": "[data-testid='component-3']", "expected_state": "responsive"})
        ]

    def _generate_error_testing_steps(self) -> List[Dict[str, Any]]:
        """Generate steps for error testing"""
        return [
            self._create_step("click", {"selector": "[data-testid='trigger-error']", "wait_after": 300}),
            self._create_step("verify", {"selector": "[data-testid='error-boundary']", "expected_state": "displayed"}),
            self._create_step("click", {"selector": "[data-testid='recover-error']", "wait_after": 500}),
            self._create_step("verify", {"selector": "[data-testid='app-recovered']", "expected_state": "functional"})
        ]

    def _generate_performance_testing_steps(self) -> List[Dict[str, Any]]:
        """Generate steps for performance testing"""
        return [
            self._create_step("click", {"selector": "[data-testid='load-data']", "wait_after": 100}),
            self._create_step("wait", {"condition": "data_loaded", "timeout": 3000}),
            self._create_step("verify", {"selector": "[data-testid='performance-metrics']", "expected_state": "acceptable"}),
            self._create_step("extract", {"selector": "[data-testid='load-time']", "attribute": "textContent"})
        ]

    def _generate_generic_intelligent_steps(self) -> List[Dict[str, Any]]:
        """Generate generic intelligent test steps"""
        return [
            self._create_step("click", {"selector": "[data-testid='smart-component']", "wait_after": 200}),
            self._create_step("verify", {"selector": "[data-testid='smart-result']", "expected_state": "intelligent"}),
            self._create_step("extract", {"selector": "[data-testid='analytics']", "attribute": "data-value"})
        ]

    def _generate_default_flow(self, scenario: Dict[str, Any], teststore_result: Dict[str, Any]) -> Dict[str, Any]:
        """Generate default flow for unknown scenario types"""

        scenario_id = scenario.get("scenario_id", "unknown")

        steps = [
            self._create_step("navigate", {"target_url": "/", "wait_condition": "page_loaded"}),
            self._create_step("wait", {"condition": "ready", "timeout": 5000}),
            self._create_step("click", {"selector": "[data-testid='main-action']", "wait_after": 200}),
            self._create_step("verify", {"selector": "[data-testid='result']", "expected_state": "visible"})
        ]

        return {
            "flow_id": f"{scenario_id}_default",
            "flow_name": f"Default Flow for {scenario.get('scenario_name', 'Unknown')}",
            "scenario_id": scenario_id,
            "flow_type": "linear",
            "priority": "medium",
            "test_case_type": "basic",
            "estimated_duration": len(steps) * 2,
            "steps": steps,
            "preconditions": ["Application is running"],
            "expected_results": ["Basic functionality works"],
            "cleanup_steps": []
        }

    def _create_step(self, action_type: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Create a standardized test step"""

        template = self.action_templates.get(action_type, {})

        return {
            "action": action_type,
            "action_type": template.get("type", "unknown"),
            "parameters": params,
            "timeout": params.get("timeout", 5000),
            "retry_count": params.get("retry_count", 2),
            "wait_after": params.get("wait_after", 100),
            "description": self._generate_step_description(action_type, params)
        }

    def _generate_step_description(self, action_type: str, params: Dict[str, Any]) -> str:
        """Generate human-readable description for test step"""

        descriptions = {
            "navigate": f"Navigate to {params.get('target_url', 'page')}",
            "click": f"Click element {params.get('selector', 'unknown')}",
            "type": f"Type '{params.get('text', 'text')}' into {params.get('selector', 'field')}",
            "select": f"Select option '{params.get('option', 'option')}' from {params.get('selector', 'dropdown')}",
            "wait": f"Wait for condition '{params.get('condition', 'condition')}'",
            "verify": f"Verify {params.get('selector', 'element')} is {params.get('expected_state', 'correct')}",
            "extract": f"Extract {params.get('attribute', 'data')} from {params.get('selector', 'element')}"
        }

        return descriptions.get(action_type, f"Perform {action_type} action")

    def _analyze_generated_flows(self, test_flows: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze generated flows for insights"""

        flow_types = {}
        complexity_distribution = {"low": 0, "medium": 0, "high": 0}
        test_case_types = {}

        for flow in test_flows:
            # Count flow types
            flow_type = flow.get("flow_type", "unknown")
            flow_types[flow_type] = flow_types.get(flow_type, 0) + 1

            # Count test case types
            test_case_type = flow.get("test_case_type", "unknown")
            test_case_types[test_case_type] = test_case_types.get(test_case_type, 0) + 1

            # Assess complexity
            step_count = len(flow.get("steps", []))
            if step_count <= 3:
                complexity_distribution["low"] += 1
            elif step_count <= 6:
                complexity_distribution["medium"] += 1
            else:
                complexity_distribution["high"] += 1

        return {
            "flow_types": flow_types,
            "complexity_distribution": complexity_distribution,
            "test_case_types": test_case_types,
            "analysis_timestamp": datetime.now().isoformat()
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