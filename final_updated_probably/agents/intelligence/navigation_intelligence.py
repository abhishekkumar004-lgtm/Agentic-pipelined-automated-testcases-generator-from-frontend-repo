#!/usr/bin/env python3
"""
Navigation Intelligence Agent
Analyzes navigation patterns and optimizes test flows
"""

import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType
from databases.db_manager import DatabaseManager

logger = logging.getLogger(__name__)


class NavigationIntelligenceAgent(LayeredAgent):
    """
    Navigation Intelligence Agent - Intelligence Layer

    Capabilities:
    - Analyze user navigation patterns
    - Optimize test flow sequences
    - Detect navigation bottlenecks
    - Generate intelligent routing tests
    - Learn from navigation analytics
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None, graph_db=None):
        """Initialize Navigation Intelligence Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.INTELLIGENCE,
            dependencies=["script_generator"],
            max_concurrent_tasks=2,
            timeout_seconds=300
        )

        self._capabilities = [
            AgentCapability(
                name="analyze_navigation_patterns",
                description="Analyze navigation patterns from test scripts",
                input_schema={
                    "type": "object",
                    "properties": {
                        "script_result": {"type": "object"},
                        "test_plan_result": {"type": "object"},
                        "teststore_result": {"type": "object"}
                    },
                    "required": ["script_result", "test_plan_result", "teststore_result"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "navigation_analysis_id": {"type": "string"},
                        "navigation_patterns": {"type": "object"},
                        "optimization_recommendations": {"type": "array"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="navigation_intelligence",
            agent_name="Navigation Intelligence",
            config=agent_config,
            capabilities=self._capabilities
        )

        self.config = config or {}
        self.graph_db = graph_db

        # Initialize database manager for analytics storage
        db_config = {
            'vector_db': {'persist_directory': str(Path('./data/vector/chroma_data'))},
            'graph_db': {'uri': 'bolt://localhost:7687', 'username': 'neo4j', 'password': 'password'},
            'teststore_db': {
                'host': 'localhost', 'port': 5433, 'database': 'test_intelligence',
                'user': 'postgres', 'password': 'password'
            }
        }

        try:
            self.db_manager = DatabaseManager(db_config)
            logger.info("🧠 Navigation Intelligence connected to databases")
        except Exception as e:
            logger.warning(f"⚠️ Could not connect to databases: {e}")
            self.db_manager = None

        # Navigation pattern analysis
        self.pattern_types = {
            "linear": {"description": "Sequential page navigation", "complexity": "low"},
            "hub_spoke": {"description": "Central hub with spoke navigation", "complexity": "medium"},
            "mesh": {"description": "Interconnected navigation", "complexity": "high"},
            "hierarchical": {"description": "Tree-like navigation structure", "complexity": "medium"},
            "modal": {"description": "Modal-based navigation", "complexity": "medium"}
        }

        logger.info("🧭 Navigation Intelligence Agent initialized")

    def get_capabilities(self) -> List[AgentCapability]:
        """Return list of agent capabilities"""
        return self._capabilities

    def analyze_navigation(self, flow_data: Dict[str, Any], module_name: str) -> Dict[str, Any]:
        """Public method to analyze navigation patterns"""
        return {
            "navigation_steps": 0,
            "transitions": 0,
            "patterns": []
        }

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "analyze_navigation_patterns":
                    return self._handle_navigation_analysis_request(message)

        except Exception as e:
            logger.error(f"❌ Navigation Intelligence error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_navigation_analysis_request(self, message: AgentMessage) -> AgentMessage:
        """Handle navigation pattern analysis request"""
        content = message.content
        payload = content.get("payload", {})

        script_result = payload.get("script_result")
        test_plan_result = payload.get("test_plan_result")
        teststore_result = payload.get("teststore_result")

        if not all([script_result, test_plan_result, teststore_result]):
            return self._create_error_response(message, "script_result, test_plan_result, and teststore_result are required")

        logger.info(f"🧭 Analyzing navigation patterns from scripts: {script_result.get('script_generation_id')}")

        try:
            navigation_analysis = self._analyze_navigation_patterns(script_result, test_plan_result, teststore_result)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Failure Intelligence
            return AgentMessage(
                id=f"navigation_analysis_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="failure_intelligence",
                message_type=MessageType.REQUEST,
                content={
                    "action": "analyze_failure_patterns",
                    "payload": {
                        "navigation_analysis": navigation_analysis,
                        "script_result": script_result,
                        "test_plan_result": test_plan_result,
                        "teststore_result": teststore_result
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Navigation analysis failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _analyze_navigation_patterns(self, script_result: Dict[str, Any], test_plan_result: Dict[str, Any],
                                   teststore_result: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze navigation patterns from test scripts and flows"""

        navigation_analysis_id = f"nav_analysis_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        generated_scripts = script_result.get("generated_scripts", [])

        # Extract navigation patterns from scripts
        navigation_flows = self._extract_navigation_flows(generated_scripts)

        # Analyze flow patterns
        pattern_analysis = self._analyze_flow_patterns(navigation_flows)

        # Detect navigation bottlenecks
        bottlenecks = self._detect_navigation_bottlenecks(navigation_flows)

        # Generate optimization recommendations
        optimizations = self._generate_optimization_recommendations(pattern_analysis, bottlenecks)

        # Calculate navigation metrics
        navigation_metrics = self._calculate_navigation_metrics(navigation_flows, pattern_analysis)

        # Store navigation intelligence in graph database
        if self.db_manager:
            self._store_navigation_intelligence(navigation_analysis_id, pattern_analysis, bottlenecks)

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        navigation_analysis = {
            "navigation_analysis_id": navigation_analysis_id,
            "script_generation_id": script_result.get("script_generation_id"),
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "navigation_patterns": {
                "total_flows": len(navigation_flows),
                "pattern_analysis": pattern_analysis,
                "flow_complexity": self._assess_flow_complexity(navigation_flows),
                "common_paths": self._identify_common_paths(navigation_flows)
            },
            "bottleneck_analysis": {
                "detected_bottlenecks": bottlenecks,
                "bottleneck_count": len(bottlenecks),
                "critical_paths": self._identify_critical_paths(navigation_flows)
            },
            "optimization_recommendations": optimizations,
            "navigation_metrics": navigation_metrics,
            "intelligence_insights": {
                "navigation_efficiency_score": self._calculate_efficiency_score(pattern_analysis),
                "test_coverage_gaps": self._identify_coverage_gaps(navigation_flows),
                "automation_opportunities": self._identify_automation_opportunities(navigation_flows)
            }
        }

        logger.info(f"✅ Navigation analysis completed: {len(navigation_flows)} flows analyzed in {analysis_duration:.2f}s")
        return navigation_analysis

    def _extract_navigation_flows(self, generated_scripts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Extract navigation flows from generated scripts"""

        navigation_flows = []

        for script in generated_scripts:
            if script.get("script_type") == "test":
                flow = self._extract_flow_from_script(script)
                if flow:
                    navigation_flows.append(flow)

        return navigation_flows

    def _extract_flow_from_script(self, script: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Extract navigation flow from a single script"""

        script_content = script.get("script_content", "")
        script_id = script.get("script_id", "unknown")

        # Parse navigation steps from script content
        navigation_steps = []

        # Look for navigation patterns in different frameworks
        framework = script.get("framework", "unknown")

        if framework == "playwright":
            navigation_steps.extend(self._extract_playwright_navigation(script_content))
        elif framework == "selenium":
            navigation_steps.extend(self._extract_selenium_navigation(script_content))
        elif framework == "cypress":
            navigation_steps.extend(self._extract_cypress_navigation(script_content))

        if not navigation_steps:
            return None

        return {
            "flow_id": script_id,
            "script_name": script.get("script_name", "unknown"),
            "framework": framework,
            "navigation_steps": navigation_steps,
            "flow_complexity": len(navigation_steps),
            "estimated_runtime": script.get("estimated_runtime", 30),
            "priority": script.get("priority", "medium")
        }

    def _extract_playwright_navigation(self, script_content: str) -> List[Dict[str, Any]]:
        """Extract navigation steps from Playwright script"""
        import re

        steps = []

        # Find goto calls
        goto_pattern = r"await page\.goto\(['\"]([^'\"]+)['\"]\)"
        goto_matches = re.findall(goto_pattern, script_content)

        for url in goto_matches:
            steps.append({
                "action": "navigate",
                "target": url,
                "step_type": "page_navigation"
            })

        # Find click navigation
        click_pattern = r"await page\.click\(['\"]([^'\"]*nav[^'\"]*|[^'\"]*menu[^'\"]*|[^'\"]*link[^'\"]*)['\"]"
        click_matches = re.findall(click_pattern, script_content)

        for selector in click_matches:
            steps.append({
                "action": "click_navigate",
                "target": selector,
                "step_type": "element_navigation"
            })

        return steps

    def _extract_selenium_navigation(self, script_content: str) -> List[Dict[str, Any]]:
        """Extract navigation steps from Selenium script"""
        import re

        steps = []

        # Find get calls
        get_pattern = r"driver\.get\(['\"]([^'\"]+)['\"]\)"
        get_matches = re.findall(get_pattern, script_content)

        for url in get_matches:
            steps.append({
                "action": "navigate",
                "target": url,
                "step_type": "page_navigation"
            })

        # Find click navigation
        click_pattern = r"find_element\([^)]*['\"]([^'\"]*nav[^'\"]*|[^'\"]*menu[^'\"]*|[^'\"]*link[^'\"]*)['\"]"
        click_matches = re.findall(click_pattern, script_content)

        for selector in click_matches:
            steps.append({
                "action": "click_navigate",
                "target": selector,
                "step_type": "element_navigation"
            })

        return steps

    def _extract_cypress_navigation(self, script_content: str) -> List[Dict[str, Any]]:
        """Extract navigation steps from Cypress script"""
        import re

        steps = []

        # Find visit calls
        visit_pattern = r"cy\.visit\(['\"]([^'\"]+)['\"]\)"
        visit_matches = re.findall(visit_pattern, script_content)

        for url in visit_matches:
            steps.append({
                "action": "navigate",
                "target": url,
                "step_type": "page_navigation"
            })

        # Find click navigation
        click_pattern = r"cy\.get\(['\"]([^'\"]*nav[^'\"]*|[^'\"]*menu[^'\"]*|[^'\"]*link[^'\"]*)['\"].*\.click"
        click_matches = re.findall(click_pattern, script_content)

        for selector in click_matches:
            steps.append({
                "action": "click_navigate",
                "target": selector,
                "step_type": "element_navigation"
            })

        return steps

    def _analyze_flow_patterns(self, navigation_flows: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze patterns in navigation flows"""

        pattern_analysis = {
            "pattern_types": {},
            "flow_characteristics": {},
            "navigation_depth": {"shallow": 0, "medium": 0, "deep": 0},
            "navigation_breadth": {"narrow": 0, "medium": 0, "wide": 0}
        }

        for flow in navigation_flows:
            steps = flow.get("navigation_steps", [])

            # Classify pattern type
            pattern_type = self._classify_navigation_pattern(steps)
            pattern_analysis["pattern_types"][pattern_type] = pattern_analysis["pattern_types"].get(pattern_type, 0) + 1

            # Analyze depth (how many sequential navigations)
            depth = len([s for s in steps if s.get("action") == "navigate"])
            if depth <= 2:
                pattern_analysis["navigation_depth"]["shallow"] += 1
            elif depth <= 5:
                pattern_analysis["navigation_depth"]["medium"] += 1
            else:
                pattern_analysis["navigation_depth"]["deep"] += 1

            # Analyze breadth (how many different targets)
            targets = set(s.get("target", "") for s in steps)
            breadth = len(targets)
            if breadth <= 2:
                pattern_analysis["navigation_breadth"]["narrow"] += 1
            elif breadth <= 5:
                pattern_analysis["navigation_breadth"]["medium"] += 1
            else:
                pattern_analysis["navigation_breadth"]["wide"] += 1

        return pattern_analysis

    def _classify_navigation_pattern(self, steps: List[Dict[str, Any]]) -> str:
        """Classify navigation pattern type"""

        if not steps:
            return "static"

        # Analyze step sequence
        navigate_count = len([s for s in steps if s.get("action") == "navigate"])
        click_count = len([s for s in steps if s.get("action") == "click_navigate"])

        # Simple heuristics for pattern classification
        if navigate_count <= 1 and click_count == 0:
            return "linear"
        elif navigate_count <= 2 and click_count <= 2:
            return "hub_spoke"
        elif click_count > navigate_count:
            return "modal"
        elif navigate_count > 3:
            return "hierarchical"
        else:
            return "mesh"

    def _detect_navigation_bottlenecks(self, navigation_flows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect potential navigation bottlenecks"""

        bottlenecks = []

        # Count navigation target frequency
        target_frequency = {}
        step_complexity = {}

        for flow in navigation_flows:
            for step in flow.get("navigation_steps", []):
                target = step.get("target", "")
                target_frequency[target] = target_frequency.get(target, 0) + 1

                # Assess step complexity
                complexity = self._assess_step_complexity(step)
                if target not in step_complexity:
                    step_complexity[target] = []
                step_complexity[target].append(complexity)

        # Identify bottlenecks
        for target, frequency in target_frequency.items():
            if frequency > len(navigation_flows) * 0.7:  # More than 70% of flows use this target
                avg_complexity = sum(step_complexity.get(target, [1])) / len(step_complexity.get(target, [1]))

                bottleneck = {
                    "target": target,
                    "frequency": frequency,
                    "usage_percentage": (frequency / len(navigation_flows)) * 100,
                    "average_complexity": avg_complexity,
                    "bottleneck_type": self._classify_bottleneck_type(target, frequency, avg_complexity),
                    "impact": "high" if frequency > len(navigation_flows) * 0.8 else "medium"
                }

                bottlenecks.append(bottleneck)

        return sorted(bottlenecks, key=lambda x: x["frequency"], reverse=True)

    def _assess_step_complexity(self, step: Dict[str, Any]) -> float:
        """Assess complexity of a navigation step"""

        base_complexity = 1.0

        action = step.get("action", "")
        target = step.get("target", "")

        # Action complexity
        if action == "navigate":
            base_complexity *= 1.0
        elif action == "click_navigate":
            base_complexity *= 1.2

        # Target complexity (based on selector complexity)
        if "[data-testid" in target:
            base_complexity *= 0.8  # Reliable selector
        elif "." in target and "#" not in target:
            base_complexity *= 1.3  # Class-based selector
        elif len(target.split()) > 1:
            base_complexity *= 1.5  # Complex selector

        return base_complexity

    def _classify_bottleneck_type(self, target: str, frequency: int, complexity: float) -> str:
        """Classify type of bottleneck"""

        if "login" in target.lower() or "auth" in target.lower():
            return "authentication"
        elif "nav" in target.lower() or "menu" in target.lower():
            return "navigation_hub"
        elif "/" == target or target.endswith("/"):
            return "homepage"
        elif complexity > 1.5:
            return "complex_interaction"
        else:
            return "common_path"

    def _generate_optimization_recommendations(self, pattern_analysis: Dict[str, Any],
                                             bottlenecks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate optimization recommendations"""

        recommendations = []

        # Analyze pattern distribution
        pattern_types = pattern_analysis.get("pattern_types", {})
        total_flows = sum(pattern_types.values()) if pattern_types else 1

        # Recommendation 1: Simplify complex patterns
        complex_patterns = ["mesh", "hierarchical"]
        complex_count = sum(pattern_types.get(pattern, 0) for pattern in complex_patterns)

        if complex_count / total_flows > 0.3:  # More than 30% complex patterns
            recommendations.append({
                "type": "pattern_simplification",
                "priority": "high",
                "title": "Simplify Complex Navigation Patterns",
                "description": "High percentage of complex navigation patterns detected",
                "impact": "Reduced test execution time and improved reliability",
                "implementation": [
                    "Consolidate related navigation steps",
                    "Implement page object models",
                    "Use direct navigation where possible"
                ]
            })

        # Recommendation 2: Address bottlenecks
        high_impact_bottlenecks = [b for b in bottlenecks if b.get("impact") == "high"]

        if high_impact_bottlenecks:
            recommendations.append({
                "type": "bottleneck_resolution",
                "priority": "high",
                "title": "Resolve Navigation Bottlenecks",
                "description": f"Found {len(high_impact_bottlenecks)} high-impact navigation bottlenecks",
                "impact": "Improved test parallelization and reduced dependencies",
                "implementation": [
                    "Optimize authentication flows",
                    "Implement navigation shortcuts",
                    "Cache navigation states"
                ]
            })

        # Recommendation 3: Improve shallow navigation
        depth_analysis = pattern_analysis.get("navigation_depth", {})
        shallow_ratio = depth_analysis.get("shallow", 0) / total_flows

        if shallow_ratio > 0.7:  # More than 70% shallow navigation
            recommendations.append({
                "type": "coverage_improvement",
                "priority": "medium",
                "title": "Increase Navigation Depth Coverage",
                "description": "Tests focus too heavily on shallow navigation",
                "impact": "Better coverage of deep application flows",
                "implementation": [
                    "Add end-to-end journey tests",
                    "Test multi-step workflows",
                    "Include edge case navigation paths"
                ]
            })

        return recommendations

    def _calculate_navigation_metrics(self, navigation_flows: List[Dict[str, Any]],
                                    pattern_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate navigation intelligence metrics"""

        if not navigation_flows:
            return {"error": "No navigation flows to analyze"}

        total_steps = sum(len(flow.get("navigation_steps", [])) for flow in navigation_flows)
        total_runtime = sum(flow.get("estimated_runtime", 30) for flow in navigation_flows)

        metrics = {
            "flow_count": len(navigation_flows),
            "total_navigation_steps": total_steps,
            "average_steps_per_flow": total_steps / len(navigation_flows),
            "total_estimated_runtime": total_runtime,
            "average_runtime_per_flow": total_runtime / len(navigation_flows),
            "pattern_diversity": len(pattern_analysis.get("pattern_types", {})),
            "navigation_efficiency": self._calculate_navigation_efficiency(navigation_flows),
            "automation_readiness": self._assess_automation_readiness(navigation_flows)
        }

        return metrics

    def _calculate_navigation_efficiency(self, navigation_flows: List[Dict[str, Any]]) -> float:
        """Calculate navigation efficiency score"""

        if not navigation_flows:
            return 0.0

        efficiency_scores = []

        for flow in navigation_flows:
            steps = flow.get("navigation_steps", [])
            runtime = flow.get("estimated_runtime", 30)

            # Basic efficiency = steps per minute
            steps_per_minute = len(steps) / (runtime / 60) if runtime > 0 else 0

            # Normalize to 0-1 scale (assume 10 steps per minute is optimal)
            efficiency = min(steps_per_minute / 10.0, 1.0)
            efficiency_scores.append(efficiency)

        return sum(efficiency_scores) / len(efficiency_scores)

    def _assess_automation_readiness(self, navigation_flows: List[Dict[str, Any]]) -> float:
        """Assess how ready navigation flows are for automation"""

        if not navigation_flows:
            return 0.0

        readiness_scores = []

        for flow in navigation_flows:
            score = 1.0
            steps = flow.get("navigation_steps", [])

            for step in steps:
                target = step.get("target", "")

                # Penalize complex selectors
                if len(target.split()) > 2:
                    score *= 0.9

                # Reward test-friendly selectors
                if "data-testid" in target:
                    score *= 1.1
                elif "#" in target:
                    score *= 1.05

            readiness_scores.append(min(score, 1.0))

        return sum(readiness_scores) / len(readiness_scores)

    def _assess_flow_complexity(self, navigation_flows: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Assess overall flow complexity"""

        complexity_scores = {"simple": 0, "moderate": 0, "complex": 0}

        for flow in navigation_flows:
            steps = flow.get("navigation_steps", [])
            step_count = len(steps)

            # Assess complexity based on step count and pattern
            if step_count <= 3:
                complexity_scores["simple"] += 1
            elif step_count <= 7:
                complexity_scores["moderate"] += 1
            else:
                complexity_scores["complex"] += 1

        return complexity_scores

    def _identify_common_paths(self, navigation_flows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Identify common navigation paths"""

        path_frequency = {}

        for flow in navigation_flows:
            steps = flow.get("navigation_steps", [])

            # Create path signature
            path_signature = " -> ".join(step.get("target", "unknown") for step in steps)

            if path_signature not in path_frequency:
                path_frequency[path_signature] = {
                    "path": path_signature,
                    "frequency": 0,
                    "flows": []
                }

            path_frequency[path_signature]["frequency"] += 1
            path_frequency[path_signature]["flows"].append(flow.get("flow_id"))

        # Return top 5 common paths
        common_paths = sorted(path_frequency.values(), key=lambda x: x["frequency"], reverse=True)
        return common_paths[:5]

    def _identify_critical_paths(self, navigation_flows: List[Dict[str, Any]]) -> List[str]:
        """Identify critical navigation paths"""

        critical_keywords = ["login", "auth", "checkout", "payment", "signup", "register"]
        critical_paths = []

        for flow in navigation_flows:
            for step in flow.get("navigation_steps", []):
                target = step.get("target", "").lower()

                if any(keyword in target for keyword in critical_keywords):
                    if target not in critical_paths:
                        critical_paths.append(target)

        return critical_paths

    def _calculate_efficiency_score(self, pattern_analysis: Dict[str, Any]) -> float:
        """Calculate overall navigation efficiency score"""

        pattern_types = pattern_analysis.get("pattern_types", {})
        if not pattern_types:
            return 0.5

        # Weight patterns by efficiency
        efficiency_weights = {
            "linear": 1.0,
            "hub_spoke": 0.8,
            "hierarchical": 0.7,
            "modal": 0.6,
            "mesh": 0.4
        }

        total_flows = sum(pattern_types.values())
        weighted_score = 0

        for pattern, count in pattern_types.items():
            weight = efficiency_weights.get(pattern, 0.5)
            weighted_score += (count / total_flows) * weight

        return weighted_score

    def _identify_coverage_gaps(self, navigation_flows: List[Dict[str, Any]]) -> List[str]:
        """Identify navigation coverage gaps"""

        gaps = []

        # Check for missing common navigation patterns
        all_targets = set()
        for flow in navigation_flows:
            for step in flow.get("navigation_steps", []):
                all_targets.add(step.get("target", ""))

        # Common navigation elements that should be tested
        expected_elements = ["nav", "menu", "footer", "header", "sidebar", "breadcrumb"]

        for element in expected_elements:
            if not any(element in target.lower() for target in all_targets):
                gaps.append(f"Missing {element} navigation tests")

        return gaps

    def _identify_automation_opportunities(self, navigation_flows: List[Dict[str, Any]]) -> List[str]:
        """Identify automation opportunities"""

        opportunities = []

        # Analyze for automation potential
        high_frequency_paths = self._identify_common_paths(navigation_flows)

        if len(high_frequency_paths) > 3:
            opportunities.append("High-frequency paths suitable for test automation")

        # Check for repetitive patterns
        total_flows = len(navigation_flows)
        if total_flows > 10:
            opportunities.append("Large flow volume suitable for automated regression testing")

        return opportunities

    def _store_navigation_intelligence(self, analysis_id: str, pattern_analysis: Dict[str, Any],
                                     bottlenecks: List[Dict[str, Any]]) -> None:
        """Store navigation intelligence in graph database"""

        if not self.db_manager or not self.db_manager.graph_db:
            return

        try:
            # Store navigation patterns as nodes
            for pattern_type, count in pattern_analysis.get("pattern_types", {}).items():
                self.db_manager.graph_db.create_navigation_pattern_node(
                    pattern_id=f"{analysis_id}_{pattern_type}",
                    pattern_type=pattern_type,
                    occurrence_count=count,
                    metadata={
                        "analysis_id": analysis_id,
                        "created_at": datetime.now().isoformat()
                    }
                )

            # Store bottlenecks as nodes
            for i, bottleneck in enumerate(bottlenecks):
                self.db_manager.graph_db.create_bottleneck_node(
                    bottleneck_id=f"{analysis_id}_bottleneck_{i}",
                    target=bottleneck.get("target", ""),
                    bottleneck_type=bottleneck.get("bottleneck_type", "unknown"),
                    metadata=bottleneck
                )

        except Exception as e:
            logger.warning(f"⚠️ Could not store navigation intelligence: {e}")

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