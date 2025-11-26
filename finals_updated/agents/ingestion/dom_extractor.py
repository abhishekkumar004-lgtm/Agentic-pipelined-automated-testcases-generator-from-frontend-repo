#!/usr/bin/env python3
"""
DOM Extractor Agent
Extracts DOM elements and generates selectors for testing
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


class DOMExtractorAgent(LayeredAgent):
    """
    DOM Extractor Agent - Ingestion Layer

    Capabilities:
    - Extract DOM elements from JSX/ReScript
    - Generate CSS selectors and XPath expressions
    - Create semantic element mappings
    - Identify interactive elements
    - Build element hierarchy
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize DOM Extractor Agent"""

        agent_config = AgentConfig(
            layer=AgentLayer.INGESTION,
            dependencies=["repository_scanner", "component_analyzer"],
            max_concurrent_tasks=2,
            timeout_seconds=240
        )

        capabilities = [
            AgentCapability(
                name="extract_dom_elements",
                description="Extract DOM elements and generate selectors",
                input_schema={
                    "type": "object",
                    "properties": {
                        "analysis_result": {"type": "object"},
                        "repository_path": {"type": "string"}
                    },
                    "required": ["analysis_result", "repository_path"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "extraction_id": {"type": "string"},
                        "dom_elements": {"type": "array"},
                        "selector_mappings": {"type": "object"},
                        "extraction_summary": {"type": "object"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="dom_extractor",
            agent_name="DOM Extractor",
            config=agent_config,
            capabilities=capabilities
        )

        self.config = config or {}

        # Interactive element patterns
        self.interactive_elements = {
            'button', 'input', 'select', 'textarea', 'a', 'form',
            'checkbox', 'radio', 'submit', 'reset'
        }

        # Form element patterns
        self.form_elements = {
            'input', 'select', 'textarea', 'button', 'form',
            'fieldset', 'legend', 'label'
        }

        # Navigation element patterns
        self.navigation_elements = {
            'nav', 'menu', 'menuitem', 'link', 'a'
        }

        # Semantic element mappings
        self.semantic_mappings = {
            'header': ['header', 'nav', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'],
            'content': ['main', 'article', 'section', 'div', 'p'],
            'sidebar': ['aside', 'nav'],
            'footer': ['footer'],
            'form': ['form', 'input', 'select', 'textarea', 'button'],
            'media': ['img', 'video', 'audio', 'canvas', 'svg'],
            'table': ['table', 'thead', 'tbody', 'tr', 'td', 'th']
        }

        logger.info("🎯 DOM Extractor Agent initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "extract_dom_elements":
                    return self._handle_extraction_request(message)

        except Exception as e:
            logger.error(f"❌ DOM Extractor error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_extraction_request(self, message: AgentMessage) -> AgentMessage:
        """Handle DOM extraction request"""
        content = message.content
        payload = content.get("payload", {})

        analysis_result = payload.get("analysis_result")
        repository_path = payload.get("repository_path")

        if not analysis_result or not repository_path:
            return self._create_error_response(message, "analysis_result and repository_path are required")

        logger.info(f"🔍 Extracting DOM elements from analysis: {analysis_result.get('analysis_id')}")

        try:
            extraction_result = self._extract_dom_elements(analysis_result, repository_path)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send results to Vector Store Manager
            return AgentMessage(
                id=f"extraction_result_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="vector_store_manager",
                message_type=MessageType.REQUEST,
                content={
                    "action": "store_component_data",
                    "payload": {
                        "extraction_result": extraction_result,
                        "analysis_result": analysis_result,
                        "repository_path": repository_path
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ DOM extraction failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _extract_dom_elements(self, analysis_result: Dict[str, Any], repository_path: str) -> Dict[str, Any]:
        """Extract DOM elements from analyzed components"""

        extraction_id = f"extraction_{int(datetime.now().timestamp())}"
        extraction_start = datetime.now()

        components_analyzed = analysis_result.get("components_analyzed", [])
        all_dom_elements = []
        selector_mappings = {}
        component_dom_mappings = {}

        logger.info(f"🎯 Processing {len(components_analyzed)} components for DOM extraction")

        for component in components_analyzed:
            try:
                component_name = component.get("component_name")
                if not component_name:
                    continue

                # Extract DOM elements from component
                dom_elements = self._extract_component_dom(component, repository_path)

                if dom_elements:
                    all_dom_elements.extend(dom_elements)
                    component_dom_mappings[component_name] = dom_elements

                    # Generate selectors for component elements
                    component_selectors = self._generate_component_selectors(component_name, dom_elements)
                    selector_mappings[component_name] = component_selectors

                    logger.debug(f"✅ Extracted {len(dom_elements)} DOM elements from {component_name}")

            except Exception as e:
                logger.warning(f"⚠️ Could not extract DOM from component {component.get('component_name', 'unknown')}: {e}")

        extraction_duration = (datetime.now() - extraction_start).total_seconds()

        # Analyze extracted elements
        element_analysis = self._analyze_extracted_elements(all_dom_elements)

        # Generate global selector strategies
        global_selectors = self._generate_global_selectors(all_dom_elements)

        extraction_result = {
            "extraction_id": extraction_id,
            "analysis_id": analysis_result.get("analysis_id"),
            "repository_path": repository_path,
            "extraction_timestamp": datetime.now().isoformat(),
            "extraction_duration": extraction_duration,
            "dom_elements": all_dom_elements,
            "component_dom_mappings": component_dom_mappings,
            "selector_mappings": selector_mappings,
            "global_selectors": global_selectors,
            "extraction_summary": {
                "components_processed": len(components_analyzed),
                "total_dom_elements": len(all_dom_elements),
                "interactive_elements": len([el for el in all_dom_elements if el.get("is_interactive", False)]),
                "form_elements": len([el for el in all_dom_elements if el.get("is_form_element", False)]),
                "navigation_elements": len([el for el in all_dom_elements if el.get("is_navigation", False)]),
                "element_types": element_analysis.get("element_types", {}),
                "selector_types": element_analysis.get("selector_types", {}),
                "complexity_distribution": element_analysis.get("complexity_distribution", {})
            }
        }

        logger.info(f"✅ DOM extraction completed: {len(all_dom_elements)} elements in {extraction_duration:.2f}s")
        return extraction_result

    def _extract_component_dom(self, component: Dict[str, Any], repository_path: str) -> List[Dict[str, Any]]:
        """Extract DOM elements from a single component"""

        component_name = component.get("component_name")
        file_path = Path(repository_path) / component["file_path"]

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            logger.warning(f"Could not read component file {file_path}: {e}")
            return []

        dom_elements = []

        # Extract JSX elements from the component analysis
        jsx_elements = component.get("jsx_elements", [])

        for jsx_element in jsx_elements:
            try:
                dom_element = self._analyze_jsx_element(jsx_element, component_name, content)
                if dom_element:
                    dom_elements.append(dom_element)
            except Exception as e:
                logger.warning(f"Could not analyze JSX element {jsx_element}: {e}")

        # Extract additional DOM patterns from content
        additional_elements = self._extract_dom_patterns(content, component_name)
        dom_elements.extend(additional_elements)

        # Generate unique IDs and selectors
        for i, element in enumerate(dom_elements):
            element["element_id"] = f"{component_name}_{element.get('tag', 'unknown')}_{i}"
            element["component_context"] = component_name

        return dom_elements

    def _analyze_jsx_element(self, jsx_element: Dict[str, Any], component_name: str, content: str) -> Optional[Dict[str, Any]]:
        """Analyze a single JSX element"""

        tag = jsx_element.get("tag", "").lower()
        attributes = jsx_element.get("attributes", [])
        is_custom = jsx_element.get("is_custom_component", False)

        if not tag:
            return None

        # Create base element data
        element_data = {
            "tag": tag,
            "original_tag": jsx_element.get("tag"),
            "is_custom_component": is_custom,
            "attributes": attributes,
            "self_closing": jsx_element.get("self_closing", False),
            "is_interactive": self._is_interactive_element(tag, attributes),
            "is_form_element": tag in self.form_elements,
            "is_navigation": tag in self.navigation_elements,
            "semantic_category": self._get_semantic_category(tag),
            "text_content": self._extract_text_content(jsx_element, content),
            "css_selectors": [],
            "xpath_selectors": [],
            "selector_hints": [],
            "accessibility_info": {},
            "interaction_patterns": []
        }

        # Analyze attributes for selector generation
        element_data["css_selectors"] = self._generate_css_selectors(tag, attributes)
        element_data["xpath_selectors"] = self._generate_xpath_selectors(tag, attributes)
        element_data["selector_hints"] = self._generate_selector_hints(tag, attributes)

        # Extract accessibility information
        element_data["accessibility_info"] = self._extract_accessibility_info(attributes)

        # Determine interaction patterns
        element_data["interaction_patterns"] = self._determine_interaction_patterns(tag, attributes)

        # Generate semantic label
        element_data["semantic_label"] = self._generate_semantic_label(element_data)

        return element_data

    def _extract_dom_patterns(self, content: str, component_name: str) -> List[Dict[str, Any]]:
        """Extract additional DOM patterns from component content"""
        elements = []

        # Look for conditional rendering patterns
        conditional_patterns = [
            r'{(\w+)\s*&&\s*<(\w+)',  # {condition && <element>}
            r'{\s*(\w+)\s*\?\s*<(\w+)',  # {condition ? <element> : ...}
            r'map\([^)]+\)\s*=>\s*<(\w+)'  # map(() => <element>)
        ]

        for pattern in conditional_patterns:
            matches = re.finditer(pattern, content)
            for match in matches:
                if len(match.groups()) >= 2:
                    condition = match.group(1) if len(match.groups()) > 1 else "dynamic"
                    tag = match.group(2) if len(match.groups()) > 1 else match.group(1)

                    elements.append({
                        "tag": tag.lower(),
                        "original_tag": tag,
                        "is_custom_component": tag[0].isupper() if tag else False,
                        "is_conditional": True,
                        "condition": condition,
                        "attributes": [],
                        "semantic_category": self._get_semantic_category(tag.lower()),
                        "semantic_label": f"conditional_{tag.lower()}",
                        "css_selectors": [f".{component_name.lower()}-{tag.lower()}"],
                        "xpath_selectors": [f"//{tag.lower()}"],
                        "selector_hints": [f"[data-component='{component_name}']"]
                    })

        return elements

    def _is_interactive_element(self, tag: str, attributes: List[str]) -> bool:
        """Determine if element is interactive"""
        if tag in self.interactive_elements:
            return True

        # Check for event handlers in attributes
        event_handlers = ['onclick', 'onchange', 'onsubmit', 'onhover', 'onfocus']
        return any(handler in attr.lower() for attr in attributes for handler in event_handlers)

    def _get_semantic_category(self, tag: str) -> str:
        """Get semantic category for element"""
        for category, tags in self.semantic_mappings.items():
            if tag in tags:
                return category
        return "content"

    def _extract_text_content(self, jsx_element: Dict[str, Any], content: str) -> str:
        """Extract text content from JSX element"""
        # This is a simplified extraction - in a real implementation,
        # you'd need more sophisticated JSX parsing
        tag = jsx_element.get("tag", "")

        # Look for text patterns near the tag
        text_patterns = [
            rf'<{tag}[^>]*>([^<]+)</{tag}>',
            rf'<{tag}[^>]*>\s*{{[^}}]+}}\s*</{tag}>',
            rf'{tag}[^>]*title=["\']([^"\']+)["\']',
            rf'{tag}[^>]*placeholder=["\']([^"\']+)["\']'
        ]

        for pattern in text_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            if matches:
                return matches[0].strip()

        return ""

    def _generate_css_selectors(self, tag: str, attributes: List[str]) -> List[str]:
        """Generate CSS selectors for element"""
        selectors = []

        # Tag selector
        selectors.append(tag)

        # Attribute-based selectors
        for attr in attributes:
            attr_lower = attr.lower()

            if 'class' in attr_lower:
                # Extract class names
                class_pattern = r'class(?:Name)?=["\']([^"\']+)["\']'
                matches = re.findall(class_pattern, attr)
                for class_list in matches:
                    classes = class_list.split()
                    for cls in classes:
                        selectors.append(f".{cls}")
                        selectors.append(f"{tag}.{cls}")

            elif 'id' in attr_lower:
                # Extract ID
                id_pattern = r'id=["\']([^"\']+)["\']'
                matches = re.findall(id_pattern, attr)
                for id_val in matches:
                    selectors.append(f"#{id_val}")
                    selectors.append(f"{tag}#{id_val}")

            elif 'data-' in attr_lower:
                # Data attributes
                data_pattern = r'data-([^=\s]+)(?:=["\']([^"\']+)["\'])?'
                matches = re.findall(data_pattern, attr)
                for data_attr, data_val in matches:
                    if data_val:
                        selectors.append(f'[data-{data_attr}="{data_val}"]')
                    else:
                        selectors.append(f'[data-{data_attr}]')

            elif 'type' in attr_lower:
                # Input type
                type_pattern = r'type=["\']([^"\']+)["\']'
                matches = re.findall(type_pattern, attr)
                for type_val in matches:
                    selectors.append(f'{tag}[type="{type_val}"]')

            elif 'name' in attr_lower:
                # Name attribute
                name_pattern = r'name=["\']([^"\']+)["\']'
                matches = re.findall(name_pattern, attr)
                for name_val in matches:
                    selectors.append(f'[name="{name_val}"]')

        return list(set(selectors))  # Remove duplicates

    def _generate_xpath_selectors(self, tag: str, attributes: List[str]) -> List[str]:
        """Generate XPath selectors for element"""
        xpaths = []

        # Basic tag XPath
        xpaths.append(f"//{tag}")

        # Attribute-based XPaths
        for attr in attributes:
            attr_lower = attr.lower()

            if 'text()' in attr_lower or 'contains' in attr_lower:
                # Text-based XPath
                text_pattern = r'(?:text\(\)|contains\([^)]+\))'
                if re.search(text_pattern, attr):
                    xpaths.append(f"//{tag}[{attr}]")

            elif '=' in attr:
                # Attribute value XPath
                attr_pattern = r'([^=\s]+)=["\']([^"\']+)["\']'
                matches = re.findall(attr_pattern, attr)
                for attr_name, attr_val in matches:
                    xpaths.append(f"//{tag}[@{attr_name}='{attr_val}']")

        # Common XPath patterns
        xpaths.extend([
            f"//{tag}[1]",  # First element
            f"//{tag}[last()]",  # Last element
            f"//*[@class and contains(@class, '{tag}')]",  # Class contains tag name
            f"//{tag}[contains(@class, 'btn') or contains(@class, 'button')]" if tag in ['button', 'input'] else None
        ])

        # Remove None values and duplicates
        return list(set(filter(None, xpaths)))

    def _generate_selector_hints(self, tag: str, attributes: List[str]) -> List[str]:
        """Generate selector hints for testing"""
        hints = []

        # Role-based hints
        if tag == 'button':
            hints.extend(['[role="button"]', 'button'])
        elif tag == 'input':
            hints.extend(['input', '[type]'])
        elif tag == 'form':
            hints.extend(['form', '[role="form"]'])

        # Accessibility hints
        aria_pattern = r'aria-([^=\s]+)(?:=["\']([^"\']+)["\'])?'
        for attr in attributes:
            aria_matches = re.findall(aria_pattern, attr)
            for aria_attr, aria_val in aria_matches:
                if aria_val:
                    hints.append(f'[aria-{aria_attr}="{aria_val}"]')
                else:
                    hints.append(f'[aria-{aria_attr}]')

        # Test-friendly hints
        hints.extend([
            f'[data-testid*="{tag}"]',
            f'[data-cy*="{tag}"]',
            f'[data-test*="{tag}"]'
        ])

        return list(set(hints))

    def _extract_accessibility_info(self, attributes: List[str]) -> Dict[str, Any]:
        """Extract accessibility information from attributes"""
        a11y_info = {}

        for attr in attributes:
            # ARIA attributes
            aria_pattern = r'aria-([^=\s]+)=["\']([^"\']+)["\']'
            matches = re.findall(aria_pattern, attr)
            for aria_attr, aria_val in matches:
                a11y_info[f"aria_{aria_attr}"] = aria_val

            # Role attribute
            role_pattern = r'role=["\']([^"\']+)["\']'
            matches = re.findall(role_pattern, attr)
            if matches:
                a11y_info["role"] = matches[0]

            # Alt text
            alt_pattern = r'alt=["\']([^"\']+)["\']'
            matches = re.findall(alt_pattern, attr)
            if matches:
                a11y_info["alt_text"] = matches[0]

            # Title attribute
            title_pattern = r'title=["\']([^"\']+)["\']'
            matches = re.findall(title_pattern, attr)
            if matches:
                a11y_info["title"] = matches[0]

        return a11y_info

    def _determine_interaction_patterns(self, tag: str, attributes: List[str]) -> List[str]:
        """Determine possible interaction patterns for element"""
        patterns = []

        if tag == 'button':
            patterns.extend(['click', 'hover', 'focus'])
        elif tag == 'input':
            patterns.extend(['type', 'clear', 'focus', 'blur'])
        elif tag == 'select':
            patterns.extend(['select', 'click', 'focus'])
        elif tag == 'form':
            patterns.extend(['submit', 'reset'])
        elif tag == 'a':
            patterns.extend(['click', 'hover'])

        # Check for event handlers in attributes
        event_patterns = {
            'onclick': 'click',
            'onchange': 'change',
            'onsubmit': 'submit',
            'onhover': 'hover',
            'onfocus': 'focus',
            'onblur': 'blur'
        }

        for attr in attributes:
            attr_lower = attr.lower()
            for event, pattern in event_patterns.items():
                if event in attr_lower:
                    patterns.append(pattern)

        return list(set(patterns))

    def _generate_semantic_label(self, element_data: Dict[str, Any]) -> str:
        """Generate semantic label for element"""
        tag = element_data.get("tag", "")
        text_content = element_data.get("text_content", "")
        a11y_info = element_data.get("accessibility_info", {})

        # Use ARIA label if available
        if "aria_label" in a11y_info:
            return a11y_info["aria_label"]

        # Use text content if available
        if text_content:
            return f"{tag}_{text_content[:20].replace(' ', '_').lower()}"

        # Use role if available
        if "role" in a11y_info:
            return f"{a11y_info['role']}_{tag}"

        # Use tag and type
        attributes = element_data.get("attributes", [])
        for attr in attributes:
            if 'type=' in attr:
                type_match = re.search(r'type=["\']([^"\']+)["\']', attr)
                if type_match:
                    return f"{tag}_{type_match.group(1)}"

        # Default semantic label
        return f"{tag}_element"

    def _generate_component_selectors(self, component_name: str, dom_elements: List[Dict]) -> Dict[str, Any]:
        """Generate component-specific selectors"""
        return {
            "component_selector": f'[data-component="{component_name}"]',
            "element_count": len(dom_elements),
            "interactive_selectors": [
                el["css_selectors"][0] if el.get("css_selectors") else el["tag"]
                for el in dom_elements if el.get("is_interactive", False)
            ],
            "form_selectors": [
                el["css_selectors"][0] if el.get("css_selectors") else el["tag"]
                for el in dom_elements if el.get("is_form_element", False)
            ]
        }

    def _generate_global_selectors(self, all_elements: List[Dict]) -> Dict[str, Any]:
        """Generate global selector strategies"""
        # Group elements by type
        element_groups = {}
        for element in all_elements:
            tag = element.get("tag", "unknown")
            if tag not in element_groups:
                element_groups[tag] = []
            element_groups[tag].append(element)

        # Generate strategies for common elements
        strategies = {}

        for tag, elements in element_groups.items():
            if len(elements) > 1:
                strategies[tag] = {
                    "count": len(elements),
                    "common_selectors": self._find_common_selectors(elements),
                    "unique_selectors": self._find_unique_selectors(elements),
                    "recommended_strategy": self._recommend_selector_strategy(tag, elements)
                }

        return strategies

    def _find_common_selectors(self, elements: List[Dict]) -> List[str]:
        """Find selectors common to multiple elements"""
        if not elements:
            return []

        common = set(elements[0].get("css_selectors", []))
        for element in elements[1:]:
            element_selectors = set(element.get("css_selectors", []))
            common &= element_selectors

        return list(common)

    def _find_unique_selectors(self, elements: List[Dict]) -> Dict[str, List[str]]:
        """Find unique selectors for each element"""
        unique_map = {}

        for element in elements:
            element_id = element.get("element_id", "unknown")
            element_selectors = set(element.get("css_selectors", []))

            # Find selectors unique to this element
            other_selectors = set()
            for other_element in elements:
                if other_element != element:
                    other_selectors.update(other_element.get("css_selectors", []))

            unique_selectors = element_selectors - other_selectors
            unique_map[element_id] = list(unique_selectors)

        return unique_map

    def _recommend_selector_strategy(self, tag: str, elements: List[Dict]) -> Dict[str, Any]:
        """Recommend best selector strategy for element type"""
        if not elements:
            return {}

        # Analyze selector reliability
        selector_scores = {}
        all_selectors = set()

        for element in elements:
            for selector in element.get("css_selectors", []):
                all_selectors.add(selector)

        # Score selectors based on reliability
        for selector in all_selectors:
            score = 0

            # Prefer ID selectors
            if selector.startswith('#'):
                score += 10
            # Prefer class selectors
            elif selector.startswith('.'):
                score += 7
            # Prefer attribute selectors
            elif '[' in selector:
                score += 5
            # Tag selectors are less reliable
            else:
                score += 2

            # Bonus for data attributes
            if 'data-' in selector:
                score += 3

            # Penalty for overly generic selectors
            if selector in ['div', 'span', 'p']:
                score -= 2

            selector_scores[selector] = score

        # Sort by score
        best_selectors = sorted(selector_scores.items(), key=lambda x: x[1], reverse=True)

        return {
            "primary_selector": best_selectors[0][0] if best_selectors else tag,
            "fallback_selectors": [sel[0] for sel in best_selectors[1:4]],
            "reliability_score": best_selectors[0][1] if best_selectors else 0,
            "strategy": "id_first" if any(s.startswith('#') for s, _ in best_selectors[:3]) else "class_based"
        }

    def _analyze_extracted_elements(self, all_elements: List[Dict]) -> Dict[str, Any]:
        """Analyze all extracted elements for insights"""
        analysis = {
            "element_types": {},
            "selector_types": {},
            "complexity_distribution": {"simple": 0, "medium": 0, "complex": 0},
            "interaction_coverage": {},
            "accessibility_coverage": 0
        }

        # Count element types
        for element in all_elements:
            tag = element.get("tag", "unknown")
            analysis["element_types"][tag] = analysis["element_types"].get(tag, 0) + 1

            # Count selector types
            for selector in element.get("css_selectors", []):
                if selector.startswith('#'):
                    analysis["selector_types"]["id"] = analysis["selector_types"].get("id", 0) + 1
                elif selector.startswith('.'):
                    analysis["selector_types"]["class"] = analysis["selector_types"].get("class", 0) + 1
                elif '[' in selector:
                    analysis["selector_types"]["attribute"] = analysis["selector_types"].get("attribute", 0) + 1
                else:
                    analysis["selector_types"]["tag"] = analysis["selector_types"].get("tag", 0) + 1

            # Assess complexity
            selector_count = len(element.get("css_selectors", []))
            if selector_count <= 2:
                analysis["complexity_distribution"]["simple"] += 1
            elif selector_count <= 5:
                analysis["complexity_distribution"]["medium"] += 1
            else:
                analysis["complexity_distribution"]["complex"] += 1

            # Check interaction patterns
            for pattern in element.get("interaction_patterns", []):
                analysis["interaction_coverage"][pattern] = analysis["interaction_coverage"].get(pattern, 0) + 1

            # Check accessibility
            if element.get("accessibility_info"):
                analysis["accessibility_coverage"] += 1

        # Calculate accessibility percentage
        if all_elements:
            analysis["accessibility_coverage"] = (analysis["accessibility_coverage"] / len(all_elements)) * 100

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