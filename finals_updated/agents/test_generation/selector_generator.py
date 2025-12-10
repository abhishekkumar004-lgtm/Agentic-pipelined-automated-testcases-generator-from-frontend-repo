#!/usr/bin/env python3
"""
Selector Generator Agent
Generates robust selectors for test automation
"""

import re
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class SelectorGeneratorAgent(LayeredAgent):
    """
    Selector Generator Agent - Test Generation Core Layer

    Capabilities:
    - Generate robust CSS selectors and XPath expressions
    - Create fallback selector strategies
    - Optimize selectors for reliability and performance
    - Generate data-testid recommendations
    - Create selector validation rules
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None, vector_store=None, graph_store=None, hybrid_system=None, **kwargs):
        """Initialize Selector Generator Agent"""

        self.vector_store = vector_store
        self.graph_store = graph_store
        self.hybrid_system = hybrid_system  # Store hybrid DB reference

        agent_config = AgentConfig(
            layer=AgentLayer.TEST_GENERATION,
            dependencies=["flow_generator"],
            max_concurrent_tasks=3,
            timeout_seconds=360
        )

        capabilities = [
            AgentCapability(
                name="generate_selectors",
                description="Generate robust selectors for test flows",
                input_schema={
                    "type": "object",
                    "properties": {
                        "flow_result": {"type": "object"},
                        "test_plan_result": {"type": "object"},
                        "teststore_result": {"type": "object"}
                    },
                    "required": ["flow_result", "test_plan_result", "teststore_result"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "selector_generation_id": {"type": "string"},
                        "selector_mappings": {"type": "object"},
                        "selector_strategies": {"type": "object"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="selector_generator",
            agent_name="Selector Generator",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}

        # Selector priority rankings (higher = more reliable)
        self.selector_priorities = {
            "data-testid": 10,
            "id": 9,
            "data-cy": 8,
            "data-test": 8,
            "name": 7,
            "class_single": 6,
            "role": 5,
            "aria-label": 5,
            "type": 4,
            "class_multiple": 3,
            "tag_with_text": 3,
            "xpath_text": 2,
            "tag": 1
        }

        # Common selector patterns
        self.selector_patterns = {
            "form_elements": {
                "input": ["[name='{}']", "[type='{}']", "input[placeholder*='{}']"],
                "select": ["select[name='{}']", "select[aria-label*='{}']"],
                "textarea": ["textarea[name='{}']", "textarea[placeholder*='{}']"],
                "button": ["button[type='{}']", "button:contains('{}')"],
                "form": ["form[id='{}']", "form[name='{}']"]
            },
            "navigation": {
                "link": ["a[href='{}']", "a:contains('{}')"],
                "nav": ["nav[role='navigation']", "[data-testid*='nav']"],
                "menu": ["[role='menu']", "[data-testid*='menu']"]
            },
            "content": {
                "heading": ["h{}:contains('{}')", "[role='heading']:contains('{}')"],
                "text": ["*:contains('{}')", "[aria-label*='{}']"],
                "image": ["img[alt*='{}']", "img[src*='{}']"]
            }
        }

        logger.info("🎯 Selector Generator Agent initialized")

    def get_capabilities(self) -> List[AgentCapability]:
        """Return list of agent capabilities"""
        return self._capabilities if hasattr(self, '_capabilities') else self.capabilities

    def enhance_selectors(self, fields: list, navigation_context: Dict[str, Any], module_name: str = None) -> list:
        """Public method to enhance selectors WITH HYBRID DB QUERY + DIRECT RESCRIPT SEARCH"""

        # Query Hybrid DB for verified selectors
        if self.hybrid_system and module_name:
            try:
                logger.info(f"🔍 Selector Generator querying verified selectors from DB for {module_name}...")
                # Query selectors_verified_scored collection
                from agents.test_generation.enhanced_context_builder import EnhancedContextBuilder
                context_builder = EnhancedContextBuilder(chroma_client=self.hybrid_system.vector_system.client)
                context = context_builder.build_test_context(module_name, "")

                # Merge DB fields with provided fields, prioritize DB fields
                db_fields = context.get('fields', [])
                if len(db_fields) > 0:
                    logger.info(f"✅ Found {len(db_fields)} verified selectors from DB, merging with flow fields")
                    # Create a map of field names to DB fields
                    db_field_map = {f['name']: f for f in db_fields}

                    # Track fields not found in DB for direct search
                    fields_not_in_db = []

                    # Enrich provided fields with DB data
                    for field in fields:
                        field_name = field.get('field_name')
                        if field_name in db_field_map:
                            # Merge DB selector info
                            db_field = db_field_map[field_name]
                            field['db_verified'] = True
                            if not field.get('primary_selector'):
                                field['primary_selector'] = {
                                    'selector': db_field.get('selector'),
                                    'type': db_field.get('type'),
                                    'confidence': 0.9
                                }
                        else:
                            # Field not in DB - add to search list
                            fields_not_in_db.append(field)

                    # NEW: Direct ReScript search for fields not in DB
                    if fields_not_in_db and hasattr(self.hybrid_system, 'comprehensive_system'):
                        logger.info(f"🔍 {len(fields_not_in_db)} fields not in DB, searching ReScript files...")
                        for field in fields_not_in_db:
                            field_name = field.get('field_name')
                            try:
                                smart_selectors = self.hybrid_system.comprehensive_system.smart_selector_search(
                                    module_name=module_name,
                                    element_identifier=field_name,
                                    search_type="auto"
                                )

                                if smart_selectors:
                                    field['selectors'] = smart_selectors[:5]
                                    field['primary_selector'] = smart_selectors[0]
                                    field['xpath_selectors'] = [s for s in smart_selectors if 'xpath' in s.get('type', '')]
                                    field['code_search_generated'] = True
                                    logger.info(f"✅ Generated {len(smart_selectors)} selectors for '{field_name}' from code search")
                            except Exception as e:
                                logger.warning(f"⚠️ Could not search ReScript files for '{field_name}': {e}")
            except Exception as e:
                logger.warning(f"⚠️ Could not query hybrid DB for selectors: {e}")
        return fields

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "generate_selectors":
                    return self._handle_selector_generation_request(message)

        except Exception as e:
            logger.error(f"❌ Selector Generator error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_selector_generation_request(self, message: AgentMessage) -> AgentMessage:
        """Handle selector generation request"""
        content = message.content
        payload = content.get("payload", {})

        flow_result = payload.get("flow_result")
        test_plan_result = payload.get("test_plan_result")
        teststore_result = payload.get("teststore_result")

        if not all([flow_result, test_plan_result, teststore_result]):
            return self._create_error_response(message, "flow_result, test_plan_result, and teststore_result are required")

        logger.info(f"🎯 Generating selectors for flows: {flow_result.get('flow_generation_id')}")

        try:
            selector_result = self._generate_selectors(flow_result, test_plan_result, teststore_result)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Script Generator
            return AgentMessage(
                id=f"selector_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="script_generator",
                message_type=MessageType.REQUEST,
                content={
                    "action": "generate_scripts",
                    "payload": {
                        "selector_result": selector_result,
                        "flow_result": flow_result,
                        "test_plan_result": test_plan_result,
                        "teststore_result": teststore_result
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Selector generation failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _generate_selectors(self, flow_result: Dict[str, Any], test_plan_result: Dict[str, Any],
                           teststore_result: Dict[str, Any]) -> Dict[str, Any]:
        """Generate selectors for all test flows"""

        selector_generation_id = f"selectors_{int(datetime.now().timestamp())}"
        generation_start = datetime.now()

        test_flows = flow_result.get("test_flows", [])
        selector_mappings = {}
        selector_strategies = {}

        logger.info(f"🎯 Processing {len(test_flows)} flows for selector generation")

        # Extract unique selectors from all flows
        unique_selectors = self._extract_unique_selectors(test_flows)

        # Generate optimized selectors for each unique target
        for selector_key, selector_info in unique_selectors.items():
            try:
                optimized_selectors = self._generate_optimized_selectors(selector_key, selector_info)
                selector_mappings[selector_key] = optimized_selectors
                logger.debug(f"✅ Generated selectors for: {selector_key}")
            except Exception as e:
                logger.warning(f"⚠️ Could not generate selectors for {selector_key}: {e}")

        # Generate global selector strategies
        selector_strategies = self._generate_selector_strategies(selector_mappings, test_flows)

        # Update flows with optimized selectors
        updated_flows = self._update_flows_with_selectors(test_flows, selector_mappings)

        generation_duration = (datetime.now() - generation_start).total_seconds()

        selector_result = {
            "selector_generation_id": selector_generation_id,
            "flow_generation_id": flow_result.get("flow_generation_id"),
            "generation_timestamp": datetime.now().isoformat(),
            "generation_duration": generation_duration,
            "selector_mappings": selector_mappings,
            "selector_strategies": selector_strategies,
            "updated_flows": updated_flows,
            "selector_summary": {
                "total_unique_selectors": len(selector_mappings),
                "flows_updated": len(updated_flows),
                "strategy_types": list(selector_strategies.keys()),
                "optimization_applied": True,
                "fallback_selectors_generated": sum(len(s.get("fallback_selectors", [])) for s in selector_mappings.values())
            }
        }

        logger.info(f"✅ Selector generation completed: {len(selector_mappings)} selectors in {generation_duration:.2f}s")
        return selector_result

    def _extract_unique_selectors(self, test_flows: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
        """Extract unique selectors from all test flows"""

        unique_selectors = {}

        for flow in test_flows:
            steps = flow.get("steps", [])
            for step in steps:
                params = step.get("parameters", {})
                selector = params.get("selector")

                if selector and selector not in unique_selectors:
                    # Analyze selector to understand its purpose
                    selector_info = self._analyze_selector(selector, step, flow)
                    unique_selectors[selector] = selector_info

        return unique_selectors

    def _analyze_selector(self, selector: str, step: Dict[str, Any], flow: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze a selector to understand its purpose and characteristics"""

        action = step.get("action", "unknown")
        action_type = step.get("action_type", "unknown")

        # Determine element type and purpose
        element_type = self._infer_element_type(selector, action)
        purpose = self._infer_purpose(selector, action, action_type)

        # Extract selector components
        selector_components = self._parse_selector(selector)

        return {
            "original_selector": selector,
            "element_type": element_type,
            "purpose": purpose,
            "action": action,
            "action_type": action_type,
            "components": selector_components,
            "flow_context": {
                "flow_id": flow.get("flow_id"),
                "flow_type": flow.get("flow_type"),
                "priority": flow.get("priority")
            },
            "optimization_hints": self._get_optimization_hints(selector, action, element_type)
        }

    def _infer_element_type(self, selector: str, action: str) -> str:
        """Infer element type from selector and action"""

        # Check for explicit element types in selector
        if "input" in selector.lower():
            return "input"
        elif "button" in selector.lower():
            return "button"
        elif "form" in selector.lower():
            return "form"
        elif "nav" in selector.lower():
            return "navigation"
        elif "select" in selector.lower():
            return "select"
        elif "textarea" in selector.lower():
            return "textarea"
        elif "img" in selector.lower():
            return "image"
        elif "a" in selector.lower() or "link" in selector.lower():
            return "link"

        # Infer from action type
        action_to_element = {
            "click": "clickable",
            "type": "input",
            "select": "select",
            "navigate": "link",
            "verify": "display"
        }

        return action_to_element.get(action, "generic")

    def _infer_purpose(self, selector: str, action: str, action_type: str) -> str:
        """Infer the purpose of the selector"""

        # Check for common purpose keywords
        purpose_keywords = {
            "submit": "form_submission",
            "login": "authentication",
            "signup": "registration",
            "nav": "navigation",
            "menu": "navigation",
            "search": "search",
            "filter": "filtering",
            "sort": "sorting",
            "edit": "editing",
            "delete": "deletion",
            "save": "saving",
            "cancel": "cancellation",
            "close": "closing",
            "open": "opening"
        }

        selector_lower = selector.lower()
        for keyword, purpose in purpose_keywords.items():
            if keyword in selector_lower:
                return purpose

        # Default purpose based on action type
        action_purposes = {
            "navigation": "page_navigation",
            "interaction": "user_interaction",
            "input": "data_entry",
            "assertion": "verification",
            "synchronization": "timing_control"
        }

        return action_purposes.get(action_type, "general_testing")

    def _parse_selector(self, selector: str) -> Dict[str, Any]:
        """Parse selector into its components"""

        components = {
            "type": "css",  # Default assumption
            "has_id": "#" in selector,
            "has_class": "." in selector,
            "has_data_testid": "data-testid" in selector,
            "has_data_cy": "data-cy" in selector,
            "has_name": "name=" in selector,
            "has_type": "type=" in selector,
            "has_role": "role=" in selector,
            "has_aria": "aria-" in selector,
            "has_text_content": ":contains" in selector or "text()" in selector,
            "is_xpath": selector.startswith("//") or selector.startswith("(//"),
            "complexity": "simple"
        }

        # Determine complexity
        complexity_indicators = [
            components["has_text_content"],
            " > " in selector,  # Direct child combinator
            " + " in selector,  # Adjacent sibling
            " ~ " in selector,  # General sibling
            selector.count("[") > 1,  # Multiple attributes
            ":nth-" in selector   # Position selectors
        ]

        complexity_count = sum(1 for indicator in complexity_indicators if indicator)

        if complexity_count == 0:
            components["complexity"] = "simple"
        elif complexity_count <= 2:
            components["complexity"] = "medium"
        else:
            components["complexity"] = "complex"

        return components

    def _get_optimization_hints(self, selector: str, action: str, element_type: str) -> List[str]:
        """Get optimization hints for selector"""

        hints = []

        # Check if selector has test-friendly attributes
        if "data-testid" not in selector and "data-cy" not in selector:
            hints.append("consider_adding_data_testid")

        # Check for brittle selectors
        if selector.count(".") > 2:  # Too many classes
            hints.append("reduce_class_dependency")

        if ":nth-child" in selector or ":nth-of-type" in selector:
            hints.append("avoid_position_dependency")

        # Action-specific hints
        if action == "click" and element_type == "clickable":
            hints.append("ensure_clickable_state")

        if action == "type" and element_type == "input":
            hints.append("verify_input_enabled")

        return hints

    def _generate_optimized_selectors(self, selector_key: str, selector_info: Dict[str, Any]) -> Dict[str, Any]:
        """Generate optimized selectors for a given target"""

        original_selector = selector_info["original_selector"]
        element_type = selector_info["element_type"]
        purpose = selector_info["purpose"]
        action = selector_info["action"]

        # Generate primary selector (most reliable)
        primary_selector = self._generate_primary_selector(original_selector, element_type, purpose)

        # Generate fallback selectors
        fallback_selectors = self._generate_fallback_selectors(original_selector, element_type, action)

        # Generate xpath alternatives
        xpath_selectors = self._generate_xpath_selectors(original_selector, element_type)

        # Calculate reliability scores
        reliability_scores = self._calculate_reliability_scores([primary_selector] + fallback_selectors)

        return {
            "original_selector": original_selector,
            "primary_selector": primary_selector,
            "fallback_selectors": fallback_selectors,
            "xpath_alternatives": xpath_selectors,
            "reliability_scores": reliability_scores,
            "element_type": element_type,
            "purpose": purpose,
            "optimization_applied": True,
            "recommended_testid": self._generate_testid_recommendation(selector_key, element_type, purpose)
        }

    def _generate_primary_selector(self, original: str, element_type: str, purpose: str) -> str:
        """Generate the most reliable primary selector"""

        # If original already has data-testid, use it
        if "data-testid" in original:
            return original

        # If original has ID, prefer it
        if "#" in original and not original.count("#") > 1:
            return original

        # Generate test-friendly selector based on element type and purpose
        testid_hint = f"{element_type.replace('_', '-')}-{purpose.replace('_', '-')}"
        return f"[data-testid='{testid_hint}']"

    def _generate_fallback_selectors(self, original: str, element_type: str, action: str) -> List[str]:
        """Generate fallback selectors"""

        fallbacks = []

        # Fallback 1: Name attribute if it's a form element
        if element_type in ["input", "select", "textarea", "button"]:
            # Extract potential name from original selector
            if "name=" in original:
                fallbacks.append(original)
            else:
                fallbacks.append(f"{element_type}[name*='{element_type}']")

        # Fallback 2: Role-based selector
        role_mappings = {
            "button": "button",
            "input": "textbox",
            "select": "combobox",
            "textarea": "textbox",
            "link": "link",
            "navigation": "navigation"
        }

        if element_type in role_mappings:
            fallbacks.append(f"[role='{role_mappings[element_type]}']")

        # Fallback 3: Type-based for inputs
        if element_type == "input":
            fallbacks.extend([
                "input[type='text']",
                "input[type='email']",
                "input[type='password']"
            ])

        # Fallback 4: Generic tag selector (least reliable)
        if element_type != "generic":
            fallbacks.append(element_type)

        return fallbacks[:3]  # Limit to top 3 fallbacks

    def _generate_xpath_selectors(self, original: str, element_type: str) -> List[str]:
        """Generate XPath alternatives"""

        xpaths = []

        # Convert CSS to basic XPath
        if original.startswith("[data-testid"):
            testid_value = self._extract_attribute_value(original, "data-testid")
            if testid_value:
                xpaths.append(f"//*[@data-testid='{testid_value}']")

        # Element-specific XPaths
        if element_type == "button":
            xpaths.extend([
                "//button[@type='submit']",
                "//button[contains(@class, 'btn')]",
                "//input[@type='submit']"
            ])
        elif element_type == "input":
            xpaths.extend([
                "//input[@type='text']",
                "//input[@name]",
                "//textarea"
            ])
        elif element_type == "link":
            xpaths.extend([
                "//a[@href]",
                "//a[contains(text(), 'Click')]"
            ])

        # Generic XPath fallback
        if element_type != "generic":
            xpaths.append(f"//{element_type}")

        return xpaths[:3]  # Limit to top 3 XPath alternatives

    def generate_context_aware_xpath(self, field_name: str, base_selector: str,
                                     component_name: str, behavioral_context: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Generate xpath scoped to component/modal context using behavioral data

        Transforms generic xpaths like //input[@name='amount']
        into context-aware xpaths like //div[@data-modal='create']//input[@name='amount']

        Args:
            field_name: Field identifier (e.g., 'amount', 'email')
            base_selector: Base CSS or xpath selector
            component_name: Component name for context
            behavioral_context: Behavioral data from query_behavioral_context()

        Returns:
            Dict containing:
            - xpath: Context-scoped xpath
            - wait_condition: Wait condition for parent element
            - confidence: Confidence score (0-1)
            - scope_type: 'modal', 'component', or 'generic'
        """

        logger.info(f"  🎯 Generating context-aware xpath for: {field_name} in {component_name}")

        # If no behavioral context, query it now
        if not behavioral_context and self.hybrid_system:
            try:
                behavioral_context = self.hybrid_system.query_behavioral_context(
                    component_name=component_name,
                    field_name=field_name
                )
            except Exception as e:
                logger.warning(f"  ⚠️ Failed to query behavioral context: {e}")
                behavioral_context = {}

        if not behavioral_context:
            behavioral_context = {}

        # Convert CSS to xpath if needed
        if base_selector.startswith('//'):
            base_xpath = base_selector
        else:
            # Simple CSS to xpath conversion
            if '[name=' in base_selector:
                name_match = re.search(r"\[name=['\"]([^'\"]+)['\"]\]", base_selector)
                if name_match:
                    base_xpath = f"//input[@name='{name_match.group(1)}']"
                else:
                    base_xpath = f"//*[contains(@class, '{base_selector}')]"
            elif base_selector.startswith('.'):
                base_xpath = f"//*[contains(@class, '{base_selector[1:]}')]"
            elif base_selector.startswith('#'):
                base_xpath = f"//*[@id='{base_selector[1:]}']"
            else:
                base_xpath = f"//{base_selector}"

        # Check for modal context
        modal_context = behavioral_context.get('modal_context')
        component_data_attr = behavioral_context.get('component_data_attr')

        result = {
            'field_name': field_name,
            'base_xpath': base_xpath,
            'scoped_xpath': None,
            'wait_condition': None,
            'confidence': 0.7,  # Default
            'scope_type': 'generic'
        }

        if modal_context:
            # Scope to modal
            modal_xpath = f"//div[@data-modal='{modal_context}']"
            result['scoped_xpath'] = f"{modal_xpath}{base_xpath}"
            result['wait_condition'] = {
                'type': 'visibility',
                'locator_type': 'XPATH',
                'locator': modal_xpath,
                'timeout': 10,
                'description': f"Wait for {modal_context} modal to appear"
            }
            result['confidence'] = 0.95
            result['scope_type'] = 'modal'
            logger.info(f"    ✅ Scoped to modal: {modal_context}")

        elif component_data_attr:
            # Scope to component
            comp_xpath = f"//div[{component_data_attr}]"
            result['scoped_xpath'] = f"{comp_xpath}{base_xpath}"
            result['wait_condition'] = {
                'type': 'presence',
                'locator_type': 'XPATH',
                'locator': comp_xpath,
                'timeout': 5,
                'description': f"Wait for {component_name} component to be present"
            }
            result['confidence'] = 0.85
            result['scope_type'] = 'component'
            logger.info(f"    ✅ Scoped to component: {component_name}")

        else:
            # Generic xpath (no scoping)
            result['scoped_xpath'] = base_xpath
            result['confidence'] = 0.7
            result['scope_type'] = 'generic'
            logger.info(f"    ⚠️ No behavioral context found, using generic xpath")

        # Add alternative xpaths using label/placeholder
        alternatives = []

        # Try label-based xpath
        field_label = field_name.replace('_', ' ').title()
        alternatives.append(f"//label[contains(text(), '{field_label}')]/following-sibling::input")

        # Try placeholder-based xpath
        alternatives.append(f"//input[@placeholder='{field_label}']")

        result['alternative_xpaths'] = alternatives[:2]

        return result

    def _extract_attribute_value(self, selector: str, attribute: str) -> Optional[str]:
        """Extract attribute value from CSS selector"""

        pattern = rf"{attribute}=['\"]([^'\"]+)['\"]"
        match = re.search(pattern, selector)
        return match.group(1) if match else None

    def _calculate_reliability_scores(self, selectors: List[str]) -> Dict[str, float]:
        """Calculate reliability scores for selectors"""

        scores = {}

        for selector in selectors:
            score = 0.0

            # Score based on selector type
            if "data-testid" in selector:
                score += self.selector_priorities["data-testid"]
            elif "#" in selector:
                score += self.selector_priorities["id"]
            elif "data-cy" in selector:
                score += self.selector_priorities["data-cy"]
            elif "name=" in selector:
                score += self.selector_priorities["name"]
            elif "role=" in selector:
                score += self.selector_priorities["role"]
            elif "." in selector:
                class_count = selector.count(".")
                if class_count == 1:
                    score += self.selector_priorities["class_single"]
                else:
                    score += self.selector_priorities["class_multiple"]
            else:
                score += self.selector_priorities["tag"]

            # Penalty for complex selectors
            if " > " in selector or " + " in selector:
                score *= 0.8
            if ":nth-" in selector:
                score *= 0.6

            # Normalize to 0-1 scale
            scores[selector] = min(score / 10.0, 1.0)

        return scores

    def _generate_testid_recommendation(self, selector_key: str, element_type: str, purpose: str) -> str:
        """Generate data-testid recommendation"""

        # Clean up the selector key to create a meaningful testid
        clean_key = re.sub(r'[^\w\-]', '', selector_key.lower())

        # Combine element type and purpose
        testid_parts = []

        if element_type != "generic":
            testid_parts.append(element_type.replace("_", "-"))

        if purpose != "general_testing":
            testid_parts.append(purpose.replace("_", "-"))

        # Add unique identifier if needed
        if clean_key not in testid_parts:
            testid_parts.append(clean_key[:20])  # Limit length

        return "-".join(testid_parts)

    def _generate_selector_strategies(self, selector_mappings: Dict[str, Any], test_flows: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate global selector strategies"""

        strategies = {
            "reliability_strategy": self._create_reliability_strategy(selector_mappings),
            "fallback_strategy": self._create_fallback_strategy(selector_mappings),
            "maintenance_strategy": self._create_maintenance_strategy(selector_mappings),
            "performance_strategy": self._create_performance_strategy(selector_mappings)
        }

        return strategies

    def _create_reliability_strategy(self, selector_mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Create reliability-focused strategy"""

        high_reliability_count = 0
        medium_reliability_count = 0
        low_reliability_count = 0

        for mapping in selector_mappings.values():
            scores = mapping.get("reliability_scores", {})
            max_score = max(scores.values()) if scores else 0

            if max_score >= 0.8:
                high_reliability_count += 1
            elif max_score >= 0.5:
                medium_reliability_count += 1
            else:
                low_reliability_count += 1

        return {
            "name": "Reliability-First Strategy",
            "description": "Prioritize selectors with highest reliability scores",
            "distribution": {
                "high_reliability": high_reliability_count,
                "medium_reliability": medium_reliability_count,
                "low_reliability": low_reliability_count
            },
            "recommendations": [
                "Use data-testid attributes for all interactive elements",
                "Avoid position-dependent selectors",
                "Implement multiple fallback options"
            ]
        }

    def _create_fallback_strategy(self, selector_mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Create fallback strategy"""

        total_fallbacks = sum(len(mapping.get("fallback_selectors", [])) for mapping in selector_mappings.values())

        return {
            "name": "Fallback Strategy",
            "description": "Define fallback sequences for selector failure",
            "total_fallbacks_generated": total_fallbacks,
            "average_fallbacks_per_element": total_fallbacks / len(selector_mappings) if selector_mappings else 0,
            "execution_order": [
                "1. Try primary selector",
                "2. Try fallback selectors in order",
                "3. Try XPath alternatives",
                "4. Fail with clear error message"
            ]
        }

    def _create_maintenance_strategy(self, selector_mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Create maintenance strategy"""

        testid_recommendations = sum(1 for mapping in selector_mappings.values()
                                    if mapping.get("recommended_testid"))

        return {
            "name": "Maintenance Strategy",
            "description": "Strategies for long-term selector maintenance",
            "testid_recommendations": testid_recommendations,
            "maintenance_actions": [
                "Regular selector health checks",
                "Automated selector validation",
                "Proactive testid implementation",
                "Selector usage analytics"
            ]
        }

    def _create_performance_strategy(self, selector_mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Create performance strategy"""

        simple_selectors = sum(1 for mapping in selector_mappings.values()
                              if mapping.get("original_selector", "").count(" ") <= 1)

        return {
            "name": "Performance Strategy",
            "description": "Optimize selectors for execution speed",
            "simple_selectors": simple_selectors,
            "complex_selectors": len(selector_mappings) - simple_selectors,
            "optimizations": [
                "Prefer ID and data-testid selectors",
                "Minimize DOM traversal",
                "Cache frequently used selectors",
                "Avoid text-based selectors when possible"
            ]
        }

    def _update_flows_with_selectors(self, test_flows: List[Dict[str, Any]], selector_mappings: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Update test flows with optimized selectors"""

        updated_flows = []

        for flow in test_flows:
            updated_flow = flow.copy()
            updated_steps = []

            for step in flow.get("steps", []):
                updated_step = step.copy()
                params = step.get("parameters", {}).copy()
                original_selector = params.get("selector")

                if original_selector and original_selector in selector_mappings:
                    mapping = selector_mappings[original_selector]

                    # Update with primary selector
                    params["selector"] = mapping["primary_selector"]

                    # Add fallback information
                    params["fallback_selectors"] = mapping["fallback_selectors"]
                    params["xpath_alternatives"] = mapping["xpath_alternatives"]
                    params["reliability_score"] = max(mapping["reliability_scores"].values()) if mapping["reliability_scores"] else 0.5

                updated_step["parameters"] = params
                updated_steps.append(updated_step)

            updated_flow["steps"] = updated_steps
            updated_flows.append(updated_flow)

        return updated_flows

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