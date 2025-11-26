#!/usr/bin/env python3
"""
Learning Engine Agent
Learns from test execution patterns and continuously improves the system
"""

import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import statistics

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class LearningEngineAgent(LayeredAgent):
    """
    Learning Engine Agent - Execution & Feedback Layer

    Capabilities:
    - Learn from execution patterns
    - Improve test generation strategies
    - Optimize system performance
    - Generate learning insights
    - Adapt to changing requirements
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Learning Engine Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.EXECUTION_FEEDBACK,
            dependencies=["qa_feedback_processor"],
            max_concurrent_tasks=3,
            timeout_seconds=300
        )

        capabilities = [
            AgentCapability(
                name="process_learning_data",
                description="Process learning data from QA feedback and execution history",
                input_schema={
                    "type": "object",
                    "properties": {
                        "qa_feedback": {"type": "object"},
                        "execution_result": {"type": "object"},
                        "performance_analysis": {"type": "object"},
                        "failure_analysis": {"type": "object"}
                    },
                    "required": ["qa_feedback"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "learning_insights_id": {"type": "string"},
                        "learning_patterns": {"type": "array"},
                        "optimization_recommendations": {"type": "array"},
                        "system_improvements": {"type": "array"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="learning_engine",
            agent_name="Learning Engine",
            config=agent_config,
            capabilities=capabilities
        )

        # Learning configuration
        self.learning_window_days = 30
        self.min_pattern_occurrences = 3
        self.confidence_threshold = 0.7

        # Learning categories
        self.learning_categories = {
            "test_effectiveness": {
                "metrics": ["pass_rate", "bug_detection", "coverage"],
                "weight": 0.35
            },
            "execution_efficiency": {
                "metrics": ["execution_time", "resource_usage", "stability"],
                "weight": 0.25
            },
            "failure_patterns": {
                "metrics": ["failure_rate", "failure_types", "recovery_time"],
                "weight": 0.20
            },
            "user_feedback": {
                "metrics": ["qa_ratings", "manual_interventions", "satisfaction"],
                "weight": 0.20
            }
        }

        logger.info("🧠 Learning Engine Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "process_learning_data":
                    return self._handle_learning_request(message)

        except Exception as e:
            logger.error(f"❌ Learning Engine error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_learning_request(self, message: AgentMessage) -> AgentMessage:
        """Handle learning data processing request"""
        content = message.content
        payload = content.get("payload", {})

        qa_feedback = payload.get("qa_feedback")
        execution_result = payload.get("execution_result")
        performance_analysis = payload.get("performance_analysis")
        failure_analysis = payload.get("failure_analysis")

        if not qa_feedback:
            return self._create_error_response(message, "qa_feedback is required")

        logger.info(f"🧠 Processing learning data from QA feedback: {qa_feedback.get('feedback_analysis_id')}")

        try:
            learning_insights = self._process_learning_data(
                qa_feedback, execution_result, performance_analysis, failure_analysis
            )

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Return learning insights (final step in pipeline)
            return AgentMessage(
                id=f"learning_insights_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id=message.sender_id,
                message_type=MessageType.RESPONSE,
                content={
                    "status": "completed",
                    "learning_insights": learning_insights
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Learning processing failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _process_learning_data(self, qa_feedback: Dict[str, Any],
                             execution_result: Optional[Dict[str, Any]],
                             performance_analysis: Optional[Dict[str, Any]],
                             failure_analysis: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Process learning data and generate insights"""

        learning_insights_id = f"learning_insights_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        # Extract learning patterns from different data sources
        learning_patterns = []

        # Learn from QA feedback
        qa_patterns = self._extract_qa_learning_patterns(qa_feedback)
        learning_patterns.extend(qa_patterns)

        # Learn from execution results
        if execution_result:
            execution_patterns = self._extract_execution_learning_patterns(execution_result)
            learning_patterns.extend(execution_patterns)

        # Learn from performance analysis
        if performance_analysis:
            performance_patterns = self._extract_performance_learning_patterns(performance_analysis)
            learning_patterns.extend(performance_patterns)

        # Learn from failure analysis
        if failure_analysis:
            failure_patterns = self._extract_failure_learning_patterns(failure_analysis)
            learning_patterns.extend(failure_patterns)

        # Generate optimization recommendations
        optimization_recommendations = self._generate_optimization_recommendations(learning_patterns)

        # Generate system improvements
        system_improvements = self._generate_system_improvements(learning_patterns)

        # Calculate learning metrics
        learning_metrics = self._calculate_learning_metrics(learning_patterns)

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        learning_insights = {
            "learning_insights_id": learning_insights_id,
            "qa_feedback_id": qa_feedback.get("feedback_analysis_id"),
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "learning_patterns": learning_patterns,
            "optimization_recommendations": optimization_recommendations,
            "system_improvements": system_improvements,
            "learning_metrics": learning_metrics,
            "confidence_score": self._calculate_overall_confidence(learning_patterns),
            "learning_summary": self._generate_learning_summary(learning_patterns, optimization_recommendations)
        }

        logger.info(f"✅ Learning insights generated: {len(learning_patterns)} patterns in {analysis_duration:.2f}s")
        return learning_insights

    def _extract_qa_learning_patterns(self, qa_feedback: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract learning patterns from QA feedback"""

        patterns = []
        feedback_metrics = qa_feedback.get("feedback_metrics", {})
        improvement_recommendations = qa_feedback.get("improvement_recommendations", [])

        # Learn from QA ratings and feedback
        qa_effectiveness = feedback_metrics.get("average_quality_rating", 0)
        manual_interventions = feedback_metrics.get("manual_interventions", 0)

        if qa_effectiveness > 4.0:  # High QA satisfaction
            patterns.append({
                "pattern_type": "qa_satisfaction",
                "category": "user_feedback",
                "pattern_description": "High QA satisfaction indicates effective test generation",
                "confidence": 0.9,
                "impact": "positive",
                "metrics": {
                    "qa_rating": qa_effectiveness,
                    "manual_interventions": manual_interventions
                },
                "learned_insight": "Current test generation strategies are working well",
                "actionable_recommendation": "Maintain current approaches and replicate successful patterns"
            })
        elif qa_effectiveness < 2.5:  # Low QA satisfaction
            patterns.append({
                "pattern_type": "qa_dissatisfaction",
                "category": "user_feedback",
                "pattern_description": "Low QA satisfaction indicates need for improvement",
                "confidence": 0.8,
                "impact": "negative",
                "metrics": {
                    "qa_rating": qa_effectiveness,
                    "manual_interventions": manual_interventions
                },
                "learned_insight": "Test generation needs significant improvement",
                "actionable_recommendation": "Review and revise test generation strategies"
            })

        # Learn from improvement recommendations
        if improvement_recommendations:
            recommendation_categories = {}
            for rec in improvement_recommendations:
                category = rec.get("category", "general")
                recommendation_categories[category] = recommendation_categories.get(category, 0) + 1

            # Identify most common improvement areas
            for category, count in recommendation_categories.items():
                if count >= self.min_pattern_occurrences:
                    patterns.append({
                        "pattern_type": "improvement_trend",
                        "category": "user_feedback",
                        "pattern_description": f"Repeated improvement needs in {category}",
                        "confidence": min(0.9, 0.5 + (count * 0.1)),
                        "impact": "negative",
                        "metrics": {
                            "occurrence_count": count,
                            "improvement_category": category
                        },
                        "learned_insight": f"System consistently needs improvement in {category}",
                        "actionable_recommendation": f"Prioritize enhancements to {category} functionality"
                    })

        return patterns

    def _extract_execution_learning_patterns(self, execution_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract learning patterns from execution results"""

        patterns = []
        execution_metrics = execution_result.get("execution_metrics", {})

        # Learn from execution success rates
        total_tests = execution_metrics.get("total_tests", 0)
        passed_tests = execution_metrics.get("passed_tests", 0)
        failed_tests = execution_metrics.get("failed_tests", 0)

        if total_tests > 0:
            success_rate = passed_tests / total_tests
            failure_rate = failed_tests / total_tests

            if success_rate > 0.9:  # High success rate
                patterns.append({
                    "pattern_type": "high_test_success",
                    "category": "test_effectiveness",
                    "pattern_description": "Tests show high success rate",
                    "confidence": 0.85,
                    "impact": "positive",
                    "metrics": {
                        "success_rate": success_rate,
                        "total_tests": total_tests
                    },
                    "learned_insight": "Generated tests are highly effective",
                    "actionable_recommendation": "Continue current test generation approach"
                })
            elif failure_rate > 0.3:  # High failure rate
                patterns.append({
                    "pattern_type": "high_test_failure",
                    "category": "test_effectiveness",
                    "pattern_description": "Tests show high failure rate",
                    "confidence": 0.8,
                    "impact": "negative",
                    "metrics": {
                        "failure_rate": failure_rate,
                        "total_tests": total_tests
                    },
                    "learned_insight": "Generated tests have reliability issues",
                    "actionable_recommendation": "Review test generation logic and improve robustness"
                })

        # Learn from execution times
        avg_execution_time = execution_metrics.get("average_execution_time", 0)
        if avg_execution_time > 60:  # Slow execution
            patterns.append({
                "pattern_type": "slow_execution",
                "category": "execution_efficiency",
                "pattern_description": "Tests have slow execution times",
                "confidence": 0.75,
                "impact": "negative",
                "metrics": {
                    "avg_execution_time": avg_execution_time
                },
                "learned_insight": "Test execution is slower than optimal",
                "actionable_recommendation": "Optimize test scripts and execution environment"
            })

        return patterns

    def _extract_performance_learning_patterns(self, performance_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract learning patterns from performance analysis"""

        patterns = []
        performance_metrics = performance_analysis.get("performance_metrics", {})

        # Learn from bottleneck patterns
        bottleneck_count = performance_metrics.get("bottleneck_count", 0)
        if bottleneck_count > 5:
            patterns.append({
                "pattern_type": "performance_bottlenecks",
                "category": "execution_efficiency",
                "pattern_description": "Multiple performance bottlenecks detected",
                "confidence": 0.8,
                "impact": "negative",
                "metrics": {
                    "bottleneck_count": bottleneck_count
                },
                "learned_insight": "System has performance optimization opportunities",
                "actionable_recommendation": "Address identified performance bottlenecks systematically"
            })

        # Learn from parallelization efficiency
        parallelization_score = performance_metrics.get("parallelization_score", 0)
        if parallelization_score < 0.5:
            patterns.append({
                "pattern_type": "poor_parallelization",
                "category": "execution_efficiency",
                "pattern_description": "Low parallelization efficiency",
                "confidence": 0.75,
                "impact": "negative",
                "metrics": {
                    "parallelization_score": parallelization_score
                },
                "learned_insight": "Tests are not efficiently parallelized",
                "actionable_recommendation": "Improve test parallelization strategies"
            })

        return patterns

    def _extract_failure_learning_patterns(self, failure_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract learning patterns from failure analysis"""

        patterns = []
        failure_predictions = failure_analysis.get("failure_predictions", [])
        failure_metrics = failure_analysis.get("failure_metrics", {})

        # Learn from high-risk test patterns
        high_risk_tests = failure_metrics.get("high_risk_tests", 0)
        total_risk_score = failure_metrics.get("total_risk_score", 0)

        if high_risk_tests > 5:
            patterns.append({
                "pattern_type": "high_failure_risk",
                "category": "failure_patterns",
                "pattern_description": "Many tests identified as high failure risk",
                "confidence": 0.85,
                "impact": "negative",
                "metrics": {
                    "high_risk_tests": high_risk_tests,
                    "total_risk_score": total_risk_score
                },
                "learned_insight": "Generated tests are prone to failures",
                "actionable_recommendation": "Implement resilience patterns and improve test stability"
            })

        # Learn from common failure patterns
        if failure_predictions:
            pattern_counts = {}
            for prediction in failure_predictions:
                pattern = prediction.get("failure_pattern", "unknown")
                pattern_counts[pattern] = pattern_counts.get(pattern, 0) + 1

            for pattern, count in pattern_counts.items():
                if count >= self.min_pattern_occurrences:
                    patterns.append({
                        "pattern_type": f"frequent_{pattern}_failures",
                        "category": "failure_patterns",
                        "pattern_description": f"Frequent {pattern} failure pattern detected",
                        "confidence": min(0.9, 0.6 + (count * 0.05)),
                        "impact": "negative",
                        "metrics": {
                            "pattern_occurrence": count,
                            "failure_type": pattern
                        },
                        "learned_insight": f"System is susceptible to {pattern} failures",
                        "actionable_recommendation": f"Implement specific mitigation for {pattern} failures"
                    })

        return patterns

    def _generate_optimization_recommendations(self, learning_patterns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate optimization recommendations based on learning patterns"""

        recommendations = []

        # Group patterns by category
        category_patterns = {}
        for pattern in learning_patterns:
            category = pattern.get("category", "general")
            if category not in category_patterns:
                category_patterns[category] = []
            category_patterns[category].append(pattern)

        # Generate category-specific recommendations
        for category, patterns in category_patterns.items():
            negative_patterns = [p for p in patterns if p.get("impact") == "negative"]
            positive_patterns = [p for p in patterns if p.get("impact") == "positive"]

            if negative_patterns:
                # Calculate average confidence for negative patterns
                avg_confidence = statistics.mean([p.get("confidence", 0) for p in negative_patterns])

                recommendation = {
                    "category": category,
                    "priority": "high" if avg_confidence > 0.8 else "medium",
                    "title": f"Optimize {category.replace('_', ' ').title()}",
                    "description": f"Found {len(negative_patterns)} improvement opportunities in {category}",
                    "confidence": avg_confidence,
                    "specific_actions": [p.get("actionable_recommendation") for p in negative_patterns],
                    "expected_impact": self._calculate_expected_impact(negative_patterns),
                    "learning_evidence": [p.get("learned_insight") for p in negative_patterns]
                }
                recommendations.append(recommendation)

            if positive_patterns:
                # Reinforce successful patterns
                recommendation = {
                    "category": f"{category}_reinforcement",
                    "priority": "low",
                    "title": f"Reinforce Successful {category.replace('_', ' ').title()} Patterns",
                    "description": f"Found {len(positive_patterns)} successful patterns to replicate",
                    "confidence": statistics.mean([p.get("confidence", 0) for p in positive_patterns]),
                    "specific_actions": [p.get("actionable_recommendation") for p in positive_patterns],
                    "expected_impact": "maintain_quality",
                    "learning_evidence": [p.get("learned_insight") for p in positive_patterns]
                }
                recommendations.append(recommendation)

        return recommendations

    def _generate_system_improvements(self, learning_patterns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate system-wide improvement suggestions"""

        improvements = []

        # Analyze pattern trends for system improvements
        high_confidence_patterns = [p for p in learning_patterns if p.get("confidence", 0) > self.confidence_threshold]

        if len(high_confidence_patterns) > 10:
            improvements.append({
                "improvement_type": "learning_system_enhancement",
                "title": "Enhanced Learning Capabilities",
                "description": "High volume of reliable learning patterns suggests room for advanced learning algorithms",
                "implementation_priority": "medium",
                "estimated_effort": "high",
                "potential_benefits": [
                    "More accurate pattern recognition",
                    "Better prediction capabilities",
                    "Reduced manual intervention"
                ]
            })

        # Check for recurring failure patterns
        failure_patterns = [p for p in learning_patterns if "failure" in p.get("pattern_type", "")]
        if len(failure_patterns) > 5:
            improvements.append({
                "improvement_type": "proactive_failure_prevention",
                "title": "Proactive Failure Prevention System",
                "description": "Multiple failure patterns suggest need for preventive measures",
                "implementation_priority": "high",
                "estimated_effort": "medium",
                "potential_benefits": [
                    "Reduced test failures",
                    "Improved test reliability",
                    "Lower maintenance overhead"
                ]
            })

        # Check for efficiency patterns
        efficiency_patterns = [p for p in learning_patterns if p.get("category") == "execution_efficiency"]
        if efficiency_patterns:
            improvements.append({
                "improvement_type": "execution_optimization",
                "title": "Execution Performance Optimization",
                "description": "Efficiency patterns suggest optimization opportunities",
                "implementation_priority": "medium",
                "estimated_effort": "medium",
                "potential_benefits": [
                    "Faster test execution",
                    "Better resource utilization",
                    "Improved scalability"
                ]
            })

        return improvements

    def _calculate_learning_metrics(self, learning_patterns: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate comprehensive learning metrics"""

        if not learning_patterns:
            return {
                "total_patterns": 0,
                "average_confidence": 0,
                "learning_categories": {},
                "improvement_potential": 0
            }

        # Basic metrics
        total_patterns = len(learning_patterns)
        average_confidence = statistics.mean([p.get("confidence", 0) for p in learning_patterns])

        # Category distribution
        learning_categories = {}
        for pattern in learning_patterns:
            category = pattern.get("category", "unknown")
            if category not in learning_categories:
                learning_categories[category] = {"count": 0, "avg_confidence": 0, "patterns": []}

            learning_categories[category]["count"] += 1
            learning_categories[category]["patterns"].append(pattern)

        # Calculate average confidence per category
        for category, data in learning_categories.items():
            data["avg_confidence"] = statistics.mean([p.get("confidence", 0) for p in data["patterns"]])
            del data["patterns"]  # Remove patterns from final metrics

        # Calculate improvement potential
        negative_patterns = [p for p in learning_patterns if p.get("impact") == "negative"]
        improvement_potential = len(negative_patterns) / total_patterns if total_patterns > 0 else 0

        return {
            "total_patterns": total_patterns,
            "average_confidence": average_confidence,
            "high_confidence_patterns": len([p for p in learning_patterns if p.get("confidence", 0) > self.confidence_threshold]),
            "learning_categories": learning_categories,
            "improvement_potential": improvement_potential,
            "positive_patterns": len([p for p in learning_patterns if p.get("impact") == "positive"]),
            "negative_patterns": len(negative_patterns)
        }

    def _calculate_overall_confidence(self, learning_patterns: List[Dict[str, Any]]) -> float:
        """Calculate overall confidence score for learning insights"""

        if not learning_patterns:
            return 0.0

        # Weight by pattern confidence and frequency
        weighted_confidence = 0
        total_weight = 0

        for pattern in learning_patterns:
            confidence = pattern.get("confidence", 0)
            # Higher confidence patterns get more weight
            weight = confidence ** 2
            weighted_confidence += confidence * weight
            total_weight += weight

        return weighted_confidence / total_weight if total_weight > 0 else 0.0

    def _calculate_expected_impact(self, patterns: List[Dict[str, Any]]) -> str:
        """Calculate expected impact of addressing patterns"""

        if not patterns:
            return "minimal"

        avg_confidence = statistics.mean([p.get("confidence", 0) for p in patterns])
        pattern_count = len(patterns)

        if avg_confidence > 0.8 and pattern_count > 3:
            return "high"
        elif avg_confidence > 0.6 and pattern_count > 2:
            return "medium"
        else:
            return "low"

    def _generate_learning_summary(self, learning_patterns: List[Dict[str, Any]],
                                 optimization_recommendations: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate a comprehensive learning summary"""

        positive_patterns = [p for p in learning_patterns if p.get("impact") == "positive"]
        negative_patterns = [p for p in learning_patterns if p.get("impact") == "negative"]

        high_priority_recommendations = [r for r in optimization_recommendations if r.get("priority") == "high"]

        summary = {
            "overall_assessment": self._get_overall_assessment(positive_patterns, negative_patterns),
            "key_insights": self._get_key_insights(learning_patterns),
            "priority_actions": [r.get("title") for r in high_priority_recommendations],
            "success_indicators": [p.get("learned_insight") for p in positive_patterns[:3]],  # Top 3
            "improvement_areas": [p.get("learned_insight") for p in negative_patterns[:3]],  # Top 3
            "confidence_level": self._calculate_overall_confidence(learning_patterns),
            "learning_trend": "improving" if len(positive_patterns) > len(negative_patterns) else "needs_attention"
        }

        return summary

    def _get_overall_assessment(self, positive_patterns: List[Dict[str, Any]],
                              negative_patterns: List[Dict[str, Any]]) -> str:
        """Get overall assessment of the system"""

        positive_count = len(positive_patterns)
        negative_count = len(negative_patterns)
        total_count = positive_count + negative_count

        if total_count == 0:
            return "insufficient_data"

        positive_ratio = positive_count / total_count

        if positive_ratio > 0.7:
            return "excellent_performance"
        elif positive_ratio > 0.5:
            return "good_performance"
        elif positive_ratio > 0.3:
            return "mixed_performance"
        else:
            return "needs_improvement"

    def _get_key_insights(self, learning_patterns: List[Dict[str, Any]]) -> List[str]:
        """Extract key insights from learning patterns"""

        insights = []

        # Group by pattern type and find most common
        pattern_types = {}
        for pattern in learning_patterns:
            ptype = pattern.get("pattern_type", "unknown")
            if ptype not in pattern_types:
                pattern_types[ptype] = []
            pattern_types[ptype].append(pattern)

        # Get top insights from most frequent patterns
        for ptype, patterns in sorted(pattern_types.items(), key=lambda x: len(x[1]), reverse=True)[:3]:
            # Use the insight from the highest confidence pattern of this type
            best_pattern = max(patterns, key=lambda p: p.get("confidence", 0))
            insights.append(best_pattern.get("learned_insight", f"Pattern identified: {ptype}"))

        return insights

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