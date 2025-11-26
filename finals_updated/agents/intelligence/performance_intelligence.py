#!/usr/bin/env python3
"""
Performance Intelligence Agent
Analyzes performance patterns and optimizes test execution
"""

import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class PerformanceIntelligenceAgent(LayeredAgent):
    """
    Performance Intelligence Agent - Intelligence Layer

    Capabilities:
    - Analyze test execution performance patterns
    - Optimize test runtime and resource usage
    - Detect performance bottlenecks
    - Generate performance improvement recommendations
    - Monitor test execution efficiency
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Performance Intelligence Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.INTELLIGENCE,
            dependencies=["failure_intelligence"],
            max_concurrent_tasks=2,
            timeout_seconds=180
        )

        capabilities = [
            AgentCapability(
                name="analyze_performance_patterns",
                description="Analyze performance patterns in test execution",
                input_schema={
                    "type": "object",
                    "properties": {
                        "failure_analysis": {"type": "object"},
                        "navigation_analysis": {"type": "object"},
                        "script_result": {"type": "object"}
                    },
                    "required": ["script_result"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "performance_analysis_id": {"type": "string"},
                        "performance_metrics": {"type": "object"},
                        "optimization_recommendations": {"type": "array"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="performance_intelligence",
            agent_name="Performance Intelligence",
            config=agent_config,
            capabilities=capabilities
        )

        # Performance analysis thresholds
        self.performance_thresholds = {
            "execution_time": {"fast": 30, "moderate": 120, "slow": 300},
            "step_count": {"simple": 5, "moderate": 15, "complex": 30},
            "selector_complexity": {"simple": 1.0, "moderate": 1.5, "complex": 2.0},
            "parallelization": {"low": 0.3, "medium": 0.6, "high": 0.8}
        }

        # Performance optimization patterns
        self.optimization_patterns = {
            "parallel_execution": {
                "description": "Execute independent tests in parallel",
                "impact": "high",
                "complexity": "medium"
            },
            "selective_execution": {
                "description": "Run only changed/affected tests",
                "impact": "high",
                "complexity": "low"
            },
            "test_data_optimization": {
                "description": "Optimize test data setup and cleanup",
                "impact": "medium",
                "complexity": "medium"
            },
            "browser_optimization": {
                "description": "Optimize browser startup and configuration",
                "impact": "medium",
                "complexity": "low"
            },
            "step_consolidation": {
                "description": "Consolidate redundant test steps",
                "impact": "medium",
                "complexity": "high"
            }
        }

        logger.info("⚡ Performance Intelligence Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "analyze_performance_patterns":
                    return self._handle_performance_analysis_request(message)

        except Exception as e:
            logger.error(f"❌ Performance Intelligence error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_performance_analysis_request(self, message: AgentMessage) -> AgentMessage:
        """Handle performance analysis request"""
        content = message.content
        payload = content.get("payload", {})

        failure_analysis = payload.get("failure_analysis")
        navigation_analysis = payload.get("navigation_analysis")
        script_result = payload.get("script_result")

        if not script_result:
            return self._create_error_response(message, "script_result is required")

        logger.info("⚡ Analyzing performance patterns in test scripts")

        try:
            performance_analysis = self._analyze_performance_patterns(
                failure_analysis, navigation_analysis, script_result
            )

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Test Executor (Execution Layer)
            return AgentMessage(
                id=f"performance_analysis_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="test_executor",
                message_type=MessageType.REQUEST,
                content={
                    "action": "execute_tests",
                    "payload": {
                        "performance_analysis": performance_analysis,
                        "script_result": script_result,
                        "optimization_applied": True
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Performance analysis failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _analyze_performance_patterns(self, failure_analysis: Optional[Dict[str, Any]],
                                    navigation_analysis: Optional[Dict[str, Any]],
                                    script_result: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze performance patterns in test execution"""

        performance_analysis_id = f"perf_analysis_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        generated_scripts = script_result.get("generated_scripts", [])

        # Analyze individual script performance
        script_performance = self._analyze_script_performance(generated_scripts)

        # Analyze execution patterns
        execution_patterns = self._analyze_execution_patterns(generated_scripts, navigation_analysis)

        # Detect performance bottlenecks
        bottlenecks = self._detect_performance_bottlenecks(generated_scripts, failure_analysis)

        # Generate optimization recommendations
        optimizations = self._generate_performance_optimizations(
            script_performance, execution_patterns, bottlenecks
        )

        # Calculate performance metrics
        performance_metrics = self._calculate_performance_metrics(generated_scripts, script_performance)

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        performance_analysis = {
            "performance_analysis_id": performance_analysis_id,
            "script_generation_id": script_result.get("script_generation_id"),
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "performance_metrics": performance_metrics,
            "script_performance": script_performance,
            "execution_patterns": execution_patterns,
            "performance_bottlenecks": bottlenecks,
            "optimization_recommendations": optimizations,
            "performance_insights": {
                "total_estimated_runtime": performance_metrics.get("total_estimated_runtime", 0),
                "parallelization_potential": self._assess_parallelization_potential(generated_scripts),
                "optimization_impact": self._estimate_optimization_impact(optimizations),
                "resource_requirements": self._estimate_resource_requirements(generated_scripts)
            }
        }

        logger.info(f"✅ Performance analysis completed in {analysis_duration:.2f}s")
        return performance_analysis

    def _analyze_script_performance(self, generated_scripts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Analyze performance characteristics of individual scripts"""

        script_performance = []

        for script in generated_scripts:
            if script.get("script_type") == "test":
                perf_analysis = self._analyze_individual_script(script)
                script_performance.append(perf_analysis)

        return script_performance

    def _analyze_individual_script(self, script: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze performance of individual script"""

        script_content = script.get("script_content", "")
        estimated_runtime = script.get("estimated_runtime", 30)

        # Count performance-impacting elements
        step_count = self._count_script_steps(script_content)
        wait_count = script_content.lower().count("wait")
        navigation_count = script_content.lower().count("goto") + script_content.lower().count("visit")
        click_count = script_content.lower().count("click")
        type_count = script_content.lower().count("type") + script_content.lower().count("fill")

        # Assess complexity factors
        complexity_score = self._calculate_complexity_score(step_count, wait_count, navigation_count)

        # Classify performance tier
        performance_tier = self._classify_performance_tier(estimated_runtime, complexity_score)

        return {
            "script_id": script.get("script_id"),
            "script_name": script.get("script_name"),
            "framework": script.get("framework"),
            "estimated_runtime": estimated_runtime,
            "performance_metrics": {
                "step_count": step_count,
                "wait_count": wait_count,
                "navigation_count": navigation_count,
                "click_count": click_count,
                "type_count": type_count,
                "complexity_score": complexity_score
            },
            "performance_tier": performance_tier,
            "optimization_opportunities": self._identify_script_optimizations(script_content),
            "parallelization_friendly": self._is_parallelization_friendly(script_content)
        }

    def _count_script_steps(self, script_content: str) -> int:
        """Count the number of test steps in script"""
        # Simple heuristic: count lines that look like test actions
        lines = script_content.split('\n')
        step_indicators = ['await', 'cy.', 'driver.', 'click', 'type', 'visit', 'goto', 'wait']

        step_count = 0
        for line in lines:
            line_lower = line.strip().lower()
            if any(indicator in line_lower for indicator in step_indicators):
                step_count += 1

        return step_count

    def _calculate_complexity_score(self, step_count: int, wait_count: int, navigation_count: int) -> float:
        """Calculate complexity score for script"""

        base_score = step_count * 0.1
        wait_penalty = wait_count * 0.2
        navigation_penalty = navigation_count * 0.3

        return base_score + wait_penalty + navigation_penalty

    def _classify_performance_tier(self, estimated_runtime: int, complexity_score: float) -> str:
        """Classify script into performance tier"""

        thresholds = self.performance_thresholds

        if estimated_runtime <= thresholds["execution_time"]["fast"] and complexity_score <= 1.0:
            return "fast"
        elif estimated_runtime <= thresholds["execution_time"]["moderate"] and complexity_score <= 2.0:
            return "moderate"
        else:
            return "slow"

    def _identify_script_optimizations(self, script_content: str) -> List[str]:
        """Identify optimization opportunities in script"""

        optimizations = []

        # Check for hard-coded waits
        if "sleep(" in script_content or "wait(" in script_content:
            optimizations.append("Replace hard-coded waits with explicit waits")

        # Check for redundant navigation
        navigation_count = script_content.lower().count("goto") + script_content.lower().count("visit")
        if navigation_count > 2:
            optimizations.append("Consolidate navigation steps")

        # Check for repeated selectors
        if script_content.count("[data-testid") < script_content.count("querySelector"):
            optimizations.append("Use more efficient selectors")

        # Check for missing parallelization opportunities
        if "async" not in script_content and "await" in script_content:
            optimizations.append("Consider parallel execution of independent actions")

        return optimizations

    def _is_parallelization_friendly(self, script_content: str) -> bool:
        """Check if script is suitable for parallel execution"""

        # Scripts with no shared state are parallelization-friendly
        shared_state_indicators = ["localStorage", "sessionStorage", "global", "window."]

        has_shared_state = any(indicator in script_content for indicator in shared_state_indicators)

        # Scripts with minimal navigation are more parallelization-friendly
        navigation_count = script_content.lower().count("goto") + script_content.lower().count("visit")
        minimal_navigation = navigation_count <= 2

        return not has_shared_state and minimal_navigation

    def _analyze_execution_patterns(self, generated_scripts: List[Dict[str, Any]],
                                  navigation_analysis: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze execution patterns across all scripts"""

        frameworks = {}
        performance_tiers = {"fast": 0, "moderate": 0, "slow": 0}
        parallelizable_count = 0

        for script in generated_scripts:
            if script.get("script_type") == "test":
                # Count frameworks
                framework = script.get("framework", "unknown")
                frameworks[framework] = frameworks.get(framework, 0) + 1

                # Analyze performance characteristics
                content = script.get("script_content", "")
                runtime = script.get("estimated_runtime", 30)

                if runtime <= 30:
                    performance_tiers["fast"] += 1
                elif runtime <= 120:
                    performance_tiers["moderate"] += 1
                else:
                    performance_tiers["slow"] += 1

                # Check parallelization potential
                if self._is_parallelization_friendly(content):
                    parallelizable_count += 1

        execution_patterns = {
            "framework_distribution": frameworks,
            "performance_distribution": performance_tiers,
            "total_test_scripts": len([s for s in generated_scripts if s.get("script_type") == "test"]),
            "parallelizable_tests": parallelizable_count,
            "parallelization_ratio": parallelizable_count / len(generated_scripts) if generated_scripts else 0,
            "execution_strategy": self._recommend_execution_strategy(performance_tiers, parallelizable_count)
        }

        # Integrate navigation analysis if available
        if navigation_analysis:
            navigation_metrics = navigation_analysis.get("navigation_metrics", {})
            execution_patterns["navigation_integration"] = {
                "navigation_efficiency": navigation_metrics.get("navigation_efficiency", 0.5),
                "pattern_complexity": len(navigation_analysis.get("navigation_patterns", {}).get("pattern_analysis", {}).get("pattern_types", {}))
            }

        return execution_patterns

    def _recommend_execution_strategy(self, performance_tiers: Dict[str, int], parallelizable_count: int) -> str:
        """Recommend execution strategy based on performance analysis"""

        total_tests = sum(performance_tiers.values())
        if total_tests == 0:
            return "sequential"

        fast_ratio = performance_tiers["fast"] / total_tests
        parallel_ratio = parallelizable_count / total_tests if total_tests > 0 else 0

        if parallel_ratio > 0.7 and fast_ratio > 0.5:
            return "high_parallelization"
        elif parallel_ratio > 0.4:
            return "moderate_parallelization"
        elif fast_ratio > 0.7:
            return "sequential_optimized"
        else:
            return "sequential_with_batching"

    def _detect_performance_bottlenecks(self, generated_scripts: List[Dict[str, Any]],
                                       failure_analysis: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect performance bottlenecks in test suite"""

        bottlenecks = []

        # Analyze script runtime distribution
        runtimes = [script.get("estimated_runtime", 30) for script in generated_scripts if script.get("script_type") == "test"]
        if runtimes:
            avg_runtime = sum(runtimes) / len(runtimes)
            max_runtime = max(runtimes)

            # Detect long-running tests
            if max_runtime > avg_runtime * 3:  # More than 3x average
                long_tests = [s for s in generated_scripts
                            if s.get("estimated_runtime", 30) > avg_runtime * 2]

                bottlenecks.append({
                    "type": "long_running_tests",
                    "severity": "high",
                    "description": f"{len(long_tests)} tests significantly exceed average runtime",
                    "impact": f"May increase total execution time by {sum(s.get('estimated_runtime', 30) for s in long_tests)} seconds",
                    "affected_tests": [s.get("script_id") for s in long_tests],
                    "recommended_action": "Optimize or break down long-running tests"
                })

        # Check for shared resource contention
        shared_resources = self._identify_shared_resources(generated_scripts)
        if shared_resources:
            bottlenecks.append({
                "type": "shared_resource_contention",
                "severity": "medium",
                "description": f"Tests share {len(shared_resources)} common resources",
                "impact": "May limit parallelization effectiveness",
                "shared_resources": shared_resources,
                "recommended_action": "Implement resource isolation or sequencing"
            })

        # Integrate failure analysis bottlenecks
        if failure_analysis:
            high_risk_tests = [
                p for p in failure_analysis.get("failure_predictions", [])
                if p.get("risk_level") == "high"
            ]

            if high_risk_tests:
                bottlenecks.append({
                    "type": "failure_prone_tests",
                    "severity": "high",
                    "description": f"{len(high_risk_tests)} tests have high failure risk",
                    "impact": "May require retries and increase execution time",
                    "affected_tests": [t.get("script_id") for t in high_risk_tests],
                    "recommended_action": "Implement retry logic and improve test resilience"
                })

        return bottlenecks

    def _identify_shared_resources(self, generated_scripts: List[Dict[str, Any]]) -> List[str]:
        """Identify shared resources across tests"""

        shared_resources = []

        # Check for common patterns that indicate shared resources
        all_content = " ".join(script.get("script_content", "") for script in generated_scripts)

        shared_patterns = {
            "authentication": ["login", "auth", "signin"],
            "database": ["database", "db", "sql"],
            "external_api": ["api", "fetch", "xhr"],
            "file_system": ["file", "upload", "download"],
            "browser_state": ["localStorage", "sessionStorage", "cookies"]
        }

        for resource_type, indicators in shared_patterns.items():
            if any(indicator in all_content.lower() for indicator in indicators):
                shared_resources.append(resource_type)

        return shared_resources

    def _generate_performance_optimizations(self, script_performance: List[Dict[str, Any]],
                                          execution_patterns: Dict[str, Any],
                                          bottlenecks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate performance optimization recommendations"""

        optimizations = []

        # Optimization 1: Parallelization
        parallelizable_ratio = execution_patterns.get("parallelization_ratio", 0)
        if parallelizable_ratio > 0.3:
            optimizations.append({
                "type": "parallelization",
                "priority": "high",
                "title": "Implement Parallel Test Execution",
                "description": f"{parallelizable_ratio:.1%} of tests can run in parallel",
                "estimated_improvement": f"Reduce execution time by {parallelizable_ratio * 50:.0f}%",
                "implementation": [
                    "Configure test runner for parallel execution",
                    "Ensure test isolation",
                    "Implement proper resource management"
                ]
            })

        # Optimization 2: Fast test prioritization
        performance_dist = execution_patterns.get("performance_distribution", {})
        fast_tests = performance_dist.get("fast", 0)
        total_tests = sum(performance_dist.values())

        if fast_tests > total_tests * 0.4:  # More than 40% fast tests
            optimizations.append({
                "type": "test_prioritization",
                "priority": "medium",
                "title": "Prioritize Fast Tests in CI",
                "description": f"{fast_tests} fast tests can provide quick feedback",
                "estimated_improvement": "Faster feedback in development workflow",
                "implementation": [
                    "Create fast test suite for CI",
                    "Run comprehensive tests nightly",
                    "Implement test categorization"
                ]
            })

        # Optimization 3: Address bottlenecks
        high_severity_bottlenecks = [b for b in bottlenecks if b.get("severity") == "high"]
        if high_severity_bottlenecks:
            optimizations.append({
                "type": "bottleneck_resolution",
                "priority": "critical",
                "title": "Resolve Performance Bottlenecks",
                "description": f"Found {len(high_severity_bottlenecks)} critical performance issues",
                "estimated_improvement": "Significant reduction in execution time",
                "implementation": [
                    "Optimize long-running tests",
                    "Implement retry strategies",
                    "Improve test data management"
                ]
            })

        # Optimization 4: Framework consolidation
        frameworks = execution_patterns.get("framework_distribution", {})
        if len(frameworks) > 2:
            optimizations.append({
                "type": "framework_consolidation",
                "priority": "low",
                "title": "Consider Framework Consolidation",
                "description": f"Tests use {len(frameworks)} different frameworks",
                "estimated_improvement": "Reduced maintenance and setup overhead",
                "implementation": [
                    "Evaluate framework standardization",
                    "Migrate to preferred framework",
                    "Consolidate test utilities"
                ]
            })

        return optimizations

    def _calculate_performance_metrics(self, generated_scripts: List[Dict[str, Any]],
                                     script_performance: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate comprehensive performance metrics"""

        test_scripts = [s for s in generated_scripts if s.get("script_type") == "test"]
        total_runtime = sum(script.get("estimated_runtime", 30) for script in test_scripts)

        if not test_scripts:
            return {"error": "No test scripts to analyze"}

        # Calculate efficiency metrics
        avg_runtime = total_runtime / len(test_scripts)
        parallelizable_tests = len([s for s in script_performance if s.get("parallelization_friendly", False)])

        metrics = {
            "total_test_scripts": len(test_scripts),
            "total_estimated_runtime": total_runtime,
            "average_runtime_per_test": avg_runtime,
            "parallelizable_tests": parallelizable_tests,
            "parallelization_potential": parallelizable_tests / len(test_scripts) if test_scripts else 0,
            "performance_distribution": {
                "fast_tests": len([s for s in script_performance if s.get("performance_tier") == "fast"]),
                "moderate_tests": len([s for s in script_performance if s.get("performance_tier") == "moderate"]),
                "slow_tests": len([s for s in script_performance if s.get("performance_tier") == "slow"])
            },
            "complexity_metrics": {
                "total_steps": sum(s.get("performance_metrics", {}).get("step_count", 0) for s in script_performance),
                "average_complexity": sum(s.get("performance_metrics", {}).get("complexity_score", 0) for s in script_performance) / len(script_performance) if script_performance else 0
            },
            "optimization_potential": self._calculate_optimization_potential(script_performance)
        }

        return metrics

    def _calculate_optimization_potential(self, script_performance: List[Dict[str, Any]]) -> float:
        """Calculate overall optimization potential"""

        if not script_performance:
            return 0.0

        optimization_scores = []

        for script in script_performance:
            opportunities = script.get("optimization_opportunities", [])
            parallelizable = script.get("parallelization_friendly", False)

            # Base score from optimization opportunities
            opp_score = min(len(opportunities) * 0.2, 1.0)

            # Bonus for parallelization potential
            if parallelizable:
                opp_score += 0.3

            optimization_scores.append(min(opp_score, 1.0))

        return sum(optimization_scores) / len(optimization_scores)

    def _assess_parallelization_potential(self, generated_scripts: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Assess overall parallelization potential"""

        test_scripts = [s for s in generated_scripts if s.get("script_type") == "test"]
        if not test_scripts:
            return {"potential": "none", "reason": "No test scripts"}

        parallelizable = len([s for s in test_scripts if self._is_parallelization_friendly(s.get("script_content", ""))])
        ratio = parallelizable / len(test_scripts)

        if ratio >= 0.8:
            return {"potential": "high", "ratio": ratio, "parallelizable_tests": parallelizable}
        elif ratio >= 0.5:
            return {"potential": "medium", "ratio": ratio, "parallelizable_tests": parallelizable}
        elif ratio >= 0.2:
            return {"potential": "low", "ratio": ratio, "parallelizable_tests": parallelizable}
        else:
            return {"potential": "none", "ratio": ratio, "parallelizable_tests": parallelizable}

    def _estimate_optimization_impact(self, optimizations: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Estimate impact of proposed optimizations"""

        impact_estimates = {
            "time_reduction": "0-20%",
            "resource_efficiency": "moderate",
            "maintenance_reduction": "low"
        }

        high_impact_count = len([o for o in optimizations if o.get("priority") == "high"])
        critical_count = len([o for o in optimizations if o.get("priority") == "critical"])

        if critical_count > 0:
            impact_estimates["time_reduction"] = "30-60%"
            impact_estimates["resource_efficiency"] = "high"
        elif high_impact_count > 2:
            impact_estimates["time_reduction"] = "20-40%"
            impact_estimates["resource_efficiency"] = "high"
        elif high_impact_count > 0:
            impact_estimates["time_reduction"] = "10-30%"

        return impact_estimates

    def _estimate_resource_requirements(self, generated_scripts: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Estimate resource requirements for test execution"""

        test_scripts = [s for s in generated_scripts if s.get("script_type") == "test"]
        frameworks = set(script.get("framework", "unknown") for script in test_scripts)

        # Estimate based on script count and complexity
        browser_instances = min(len(test_scripts), 4)  # Assume max 4 parallel browsers
        memory_per_browser = 512  # MB
        estimated_memory = browser_instances * memory_per_browser

        return {
            "browser_instances": browser_instances,
            "estimated_memory_mb": estimated_memory,
            "cpu_cores": min(browser_instances, 4),
            "frameworks": list(frameworks),
            "scaling_recommendation": self._get_scaling_recommendation(len(test_scripts))
        }

    def _get_scaling_recommendation(self, test_count: int) -> str:
        """Get scaling recommendation based on test count"""

        if test_count <= 10:
            return "single_machine"
        elif test_count <= 50:
            return "multi_core_single_machine"
        elif test_count <= 200:
            return "distributed_execution"
        else:
            return "cloud_based_scaling"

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