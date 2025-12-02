#!/usr/bin/env python3
"""
Failure Intelligence Agent
Analyzes failure patterns and predicts potential test failures
"""

import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class FailureIntelligenceAgent(LayeredAgent):
    """
    Failure Intelligence Agent - Intelligence Layer

    Capabilities:
    - Analyze test failure patterns
    - Predict potential failure points
    - Generate failure prevention strategies
    - Learn from historical failures
    - Optimize test resilience
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None, **kwargs):
        """Initialize Failure Intelligence Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.INTELLIGENCE,
            dependencies=["navigation_intelligence"],
            max_concurrent_tasks=2,
            timeout_seconds=240
        )

        capabilities = [
            AgentCapability(
                name="analyze_failure_patterns",
                description="Analyze potential failure patterns in tests",
                input_schema={
                    "type": "object",
                    "properties": {
                        "navigation_analysis": {"type": "object"},
                        "script_result": {"type": "object"},
                        "test_plan_result": {"type": "object"},
                        "teststore_result": {"type": "object"}
                    },
                    "required": ["navigation_analysis", "script_result"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "failure_analysis_id": {"type": "string"},
                        "failure_predictions": {"type": "array"},
                        "resilience_recommendations": {"type": "array"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="failure_intelligence",
            agent_name="Failure Intelligence",
            config=agent_config,
            capabilities=capabilities
        )

        # Failure pattern analysis
        self.failure_patterns = {
            "timing": {"indicators": ["timeout", "wait", "loading"], "risk": "high"},
            "selector": {"indicators": ["not found", "stale", "changed"], "risk": "medium"},
            "network": {"indicators": ["xhr", "fetch", "api"], "risk": "medium"},
            "browser": {"indicators": ["viewport", "resize", "compatibility"], "risk": "low"},
            "data": {"indicators": ["null", "undefined", "empty"], "risk": "medium"}
        }

        logger.info("🔍 Failure Intelligence Agent initialized")

    def get_capabilities(self) -> List[AgentCapability]:
        """Return list of agent capabilities"""
        return self._capabilities if hasattr(self, '_capabilities') else self.capabilities

    def suggest_failure_scenarios(self, flow_data: Dict[str, Any], fields: list) -> list:
        """Public method to suggest failure scenarios"""
        return []

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "analyze_failure_patterns":
                    return self._handle_failure_analysis_request(message)

        except Exception as e:
            logger.error(f"❌ Failure Intelligence error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_failure_analysis_request(self, message: AgentMessage) -> AgentMessage:
        """Handle failure pattern analysis request"""
        content = message.content
        payload = content.get("payload", {})

        navigation_analysis = payload.get("navigation_analysis")
        script_result = payload.get("script_result")

        if not navigation_analysis or not script_result:
            return self._create_error_response(message, "navigation_analysis and script_result are required")

        logger.info(f"🔍 Analyzing failure patterns from navigation: {navigation_analysis.get('navigation_analysis_id')}")

        try:
            failure_analysis = self._analyze_failure_patterns(navigation_analysis, script_result)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Performance Intelligence
            return AgentMessage(
                id=f"failure_analysis_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="performance_intelligence",
                message_type=MessageType.REQUEST,
                content={
                    "action": "analyze_performance_patterns",
                    "payload": {
                        "failure_analysis": failure_analysis,
                        "navigation_analysis": navigation_analysis,
                        "script_result": script_result
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Failure analysis failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _analyze_failure_patterns(self, navigation_analysis: Dict[str, Any],
                                 script_result: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze potential failure patterns"""

        failure_analysis_id = f"failure_analysis_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        # Analyze scripts for failure indicators
        failure_predictions = self._predict_failures(script_result)

        # Analyze navigation bottlenecks for failure risk
        navigation_risks = self._analyze_navigation_failure_risks(navigation_analysis)

        # Generate resilience recommendations
        resilience_recommendations = self._generate_resilience_recommendations(failure_predictions, navigation_risks)

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        failure_analysis = {
            "failure_analysis_id": failure_analysis_id,
            "navigation_analysis_id": navigation_analysis.get("navigation_analysis_id"),
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "failure_predictions": failure_predictions,
            "navigation_failure_risks": navigation_risks,
            "resilience_recommendations": resilience_recommendations,
            "failure_metrics": {
                "high_risk_tests": len([p for p in failure_predictions if p.get("risk_level") == "high"]),
                "medium_risk_tests": len([p for p in failure_predictions if p.get("risk_level") == "medium"]),
                "total_risk_score": sum(p.get("risk_score", 0) for p in failure_predictions)
            }
        }

        logger.info(f"✅ Failure analysis completed: {len(failure_predictions)} predictions in {analysis_duration:.2f}s")
        return failure_analysis

    def _predict_failures(self, script_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Predict potential failures in generated scripts"""

        predictions = []
        generated_scripts = script_result.get("generated_scripts", [])

        for script in generated_scripts:
            script_predictions = self._analyze_script_for_failures(script)
            predictions.extend(script_predictions)

        return predictions

    def _analyze_script_for_failures(self, script: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Analyze individual script for failure patterns"""

        predictions = []
        script_content = script.get("script_content", "")
        script_id = script.get("script_id", "unknown")
        framework = script.get("framework", "unknown")

        # Analyze for different failure patterns
        for pattern_type, pattern_info in self.failure_patterns.items():
            indicators = pattern_info["indicators"]
            risk_level = pattern_info["risk"]

            # Check for pattern indicators in script
            pattern_score = 0
            found_indicators = []

            for indicator in indicators:
                if indicator in script_content.lower():
                    pattern_score += 1
                    found_indicators.append(indicator)

            if pattern_score > 0:
                prediction = {
                    "script_id": script_id,
                    "framework": framework,
                    "failure_pattern": pattern_type,
                    "risk_level": risk_level,
                    "risk_score": pattern_score / len(indicators),
                    "indicators_found": found_indicators,
                    "predicted_issues": self._generate_specific_predictions(pattern_type, found_indicators),
                    "mitigation_strategies": self._generate_mitigation_strategies(pattern_type)
                }
                predictions.append(prediction)

        return predictions

    def _generate_specific_predictions(self, pattern_type: str, indicators: List[str]) -> List[str]:
        """Generate specific failure predictions"""

        predictions = {
            "timing": [
                "Tests may fail due to timeouts in slow environments",
                "Race conditions possible with async operations",
                "Loading states may not be properly handled"
            ],
            "selector": [
                "Elements may not be found if selectors change",
                "Stale element references in dynamic content",
                "Selector brittleness with DOM changes"
            ],
            "network": [
                "API failures may cause test instability",
                "Network delays could cause timeouts",
                "Offline scenarios not properly handled"
            ],
            "browser": [
                "Cross-browser compatibility issues",
                "Viewport-dependent element visibility",
                "Browser-specific behavior differences"
            ],
            "data": [
                "Tests may fail with missing test data",
                "Null reference errors possible",
                "Data validation edge cases"
            ]
        }

        return predictions.get(pattern_type, ["General stability concerns"])

    def _generate_mitigation_strategies(self, pattern_type: str) -> List[str]:
        """Generate mitigation strategies for failure patterns"""

        strategies = {
            "timing": [
                "Implement explicit waits instead of fixed delays",
                "Use retry mechanisms for flaky operations",
                "Add proper loading state verification"
            ],
            "selector": [
                "Use data-testid attributes for stable selectors",
                "Implement fallback selector strategies",
                "Add element existence verification"
            ],
            "network": [
                "Mock API responses for test consistency",
                "Implement network retry logic",
                "Add offline scenario handling"
            ],
            "browser": [
                "Test across multiple browser environments",
                "Use responsive design verification",
                "Implement browser capability detection"
            ],
            "data": [
                "Implement test data setup and teardown",
                "Add null/undefined checks",
                "Use data factories for consistent test data"
            ]
        }

        return strategies.get(pattern_type, ["Implement general error handling"])

    def _analyze_navigation_failure_risks(self, navigation_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Analyze failure risks in navigation patterns"""

        risks = []
        bottlenecks = navigation_analysis.get("bottleneck_analysis", {}).get("detected_bottlenecks", [])

        for bottleneck in bottlenecks:
            risk = {
                "target": bottleneck.get("target", "unknown"),
                "bottleneck_type": bottleneck.get("bottleneck_type", "unknown"),
                "usage_percentage": bottleneck.get("usage_percentage", 0),
                "failure_risk": self._assess_bottleneck_failure_risk(bottleneck),
                "impact_scope": "high" if bottleneck.get("usage_percentage", 0) > 80 else "medium",
                "recommended_actions": self._get_bottleneck_actions(bottleneck)
            }
            risks.append(risk)

        return risks

    def _assess_bottleneck_failure_risk(self, bottleneck: Dict[str, Any]) -> str:
        """Assess failure risk level for navigation bottleneck"""

        bottleneck_type = bottleneck.get("bottleneck_type", "")
        usage_percentage = bottleneck.get("usage_percentage", 0)
        complexity = bottleneck.get("average_complexity", 1.0)

        # High-risk conditions
        if bottleneck_type == "authentication" and usage_percentage > 70:
            return "high"
        elif complexity > 1.5 and usage_percentage > 60:
            return "high"
        elif usage_percentage > 85:
            return "high"
        elif complexity > 1.2 or usage_percentage > 50:
            return "medium"
        else:
            return "low"

    def _get_bottleneck_actions(self, bottleneck: Dict[str, Any]) -> List[str]:
        """Get recommended actions for bottleneck"""

        bottleneck_type = bottleneck.get("bottleneck_type", "")

        actions = {
            "authentication": [
                "Implement session persistence across tests",
                "Use authentication tokens instead of login flows",
                "Consider test user management"
            ],
            "navigation_hub": [
                "Cache navigation states",
                "Implement direct navigation shortcuts",
                "Optimize navigation performance"
            ],
            "homepage": [
                "Use deep linking to bypass homepage",
                "Implement homepage performance optimization",
                "Cache homepage assets"
            ],
            "complex_interaction": [
                "Simplify interaction patterns",
                "Break down complex interactions",
                "Add intermediate verification points"
            ]
        }

        return actions.get(bottleneck_type, ["Implement general optimization"])

    def _generate_resilience_recommendations(self, failure_predictions: List[Dict[str, Any]],
                                           navigation_risks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate overall resilience recommendations"""

        recommendations = []

        # High-level strategy recommendations
        high_risk_count = len([p for p in failure_predictions if p.get("risk_level") == "high"])
        total_predictions = len(failure_predictions)

        if high_risk_count > total_predictions * 0.3:  # More than 30% high risk
            recommendations.append({
                "category": "overall_strategy",
                "priority": "critical",
                "title": "High Failure Risk Detected",
                "description": f"{high_risk_count} out of {total_predictions} tests show high failure risk",
                "actions": [
                    "Implement comprehensive retry mechanisms",
                    "Add extensive error handling",
                    "Consider test environment improvements"
                ]
            })

        # Pattern-specific recommendations
        pattern_counts = {}
        for prediction in failure_predictions:
            pattern = prediction.get("failure_pattern", "unknown")
            pattern_counts[pattern] = pattern_counts.get(pattern, 0) + 1

        # Address most common patterns
        for pattern, count in sorted(pattern_counts.items(), key=lambda x: x[1], reverse=True)[:3]:
            if count > 2:  # More than 2 occurrences
                recommendations.append({
                    "category": f"{pattern}_resilience",
                    "priority": "high" if count > total_predictions * 0.2 else "medium",
                    "title": f"Address {pattern.title()} Failure Pattern",
                    "description": f"{pattern.title()} issues detected in {count} tests",
                    "actions": self._generate_mitigation_strategies(pattern)
                })

        # Navigation-specific recommendations
        critical_nav_risks = [r for r in navigation_risks if r.get("failure_risk") == "high"]
        if critical_nav_risks:
            recommendations.append({
                "category": "navigation_resilience",
                "priority": "high",
                "title": "Critical Navigation Risks",
                "description": f"Found {len(critical_nav_risks)} critical navigation failure risks",
                "actions": [
                    "Implement navigation fallback mechanisms",
                    "Add navigation health monitoring",
                    "Optimize critical navigation paths"
                ]
            })

        return recommendations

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