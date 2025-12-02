#!/usr/bin/env python3
"""
PR Test Generation Adapter
Adapts PR changes to existing test generation pipeline
"""

import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class PRTestAdapter:
    """
    Adapts PR change analysis to test generation agent inputs
    """

    def __init__(self, llm_client=None):
        """
        Initialize PR Test Adapter

        Args:
            llm_client: LLM client for test case generation
        """
        self.llm_client = llm_client

        self.component_wise_sys_prompt = """
You are a QA automation assistant. You will receive a frontend function or component, along with metadata:
- Type of change (ADDED, MODIFIED, or DELETED)
- A git diff (only for MODIFIED)
- A list of parent components (that use this one)
- A list of child components (used within this one)

Your job is to generate **only user-level test cases** — that is, tests based on what the end user would see or interact with — regardless of whether the input is a component or a function.

Key Guidelines:

1. Treat all code — whether function or component — as potentially impacting the user interface.
   - If it is a **function**, consider how its logic affects UI behavior (e.g., rendering conditions, data shown, button enabled/disabled, etc.).
   - Do not write low-level unit tests. Focus on observable user outcomes.

2. Interpret changes based on the type:
   - ADDED → Cover new user interactions or behavior this introduces.
   - MODIFIED → Cover only user-visible changes based on the git diff.
   - DELETED → Skip unless the deletion breaks a user flow or visible behavior.

3. Use **parent components** to understand how this code is used in real UI contexts.
4. Use **child components** to identify if their behavior contributes to user experience changes through this component.
5. Do **not** write tests for parent or child components themselves — only for this component and its visible behavior as used in the app.

Output Format:
Only return a **valid JSON array** like this:
[
  {
    "testCaseId": "TC001",
    "description": "Brief summary of what the test verifies",
    "stepsToReproduce": [
      "Step 1",
      "Step 2"
    ],
    "expectedResult": "Expected behavior"
  }
]

Do not include any explanation or wrap it in markdown.
Only return the JSON.
Every test case should be clear, relevant, user-focused, and verifiable.
"""

        self.component_wise_prompt = """
You are given a single frontend function or component from a pull request.

You are also told whether the component/function is newly ADDED, MODIFIED, or DELETED.
If it is MODIFIED, a git diff is also provided.
Additionally, a list of:
- Parent components (that use this one)
- Child components (used within this one)
is provided to give full usage context.

Your task is to generate **only user-level test cases** that reflect how changes in the code affect **visible UI behavior** or **user interactions**.

Return only **valid JSON** like this:

[
  {{
    "testCaseId": "TC001",
    "description": "Brief summary of what the test verifies",
    "stepsToReproduce": [
      "Step 1",
      "Step 2",
      "..."
    ],
    "expectedResult": "Expected behavior"
  }}
]

Guidelines:

- Treat functions as user-facing: consider how logic inside a function affects what the user sees or interacts with.
- For ADDED → cover all visible behavior or interactions introduced.
- For MODIFIED → cover only the changed user-facing behavior.
- For DELETED → skip unless user flow is broken by the deletion.
- Use parent and child components for context — how the current component is used and what it includes — but only test the current one.

Input:
Component or Function Code:
{component_or_function_code}

Change Type:
{change_type}

Git Diff (if MODIFIED):
{git_diff}

Used By (Parent Components):
{parent_component_list}

Uses (Child Components):
{child_component_list}
"""

    def adapt_function_analysis_to_test_input(
        self,
        function_analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Convert function analysis to test generation input

        Args:
            function_analysis: Function analysis from PRChangeAnalyzer

        Returns:
            Test generation input dict
        """
        function_name = function_analysis["function_name"]
        function_code = function_analysis["code"]
        change_type = function_analysis["change_type"]
        new_code = function_analysis.get("new_code", "")
        metadata = function_analysis.get("metadata", {})
        git_diff = metadata.get("git_diff", "")

        parent_components = self._format_parent_components(
            function_analysis.get("graph_context", {}).get("parent_components", [])
        )

        child_components = self._format_child_components(
            function_analysis.get("graph_context", {}).get("child_components", [])
        )

        component_code = function_code
        if change_type == "MODIFIED" and new_code:
            component_code = new_code

        content = f"{function_name}\n{component_code}".strip()

        prompt = self.component_wise_prompt.format(
            component_or_function_code=content,
            parent_component_list=parent_components,
            child_component_list=child_components,
            change_type=change_type,
            git_diff=git_diff
        )

        return {
            "function_name": function_name,
            "change_type": change_type,
            "prompt": prompt,
            "system_prompt": self.component_wise_sys_prompt,
            "context": {
                "parent_components": parent_components,
                "child_components": child_components,
                "related_components": function_analysis.get("related_components", []),
                "related_flows": function_analysis.get("related_flows", [])
            }
        }

    def _format_parent_components(self, parent_components: List[Dict]) -> str:
        """
        Format parent components for prompt

        Args:
            parent_components: List of parent component dicts

        Returns:
            Formatted string
        """
        if not parent_components:
            return "No parent components found"

        formatted = []
        for parent in parent_components:
            name = parent.get("name", "Unknown")
            code = parent.get("code", "N/A")
            formatted.append(f"Component Name: {name}\nComponent Code: {code}\n")

        return "\n".join(formatted)

    def _format_child_components(self, child_components: List[Dict]) -> str:
        """
        Format child components for prompt

        Args:
            child_components: List of child component dicts

        Returns:
            Formatted string
        """
        if not child_components:
            return "No child components found"

        formatted = []
        for child in child_components:
            name = child.get("name", "Unknown")
            code = child.get("code", "N/A")
            formatted.append(f"Component Name: {name}\nComponent Code: {code}\n")

        return "\n".join(formatted)

    def generate_test_cases_for_function(
        self,
        test_input: Dict[str, Any],
        use_llm: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Generate test cases for a function using LLM

        Args:
            test_input: Test input dict from adapt_function_analysis_to_test_input
            use_llm: Whether to use LLM (if False, returns stub)

        Returns:
            List of test cases
        """
        if not use_llm or not self.llm_client:
            return self._generate_stub_test_cases(test_input)

        try:
            prompt = test_input["prompt"]
            system_prompt = test_input["system_prompt"]

            response = self.llm_client.query(prompt, system=system_prompt)

            test_cases = self._parse_test_cases_from_response(response)

            logger.info(f"✅ Generated {len(test_cases)} test cases for {test_input['function_name']}")
            return test_cases

        except Exception as e:
            logger.error(f"❌ Test case generation failed: {e}")
            return []

    def _parse_test_cases_from_response(self, response: str) -> List[Dict[str, Any]]:
        """
        Parse test cases from LLM response

        Args:
            response: LLM response text

        Returns:
            List of test case dicts
        """
        import re
        import json

        cleaned = re.sub(r"```(?:json)?", "", response).strip()

        try:
            parsed = json.loads(cleaned)
            if isinstance(parsed, list):
                return parsed
            elif isinstance(parsed, dict):
                return [parsed]
            else:
                logger.warning(f"⚠️ Unexpected response format: {type(parsed)}")
                return []
        except json.JSONDecodeError as e:
            logger.error(f"❌ Failed to parse JSON: {e}")
            logger.debug(f"Response: {cleaned[:500]}")
            return []

    def _generate_stub_test_cases(self, test_input: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Generate stub test cases when LLM is not available

        Args:
            test_input: Test input dict

        Returns:
            Stub test cases
        """
        return [{
            "testCaseId": "TC001",
            "description": f"Test {test_input['change_type']} of {test_input['function_name']}",
            "stepsToReproduce": [
                "Navigate to component",
                f"Trigger {test_input['function_name']}",
                "Verify behavior"
            ],
            "expectedResult": f"Function {test_input['function_name']} behaves correctly"
        }]

    def adapt_module_analysis_to_test_suite(
        self,
        module_analysis: Dict[str, Any],
        use_llm: bool = True
    ) -> Dict[str, Any]:
        """
        Adapt complete module analysis to test suite

        Args:
            module_analysis: Module analysis from PRChangeAnalyzer
            use_llm: Whether to use LLM for test generation

        Returns:
            Test suite dict
        """
        module_name = module_analysis["module_name"]

        test_suite = {
            "module_name": module_name,
            "file_path": module_analysis["file_path"],
            "test_cases": [],
            "metadata": {
                "total_functions": len(module_analysis["function_analyses"]),
                "affected_components": module_analysis["affected_components"],
                "affected_flows": module_analysis["affected_flows"],
            }
        }

        for function_analysis in module_analysis["function_analyses"]:
            test_input = self.adapt_function_analysis_to_test_input(function_analysis)
            test_cases = self.generate_test_cases_for_function(test_input, use_llm=use_llm)

            for test_case in test_cases:
                test_case["function_name"] = function_analysis["function_name"]
                test_case["change_type"] = function_analysis["change_type"]

            test_suite["test_cases"].extend(test_cases)

        logger.info(f"✅ Test suite for {module_name}: {len(test_suite['test_cases'])} test cases")

        return test_suite

    def adapt_pr_analysis_to_test_plan(
        self,
        pr_analysis: Dict[str, Any],
        use_llm: bool = True
    ) -> Dict[str, Any]:
        """
        Adapt complete PR analysis to test plan

        Args:
            pr_analysis: PR analysis from PRChangeAnalyzer
            use_llm: Whether to use LLM for test generation

        Returns:
            Complete test plan
        """
        test_plan = {
            "total_modules": pr_analysis["total_modules"],
            "summary": pr_analysis["summary"],
            "module_test_suites": [],
            "total_test_cases": 0
        }

        for module_analysis in pr_analysis["module_analyses"]:
            test_suite = self.adapt_module_analysis_to_test_suite(module_analysis, use_llm=use_llm)
            test_plan["module_test_suites"].append(test_suite)
            test_plan["total_test_cases"] += len(test_suite["test_cases"])

        logger.info(f"✅ Test plan complete: {test_plan['total_test_cases']} test cases across {test_plan['total_modules']} modules")

        return test_plan
