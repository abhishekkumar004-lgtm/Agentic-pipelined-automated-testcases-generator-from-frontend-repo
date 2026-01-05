#!/usr/bin/env python3
"""
Script Generator Agent
Generates executable test scripts in various frameworks
"""

import json
import logging
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType
from core.llm_client import LLMClient
from core.config import Config

logger = logging.getLogger(__name__)


class ScriptGeneratorAgent(LayeredAgent):
    """
    Script Generator Agent - Test Generation Core Layer

    Capabilities:
    - Generate Playwright test scripts
    - Generate Selenium test scripts
    - Generate Cypress test scripts
    - Create test utilities and helpers
    - Generate test data and fixtures
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None, llm_client=None, hybrid_system=None, **kwargs):
        """Initialize Script Generator Agent"""

        self.llm_client = llm_client
        self.hybrid_system = hybrid_system  # Store hybrid DB reference

        agent_config = AgentConfig(
            layer=AgentLayer.TEST_GENERATION,
            dependencies=["selector_generator"],
            max_concurrent_tasks=2,
            timeout_seconds=600
        )

        capabilities = [
            AgentCapability(
                name="generate_scripts",
                description="Generate executable test scripts",
                input_schema={
                    "type": "object",
                    "properties": {
                        "selector_result": {"type": "object"},
                        "flow_result": {"type": "object"},
                        "test_plan_result": {"type": "object"},
                        "teststore_result": {"type": "object"}
                    },
                    "required": ["selector_result", "flow_result", "test_plan_result", "teststore_result"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "script_generation_id": {"type": "string"},
                        "generated_scripts": {"type": "array"},
                        "script_summary": {"type": "object"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="script_generator",
            agent_name="Script Generator",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}

        # Initialize LLM client for script generation
        try:
            config_manager = Config()
            self.llm_client = LLMClient(config_manager)
            logger.info("🤖 Script Generator LLM client initialized")
        except Exception as e:
            logger.warning(f"⚠️ Could not initialize LLM client: {e}")
            self.llm_client = None

        # Script templates for different frameworks
        self.framework_templates = {
            "playwright": {
                "imports": [
                    "import { test, expect, Page, BrowserContext } from '@playwright/test';",
                    "import { TestUtils } from './utils/test-utils';"
                ],
                "setup": "test.beforeEach(async ({ page }) => { await TestUtils.setup(page); });",
                "teardown": "test.afterEach(async ({ page }) => { await TestUtils.cleanup(page); });"
            },
            "selenium": {
                "imports": [
                    "from selenium import webdriver",
                    "from selenium.webdriver.common.by import By",
                    "from selenium.webdriver.support.ui import WebDriverWait",
                    "from selenium.webdriver.support import expected_conditions as EC",
                    "import pytest",
                    "from utils.test_utils import TestUtils"
                ],
                "setup": "def setup_method(self, method): self.driver = TestUtils.setup_driver()",
                "teardown": "def teardown_method(self, method): TestUtils.cleanup_driver(self.driver)"
            },
            "cypress": {
                "imports": [
                    "import { TestUtils } from '../support/test-utils';"
                ],
                "setup": "beforeEach(() => { TestUtils.setup(); });",
                "teardown": "afterEach(() => { TestUtils.cleanup(); });"
            }
        }

        # Action mappings for different frameworks
        self.action_mappings = {
            "playwright": {
                "navigate": "await page.goto('{}');",
                "click": "await page.click('{}');",
                "type": "await page.fill('{}', '{}');",
                "select": "await page.selectOption('{}', '{}');",
                "wait": "await page.waitForSelector('{}', {{ timeout: {} }});",
                "verify": "await expect(page.locator('{}')).toBeVisible();",
                "extract": "const text = await page.locator('{}').textContent();"
            },
            "selenium": {
                "navigate": "self.driver.get('{}')",
                "click": "self.driver.find_element(By.CSS_SELECTOR, '{}').click()",
                "type": "element = self.driver.find_element(By.CSS_SELECTOR, '{}'); element.clear(); element.send_keys('{}')",
                "select": "Select(self.driver.find_element(By.CSS_SELECTOR, '{}')).select_by_visible_text('{}')",
                "wait": "WebDriverWait(self.driver, {}).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '{}')))",
                "verify": "assert self.driver.find_element(By.CSS_SELECTOR, '{}').is_displayed()",
                "extract": "text = self.driver.find_element(By.CSS_SELECTOR, '{}').text"
            },
            "cypress": {
                "navigate": "cy.visit('{}');",
                "click": "cy.get('{}').click();",
                "type": "cy.get('{}').clear().type('{}');",
                "select": "cy.get('{}').select('{}');",
                "wait": "cy.get('{}', {{ timeout: {} }}).should('exist');",
                "verify": "cy.get('{}').should('be.visible');",
                "extract": "cy.get('{}').invoke('text').then((text) => {{ /* use text */ }});"
            }
        }

        logger.info("📜 Script Generator Agent initialized")

    def get_capabilities(self) -> List[AgentCapability]:
        """Return list of agent capabilities"""
        return self._capabilities if hasattr(self, '_capabilities') else self.capabilities

    def generate_script(self, module_name: str, flow_data: Dict[str, Any], fields: list, framework: str, navigation_insights: Dict[str, Any], failure_scenarios: list, enhanced_context: Dict[str, Any] = None) -> str:
        """Public method to generate test script WITH HYBRID DB QUERY"""

        # Query Hybrid DB for code patterns if not already provided in enhanced_context
        if self.hybrid_system and not enhanced_context:
            try:
                logger.info(f"🔍 Script Generator querying code patterns from DB for {module_name}...")
                from agents.test_generation.enhanced_context_builder import EnhancedContextBuilder
                context_builder = EnhancedContextBuilder(chroma_client=self.hybrid_system.vector_system.client)
                enhanced_context = context_builder.build_test_context(module_name, flow_data.get('flow_name', ''))
                logger.info(f"✅ Loaded context: {len(enhanced_context.get('components', []))} components, {len(enhanced_context.get('jsx_elements', []))} JSX elements")
            except Exception as e:
                logger.warning(f"⚠️ Could not query hybrid DB for code patterns: {e}")
        if not hasattr(self, 'llm_client') or not self.llm_client:
            return f"// Test script for {module_name}\n// Generated using agent pipeline\n// No LLM client available"

        # Build comprehensive field list with proper selectors + XPath alternatives
        field_info = []
        for f in fields[:50]:  # Use top 50 fields instead of 20
            selector_info = f.get('primary_selector', {})
            xpath_selectors = f.get('xpath_selectors', [])

            field_entry = {
                'name': f.get('field_name', 'Unknown'),
                'type': f.get('field_type', 'text'),
                'selector': selector_info.get('selector', '') if selector_info else '',
                'selector_type': selector_info.get('selector_type', 'unknown') if selector_info else 'unknown',
                'component': f.get('component_name', 'Unknown'),
                'file': f.get('file_path', '').split('/')[-1] if f.get('file_path') else ''
            }

            # NEW: Add XPath alternatives if available
            if xpath_selectors:
                field_entry['xpath_alternatives'] = [x.get('selector') for x in xpath_selectors[:3] if x.get('selector')]

            field_info.append(field_entry)

        # Extract enhanced context information
        context_info = ""
        if enhanced_context:
            context_info = f"""
ACTUAL CODEBASE STRUCTURE (from vector DB):

Components Found:
{json.dumps([{'name': c['name'], 'file': c['file'], 'type': c['type']} for c in enhanced_context.get('components', [])[:5]], indent=2)}

Modals Found:
{json.dumps([{'name': m['name'], 'file': m['file']} for m in enhanced_context.get('modals', [])[:5]], indent=2)}

Forms Found:
{json.dumps([{'name': f['name'], 'file': f['file']} for f in enhanced_context.get('forms', [])[:5]], indent=2)}

Buttons/Actions (sample):
{json.dumps([{'text': b.get('text', 'N/A'), 'file': b['file']} for b in enhanced_context.get('buttons', [])[:10] if b.get('text')], indent=2)}

JSX Elements (sample):
{json.dumps([{'type': e['type'], 'text': e.get('text', '')[:30], 'file': e['file']} for e in enhanced_context.get('jsx_elements', [])[:10]], indent=2)}
"""

        # Build comprehensive prompt for script generation
        prompt = f"""Generate complete, comprehensive {framework} test code for the {module_name} module.

{context_info}

USER FLOW (follow these steps exactly):
{flow_data.get('flow_name', '')}

DETAILED STEPS TO IMPLEMENT:
{json.dumps(flow_data.get('steps', []), indent=2)}

AVAILABLE FIELDS FROM CODEBASE ({len(fields)} total, top {len(field_info)} shown):
{json.dumps(field_info, indent=2)}

NAVIGATION INSIGHTS:
{json.dumps(navigation_insights, indent=2)}

FAILURE SCENARIOS TO HANDLE:
{json.dumps(failure_scenarios, indent=2)}

CRITICAL REQUIREMENTS:
1. Follow the flow steps EXACTLY as described
2. Use ONLY the field names and selectors from the "Available Fields" list above
3. Do NOT hallucinate field names - only use fields from the list
4. Implement ALL steps from the flow (login, navigation, modal interactions, etc.)"""

        # Add framework-specific requirements
        if framework == "selenium":
            prompt += """
5. Use proper Selenium selectors based on the selector_type:
   - For 'name' type: By.NAME, "fieldName"
   - For 'id' type: By.ID, "fieldId"
   - For 'class' type: By.CLASS_NAME, "className"
   - For 'data-testid' type: By.CSS_SELECTOR, "[data-testid='value']"
   - For checkbox: By.CSS_SELECTOR, "input[type='checkbox'][name='fieldName']"
6. Add XPath alternatives when available (from xpath_alternatives field)
7. Handle modals with proper waits: WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"]')))
8. Handle dropdowns with: Select(driver.find_element(By.CSS_SELECTOR, 'selector')).select_by_visible_text('value')
9. Add proper waits after navigation and modal interactions using WebDriverWait
10. Verify table data after creation
11. Compare created data with original input

STRUCTURE:
- Import pytest, selenium, WebDriverWait, EC, By, Select
- Setup method with driver initialization
- Test methods implementing the complete flow step by step
- Validation tests for error cases
- Teardown method for cleanup

Return ONLY the complete Python/Selenium test code (no markdown, no explanations).
"""
            system_prompt = "You are an expert Selenium/Python test engineer. Generate production-ready, comprehensive E2E tests using pytest and Selenium that follow the exact flow steps provided. Use only the fields from the provided list. Do not hallucinate field names."
        else:  # playwright
            prompt += """
5. Use proper Playwright selectors based on the selector_type:
   - For 'name' type: input[name="fieldName"]
   - For 'id' type: #fieldId
   - For 'class' type: .className
   - For 'data-testid' type: [data-testid="value"]
   - For checkbox: input[type="checkbox"][name="fieldName"]
6. Add XPath alternatives as comments when available (from xpath_alternatives field)
7. Handle modals with proper waits: await page.waitForSelector('[role="dialog"]')
8. Handle dropdowns with: await page.selectOption('selector', 'value')
9. Add proper waits after navigation and modal interactions
10. Verify table data after creation
11. Compare created data with original input

STRUCTURE:
- Import Playwright test and expect
- Setup beforeEach with page initialization
- Main test implementing the complete flow step by step
- Validation tests for error cases
- Cleanup in afterEach

Return ONLY the complete TypeScript test code (no markdown, no explanations).
"""
            system_prompt = "You are an expert Playwright test engineer. Generate production-ready, comprehensive E2E tests that follow the exact flow steps provided. Use only the fields from the provided list. Do not hallucinate field names."

        try:
            logger.info(f"🤖 Generating {framework} script with {len(fields)} fields and {len(flow_data.get('steps', []))} steps")
            script = self.llm_client.query(prompt, system=system_prompt)

            # NEW: Remove markdown code fences if present
            import re
            script = re.sub(r'```(?:typescript|python|py)\s*\n', '', script)
            script = re.sub(r'```\s*$', '', script)
            script = re.sub(r'```\s*\n', '', script)
            script = script.strip()

            logger.info(f"✅ Generated script: {len(script)} characters")
            return script
        except Exception as e:
            logger.error(f"Script generation failed: {e}")
            return f"// Test script for {module_name}\n// Error: {str(e)}"

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "generate_scripts":
                    return self._handle_script_generation_request(message)

        except Exception as e:
            logger.error(f"❌ Script Generator error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_script_generation_request(self, message: AgentMessage) -> AgentMessage:
        """Handle script generation request"""
        content = message.content
        payload = content.get("payload", {})

        selector_result = payload.get("selector_result")
        flow_result = payload.get("flow_result")
        test_plan_result = payload.get("test_plan_result")
        teststore_result = payload.get("teststore_result")

        if not all([selector_result, flow_result, test_plan_result, teststore_result]):
            return self._create_error_response(message, "All required results are needed for script generation")

        logger.info(f"📜 Generating test scripts from selectors: {selector_result.get('selector_generation_id')}")

        try:
            script_result = self._generate_scripts(selector_result, flow_result, test_plan_result, teststore_result)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Navigation Intelligence (Intelligence Layer)
            return AgentMessage(
                id=f"script_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="navigation_intelligence",
                message_type=MessageType.REQUEST,
                content={
                    "action": "analyze_navigation_patterns",
                    "payload": {
                        "script_result": script_result,
                        "test_plan_result": test_plan_result,
                        "teststore_result": teststore_result
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Script generation failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _generate_scripts(self, selector_result: Dict[str, Any], flow_result: Dict[str, Any],
                         test_plan_result: Dict[str, Any], teststore_result: Dict[str, Any]) -> Dict[str, Any]:
        """Generate test scripts for all frameworks"""

        script_generation_id = f"scripts_{int(datetime.now().timestamp())}"
        generation_start = datetime.now()

        updated_flows = selector_result.get("updated_flows", [])
        generated_scripts = []

        # Generate scripts for selected frameworks based on environment variable
        frameworks_env = os.getenv('TEST_FRAMEWORKS', 'selenium').lower()
        if frameworks_env == 'all':
            frameworks = ["playwright", "selenium", "cypress"]
        else:
            frameworks = [fw.strip() for fw in frameworks_env.split(',') if fw.strip() in ["playwright", "selenium", "cypress"]]
            if not frameworks:
                frameworks = ["selenium"]  # Default fallback

        logger.info(f"📜 Generating scripts for {len(updated_flows)} flows across {len(frameworks)} frameworks")

        for framework in frameworks:
            framework_scripts = self._generate_framework_scripts(framework, updated_flows, test_plan_result)
            generated_scripts.extend(framework_scripts)

        # Generate utility files
        utility_scripts = self._generate_utility_scripts(frameworks, test_plan_result)
        generated_scripts.extend(utility_scripts)

        # Generate test data
        test_data_scripts = self._generate_test_data_scripts(test_plan_result)
        generated_scripts.extend(test_data_scripts)

        generation_duration = (datetime.now() - generation_start).total_seconds()

        # Analyze generated scripts
        script_analysis = self._analyze_generated_scripts(generated_scripts)

        script_result = {
            "script_generation_id": script_generation_id,
            "selector_generation_id": selector_result.get("selector_generation_id"),
            "generation_timestamp": datetime.now().isoformat(),
            "generation_duration": generation_duration,
            "generated_scripts": generated_scripts,
            "script_summary": {
                "total_scripts": len(generated_scripts),
                "frameworks_supported": frameworks,
                "flows_converted": len(updated_flows),
                "utility_scripts": len(utility_scripts),
                "test_data_scripts": len(test_data_scripts),
                "script_analysis": script_analysis,
                "estimated_execution_time": sum(script.get("estimated_runtime", 30) for script in generated_scripts)
            }
        }

        # Write scripts to files if enabled
        if os.getenv('WRITE_TEST_FILES', 'false').lower() == 'true':
            self._write_scripts_to_files(generated_scripts, script_generation_id)

        logger.info(f"✅ Script generation completed: {len(generated_scripts)} scripts in {generation_duration:.2f}s")
        return script_result

    def _generate_framework_scripts(self, framework: str, updated_flows: List[Dict[str, Any]],
                                   test_plan_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate scripts for a specific framework"""

        framework_scripts = []

        for flow in updated_flows:
            try:
                script = self._generate_single_flow_script(framework, flow, test_plan_result)
                if script:
                    framework_scripts.append(script)
                    logger.debug(f"✅ Generated {framework} script for flow: {flow.get('flow_name')}")
            except Exception as e:
                logger.warning(f"⚠️ Could not generate {framework} script for flow {flow.get('flow_id', 'unknown')}: {e}")

        return framework_scripts

    def _generate_single_flow_script(self, framework: str, flow: Dict[str, Any],
                                    test_plan_result: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Generate script for a single flow"""

        flow_id = flow.get("flow_id", "unknown")
        flow_name = flow.get("flow_name", "Test Flow")
        flow_steps = flow.get("steps", [])

        if not flow_steps:
            return None

        # Generate script content
        script_lines = []

        # Add imports
        template = self.framework_templates.get(framework, {})
        imports = template.get("imports", [])
        script_lines.extend(imports)
        script_lines.append("")

        # Add test description and setup
        if framework == "playwright":
            script_lines.extend([
                f"test.describe('{flow_name}', () => {{",
                f"  test('{flow_name}', async ({{ page }}) => {{"
            ])
        elif framework == "selenium":
            script_lines.extend([
                f"class Test{self._sanitize_class_name(flow_name)}:",
                f"    def test_{self._sanitize_method_name(flow_id)}(self):"
            ])
        elif framework == "cypress":
            script_lines.extend([
                f"describe('{flow_name}', () => {{",
                f"  it('should {flow_name.lower()}', () => {{"
            ])

        # Add step implementations
        step_lines = self._generate_step_implementations(framework, flow_steps)
        script_lines.extend(step_lines)

        # Add test closure
        if framework == "playwright":
            script_lines.extend([
                "  });",
                "});"
            ])
        elif framework == "cypress":
            script_lines.extend([
                "  });",
                "});"
            ])

        # Generate script content
        script_content = "\n".join(script_lines)

        # Enhance with LLM if available
        if self.llm_client:
            script_content = self._enhance_script_with_llm(script_content, framework, flow)

        return {
            "script_id": f"{flow_id}_{framework}",
            "flow_id": flow_id,
            "framework": framework,
            "script_name": f"{self._sanitize_filename(flow_name)}.{self._get_file_extension(framework)}",
            "script_content": script_content,
            "script_type": "test",
            "estimated_runtime": len(flow_steps) * 2,  # 2 seconds per step estimate
            "priority": flow.get("priority", "medium"),
            "test_case_type": flow.get("test_case_type", "functional"),
            "dependencies": self._extract_dependencies(flow),
            "generation_metadata": {
                "generated_at": datetime.now().isoformat(),
                "framework": framework,
                "step_count": len(flow_steps),
                "llm_enhanced": bool(self.llm_client)
            }
        }

    def _generate_step_implementations(self, framework: str, flow_steps: List[Dict[str, Any]]) -> List[str]:
        """Generate step implementations for framework"""

        step_lines = []
        action_map = self.action_mappings.get(framework, {})
        indent = "    " if framework == "selenium" else "    "

        for step in flow_steps:
            action = step.get("action", "unknown")
            params = step.get("parameters", {})

            if action in action_map:
                try:
                    step_line = self._generate_step_line(framework, action, params, action_map)
                    if step_line:
                        step_lines.append(f"{indent}{step_line}")

                        # Add wait after step if specified
                        wait_after = params.get("wait_after", 0)
                        if wait_after > 0:
                            if framework == "playwright":
                                step_lines.append(f"{indent}await page.waitForTimeout({wait_after});")
                            elif framework == "selenium":
                                step_lines.append(f"{indent}time.sleep({wait_after / 1000})")
                            elif framework == "cypress":
                                step_lines.append(f"{indent}cy.wait({wait_after});")

                except Exception as e:
                    logger.warning(f"⚠️ Could not generate step for {action}: {e}")
                    # Add comment for manual implementation
                    step_lines.append(f"{indent}// TODO: Implement {action} - {step.get('description', '')}")

        return step_lines

    def _generate_step_line(self, framework: str, action: str, params: Dict[str, Any], action_map: Dict[str, str]) -> Optional[str]:
        """Generate a single step line"""

        template = action_map.get(action)
        if not template:
            return None

        if action == "navigate":
            target_url = params.get("target_url", "/")
            return template.format(target_url)

        elif action == "click":
            selector = params.get("selector", "")
            return template.format(selector)

        elif action == "type":
            selector = params.get("selector", "")
            text = params.get("text", "")
            return template.format(selector, text)

        elif action == "select":
            selector = params.get("selector", "")
            option = params.get("option", "")
            return template.format(selector, option)

        elif action == "wait":
            if framework == "playwright":
                selector = params.get("condition", "").replace("_visible", "").replace("_loaded", "")
                timeout = params.get("timeout", 5000)
                return template.format(selector, timeout)
            elif framework == "selenium":
                timeout_seconds = params.get("timeout", 5000) / 1000
                selector = params.get("condition", "").replace("_visible", "").replace("_loaded", "")
                return template.format(timeout_seconds, selector)
            else:
                selector = params.get("condition", "").replace("_visible", "").replace("_loaded", "")
                timeout = params.get("timeout", 5000)
                return template.format(selector, timeout)

        elif action == "verify":
            selector = params.get("selector", "")
            return template.format(selector)

        elif action == "extract":
            selector = params.get("selector", "")
            return template.format(selector)

        return None

    def _enhance_script_with_llm(self, script_content: str, framework: str, flow: Dict[str, Any]) -> str:
        """Enhance script using LLM for better quality"""

        try:
            prompt = f"""
            Enhance this {framework} test script with the following improvements:
            1. Add proper error handling
            2. Add meaningful comments
            3. Add retry logic where appropriate
            4. Optimize for reliability
            5. Add assertions where missing

            Flow context:
            - Flow Type: {flow.get('flow_type', 'unknown')}
            - Priority: {flow.get('priority', 'medium')}
            - Test Case Type: {flow.get('test_case_type', 'functional')}

            Current script:
            {script_content}

            Please return the enhanced script maintaining the same structure but with improvements.
            """

            enhanced_script = self.llm_client.query(prompt)

            # Basic validation - ensure the enhanced script looks reasonable
            if len(enhanced_script) > len(script_content) * 0.8 and framework in enhanced_script:
                return enhanced_script
            else:
                logger.warning("⚠️ LLM enhancement did not produce valid script, using original")
                return script_content

        except Exception as e:
            logger.warning(f"⚠️ LLM enhancement failed: {e}")
            return script_content

    def _generate_utility_scripts(self, frameworks: List[str], test_plan_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate utility scripts for frameworks"""

        utility_scripts = []

        for framework in frameworks:
            # Generate test utilities
            util_script = self._generate_test_utils(framework)
            if util_script:
                utility_scripts.append(util_script)

            # Generate page object models
            pom_script = self._generate_page_objects(framework, test_plan_result)
            if pom_script:
                utility_scripts.append(pom_script)

        # Generate configuration files
        config_scripts = self._generate_config_files(frameworks)
        utility_scripts.extend(config_scripts)

        return utility_scripts

    def _generate_test_utils(self, framework: str) -> Optional[Dict[str, Any]]:
        """Generate test utilities for framework"""

        if framework == "playwright":
            content = '''
import { Page, BrowserContext } from '@playwright/test';

export class TestUtils {
    static async setup(page: Page): Promise<void> {
        // Set default timeout
        page.setDefaultTimeout(30000);

        // Setup viewport
        await page.setViewportSize({ width: 1280, height: 720 });

        // Add custom commands
        await this.addCustomCommands(page);
    }

    static async cleanup(page: Page): Promise<void> {
        // Clear local storage
        await page.evaluate(() => localStorage.clear());

        // Clear session storage
        await page.evaluate(() => sessionStorage.clear());
    }

    static async addCustomCommands(page: Page): Promise<void> {
        // Add custom helper functions
        await page.addInitScript(() => {
            window.testUtils = {
                waitForStableDOM: () => new Promise(resolve => {
                    let timeout;
                    const observer = new MutationObserver(() => {
                        clearTimeout(timeout);
                        timeout = setTimeout(() => {
                            observer.disconnect();
                            resolve(true);
                        }, 100);
                    });
                    observer.observe(document.body, { childList: true, subtree: true });
                })
            };
        });
    }

    static async waitForElement(page: Page, selector: string, timeout: number = 10000): Promise<void> {
        await page.waitForSelector(selector, { timeout, state: 'visible' });
    }

    static async safeClick(page: Page, selector: string): Promise<void> {
        await this.waitForElement(page, selector);
        await page.click(selector);
    }

    static async safeType(page: Page, selector: string, text: string): Promise<void> {
        await this.waitForElement(page, selector);
        await page.fill(selector, text);
    }
}
'''
        elif framework == "selenium":
            content = '''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

class TestUtils:
    @staticmethod
    def setup_driver():
        """Setup Chrome driver with optimal settings"""
        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--window-size=1280,720')

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(10)
        return driver

    @staticmethod
    def cleanup_driver(driver):
        """Clean up driver resources"""
        if driver:
            driver.quit()

    @staticmethod
    def wait_for_element(driver, selector, timeout=10):
        """Wait for element to be present and visible"""
        return WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
        )

    @staticmethod
    def safe_click(driver, selector, timeout=10):
        """Safely click element with wait"""
        element = TestUtils.wait_for_element(driver, selector, timeout)
        element.click()
        return element

    @staticmethod
    def safe_type(driver, selector, text, timeout=10):
        """Safely type into element with wait"""
        element = TestUtils.wait_for_element(driver, selector, timeout)
        element.clear()
        element.send_keys(text)
        return element

    @staticmethod
    def wait_for_stable_dom(driver, timeout=5):
        """Wait for DOM to stabilize"""
        time.sleep(0.5)  # Initial wait
        # Could implement more sophisticated DOM stability check
'''
        elif framework == "cypress":
            content = '''
export class TestUtils {
    static setup() {
        // Set viewport
        cy.viewport(1280, 720);

        // Add custom commands
        this.addCustomCommands();
    }

    static cleanup() {
        // Clear application data
        cy.clearLocalStorage();
        cy.clearCookies();
    }

    static addCustomCommands() {
        // Add custom Cypress commands
        Cypress.Commands.add('safeClick', (selector, options = {}) => {
            cy.get(selector, { timeout: 10000, ...options })
                .should('be.visible')
                .should('not.be.disabled')
                .click();
        });

        Cypress.Commands.add('safeType', (selector, text, options = {}) => {
            cy.get(selector, { timeout: 10000, ...options })
                .should('be.visible')
                .should('not.be.disabled')
                .clear()
                .type(text);
        });

        Cypress.Commands.add('waitForStableDOM', () => {
            cy.wait(100); // Basic stability wait
        });
    }

    static waitForElement(selector, timeout = 10000) {
        return cy.get(selector, { timeout }).should('exist');
    }
}
'''
        else:
            return None

        return {
            "script_id": f"test_utils_{framework}",
            "framework": framework,
            "script_name": f"test-utils.{self._get_file_extension(framework)}",
            "script_content": content.strip(),
            "script_type": "utility",
            "estimated_runtime": 0,
            "priority": "high",
            "dependencies": [],
            "generation_metadata": {
                "generated_at": datetime.now().isoformat(),
                "script_purpose": "test_utilities"
            }
        }

    def _generate_page_objects(self, framework: str, test_plan_result: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Generate page object models"""

        if framework == "playwright":
            content = '''
import { Page } from '@playwright/test';

export class BasePage {
    constructor(protected page: Page) {}

    async navigate(url: string): Promise<void> {
        await this.page.goto(url);
        await this.waitForPageLoad();
    }

    async waitForPageLoad(): Promise<void> {
        await this.page.waitForLoadState('networkidle');
    }
}

export class HomePage extends BasePage {
    // Common homepage selectors
    private selectors = {
        title: '[data-testid="page-title"]',
        navigation: '[data-testid="main-navigation"]',
        content: '[data-testid="main-content"]'
    };

    async getTitle(): Promise<string> {
        return await this.page.textContent(this.selectors.title) || '';
    }

    async isNavigationVisible(): Promise<boolean> {
        return await this.page.isVisible(this.selectors.navigation);
    }
}

export class FormPage extends BasePage {
    private selectors = {
        form: '[data-testid="main-form"]',
        submitButton: '[data-testid="submit-button"]',
        cancelButton: '[data-testid="cancel-button"]'
    };

    async fillForm(data: Record<string, string>): Promise<void> {
        for (const [field, value] of Object.entries(data)) {
            await this.page.fill(`[data-testid="${field}-input"]`, value);
        }
    }

    async submit(): Promise<void> {
        await this.page.click(this.selectors.submitButton);
    }
}
'''
        else:
            return None

        return {
            "script_id": f"page_objects_{framework}",
            "framework": framework,
            "script_name": f"page-objects.{self._get_file_extension(framework)}",
            "script_content": content.strip(),
            "script_type": "page_object",
            "estimated_runtime": 0,
            "priority": "medium",
            "dependencies": [],
            "generation_metadata": {
                "generated_at": datetime.now().isoformat(),
                "script_purpose": "page_objects"
            }
        }

    def _generate_config_files(self, frameworks: List[str]) -> List[Dict[str, Any]]:
        """Generate configuration files for frameworks"""

        config_scripts = []

        if "playwright" in frameworks:
            playwright_config = '''
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
    testDir: './tests',
    fullyParallel: true,
    forbidOnly: !!process.env.CI,
    retries: process.env.CI ? 2 : 0,
    workers: process.env.CI ? 1 : undefined,
    reporter: 'html',

    use: {
        baseURL: 'http://localhost:3000',
        trace: 'on-first-retry',
        screenshot: 'only-on-failure',
        video: 'retain-on-failure'
    },

    projects: [
        {
            name: 'chromium',
            use: { ...devices['Desktop Chrome'] },
        },
        {
            name: 'firefox',
            use: { ...devices['Desktop Firefox'] },
        },
        {
            name: 'webkit',
            use: { ...devices['Desktop Safari'] },
        },
        {
            name: 'mobile',
            use: { ...devices['Pixel 5'] },
        }
    ],

    webServer: {
        command: 'npm run start',
        url: 'http://localhost:3000',
        reuseExistingServer: !process.env.CI,
    }
});
'''

            config_scripts.append({
                "script_id": "playwright_config",
                "framework": "playwright",
                "script_name": "playwright.config.ts",
                "script_content": playwright_config.strip(),
                "script_type": "config",
                "estimated_runtime": 0,
                "priority": "high",
                "dependencies": [],
                "generation_metadata": {
                    "generated_at": datetime.now().isoformat(),
                    "script_purpose": "framework_config"
                }
            })

        if "cypress" in frameworks:
            cypress_config = '''
import { defineConfig } from 'cypress'

export default defineConfig({
    e2e: {
        baseUrl: 'http://localhost:3000',
        viewportWidth: 1280,
        viewportHeight: 720,
        video: true,
        screenshotOnRunFailure: true,
        defaultCommandTimeout: 10000,
        requestTimeout: 10000,
        responseTimeout: 10000,

        setupNodeEvents(on, config) {
            // implement node event listeners here
        },

        env: {
            'coverage': true
        }
    },

    component: {
        devServer: {
            framework: 'react',
            bundler: 'webpack',
        },
    },
})
'''

            config_scripts.append({
                "script_id": "cypress_config",
                "framework": "cypress",
                "script_name": "cypress.config.ts",
                "script_content": cypress_config.strip(),
                "script_type": "config",
                "estimated_runtime": 0,
                "priority": "high",
                "dependencies": [],
                "generation_metadata": {
                    "generated_at": datetime.now().isoformat(),
                    "script_purpose": "framework_config"
                }
            })

        return config_scripts

    def _generate_test_data_scripts(self, test_plan_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate test data and fixtures"""

        test_data_content = '''
export const TestData = {
    users: {
        validUser: {
            email: 'test.user@example.com',
            password: 'TestPass123!',
            firstName: 'Test',
            lastName: 'User'
        },
        invalidUser: {
            email: 'invalid-email',
            password: '123',
            firstName: '',
            lastName: ''
        }
    },

    forms: {
        validFormData: {
            name: 'Test Name',
            email: 'test@example.com',
            message: 'This is a test message'
        },
        invalidFormData: {
            name: '',
            email: 'invalid-email',
            message: ''
        }
    },

    navigation: {
        mainPages: [
            { name: 'Home', url: '/' },
            { name: 'About', url: '/about' },
            { name: 'Contact', url: '/contact' }
        ]
    },

    api: {
        endpoints: {
            users: '/api/users',
            auth: '/api/auth',
            data: '/api/data'
        }
    },

    timeouts: {
        short: 1000,
        medium: 5000,
        long: 10000,
        xhr: 15000
    }
};

export const generateRandomData = () => ({
    email: `test${Math.random().toString(36).substr(2, 9)}@example.com`,
    name: `TestUser${Math.random().toString(36).substr(2, 5)}`,
    id: Math.random().toString(36).substr(2, 9)
});
'''

        return [{
            "script_id": "test_data",
            "framework": "common",
            "script_name": "test-data.ts",
            "script_content": test_data_content.strip(),
            "script_type": "test_data",
            "estimated_runtime": 0,
            "priority": "medium",
            "dependencies": [],
            "generation_metadata": {
                "generated_at": datetime.now().isoformat(),
                "script_purpose": "test_data"
            }
        }]

    def _sanitize_class_name(self, name: str) -> str:
        """Sanitize name for class usage"""
        import re
        sanitized = re.sub(r'[^a-zA-Z0-9_]', '', name.replace(' ', ''))
        return sanitized.title() if sanitized else "TestClass"

    def _sanitize_method_name(self, name: str) -> str:
        """Sanitize name for method usage"""
        import re
        sanitized = re.sub(r'[^a-zA-Z0-9_]', '_', name.lower())
        return sanitized if sanitized else "test_method"

    def _sanitize_filename(self, name: str) -> str:
        """Sanitize name for filename usage"""
        import re
        sanitized = re.sub(r'[^a-zA-Z0-9_\-]', '-', name.lower())
        return sanitized.strip('-') if sanitized else "test-file"

    def _get_file_extension(self, framework: str) -> str:
        """Get file extension for framework"""
        extensions = {
            "playwright": "spec.ts",
            "selenium": "py",
            "cypress": "cy.ts"
        }
        return extensions.get(framework, "js")

    def _extract_dependencies(self, flow: Dict[str, Any]) -> List[str]:
        """Extract dependencies from flow"""
        dependencies = []

        # Check for framework-specific dependencies
        steps = flow.get("steps", [])
        for step in steps:
            action = step.get("action", "")
            if action == "select":
                dependencies.append("dropdown_handling")
            elif action == "extract":
                dependencies.append("data_extraction")

        # Add common dependencies
        if flow.get("flow_type") == "state_driven":
            dependencies.append("state_management")

        return list(set(dependencies))

    def _analyze_generated_scripts(self, generated_scripts: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze generated scripts"""

        analysis = {
            "total_scripts": len(generated_scripts),
            "script_types": {},
            "frameworks": {},
            "complexity_distribution": {"simple": 0, "medium": 0, "complex": 0},
            "total_lines": 0,
            "avg_lines_per_script": 0
        }

        for script in generated_scripts:
            # Count script types
            script_type = script.get("script_type", "unknown")
            analysis["script_types"][script_type] = analysis["script_types"].get(script_type, 0) + 1

            # Count frameworks
            framework = script.get("framework", "unknown")
            analysis["frameworks"][framework] = analysis["frameworks"].get(framework, 0) + 1

            # Analyze complexity
            content = script.get("script_content", "")
            line_count = len(content.splitlines())
            analysis["total_lines"] += line_count

            if line_count <= 50:
                analysis["complexity_distribution"]["simple"] += 1
            elif line_count <= 150:
                analysis["complexity_distribution"]["medium"] += 1
            else:
                analysis["complexity_distribution"]["complex"] += 1

        if generated_scripts:
            analysis["avg_lines_per_script"] = analysis["total_lines"] / len(generated_scripts)

        return analysis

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

    def _write_scripts_to_files(self, generated_scripts: List[Dict[str, Any]], generation_id: str) -> None:
        """Write generated test scripts to output folder"""
        try:
            # Create output directory
            output_dir = Path("output") / "test_scripts" / generation_id
            output_dir.mkdir(parents=True, exist_ok=True)

            files_written = 0

            for script in generated_scripts:
                script_content = script.get("script_content", "")
                file_path = script.get("file_path", "")
                framework = script.get("framework", "unknown")
                script_type = script.get("script_type", "test")

                if not script_content or not file_path:
                    continue

                # Ensure proper file extension
                if not file_path.endswith(self._get_file_extension(framework, script_type)):
                    file_path += self._get_file_extension(framework, script_type)

                # Create framework subdirectory
                framework_dir = output_dir / framework
                framework_dir.mkdir(exist_ok=True)

                # Write script to file
                full_file_path = framework_dir / file_path
                full_file_path.parent.mkdir(parents=True, exist_ok=True)

                with open(full_file_path, 'w', encoding='utf-8') as f:
                    f.write(script_content)

                files_written += 1
                logger.debug(f"📄 Written {framework} script: {full_file_path}")

            # Write generation summary
            summary_file = output_dir / "generation_summary.json"
            summary = {
                "generation_id": generation_id,
                "timestamp": datetime.now().isoformat(),
                "total_scripts": len(generated_scripts),
                "files_written": files_written,
                "frameworks": list(set(s.get("framework", "unknown") for s in generated_scripts)),
                "script_types": list(set(s.get("script_type", "test") for s in generated_scripts))
            }

            with open(summary_file, 'w', encoding='utf-8') as f:
                json.dump(summary, f, indent=2)

            logger.info(f"📁 Test scripts written to {output_dir} - {files_written} files")

        except Exception as e:
            logger.error(f"❌ Failed to write test scripts to files: {e}")

    def _get_file_extension(self, framework: str, script_type: str) -> str:
        """Get appropriate file extension for framework and script type"""
        if framework in ["playwright", "cypress"]:
            if script_type in ["config", "utils"]:
                return ".ts" if script_type == "config" else ".ts"
            return ".spec.ts"
        elif framework == "selenium":
            if script_type in ["config", "utils"]:
                return ".py"
            return "_test.py"
        else:
            return ".js"