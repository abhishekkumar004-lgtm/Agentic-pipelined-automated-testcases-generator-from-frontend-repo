#!/usr/bin/env python3
"""
QA Feedback Processor Agent
Processes QA feedback and test execution results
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


class QAFeedbackProcessorAgent(LayeredAgent):
    """
    QA Feedback Processor Agent - Execution & Feedback Layer

    Capabilities:
    - Process test execution feedback
    - Analyze test failures and patterns
    - Collect QA insights and recommendations
    - Generate improvement suggestions
    - Track test quality metrics over time
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize QA Feedback Processor Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.EXECUTION_FEEDBACK,
            dependencies=["test_executor"],
            max_concurrent_tasks=2,
            timeout_seconds=300
        )

        capabilities = [
            AgentCapability(
                name="process_execution_feedback",
                description="Process feedback from test execution",
                input_schema={
                    "type": "object",
                    "properties": {
                        "execution_result": {"type": "object"},
                        "performance_analysis": {"type": "object"},
                        "script_result": {"type": "object"}
                    },
                    "required": ["execution_result"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "feedback_analysis_id": {"type": "string"},
                        "qa_insights": {"type": "object"},
                        "improvement_recommendations": {"type": "array"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="qa_feedback_processor",
            agent_name="QA Feedback Processor",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}

        # Initialize database manager for feedback storage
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
            logger.info("💬 QA Feedback Processor connected to databases")
        except Exception as e:
            logger.warning(f"⚠️ Could not connect to databases: {e}")
            self.db_manager = None

        # QA feedback categories
        self.feedback_categories = {
            "test_quality": {
                "description": "Overall test quality assessment",
                "metrics": ["coverage", "reliability", "maintainability"]
            },
            "execution_performance": {
                "description": "Test execution performance feedback",
                "metrics": ["speed", "resource_usage", "stability"]
            },
            "test_design": {
                "description": "Test design and structure feedback",
                "metrics": ["clarity", "modularity", "reusability"]
            },
            "automation_effectiveness": {
                "description": "Test automation effectiveness",
                "metrics": ["roi", "maintenance_cost", "coverage_gaps"]
            }
        }

        logger.info("💬 QA Feedback Processor Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "process_execution_feedback":
                    return self._handle_feedback_processing_request(message)

        except Exception as e:
            logger.error(f"❌ QA Feedback Processor error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_feedback_processing_request(self, message: AgentMessage) -> AgentMessage:
        """Handle feedback processing request"""
        content = message.content
        payload = content.get("payload", {})

        execution_result = payload.get("execution_result")
        performance_analysis = payload.get("performance_analysis")
        script_result = payload.get("script_result")

        if not execution_result:
            return self._create_error_response(message, "execution_result is required")

        logger.info(f"💬 Processing feedback from execution: {execution_result.get('execution_id')}")

        try:
            feedback_analysis = self._process_execution_feedback(execution_result, performance_analysis, script_result)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Learning Engine
            return AgentMessage(
                id=f"feedback_analysis_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="learning_engine",
                message_type=MessageType.REQUEST,
                content={
                    "action": "learn_from_feedback",
                    "payload": {
                        "feedback_analysis": feedback_analysis,
                        "execution_result": execution_result,
                        "performance_analysis": performance_analysis
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Feedback processing failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _process_execution_feedback(self, execution_result: Dict[str, Any],
                                   performance_analysis: Optional[Dict[str, Any]],
                                   script_result: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Process feedback from test execution"""

        feedback_analysis_id = f"feedback_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        execution_results = execution_result.get("execution_results", {})
        execution_report = execution_result.get("execution_report", {})

        # Analyze test execution results
        test_quality_analysis = self._analyze_test_quality(execution_results)

        # Analyze performance feedback
        performance_feedback = self._analyze_performance_feedback(execution_results, performance_analysis)

        # Analyze test design feedback
        design_feedback = self._analyze_test_design(execution_results, script_result)

        # Generate QA insights
        qa_insights = self._generate_qa_insights(test_quality_analysis, performance_feedback, design_feedback)

        # Generate improvement recommendations
        improvement_recommendations = self._generate_improvement_recommendations(
            qa_insights, execution_results, performance_analysis
        )

        # Store feedback in databases
        if self.db_manager:
            self._store_feedback_data(feedback_analysis_id, qa_insights, improvement_recommendations)

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        feedback_analysis = {
            "feedback_analysis_id": feedback_analysis_id,
            "execution_id": execution_result.get("execution_id"),
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "qa_insights": qa_insights,
            "improvement_recommendations": improvement_recommendations,
            "feedback_summary": {
                "overall_quality_score": self._calculate_overall_quality_score(qa_insights),
                "critical_issues_count": len([rec for rec in improvement_recommendations if rec.get("priority") == "critical"]),
                "automation_effectiveness": qa_insights.get("automation_effectiveness", {}).get("effectiveness_score", 0),
                "recommended_actions": len(improvement_recommendations)
            }
        }

        logger.info(f"✅ Feedback analysis completed in {analysis_duration:.2f}s")
        return feedback_analysis

    def _analyze_test_quality(self, execution_results: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze test quality metrics"""

        summary = execution_results.get("summary", {})
        test_results = execution_results.get("test_results", [])

        # Calculate basic quality metrics
        total_tests = summary.get("total_tests", 0)
        passed_tests = summary.get("passed_tests", 0)
        failed_tests = summary.get("failed_tests", 0)
        success_rate = summary.get("success_rate", 0)

        # Analyze failure patterns
        failure_analysis = self._analyze_failure_patterns(test_results)

        # Assess test reliability
        reliability_score = self._assess_test_reliability(test_results, success_rate)

        # Assess test coverage (estimated)
        coverage_assessment = self._estimate_test_coverage(test_results)

        quality_analysis = {
            "basic_metrics": {
                "total_tests": total_tests,
                "success_rate": success_rate,
                "failure_rate": (failed_tests / total_tests * 100) if total_tests > 0 else 0,
                "reliability_score": reliability_score
            },
            "failure_analysis": failure_analysis,
            "coverage_assessment": coverage_assessment,
            "quality_indicators": {
                "has_consistent_results": self._check_result_consistency(test_results),
                "has_good_error_reporting": self._check_error_reporting_quality(test_results),
                "has_appropriate_test_duration": self._check_test_duration_appropriateness(test_results)
            }
        }

        return quality_analysis

    def _analyze_failure_patterns(self, test_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze patterns in test failures"""

        failed_tests = [test for test in test_results if test.get("status") != "passed"]

        failure_patterns = {
            "total_failures": len(failed_tests),
            "failure_types": {},
            "common_error_patterns": [],
            "framework_specific_failures": {}
        }

        for test in failed_tests:
            # Categorize by framework
            framework = test.get("framework", "unknown")
            if framework not in failure_patterns["framework_specific_failures"]:
                failure_patterns["framework_specific_failures"][framework] = 0
            failure_patterns["framework_specific_failures"][framework] += 1

            # Analyze error messages for patterns
            error_message = test.get("error_message", "")
            if error_message:
                error_type = self._categorize_error(error_message)
                failure_patterns["failure_types"][error_type] = failure_patterns["failure_types"].get(error_type, 0) + 1

        return failure_patterns

    def _categorize_error(self, error_message: str) -> str:
        """Categorize error type based on error message"""

        error_message_lower = error_message.lower()

        error_categories = {
            "timeout": ["timeout", "timed out", "wait"],
            "element_not_found": ["not found", "no such element", "element does not exist"],
            "assertion_failed": ["assertion", "expected", "actual"],
            "network": ["network", "connection", "xhr", "fetch"],
            "browser": ["browser", "webdriver", "session"],
            "script": ["script error", "javascript", "syntax"]
        }

        for category, keywords in error_categories.items():
            if any(keyword in error_message_lower for keyword in keywords):
                return category

        return "unknown"

    def _assess_test_reliability(self, test_results: List[Dict[str, Any]], success_rate: float) -> float:
        """Assess test reliability based on results"""

        if not test_results:
            return 0.0

        # Base reliability on success rate
        reliability = success_rate / 100.0

        # Adjust based on consistency of test durations
        durations = [test.get("duration", 0) for test in test_results if test.get("duration")]
        if durations:
            avg_duration = sum(durations) / len(durations)
            duration_variance = sum((d - avg_duration) ** 2 for d in durations) / len(durations)
            consistency_factor = 1.0 / (1.0 + duration_variance / avg_duration) if avg_duration > 0 else 1.0
            reliability *= consistency_factor

        return min(reliability, 1.0)

    def _estimate_test_coverage(self, test_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Estimate test coverage based on test results"""

        frameworks = set(test.get("framework", "unknown") for test in test_results)
        test_names = [test.get("test_name", "") for test in test_results]

        # Estimate coverage based on test name diversity
        unique_components = set()
        for name in test_names:
            # Extract component names from test names
            parts = name.lower().split()
            for part in parts:
                if "component" in part or len(part) > 5:  # Likely component name
                    unique_components.add(part)

        coverage_assessment = {
            "estimated_component_coverage": len(unique_components),
            "framework_coverage": len(frameworks),
            "test_type_diversity": self._assess_test_type_diversity(test_names),
            "coverage_completeness": "partial"  # Default assessment
        }

        # Estimate completeness
        if len(unique_components) > 10 and len(frameworks) >= 2:
            coverage_assessment["coverage_completeness"] = "comprehensive"
        elif len(unique_components) > 5:
            coverage_assessment["coverage_completeness"] = "moderate"

        return coverage_assessment

    def _assess_test_type_diversity(self, test_names: List[str]) -> Dict[str, int]:
        """Assess diversity of test types"""

        test_types = {"unit": 0, "integration": 0, "e2e": 0, "ui": 0, "api": 0}

        for name in test_names:
            name_lower = name.lower()
            if any(keyword in name_lower for keyword in ["main", "flow", "journey"]):
                test_types["e2e"] += 1
            elif any(keyword in name_lower for keyword in ["error", "edge"]):
                test_types["unit"] += 1
            elif "ui" in name_lower or "interface" in name_lower:
                test_types["ui"] += 1
            elif "api" in name_lower:
                test_types["api"] += 1
            else:
                test_types["integration"] += 1

        return test_types

    def _check_result_consistency(self, test_results: List[Dict[str, Any]]) -> bool:
        """Check if test results are consistent"""

        if len(test_results) < 2:
            return True

        # Check if similar tests have consistent results
        framework_results = {}
        for test in test_results:
            framework = test.get("framework", "unknown")
            status = test.get("status", "unknown")

            if framework not in framework_results:
                framework_results[framework] = []
            framework_results[framework].append(status)

        # Check consistency within each framework
        for framework, statuses in framework_results.items():
            if len(set(statuses)) > 1:  # Mixed results
                failure_rate = statuses.count("failed") / len(statuses)
                if failure_rate > 0.8 or failure_rate < 0.2:  # Very high or very low failure rate
                    continue
                else:
                    return False  # Inconsistent results

        return True

    def _check_error_reporting_quality(self, test_results: List[Dict[str, Any]]) -> bool:
        """Check quality of error reporting"""

        failed_tests = [test for test in test_results if test.get("status") == "failed"]

        if not failed_tests:
            return True  # No failures to report

        # Check if failed tests have meaningful error messages
        meaningful_errors = 0
        for test in failed_tests:
            error_message = test.get("error_message", "")
            if error_message and len(error_message) > 10:  # Basic check for meaningful error
                meaningful_errors += 1

        return meaningful_errors / len(failed_tests) >= 0.8  # At least 80% have meaningful errors

    def _check_test_duration_appropriateness(self, test_results: List[Dict[str, Any]]) -> bool:
        """Check if test durations are appropriate"""

        durations = [test.get("duration", 0) for test in test_results if test.get("duration")]

        if not durations:
            return True

        avg_duration = sum(durations) / len(durations)
        max_duration = max(durations)

        # Check if durations are reasonable
        return avg_duration < 30 and max_duration < 120  # 30s average, 2m max

    def _analyze_performance_feedback(self, execution_results: Dict[str, Any],
                                    performance_analysis: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze performance-related feedback"""

        summary = execution_results.get("summary", {})
        execution_duration = summary.get("total_execution_duration", 0)
        total_tests = summary.get("total_tests", 1)

        performance_feedback = {
            "execution_performance": {
                "total_duration": execution_duration,
                "tests_per_minute": (total_tests / (execution_duration / 60)) if execution_duration > 0 else 0,
                "average_test_duration": execution_duration / total_tests if total_tests > 0 else 0
            },
            "efficiency_assessment": {
                "performance_rating": self._rate_execution_performance(execution_duration, total_tests),
                "bottleneck_indicators": self._identify_performance_bottlenecks(execution_results)
            }
        }

        # Integrate performance analysis if available
        if performance_analysis:
            perf_metrics = performance_analysis.get("performance_metrics", {})
            performance_feedback["predicted_vs_actual"] = {
                "estimated_runtime": perf_metrics.get("total_estimated_runtime", 0),
                "actual_runtime": execution_duration,
                "accuracy": self._calculate_prediction_accuracy(
                    perf_metrics.get("total_estimated_runtime", 0),
                    execution_duration
                )
            }

        return performance_feedback

    def _rate_execution_performance(self, duration: float, test_count: int) -> str:
        """Rate execution performance"""

        if test_count == 0:
            return "unknown"

        tests_per_minute = test_count / (duration / 60) if duration > 0 else 0

        if tests_per_minute >= 5:
            return "excellent"
        elif tests_per_minute >= 3:
            return "good"
        elif tests_per_minute >= 1:
            return "fair"
        else:
            return "poor"

    def _identify_performance_bottlenecks(self, execution_results: Dict[str, Any]) -> List[str]:
        """Identify performance bottlenecks"""

        bottlenecks = []
        framework_breakdown = execution_results.get("framework_breakdown", {})

        for framework, results in framework_breakdown.items():
            duration = results.get("duration", 0)
            test_count = results.get("test_count", 1)

            avg_duration = duration / test_count if test_count > 0 else 0

            if avg_duration > 10:  # More than 10 seconds per test
                bottlenecks.append(f"{framework} framework has slow test execution")

            if results.get("status") == "failed":
                bottlenecks.append(f"{framework} framework execution failed")

        return bottlenecks

    def _calculate_prediction_accuracy(self, estimated: float, actual: float) -> float:
        """Calculate accuracy of performance predictions"""

        if estimated == 0 or actual == 0:
            return 0.0

        # Calculate percentage difference
        diff = abs(estimated - actual) / estimated
        accuracy = max(0.0, 1.0 - diff)

        return accuracy

    def _analyze_test_design(self, execution_results: Dict[str, Any],
                           script_result: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze test design quality"""

        test_results = execution_results.get("test_results", [])

        design_feedback = {
            "naming_conventions": self._assess_naming_conventions(test_results),
            "test_organization": self._assess_test_organization(test_results),
            "maintainability": self._assess_maintainability(test_results, script_result)
        }

        return design_feedback

    def _assess_naming_conventions(self, test_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Assess quality of test naming conventions"""

        test_names = [test.get("test_name", "") for test in test_results]

        naming_assessment = {
            "descriptive_names": 0,
            "consistent_patterns": True,
            "follows_conventions": True
        }

        for name in test_names:
            # Check if name is descriptive (more than just "test")
            if len(name.split()) > 2:
                naming_assessment["descriptive_names"] += 1

        naming_assessment["descriptive_names"] = (
            naming_assessment["descriptive_names"] / len(test_names)
        ) if test_names else 0

        return naming_assessment

    def _assess_test_organization(self, test_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Assess test organization and structure"""

        frameworks = set(test.get("framework", "") for test in test_results)

        organization_assessment = {
            "framework_consistency": len(frameworks) <= 2,  # Not too many frameworks
            "logical_grouping": True,  # Assume logical grouping
            "test_independence": self._check_test_independence(test_results)
        }

        return organization_assessment

    def _check_test_independence(self, test_results: List[Dict[str, Any]]) -> bool:
        """Check if tests appear to be independent"""

        # Simple heuristic: if all tests have similar durations, they're likely independent
        durations = [test.get("duration", 0) for test in test_results if test.get("duration")]

        if len(durations) < 2:
            return True

        avg_duration = sum(durations) / len(durations)
        variance = sum((d - avg_duration) ** 2 for d in durations) / len(durations)

        # Low variance suggests independence
        return variance < avg_duration  # Coefficient of variation < 1

    def _assess_maintainability(self, test_results: List[Dict[str, Any]],
                               script_result: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Assess test maintainability"""

        maintainability_assessment = {
            "code_reuse_potential": "high",  # Default assumption
            "complexity_level": "moderate",
            "documentation_quality": "fair"
        }

        if script_result:
            generated_scripts = script_result.get("generated_scripts", [])

            # Assess complexity based on script characteristics
            total_lines = 0
            utility_scripts = 0

            for script in generated_scripts:
                if script.get("script_type") == "utility":
                    utility_scripts += 1
                content = script.get("script_content", "")
                total_lines += len(content.splitlines())

            if utility_scripts > 0:
                maintainability_assessment["code_reuse_potential"] = "high"
            elif total_lines > 1000:
                maintainability_assessment["complexity_level"] = "high"

        return maintainability_assessment

    def _generate_qa_insights(self, test_quality_analysis: Dict[str, Any],
                             performance_feedback: Dict[str, Any],
                             design_feedback: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive QA insights"""

        qa_insights = {
            "test_quality": {
                "overall_score": self._calculate_quality_score(test_quality_analysis),
                "key_strengths": self._identify_quality_strengths(test_quality_analysis),
                "improvement_areas": self._identify_quality_improvements(test_quality_analysis)
            },
            "performance_insights": {
                "efficiency_score": self._calculate_efficiency_score(performance_feedback),
                "performance_highlights": self._identify_performance_highlights(performance_feedback),
                "performance_concerns": self._identify_performance_concerns(performance_feedback)
            },
            "design_quality": {
                "design_score": self._calculate_design_score(design_feedback),
                "design_strengths": self._identify_design_strengths(design_feedback),
                "design_improvements": self._identify_design_improvements(design_feedback)
            },
            "automation_effectiveness": {
                "effectiveness_score": self._calculate_automation_effectiveness(
                    test_quality_analysis, performance_feedback, design_feedback
                ),
                "roi_indicators": self._assess_automation_roi(test_quality_analysis, performance_feedback),
                "scalability_assessment": self._assess_scalability(performance_feedback, design_feedback)
            }
        }

        return qa_insights

    def _calculate_quality_score(self, test_quality_analysis: Dict[str, Any]) -> float:
        """Calculate overall test quality score"""

        basic_metrics = test_quality_analysis.get("basic_metrics", {})
        success_rate = basic_metrics.get("success_rate", 0) / 100.0
        reliability_score = basic_metrics.get("reliability_score", 0)

        quality_indicators = test_quality_analysis.get("quality_indicators", {})
        consistency = 1.0 if quality_indicators.get("has_consistent_results", False) else 0.5
        error_reporting = 1.0 if quality_indicators.get("has_good_error_reporting", False) else 0.7
        duration_check = 1.0 if quality_indicators.get("has_appropriate_test_duration", False) else 0.8

        # Weighted average
        quality_score = (
            success_rate * 0.4 +
            reliability_score * 0.3 +
            consistency * 0.1 +
            error_reporting * 0.1 +
            duration_check * 0.1
        )

        return quality_score

    def _identify_quality_strengths(self, test_quality_analysis: Dict[str, Any]) -> List[str]:
        """Identify test quality strengths"""

        strengths = []
        basic_metrics = test_quality_analysis.get("basic_metrics", {})

        if basic_metrics.get("success_rate", 0) >= 95:
            strengths.append("Excellent test reliability with high success rate")

        if basic_metrics.get("reliability_score", 0) >= 0.9:
            strengths.append("Consistent and reliable test execution")

        quality_indicators = test_quality_analysis.get("quality_indicators", {})
        if quality_indicators.get("has_good_error_reporting", False):
            strengths.append("Comprehensive error reporting and diagnostics")

        return strengths

    def _identify_quality_improvements(self, test_quality_analysis: Dict[str, Any]) -> List[str]:
        """Identify test quality improvement areas"""

        improvements = []
        basic_metrics = test_quality_analysis.get("basic_metrics", {})

        if basic_metrics.get("success_rate", 0) < 90:
            improvements.append("Improve test reliability and reduce failure rate")

        failure_analysis = test_quality_analysis.get("failure_analysis", {})
        if failure_analysis.get("total_failures", 0) > 0:
            improvements.append("Address recurring test failure patterns")

        quality_indicators = test_quality_analysis.get("quality_indicators", {})
        if not quality_indicators.get("has_appropriate_test_duration", True):
            improvements.append("Optimize test execution times")

        return improvements

    def _calculate_efficiency_score(self, performance_feedback: Dict[str, Any]) -> float:
        """Calculate performance efficiency score"""

        execution_perf = performance_feedback.get("execution_performance", {})
        tests_per_minute = execution_perf.get("tests_per_minute", 0)

        # Normalize to 0-1 scale (assume 5 tests/minute is optimal)
        efficiency = min(tests_per_minute / 5.0, 1.0)

        return efficiency

    def _identify_performance_highlights(self, performance_feedback: Dict[str, Any]) -> List[str]:
        """Identify performance highlights"""

        highlights = []
        efficiency_assessment = performance_feedback.get("efficiency_assessment", {})

        rating = efficiency_assessment.get("performance_rating", "unknown")
        if rating in ["excellent", "good"]:
            highlights.append(f"Excellent test execution performance ({rating})")

        return highlights

    def _identify_performance_concerns(self, performance_feedback: Dict[str, Any]) -> List[str]:
        """Identify performance concerns"""

        concerns = []
        efficiency_assessment = performance_feedback.get("efficiency_assessment", {})

        bottlenecks = efficiency_assessment.get("bottleneck_indicators", [])
        concerns.extend(bottlenecks)

        rating = efficiency_assessment.get("performance_rating", "unknown")
        if rating in ["poor", "fair"]:
            concerns.append(f"Performance needs improvement (currently {rating})")

        return concerns

    def _calculate_design_score(self, design_feedback: Dict[str, Any]) -> float:
        """Calculate design quality score"""

        naming = design_feedback.get("naming_conventions", {})
        organization = design_feedback.get("test_organization", {})
        maintainability = design_feedback.get("maintainability", {})

        naming_score = naming.get("descriptive_names", 0)
        org_score = 1.0 if organization.get("framework_consistency", False) else 0.5
        maint_score = 0.8  # Default maintainability score

        design_score = (naming_score * 0.4 + org_score * 0.3 + maint_score * 0.3)

        return design_score

    def _identify_design_strengths(self, design_feedback: Dict[str, Any]) -> List[str]:
        """Identify design strengths"""

        strengths = []
        organization = design_feedback.get("test_organization", {})

        if organization.get("framework_consistency", False):
            strengths.append("Consistent framework usage and organization")

        if organization.get("test_independence", False):
            strengths.append("Good test isolation and independence")

        return strengths

    def _identify_design_improvements(self, design_feedback: Dict[str, Any]) -> List[str]:
        """Identify design improvements"""

        improvements = []
        naming = design_feedback.get("naming_conventions", {})

        if naming.get("descriptive_names", 0) < 0.8:
            improvements.append("Improve test naming conventions and descriptiveness")

        maintainability = design_feedback.get("maintainability", {})
        if maintainability.get("complexity_level") == "high":
            improvements.append("Reduce test complexity and improve maintainability")

        return improvements

    def _calculate_automation_effectiveness(self, test_quality_analysis: Dict[str, Any],
                                          performance_feedback: Dict[str, Any],
                                          design_feedback: Dict[str, Any]) -> float:
        """Calculate overall automation effectiveness"""

        quality_score = self._calculate_quality_score(test_quality_analysis)
        efficiency_score = self._calculate_efficiency_score(performance_feedback)
        design_score = self._calculate_design_score(design_feedback)

        # Weighted average
        effectiveness = (quality_score * 0.5 + efficiency_score * 0.3 + design_score * 0.2)

        return effectiveness

    def _assess_automation_roi(self, test_quality_analysis: Dict[str, Any],
                              performance_feedback: Dict[str, Any]) -> Dict[str, Any]:
        """Assess automation return on investment"""

        basic_metrics = test_quality_analysis.get("basic_metrics", {})
        total_tests = basic_metrics.get("total_tests", 0)

        execution_perf = performance_feedback.get("execution_performance", {})
        avg_duration = execution_perf.get("average_test_duration", 0)

        # Simple ROI calculation
        manual_time_saved = total_tests * 300  # Assume 5 minutes per manual test
        automation_time = total_tests * avg_duration

        time_savings_ratio = manual_time_saved / automation_time if automation_time > 0 else 0

        return {
            "time_savings_ratio": time_savings_ratio,
            "manual_time_equivalent": manual_time_saved / 60,  # in minutes
            "automation_time": automation_time / 60,  # in minutes
            "roi_assessment": "high" if time_savings_ratio > 10 else "medium" if time_savings_ratio > 5 else "low"
        }

    def _assess_scalability(self, performance_feedback: Dict[str, Any],
                           design_feedback: Dict[str, Any]) -> str:
        """Assess automation scalability"""

        efficiency_assessment = performance_feedback.get("efficiency_assessment", {})
        rating = efficiency_assessment.get("performance_rating", "unknown")

        organization = design_feedback.get("test_organization", {})
        maintainability = design_feedback.get("maintainability", {})

        if rating in ["excellent", "good"] and organization.get("framework_consistency", False):
            if maintainability.get("code_reuse_potential") == "high":
                return "highly_scalable"
            else:
                return "moderately_scalable"
        else:
            return "limited_scalability"

    def _generate_improvement_recommendations(self, qa_insights: Dict[str, Any],
                                            execution_results: Dict[str, Any],
                                            performance_analysis: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate comprehensive improvement recommendations"""

        recommendations = []

        # Quality-based recommendations
        quality_score = qa_insights.get("test_quality", {}).get("overall_score", 0)
        if quality_score < 0.8:
            recommendations.append({
                "category": "test_quality",
                "priority": "high",
                "title": "Improve Test Quality and Reliability",
                "description": f"Current quality score: {quality_score:.2f}",
                "actions": qa_insights.get("test_quality", {}).get("improvement_areas", [])
            })

        # Performance-based recommendations
        efficiency_score = qa_insights.get("performance_insights", {}).get("efficiency_score", 0)
        if efficiency_score < 0.6:
            recommendations.append({
                "category": "performance",
                "priority": "medium",
                "title": "Optimize Test Execution Performance",
                "description": f"Current efficiency score: {efficiency_score:.2f}",
                "actions": qa_insights.get("performance_insights", {}).get("performance_concerns", [])
            })

        # Design-based recommendations
        design_score = qa_insights.get("design_quality", {}).get("design_score", 0)
        if design_score < 0.7:
            recommendations.append({
                "category": "design",
                "priority": "medium",
                "title": "Enhance Test Design and Structure",
                "description": f"Current design score: {design_score:.2f}",
                "actions": qa_insights.get("design_quality", {}).get("design_improvements", [])
            })

        # Automation effectiveness recommendations
        effectiveness_score = qa_insights.get("automation_effectiveness", {}).get("effectiveness_score", 0)
        if effectiveness_score < 0.75:
            recommendations.append({
                "category": "automation",
                "priority": "high",
                "title": "Improve Overall Automation Effectiveness",
                "description": f"Current effectiveness score: {effectiveness_score:.2f}",
                "actions": [
                    "Focus on improving test reliability",
                    "Optimize execution performance",
                    "Enhance test maintainability"
                ]
            })

        return recommendations

    def _calculate_overall_quality_score(self, qa_insights: Dict[str, Any]) -> float:
        """Calculate overall quality score from QA insights"""

        test_quality_score = qa_insights.get("test_quality", {}).get("overall_score", 0)
        performance_score = qa_insights.get("performance_insights", {}).get("efficiency_score", 0)
        design_score = qa_insights.get("design_quality", {}).get("design_score", 0)
        automation_score = qa_insights.get("automation_effectiveness", {}).get("effectiveness_score", 0)

        # Weighted average
        overall_score = (
            test_quality_score * 0.3 +
            performance_score * 0.25 +
            design_score * 0.2 +
            automation_score * 0.25
        )

        return overall_score

    def _store_feedback_data(self, feedback_analysis_id: str, qa_insights: Dict[str, Any],
                           improvement_recommendations: List[Dict[str, Any]]) -> None:
        """Store feedback data in databases"""

        if not self.db_manager or not self.db_manager.vector_db:
            return

        try:
            # Store feedback in vector database
            self.db_manager.vector_db.store_feedback(
                feedback_type="qa_feedback",
                content=json.dumps(qa_insights),
                suggested_fix=json.dumps(improvement_recommendations),
                metadata={
                    "feedback_analysis_id": feedback_analysis_id,
                    "overall_quality_score": self._calculate_overall_quality_score(qa_insights),
                    "created_at": datetime.now().isoformat()
                }
            )

            logger.info(f"✅ Stored feedback data: {feedback_analysis_id}")

        except Exception as e:
            logger.warning(f"⚠️ Could not store feedback data: {e}")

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