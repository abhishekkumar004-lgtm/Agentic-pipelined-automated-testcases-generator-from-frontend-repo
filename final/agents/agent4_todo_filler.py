# -*- coding: utf-8 -*-
"""
Agent 4: TODO Filler
Fills TODO placeholders in generated test files with actual Selenium implementations
"""

from typing import Dict, Any, List, Optional
import json
import re
from pathlib import Path
from ..core.base_agent import BaseAgent
from ..core.llm_client import LLMClient


class TodoFillerAgent(BaseAgent):
    """
    Agent 4: Fills TODO placeholders with actual Selenium WebDriver code
    """

    def __init__(self, config):
        super().__init__(config, "Agent4_TodoFiller")
        self.llm = LLMClient(config)

        # Initialize Domain Expert if enabled
        self.domain_expert = None
        if config.ENABLE_DOMAIN_EXPERT:
            try:
                from .domain_expert_agent import DomainExpertAgent
                self.domain_expert = DomainExpertAgent(config)
                self.logger.info("🧠 Domain Expert enabled for Agent 4")
            except Exception as e:
                self.logger.warning(f"⚠️  Could not load Domain Expert: {e}")

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Fill TODOs in generated test file with actual implementations using self-loop

        Args:
            input_data: {
                'module_name': str,
                'test_file_path': str (path to generated .py file),
                'xpaths': Dict (XPath mappings from xpath_generator),
                'frontend_repo_path': str
            }

        Returns:
            {
                'original_file': str,
                'filled_file': str,
                'todos_found': int,
                'todos_filled': int,
                'todos_remaining': int,
                'total_iterations': int,
                'iteration_results': List[Dict]
            }
        """
        module_name = input_data.get('module_name', '')
        test_file_path = Path(input_data.get('test_file_path', ''))
        xpaths = input_data.get('xpaths', {})
        frontend_repo_path = input_data.get('frontend_repo_path', '')

        self.logger.info(f"🚀 Starting TODO filling for module: {module_name}")
        print(f"\n{'='*80}")
        print(f"AGENT 4: TODO FILLER (WITH SELF-LOOP)")
        print(f"{'='*80}")
        print(f"📋 Module: {module_name}")
        print(f"📄 Test File: {test_file_path}")
        print(f"🗺️  XPaths Available: {xpaths.get('total_elements', 0)}")
        print(f"🔄 Max Iterations: {self.config.AGENT4_TODO_FILL_ITERATIONS}")
        print(f"\n⚙️  Analyzing TODOs...\n")

        # Read the original test file
        with open(test_file_path, 'r', encoding='utf-8') as f:
            original_content = f.read()

        # Initialize tracking variables
        filled_content = original_content
        iteration_results = []
        max_iterations = self.config.AGENT4_TODO_FILL_ITERATIONS
        total_todos_filled = 0

        # Learning mechanism: Track failures and their reasons across iterations
        failure_history = []  # Stores failed TODOs with reasons for learning

        # Self-loop: Keep iterating until all TODOs are filled or max iterations reached
        for iteration in range(1, max_iterations + 1):
            print(f"\n{'═'*80}")
            print(f"ITERATION {iteration}/{max_iterations}")
            print(f"{'═'*80}\n")

            # Find remaining TODOs
            todos = self._find_todos_with_context(filled_content)

            if not todos:
                print(f"✅ All TODOs filled! No remaining TODOs found.\n")
                break

            print(f"📊 Found {len(todos)} remaining TODOs in iteration {iteration}\n")
            print(f"{'─'*80}")
            print(f"TODO SUMMARY (Iteration {iteration}):")
            print(f"{'─'*80}")
            for i, todo in enumerate(todos, 1):
                print(f"{i}. Line {todo['line_num']}: {todo['description'][:60]}...")
            print(f"{'─'*80}\n")

            # Track iteration stats
            iteration_todos_filled = 0
            iteration_todos_failed = 0
            iteration_failures = []  # Track failures in this iteration for learning

            # Fill each TODO one by one
            for i, todo in enumerate(todos, 1):
                print(f"\n{'#'*80}")
                print(f"ITERATION {iteration} - FILLING TODO {i}/{len(todos)}")
                print(f"{'#'*80}")
                print(f"📍 Line: {todo['line_num']}")
                print(f"📝 Description: {todo['description']}")
                print(f"🔍 Action Type: {todo['action_type']}")
                print(f"\n⚙️  Generating implementation...\n")

                # Check if this TODO failed before and retrieve learning
                previous_failure = self._find_previous_failure(todo, failure_history)

                try:
                    # Generate implementation for this TODO with learning context
                    implementation = self._generate_implementation(
                        todo=todo,
                        xpaths=xpaths,
                        module_name=module_name,
                        frontend_repo_path=frontend_repo_path,
                        test_context=filled_content,
                        iteration=iteration,
                        failure_history=previous_failure  # Pass previous failure context
                    )

                    if implementation:
                        # Validate the implementation before replacing
                        validation_result = self._validate_implementation(implementation, todo)

                        if validation_result['valid']:
                            # Replace the TODO section with the implementation
                            filled_content = self._replace_todo(filled_content, todo, implementation)
                            iteration_todos_filled += 1
                            total_todos_filled += 1
                            print(f"\n✅ TODO {i} filled successfully!")
                        else:
                            # Implementation failed validation
                            iteration_todos_failed += 1
                            failure_reason = validation_result.get('reason', 'Validation failed')
                            print(f"\n⚠️  TODO {i} failed validation: {failure_reason}")

                            # Record failure for learning
                            iteration_failures.append({
                                'todo': todo,
                                'iteration': iteration,
                                'reason': failure_reason,
                                'attempted_implementation': implementation
                            })
                    else:
                        iteration_todos_failed += 1
                        failure_reason = "No implementation generated by AI"
                        print(f"\n⚠️  TODO {i} could not be filled (no implementation generated)")

                        # Record failure for learning
                        iteration_failures.append({
                            'todo': todo,
                            'iteration': iteration,
                            'reason': failure_reason,
                            'attempted_implementation': None
                        })

                except Exception as e:
                    self.logger.error(f"Failed to fill TODO {i} in iteration {iteration}: {e}")
                    print(f"\n❌ Error filling TODO {i}: {e}")
                    iteration_todos_failed += 1

                    # Record failure for learning
                    iteration_failures.append({
                        'todo': todo,
                        'iteration': iteration,
                        'reason': str(e),
                        'attempted_implementation': None
                    })

            # Add iteration failures to overall failure history for learning
            failure_history.extend(iteration_failures)

            # Save iteration results
            iteration_result = {
                'iteration': iteration,
                'todos_found': len(todos),
                'todos_filled': iteration_todos_filled,
                'todos_failed': iteration_todos_failed,
                'success_rate': (iteration_todos_filled / len(todos) * 100) if todos else 0
            }
            iteration_results.append(iteration_result)

            # Iteration summary
            print(f"\n{'─'*80}")
            print(f"ITERATION {iteration} SUMMARY:")
            print(f"{'─'*80}")
            print(f"   TODOs Found: {len(todos)}")
            print(f"   TODOs Filled: {iteration_todos_filled}")
            print(f"   TODOs Failed: {iteration_todos_failed}")
            print(f"   Success Rate: {iteration_result['success_rate']:.1f}%")
            print(f"{'─'*80}\n")

            # If all TODOs were filled in this iteration, we're done
            if iteration_todos_failed == 0:
                print(f"✅ All TODOs filled in iteration {iteration}!\n")
                break

        # Save the filled file
        filled_file_path = test_file_path.parent / f"{test_file_path.stem}_filled{test_file_path.suffix}"
        with open(filled_file_path, 'w', encoding='utf-8') as f:
            f.write(filled_content)

        # Check for any remaining TODOs
        final_todos = self._find_todos_with_context(filled_content)
        todos_remaining = len(final_todos)

        # Final summary
        print(f"\n{'='*80}")
        print("TODO FILLING COMPLETE ✅")
        print(f"{'='*80}")
        print(f"\n📊 Overall Summary:")
        print(f"   Total Iterations: {len(iteration_results)}")
        print(f"   TODOs Filled: {total_todos_filled}")
        print(f"   TODOs Remaining: {todos_remaining}")

        # Count initial TODOs
        initial_todos = self._find_todos_with_context(original_content)
        initial_count = len(initial_todos)
        if initial_count > 0:
            overall_success_rate = (total_todos_filled / initial_count * 100)
            print(f"   Overall Success Rate: {overall_success_rate:.1f}%")

        print(f"\n📈 Iteration Breakdown:")
        for result in iteration_results:
            print(f"   Iteration {result['iteration']}: {result['todos_filled']}/{result['todos_found']} filled ({result['success_rate']:.1f}%)")

        print(f"\n📁 Output:")
        print(f"   Original File: {test_file_path}")
        print(f"   Filled File: {filled_file_path}")
        print(f"{'='*80}\n")

        result = {
            'original_file': str(test_file_path),
            'filled_file': str(filled_file_path),
            'todos_found': initial_count,
            'todos_filled': total_todos_filled,
            'todos_remaining': todos_remaining,
            'total_iterations': len(iteration_results),
            'iteration_results': iteration_results
        }

        self.save_output(result, f"agent4_todo_fill_summary_{module_name.lower()}.json")

        return result

    def _find_todos_with_context(self, content: str) -> List[Dict[str, Any]]:
        """
        Find all TODOs in the test file with surrounding context

        Args:
            content: File content

        Returns:
            List of TODO dictionaries with context
        """
        todos = []
        lines = content.split('\n')

        for i, line in enumerate(lines):
            if '# TODO:' in line or 'TODO:' in line:
                # Extract the TODO description
                todo_match = re.search(r'# TODO:\s*(.+)', line)
                description = todo_match.group(1) if todo_match else line.strip()

                # Find the context (previous comment line with step description)
                step_description = ""
                action_type = "unknown"

                # Look backwards for step description
                for j in range(i-1, max(0, i-5), -1):
                    prev_line = lines[j].strip()
                    if prev_line.startswith('# Step'):
                        step_match = re.search(r'# Step \d+:\s*(.+)', prev_line)
                        if step_match:
                            step_description = step_match.group(1)
                            # Determine action type from description
                            action_type = self._determine_action_type(step_description)
                            break

                # Get surrounding context (5 lines before and after)
                context_start = max(0, i-5)
                context_end = min(len(lines), i+5)
                context = '\n'.join(lines[context_start:context_end])

                # Get indentation level
                indentation = len(line) - len(line.lstrip())

                todos.append({
                    'line_num': i + 1,
                    'description': description,
                    'step_description': step_description,
                    'action_type': action_type,
                    'context': context,
                    'indentation': indentation,
                    'original_line': line
                })

        return todos

    def _determine_action_type(self, description: str) -> str:
        """
        Determine the action type from step description

        Args:
            description: Step description

        Returns:
            Action type (click, input, verify, wait, navigate, etc.)
        """
        description_lower = description.lower()

        if any(word in description_lower for word in ['click', 'tap', 'press', 'select']):
            return 'click'
        elif any(word in description_lower for word in ['enter', 'input', 'type', 'fill', 'provide']):
            return 'input'
        elif any(word in description_lower for word in ['verify', 'check', 'validate', 'assert', 'confirm']):
            return 'verify'
        elif any(word in description_lower for word in ['wait', 'pause', 'delay']):
            return 'wait'
        elif any(word in description_lower for word in ['navigate', 'go to', 'open', 'access']):
            return 'navigate'
        elif any(word in description_lower for word in ['scroll', 'swipe']):
            return 'scroll'
        elif any(word in description_lower for word in ['hover', 'mouse over']):
            return 'hover'
        else:
            return 'generic'

    def _generate_implementation(
        self,
        todo: Dict[str, Any],
        xpaths: Dict[str, Any],
        module_name: str,
        frontend_repo_path: str,
        test_context: str,
        iteration: int = 1,
        failure_history: Optional[Dict[str, Any]] = None
    ) -> Optional[str]:
        """
        Generate Selenium implementation for a TODO with learning from previous failures

        Args:
            todo: TODO dictionary with context
            xpaths: XPath mappings
            module_name: Module name
            frontend_repo_path: Frontend repository path
            test_context: Current test file content for context
            iteration: Current iteration number (for retry context)
            failure_history: Previous failure information for this TODO (learning)

        Returns:
            Generated implementation code or None
        """
        # 🧠 CONSULT DOMAIN EXPERT for selector recommendation (if enabled and action is click/input)
        selector_recommendation = None
        if self.domain_expert and iteration == 1:  # Only on first iteration to avoid overhead
            action_type = todo.get('action_type', '').lower()
            if action_type in ['click', 'input', 'select', 'navigate']:
                selector_recommendation = self._get_selector_recommendation(
                    module_name, todo, xpaths
                )

        # Build the prompt for code generation with learning context and selector recommendation
        prompt = self._build_implementation_prompt(
            todo=todo,
            xpaths=xpaths,
            module_name=module_name,
            frontend_repo_path=frontend_repo_path,
            test_context=test_context,
            iteration=iteration,
            failure_history=failure_history,
            selector_recommendation=selector_recommendation
        )

        # Call AI with streaming
        try:
            implementation = self.llm.create_message(
                messages=[{"role": "user", "content": prompt}],
                system=self._get_system_prompt(),
                stream=True
            )

            # Extract code from response
            code = self._extract_code_from_response(implementation)
            return code

        except Exception as e:
            self.logger.error(f"Failed to generate implementation: {e}")
            return None

    def _get_system_prompt(self) -> str:
        """Get system prompt for code generation"""
        return f"""You are an EXPERT Selenium WebDriver test automation engineer working on the {self.config.APP_NAME}.

Application: {self.config.APP_NAME}
Description: {self.config.APP_DESCRIPTION}
Frontend Repository: {self.config.FRONTEND_REPO_PATH}

Your task is to generate EXECUTABLE Selenium WebDriver Python code to replace TODO placeholders in test files.

⚠️  CRITICAL REQUIREMENTS - FOLLOW STRICTLY:

1. **NEVER use placeholders**: NEVER output "YOUR_XPATH_HERE", "TODO", "IMPLEMENT_THIS" or any placeholder text
2. **ALWAYS generate real code**: Every TODO MUST be replaced with actual executable Selenium code
3. **NO markdown**: NEVER use ```python or ``` - return ONLY raw Python code
4. **NO explanations**: Do NOT add explanations before or after the code
5. **Match indentation**: Use the EXACT indentation level specified in the prompt

SELENIUM CODE GENERATION RULES:

**For 'click' actions:**
```
try:
    element = self.wait.until(EC.element_to_be_clickable((By.XPATH, "xpath_here")))
    element.click()
    time.sleep(0.5)
except TimeoutException:
    print("❌ Failed to click element")
    raise
```

**For 'input' actions:**
```
try:
    input_field = self.wait.until(EC.visibility_of_element_located((By.XPATH, "xpath_here")))
    input_field.clear()
    input_field.send_keys("value_here")
    time.sleep(0.3)
except TimeoutException:
    print("❌ Failed to input value")
    raise
```

**For 'verify' actions:**
```
try:
    element = self.wait.until(EC.presence_of_element_located((By.XPATH, "xpath_here")))
    assert element.is_displayed(), "Element not visible"
    print("✅ Verification passed")
except (TimeoutException, AssertionError) as e:
    print(f"❌ Verification failed: {e}")
    raise
```

**For 'navigate' actions:**
```
try:
    nav_link = self.wait.until(EC.element_to_be_clickable((By.XPATH, "xpath_here")))
    nav_link.click()
    time.sleep(1.0)  # Wait for page load
except TimeoutException:
    print("❌ Failed to navigate")
    raise
```

**When NO XPath available:**
- Use CSS selectors: By.CSS_SELECTOR, ".class-name" or "#id"
- Use text-based: By.LINK_TEXT, "Link Text"
- Use partial text: By.PARTIAL_LINK_TEXT, "Partial"
- Use generic XPath: By.XPATH, "//button[contains(text(), 'Text')]"

**MANDATORY ELEMENTS IN EVERY CODE BLOCK:**
✓ Use self.driver and self.wait (already defined in class)
✓ Include try-except for TimeoutException
✓ Add time.sleep() after interactions (0.3-1.0s)
✓ Add print() statements for visibility
✓ Use actual locators - NEVER placeholders

OUTPUT FORMAT:
Return ONLY the Python code without any markdown, explanations, or extra text.
The code should be directly insertable into the test file.
"""

    def _build_implementation_prompt(
        self,
        todo: Dict[str, Any],
        xpaths: Dict[str, Any],
        module_name: str,
        frontend_repo_path: str,
        test_context: str,
        iteration: int = 1,
        failure_history: Optional[Dict[str, Any]] = None,
        selector_recommendation: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Build the prompt for implementation generation with learning from failures

        Args:
            todo: TODO dictionary
            xpaths: XPath mappings
            module_name: Module name
            frontend_repo_path: Frontend repository path
            test_context: Current test file content
            iteration: Current iteration number
            failure_history: Previous failure information (learning context)
            selector_recommendation: Domain Expert selector recommendation

        Returns:
            Formatted prompt
        """
        # Find relevant XPaths for this action
        relevant_xpaths = self._find_relevant_xpaths(todo['step_description'], xpaths)

        # Extract class context (to understand available variables)
        class_context = self._extract_class_context(test_context)

        # Build learning context from previous failures
        learning_context = ""
        if failure_history:
            learning_context = f"""

================================================================================
                        LEARNING FROM PREVIOUS FAILURES                         
================================================================================

This TODO has FAILED in previous iteration(s). Learn from these failures:

Previous Failure (Iteration {failure_history['iteration']}):
Reason: {failure_history['reason']}

"""
            if failure_history.get('attempted_implementation'):
                learning_context += f"""Failed Implementation Attempt:
```python
{failure_history['attempted_implementation'][:500]}...
```

"""
            learning_context += """CRITICAL LEARNING POINTS:
1. DO NOT repeat the same approach that failed
2. Analyze WHY the previous attempt failed
3. Use a fundamentally different strategy
4. If validation failed, ensure proper syntax and indentation
5. If XPath not found, try CSS selectors or text-based locators
6. If timeout occurred, use more flexible waiting strategies

"""

        # Build iteration-specific guidance
        iteration_guidance = ""
        if iteration > 1:
            iteration_guidance = f"""
RETRY ITERATION {iteration}:
This TODO was not filled in previous iteration(s). Please try a different approach:
- If no XPath found previously, use more generic locators (CSS selectors, text-based)
- Consider using alternative Selenium strategies (find_elements, ActionChains, JS execution)
- Use broader or more flexible locator patterns
- Add more robust error handling
"""

        xpath_context = ""
        if relevant_xpaths:
            xpath_context = "\n\nAvailable XPath Mappings:\n"
            for xpath_info in relevant_xpaths[:5]:  # Top 5 most relevant
                xpath_context += f"- Element: {xpath_info.get('identifier', 'N/A')}\n"
                xpath_context += f"  XPath: {xpath_info.get('xpath', 'N/A')}\n"
                xpath_context += f"  Confidence: {xpath_info.get('confidence', 'N/A')}\n"
                xpath_context += f"  Attributes: {xpath_info.get('attributes', {})}\n\n"
        else:
            xpath_context = "\n\nNo direct XPath mappings found. Please generate appropriate locator based on the action description and frontend patterns.\n"
            if iteration > 1:
                xpath_context += "SUGGESTION: Try using CSS selectors, text-based locators, or JavaScript execution as alternatives.\n"

        # 🧠 Add Domain Expert selector recommendation (if available)
        expert_recommendation = ""
        if selector_recommendation:
            primary = selector_recommendation.get('primary_selector', {})
            expert_recommendation = f"""

================================================================================
                     DOMAIN EXPERT SELECTOR RECOMMENDATION
================================================================================

The Domain Expert (trained on {module_name} module) recommends:

PRIMARY SELECTOR (Confidence: {primary.get('confidence', 'N/A').upper()}):
  Type: {primary.get('type', 'N/A')}
  Value: {primary.get('value', 'N/A')}
  Reasoning: {primary.get('reasoning', 'N/A')}

"""
            alternatives = selector_recommendation.get('alternatives', [])
            if alternatives:
                expert_recommendation += "ALTERNATIVE SELECTORS:\n"
                for i, alt in enumerate(alternatives[:2], 1):
                    expert_recommendation += f"  {i}. [{alt.get('type')}] {alt.get('value')} (confidence: {alt.get('confidence')})\n"

            fallback = selector_recommendation.get('fallback_strategy', '')
            if fallback:
                expert_recommendation += f"\nFALLBACK STRATEGY: {fallback}\n"

            expert_recommendation += "\n⚠️  IMPORTANT: Prefer the Domain Expert's recommendation as it's based on actual frontend knowledge.\n"

        return f"""Module: {module_name}
Frontend Repository: {frontend_repo_path}
{learning_context}
{iteration_guidance}
TODO to Replace:
Line Number: {todo['line_num']}
Description: {todo['description']}
Step Description: {todo['step_description']}
Action Type: {todo['action_type']}
Indentation: {todo['indentation']} spaces

Context (surrounding code):
```python
{todo['context']}
```

Test Class Context:
{class_context}
{xpath_context}
{expert_recommendation}

Task: Generate Selenium WebDriver code to replace this TODO.

Requirements:
1. The code should implement: {todo['step_description']}
2. Use indentation of {todo['indentation']} spaces
3. Use self.driver and self.wait from test class
4. Include try-except for TimeoutException
5. Add print statement for visibility
6. Use appropriate Selenium locators and waits
7. Follow the action type: {todo['action_type']}
{f"8. This is retry iteration {iteration} - try alternative locator strategies if previous attempts failed" if iteration > 1 else ""}

Generate ONLY the Python code (no markdown, no explanations)."""

    def _find_previous_failure(self, todo: Dict[str, Any], failure_history: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        """
        Find if this TODO failed in a previous iteration

        Args:
            todo: Current TODO being processed
            failure_history: List of all previous failures

        Returns:
            Previous failure information or None
        """
        # Match by line number and description
        for failure in reversed(failure_history):  # Check most recent first
            failed_todo = failure['todo']
            if (failed_todo['line_num'] == todo['line_num'] and
                failed_todo['description'] == todo['description']):
                return failure
        return None

    def _validate_implementation(self, implementation: str, todo: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate generated implementation before inserting

        Args:
            implementation: Generated code
            todo: TODO context

        Returns:
            Dict with 'valid': bool and optional 'reason': str
        """
        # Basic validation checks
        if not implementation or not implementation.strip():
            return {'valid': False, 'reason': 'Empty implementation'}

        # Check for markdown artifacts
        if '```' in implementation:
            return {'valid': False, 'reason': 'Contains markdown code blocks'}

        # Check for placeholder text (but be lenient with assertions)
        strict_placeholders = ['YOUR_XPATH_HERE', 'YOUR_CODE_HERE', 'IMPLEMENT_THIS']
        for placeholder in strict_placeholders:
            if placeholder in implementation:
                return {'valid': False, 'reason': f'Contains placeholder: {placeholder}'}

        # Allow TODO/FIXME in comments, just not as the only content
        if 'TODO' in implementation and not any(
            keyword in implementation for keyword in ['driver', 'wait', 'find_element', 'assert', 'self.']
        ):
            return {'valid': False, 'reason': 'Contains only TODO comments without code'}

        # Check for basic Python syntax (indentation should exist)
        lines = implementation.split('\n')
        has_code = False
        code_lines = 0
        for line in lines:
            stripped = line.strip()
            if stripped and not stripped.startswith('#'):
                has_code = True
                code_lines += 1

        if not has_code:
            return {'valid': False, 'reason': 'No actual code found (only comments)'}

        # Check action type to determine validation strictness
        action_type = todo.get('action_type', '').lower()

        # For verify/assert actions, allow assertions even without Selenium
        if action_type in ['verify', 'assert', 'check']:
            assertion_patterns = ['assert', 'self.assert', 'assertEqual', 'assertTrue', 'in', '==']
            has_assertion = any(pattern in implementation for pattern in assertion_patterns)
            if has_assertion:
                return {'valid': True}  # Valid assertion code

        # For other actions, check for Selenium patterns
        selenium_patterns = [
            'driver', 'wait', 'find_element', 'click()', 'send_keys',
            'EC.', 'By.', 'WebDriverWait', 'element', 'execute_script',
            'get_attribute', 'is_displayed', 'is_enabled'
        ]

        has_selenium = any(pattern in implementation for pattern in selenium_patterns)

        # Be lenient: if we have multiple lines of code, assume it's valid
        if code_lines >= 2 and (has_selenium or action_type in ['verify', 'assert', 'check']):
            return {'valid': True}

        if not has_selenium:
            return {'valid': False, 'reason': 'No Selenium code detected'}

        # All checks passed
        return {'valid': True}

    def _find_relevant_xpaths(self, step_description: str, xpaths: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Find relevant XPaths based on step description

        Args:
            step_description: Step description
            xpaths: All XPath mappings

        Returns:
            List of relevant XPath entries
        """
        relevant = []

        # Extract keywords from step description
        keywords = set(re.findall(r'\b\w+\b', step_description.lower()))

        # Remove common words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'with', 'from'}
        keywords = keywords - stop_words

        # Search through XPath mappings
        by_type = xpaths.get('by_type', {})

        for element_type, elements in by_type.items():
            for element in elements:
                # Check if any keyword matches the identifier or attributes
                identifier = element.get('identifier', '').lower()
                attributes = str(element.get('attributes', {})).lower()

                # Calculate relevance score
                score = 0
                for keyword in keywords:
                    if keyword in identifier:
                        score += 3
                    if keyword in attributes:
                        score += 1

                if score > 0:
                    element_copy = element.copy()
                    element_copy['relevance_score'] = score
                    relevant.append(element_copy)

        # Sort by relevance score
        relevant.sort(key=lambda x: x.get('relevance_score', 0), reverse=True)

        return relevant

    def _extract_class_context(self, test_content: str) -> str:
        """
        Extract test class context (variables, setup, etc.)

        Args:
            test_content: Test file content

        Returns:
            Context description
        """
        context_parts = []

        # Extract class name
        class_match = re.search(r'class\s+(\w+)', test_content)
        if class_match:
            context_parts.append(f"Class: {class_match.group(1)}")

        # Extract setup method variables
        if 'def setup_method' in test_content or 'def setUp' in test_content:
            context_parts.append("Available variables:")
            if 'self.driver' in test_content:
                context_parts.append("  - self.driver (WebDriver instance)")
            if 'self.wait' in test_content:
                context_parts.append("  - self.wait (WebDriverWait instance)")
            if 'self.base_url' in test_content:
                context_parts.append("  - self.base_url (Base URL)")

        return '\n'.join(context_parts) if context_parts else "Test class with standard pytest structure"

    def _extract_code_from_response(self, response: str) -> Optional[str]:
        """
        Extract code from AI response (remove markdown, explanations, etc.)

        Args:
            response: AI response

        Returns:
            Clean code or None
        """
        # Remove markdown code blocks if present
        code_block_match = re.search(r'```(?:python)?\n(.*?)\n```', response, re.DOTALL)
        if code_block_match:
            return code_block_match.group(1).strip()

        # If no markdown, assume the whole response is code
        # But remove any leading/trailing explanations
        lines = response.strip().split('\n')

        # Find first line that looks like code (has indentation or Python keywords)
        start_idx = 0
        for i, line in enumerate(lines):
            if line.strip().startswith(('#', 'try:', 'if ', 'for ', 'while ', 'def ', 'class ', 'print(', 'self.', 'element', 'driver', 'wait')):
                start_idx = i
                break

        # Find last line that looks like code
        end_idx = len(lines)
        for i in range(len(lines)-1, -1, -1):
            if lines[i].strip() and not lines[i].strip().startswith('Note:') and not lines[i].strip().startswith('Explanation:'):
                end_idx = i + 1
                break

        code = '\n'.join(lines[start_idx:end_idx])
        return code.strip() if code.strip() else None

    def _replace_todo(self, content: str, todo: Dict[str, Any], implementation: str) -> str:
        """
        Replace TODO section with implementation

        Args:
            content: File content
            todo: TODO dictionary
            implementation: Generated implementation

        Returns:
            Updated content
        """
        lines = content.split('\n')

        # Find the TODO line
        todo_line_idx = todo['line_num'] - 1  # Convert to 0-based index

        # Find the extent of the TODO block (all commented lines after the TODO)
        todo_block_start = todo_line_idx
        todo_block_end = todo_line_idx + 1

        # Extend to include all subsequent comment/TODO lines
        while todo_block_end < len(lines):
            next_line = lines[todo_block_end].strip()
            if next_line.startswith('#') or next_line == '' or 'TODO' in next_line:
                todo_block_end += 1
            else:
                break

        # Replace the TODO block with the implementation
        lines[todo_block_start:todo_block_end] = [implementation]

        return '\n'.join(lines)

    def _get_selector_recommendation(
        self,
        module_name: str,
        todo: Dict[str, Any],
        xpaths: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """
        Consult Domain Expert for selector recommendation

        Args:
            module_name: Module name
            todo: TODO dictionary
            xpaths: Available XPath mappings

        Returns:
            Selector recommendation from Domain Expert or None
        """
        try:
            # Prepare available XPaths for the expert
            relevant_xpaths = self._find_relevant_xpaths(todo['step_description'], xpaths)
            available_xpaths = []
            for xpath_info in relevant_xpaths[:3]:  # Top 3
                available_xpaths.append({
                    'xpath': xpath_info.get('xpath', ''),
                    'confidence': xpath_info.get('confidence', 'medium')
                })

            # Consult Domain Expert
            recommendation = self.domain_expert.execute({
                'query_type': 'recommend_selector',
                'module': module_name,
                'element_description': todo['step_description'],
                'available_xpaths': available_xpaths
            })

            self.logger.info(f"🧠 Domain Expert recommended: {recommendation.get('primary_selector', {}).get('type', 'N/A')}")
            return recommendation

        except Exception as e:
            self.logger.warning(f"⚠️  Domain Expert selector recommendation failed: {e}")
            return None
