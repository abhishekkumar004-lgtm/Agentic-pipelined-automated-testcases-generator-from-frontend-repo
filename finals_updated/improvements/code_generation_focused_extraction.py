#!/usr/bin/env python3
"""
Code Generation Focused Pattern Extraction

Extracts ONLY test-generation-relevant data with precise element identification.
No noise - just actionable information for automated code generation.

Focus:
✅ ACCURATE element identification (enough to form reliable xpaths)
✅ ACTIONABLE test logic (when to click, what to fill, when to wait)
✅ PRECISE relationships (field → validation → button enablement)
✅ ELEMENT location data (CSS paths, DOM hierarchy)
✅ TEST SCENARIOS (exact steps for test automation)

Reject:
❌ Generic component detections
❌ Unactionable pattern matches
❌ Duplicative information
❌ Theoretical/unused patterns
"""

import re
import json
import hashlib
import logging
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


@dataclass
class TestableElement:
    """Element that can be directly targeted in tests"""
    element_id: str
    element_type: str  # button, input, select, modal, etc.
    css_selector: str
    xpath: str  # Generated when needed
    text_content: str
    placeholder: str
    name: str
    id: str
    classes: List[str]
    attributes: Dict[str, str]
    file_path: str
    line_number: int
    component_name: str
    is_interactive: bool = False


@dataclass
class TestAction:
    """Specific action that can be performed in tests"""
    action_id: str
    action_type: str  # click, fill, select, wait, validate, navigate
    target_element_id: str
    preconditions: List[str]  # What must happen first
    validation_logic: str  # How to verify action succeeded
    wait_conditions: List[str]  # When action is possible
    test_value: str  # HIGH/MEDIUM/LOW for test importance
    file_path: str
    line_number: str


@dataclass
class ElementRelationship:
    """Relationship between testable elements"""
    relationship_id: str
    source_element_id: str
    target_element_id: str
    relationship_type: str  # enables, disables, validates, triggers, requires
    condition: str  # When this relationship applies
    test_implication: str  # How this affects test logic


@dataclass
class TestScenario:
    """Complete test scenario with steps"""
    scenario_id: str
    name: str
    description: str
    steps: List[TestAction]
    validation_points: List[Dict]
    file_path: str
    priority: str  # HIGH/MEDIUM/LOW


class CodeGenerationFocusedExtractor:
    """Extracts only test-generation-ready data"""

    def __init__(self):
        self.testable_elements: Dict[str, TestableElement] = {}
        self.test_actions: Dict[str, TestAction] = {}
        self.element_relationships: Dict[str, ElementRelationship] = {}
        self.test_scenarios: Dict[str, TestScenario] = {}
        self.extraction_stats = {
            'elements_found': 0,
            'actions_found': 0,
            'relationships_found': 0,
            'scenarios_created': 0
        }

    def extract_for_code_generation(self, component: Dict) -> Dict[str, Any]:
        """
        Extract ONLY test-generation-relevant data from component
        """
        content = component["content"]
        component_name = component["name"]
        file_path = component["file_path"]

        logger.info(f"🎯 Extracting test-generation data from: {component_name}")

        # 1. Extract testable elements (buttons, inputs, forms, etc.)
        elements = self._extract_testable_elements(content, component_name, file_path)

        # 2. Extract test actions (click, fill, wait patterns)
        actions = self._extract_test_actions(content, component_name, file_path, elements)

        # 3. Extract precise relationships
        relationships = self._extract_element_relationships(content, component_name, file_path, elements, actions)

        # 4. Create testable scenarios
        scenarios = self._create_test_scenarios(elements, actions, relationships, component_name, file_path)

        return {
            'elements': [self._element_to_dict(e) for e in elements],
            'actions': [self._action_to_dict(a) for a in actions],
            'relationships': [self._relationship_to_dict(r) for r in relationships],
            'scenarios': [self._scenario_to_dict(s) for s in scenarios],
            'component_name': component_name,
            'file_path': file_path
        }

    def _extract_testable_elements(self, content: str, component_name: str, file_path: str) -> List[TestableElement]:
        """Extract elements that can be directly targeted in tests"""
        elements = []

        # Pattern 1: Buttons with clear identification
        button_patterns = [
            (r'<Button[^>]*>([^<]*)</Button>', 'button'),
            (r'<SubmitButton[^>]*>([^<]*)</SubmitButton>', 'submit_button'),
            (r'<NavLink[^>]*>([^<]*)</NavLink>', 'nav_link'),
            (r'<button[^>]*>([^<]*)</button>', 'html_button'),
        ]

        for pattern, element_type in button_patterns:
            for match in re.finditer(pattern, content):
                full_match = match.group(0)
                text_content = match.group(1) if len(match.groups()) > 1 else ""
                line_num = content[:match.start()].count('\n') + 1

                # Extract attributes for precise identification
                attributes = self._extract_html_attributes(full_match)

                element_id = self._generate_element_id(component_name, element_type, attributes, line_num)

                element = TestableElement(
                    element_id=element_id,
                    element_type=element_type,
                    css_selector=self._create_css_selector(element_type, attributes),
                    xpath=self._create_xpath(element_type, attributes, content, match.start()),
                    text_content=text_content.strip(),
                    placeholder=attributes.get('placeholder', ''),
                    name=attributes.get('name', ''),
                    id=attributes.get('id', ''),
                    classes=[cls.strip() for cls in attributes.get('className', '').split() if cls.strip()],
                    attributes=attributes,
                    file_path=file_path,
                    line_number=line_num,
                    component_name=component_name,
                    is_interactive=True
                )

                elements.append(element)

        # Pattern 2: Input fields
        input_patterns = [
            (r'<FormRenderer\.FieldRenderer[^>]*field=\{(\w+)\}[^>]*>', 'form_field'),
            (r'<input[^>]*/?>', 'input'),
            (r'<textarea[^>]*>([^<]*)</textarea>', 'textarea',),
            (r'<select[^>]*>(.*?)</select>', 'select'),
        ]

        for pattern, element_type in input_patterns:
            for match in re.finditer(pattern, content, re.DOTALL):
                full_match = match.group(0)
                line_num = content[:match.start()].count('\n') + 1

                attributes = self._extract_rescript_attributes(full_match)
                field_name = match.group(1) if len(match.groups()) > 0 and element_type == 'form_field' else attributes.get('name', '')

                element_id = self._generate_element_id(component_name, element_type, attributes, line_num)

                element = TestableElement(
                    element_id=element_id,
                    element_type=element_type,
                    css_selector=self._create_css_selector(element_type, attributes, field_name),
                    xpath=self._create_xpath(element_type, attributes, content, match.start()),
                    text_content=match.group(1) if len(match.groups()) > 1 and match.group(1) else "",
                    placeholder=attributes.get('placeholder', ''),
                    name=field_name,
                    id=attributes.get('id', ''),
                    classes=[cls for cls in attributes.get('className', '').split() if cls.strip()],
                    attributes=attributes,
                    file_path=file_path,
                    line_number=line_num,
                    component_name=component_name,
                    is_interactive=True
                )

                elements.append(element)

        # Pattern 3: Modals and dialogs
        modal_patterns = [
            (r'<Modal[^>]*>', 'modal'),
            (r'<Dialog[^>]*>', 'dialog'),
            (r'<Drawer[^>]*>', 'drawer'),
        ]

        for pattern, element_type in modal_patterns:
            for match in re.finditer(pattern, content):
                full_match = match.group(0)
                line_num = content[:match.start()].count('\n') + 1

                attributes = self._extract_rescript_attributes(full_match)
                element_id = self._generate_element_id(component_name, element_type, attributes, line_num)

                element = TestableElement(
                    element_id=element_id,
                    element_type=element_type,
                    css_selector=self._create_css_selector(element_type, attributes),
                    xpath=self._create_xpath(element_type, attributes, content, match.start()),
                    text_content="",
                    placeholder="",
                    name=attributes.get('name', ''),
                    id=attributes.get('id', ''),
                    classes=[cls for cls in attributes.get('className', '').split() if cls.strip()],
                    attributes=attributes,
                    file_path=file_path,
                    line_number=line_num,
                    component_name=component_name,
                    is_interactive=False
                )

                elements.append(element)

        logger.info(f"  🎯 Found {len(elements)} testable elements")
        self.extraction_stats['elements_found'] += len(elements)

        return elements

    def _extract_test_actions(self, content: str, component_name: str, file_path: str, elements: List[TestableElement]) -> List[TestAction]:
        """Extract actions that can be performed in tests"""
        actions = []

        # Pattern 1: onClick handlers with navigation
        nav_click_pattern = r'onClick\s*=\s*_\s*=>\s*(RegionRouter\.push|navigate|history\.push)\s*\(\s*["\']([^"\']+)["\']'

        for match in re.finditer(nav_click_pattern, content):
            target_route = match.group(2)
            line_num = content[:match.start()].count('\n') + 1

            # Find which element this click belongs to
            context_start = max(0, match.start() - 500)
            context = content[context_start:match.end()]
            source_element = self._find_element_for_context(context, elements)

            if source_element:
                action_id = f"{component_name}_nav_click_{target_route.replace('/', '_')}"

                action = TestAction(
                    action_id=action_id,
                    action_type="navigate_on_click",
                    target_element_id=source_element.element_id,
                    preconditions=["element_visible", "element_clickable"],
                    validation_logic=f"url_contains('{target_route}')",
                    wait_conditions=["navigation_complete"],
                    test_value="HIGH",
                    file_path=file_path,
                    line_number=str(line_num)
                )

                actions.append(action)

        # Pattern 2: Form submission actions
        form_submit_pattern = r'onSubmit\s*=\s*\([^)]*\)\s*=>\s*{[^}]*setShowModal\([^)]*\)[^}]*fetch\('

        for match in re.finditer(form_submit_pattern, content, re.DOTALL):
            line_num = content[:match.start()].count('\n') + 1
            context = content[match.start()-200:match.end()+200]

            # Look for submit buttons in nearby context
            submit_elements = [e for e in elements if 'submit' in e.element_type.lower()]

            for submit_element in submit_elements:
                action_id = f"{component_name}_form_submit"

                action = TestAction(
                    action_id=action_id,
                    action_type="form_submit_with_effects",
                    target_element_id=submit_element.element_id,
                    preconditions=["form_valid", "no_validation_errors"],
                    validation_logic="modal_closed_or_api_success",
                    wait_conditions=["form_validation_complete", "no_form_errors"],
                    test_value="HIGH",
                    file_path=file_path,
                    line_number=str(line_num)
                )

                actions.append(action)

        # Pattern 3: Modal opening/closing actions
        modal_action_patterns = [
            (r'setShowModal\((?:false|_?\s*=>\s*false)\)', 'close_modal'),
            (r'setShowModal\((?:true|_?\s*=>\s*true)\)', 'open_modal')
        ]

        for pattern, action_type in modal_action_patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + 1
                context_start = max(0, match.start() - 300)
                context = content[context_start:match.end()]

                # Find buttons that trigger this action
                trigger_elements = self._find_element_for_context(context, elements)

                for trigger_element in trigger_elements:
                    action_id = f"{component_name}_{action_type}_{trigger_element.element_id}"

                    action = TestAction(
                        action_id=action_id,
                        action_type=action_type,
                        target_element_id=trigger_element.element_id,
                        preconditions=["element_visible"],
                        validation_logic="modal_state_correct",
                        wait_conditions=["animation_complete"],
                        test_value="MEDIUM",
                        file_path=file_path,
                        line_number=str(line_num)
                    )

                    actions.append(action)

        logger.info(f"  ⚡ Found {len(actions)} testable actions")
        self.extraction_stats['actions_found'] += len(actions)

        return actions

    def _extract_element_relationships(self, content: str, component_name: str, file_path: str,
                                     elements: List[TestableElement], actions: List[TestAction]) -> List[ElementRelationship]:
        """Extract precise relationships between elements"""
        relationships = []

        # Pattern 1: Button enablement depends on form validation
        button_validation_pattern = r'buttonState\s*=\s*\{([^}]+)\?\s*Disabled\s*:\s*Normal[^}]*\}'

        for match in re.finditer(button_validation_pattern, content):
            validation_logic = match.group(1)
            line_num = content[:match.start()].count('\n') + 1

            # Find button elements near this pattern
            context_start = max(0, match.start() - 200)
            context_end = min(len(content), match.end() + 200)
            context = content[context_start:context_end]

            button_elements = [e for e in elements if 'button' in e.element_type.lower()]

            for button_element in button_elements:
                if str(button_element.line_number) in str(context) or button_element.element_id in context:
                    # Find what validation logic represents
                    if 'errors' in validation_logic:
                        relationship_id = f"{component_name}_button_validation_dependency"

                        relationship = ElementRelationship(
                            relationship_id=relationship_id,
                            source_element_id="form_validation",
                            target_element_id=button_element.element_id,
                            relationship_type="enables",
                            condition=validation_logic,
                            test_implication="Button only clickable when validation passes"
                        )

                        relationships.append(relationship)

        # Pattern 2: Required field validation
        required_field_pattern = r'~isRequired\s*=\s*(true|\w+)'

        for match in re.finditer(required_field_pattern, content):
            is_required = match.group(1)
            line_num = content[:match.start()].count('\n') + 1

            # Find form fields near this pattern
            context_start = max(0, match.start() - 100)
            context_end = min(len(content), match.end() + 100)
            context = content[context_start:context_end]

            field_elements = [e for e in elements if e.element_type in ['form_field', 'input', 'textarea', 'select']]

            for field_element in field_elements:
                if str(field_element.line_number) in str(context):
                    relationship_id = f"{component_name}_required_field_{field_element.element_id}"

                    relationship = ElementRelationship(
                        relationship_id=relationship_id,
                        source_element_id=field_element.element_id,
                        target_element_id="form_validation",
                        relationship_type="requires",
                        condition="field_not_empty_and_valid",
                        test_implication=f"Field {field_element.name} must be filled validly"
                    )

                    relationships.append(relationship)

        # Pattern 3: Actions that trigger other actions
        for action in actions:
            if 'navigate' in action.action_type or 'open_modal' in action.action_type:
                # These actions typically enable/disable other elements
                relationship_id = f"{component_name}_{action.action_id}_trigger_effects"

                relationship = ElementRelationship(
                    relationship_id=relationship_id,
                    source_element_id=action.target_element_id,
                    target_element_id="ui_state",
                    relationship_type="triggers",
                    condition="on_action_completion",
                    test_implication=f"After {action.action_type}, wait for UI update"
                )

                relationships.append(relationship)

        logger.info(f"  🔗 Found {len(relationships)} element relationships")
        self.extraction_stats['relationships_found'] += len(relationships)

        return relationships

    def _create_test_scenarios(self, elements: List[TestableElement], actions: List[TestAction],
                             relationships: List[ElementRelationship], component_name: str, file_path: str) -> List[TestScenario]:
        """Create comprehensive test scenarios"""
        scenarios = []

        # Scenario 1: Form submission with validation
        form_elements = [e for e in elements if e.element_type in ['form_field', 'input', 'textarea', 'select']]
        submit_actions = [a for a in actions if 'submit' in a.action_type]

        if form_elements and submit_actions:
            scenario_id = f"{component_name}_form_submit_scenario"

            # Build test steps
            steps = []

            # Fill required fields
            required_relationships = [r for r in relationships if r.relationship_type == 'requires']
            for field in form_elements:
                is_required = any(r.source_element_id == field.element_id for r in required_relationships)
                if is_required:
                    steps.append(TestAction(
                        action_id=f"fill_{field.element_id}",
                        action_type="fill_field",
                        target_element_id=field.element_id,
                        preconditions=["element_visible"],
                        validation_logic="field_filled",
                        wait_conditions=["field_ready"],
                        test_value="HIGH",
                        file_path=file_path,
                        line_number=str(field.line_number)
                    ))

            # Add submit action
            steps.extend(submit_actions)

            scenario = TestScenario(
                scenario_id=scenario_id,
                name=f"Fill and Submit {component_name} Form",
                description=f"Complete form submission workflow for {component_name}",
                steps=steps,
                validation_points=[{"type": "form_validation", "condition": "no_validation_errors"}],
                file_path=file_path,
                priority="HIGH"
            )

            scenarios.append(scenario)

        # Scenario 2: Navigation flows
        nav_actions = [a for a in actions if 'navigate' in a.action_type]

        for nav_action in nav_actions:
            scenario_id = f"{component_name}_navigation_scenario"

            steps = [nav_action]

            scenario = TestScenario(
                scenario_id=scenario_id,
                name=f"Navigate from {component_name}",
                description=f"Navigation flow triggered by {component_name}",
                steps=steps,
                validation_points=[{"type": "navigation", "condition": "correct_route"}],
                file_path=file_path,
                priority="HIGH"
            )

            scenarios.append(scenario)

        # Scenario 3: Modal interactions
        modal_elements = [e for e in elements if e.element_type in ['modal', 'dialog', 'drawer']]
        modal_actions = [a for a in actions if 'modal' in a.action_type]

        if modal_elements and modal_actions:
            scenario_id = f"{component_name}_modal_interaction_scenario"

            # Create open and close modal scenario
            open_actions = [a for a in modal_actions if 'open' in a.action_type]
            close_actions = [a for a in modal_actions if 'close' in a.action_type]

            steps = open_actions[:1] + close_actions[:1]  # One open, one close

            scenario = TestScenario(
                scenario_id=scenario_id,
                name=f"Modal Interaction in {component_name}",
                description=f"Open and close modal workflow for {component_name}",
                steps=steps,
                validation_points=[{"type": "modal", "condition": "modal_state_correct"}],
                file_path=file_path,
                priority="MEDIUM"
            )

            scenarios.append(scenario)

        logger.info(f"  📋 Created {len(scenarios)} test scenarios")
        self.extraction_stats['scenarios_created'] += len(scenarios)

        return scenarios

    # Helper methods
    def _extract_html_attributes(self, html_string: str) -> Dict[str, str]:
        """Extract attributes from HTML/JSX string"""
        attributes = {}

        # Common attribute patterns
        attr_patterns = [
            r'id\s*=\s*["\']([^"\']+)["\']',
            r'className\s*=\s*["\']([^"\']+)["\']',
            r'name\s*=\s*["\']([^"\']+)["\']',
            r'placeholder\s*=\s*["\']([^"\']+)["\']',
            r'(type|value|disabled)\s*=\s*["\']([^"\']+)["\']',
        ]

        for pattern in attr_patterns:
            match = re.search(pattern, html_string)
            if match:
                if len(match.groups()) == 2:
                    attr_name, attr_value = match.groups()
                else:
                    attr_name = pattern.split('=')[0].strip()
                    attr_value = match.group(1)
                attributes[attr_name] = attr_value

        return attributes

    def _extract_rescript_attributes(self, rescript_string: str) -> Dict[str, str]:
        """Extract attributes from ReScript JSX-like syntax"""
        attributes = {}

        # ReScript attribute patterns
        attr_patterns = [
            r'~id\s*=\s*["\']([^"\']+)["\']',
            r'~className\s*=\s*["\']([^"\']+)["\']',
            r'~name\s*=\s*["\']([^"\']+)["\']',
            r'~placeholder\s*=\s*["\']([^"\']+)["\']',
            r'~validator\s*=\s*{([^}]+)}',
            r'~isRequired\s*=\s*(true|false|\w+)',
            r'field\s*=\s*{(\w+)}',
        ]

        for pattern in attr_patterns:
            match = re.search(pattern, rescript_string)
            if match:
                if len(match.groups()) == 2:
                    attr_name, attr_value = match.groups()
                else:
                    attr_name = pattern.split('=')[0].strip().replace('~', '')
                    attr_value = match.group(1)
                attributes[attr_name] = attr_value

        return attributes

    def _generate_element_id(self, component_name: str, element_type: str, attributes: Dict, line_num: int) -> str:
        """Generate unique element identifier"""
        # Try to use existing ID/name first
        if attributes.get('id'):
            return f"{component_name}_{attributes['id']}"
        elif attributes.get('name'):
            return f"{component_name}_{attributes['name']}"
        else:
            # Fall back to type + line number
            return f"{component_name}_{element_type}_{line_num}"

    def _create_css_selector(self, element_type: str, attributes: Dict, field_name: str = "") -> str:
        """Create precise CSS selector for the element"""
        selectors = []

        # Type selector
        if element_type == 'button':
            selectors.append('button')
        elif element_type == 'submit_button':
            selectors.append('button[type="submit"]')
        elif element_type in ['input', 'textarea', 'select']:
            selectors.append(element_type)
        elif element_type == 'form_field':
            selectors.append('input, textarea, select')

        # ID selector (most reliable)
        if attributes.get('id'):
            selectors.append(f"#{attributes['id']}")

        # Name selector
        if attributes.get('name'):
            selectors.append(f"[name='{attributes['name']}']")

        # Field name (for form fields)
        if field_name:
            selectors.append(f"[data-field='{field_name}']")

        # Class names
        if attributes.get('className'):
            classes = [cls.strip() for cls in attributes['className'].split() if cls.strip()]
            for cls in classes:
                selectors.append(f".{cls}")

        # Combine most specific selector
        if attributes.get('id'):
            return f"#{attributes['id']}"
        elif attributes.get('name'):
            return selectors[0] + f"[name='{attributes['name']}']"
        else:
            return ' '.join(selectors[:2])  # First two selectors

    def _create_xpath(self, element_type: str, attributes: Dict, content: str, position: int) -> str:
        """Create XPath for the element"""
        # Try to create unique XPath
        xpath_parts = []

        # Element type
        xml_type = {
            'button': 'button',
            'submit_button': 'button',
            'input': 'input',
            'textarea': 'textarea',
            'select': 'select',
            'modal': 'div[@role="dialog"]',
            'dialog': 'div[@role="dialog"]'
        }.get(element_type, element_type)

        xpath_parts.append(f"//{xml_type}")

        # Attributes for uniqueness
        if attributes.get('id'):
            xpath_parts[-1] = f"//{xml_type}[@id='{attributes['id']}']"
        elif attributes.get('name'):
            xpath_parts[-1] = f"//{xml_type}[@name='{attributes['name']}']"
        elif attributes.get('className'):
            classes = [cls.strip() for cls in attributes['className'].split() if cls.strip()]
            xpath_parts[-1] = f"//{xml_type}[contains(@class, '{classes[0]}')]"

        return xpath_parts[-1]

    def _find_element_for_context(self, context: str, elements: List[TestableElement]) -> List[TestableElement]:
        """Find elements that match the given context"""
        matching_elements = []

        for element in elements:
            if (element.text_content and element.text_content in context) or \
               (element.id and element.id in context) or \
               (element.name and element.name in context):
                matching_elements.append(element)

        return matching_elements

    # Dictionary conversion methods for storage
    def _element_to_dict(self, element: TestableElement) -> Dict:
        return {
            'element_id': element.element_id,
            'element_type': element.element_type,
            'css_selector': element.css_selector,
            'xpath': element.xpath,
            'text_content': element.text_content,
            'placeholder': element.placeholder,
            'name': element.name,
            'id': element.id,
            'classes': element.classes,
            'attributes': element.attributes,
            'file_path': element.file_path,
            'line_number': element.line_number,
            'component_name': element.component_name,
            'is_interactive': element.is_interactive
        }

    def _action_to_dict(self, action: TestAction) -> Dict:
        return {
            'action_id': action.action_id,
            'action_type': action.action_type,
            'target_element_id': action.target_element_id,
            'preconditions': action.preconditions,
            'validation_logic': action.validation_logic,
            'wait_conditions': action.wait_conditions,
            'test_value': action.test_value,
            'file_path': action.file_path,
            'line_number': action.line_number
        }

    def _relationship_to_dict(self, relationship: ElementRelationship) -> Dict:
        return {
            'relationship_id': relationship.relationship_id,
            'source_element_id': relationship.source_element_id,
            'target_element_id': relationship.target_element_id,
            'relationship_type': relationship.relationship_type,
            'condition': relationship.condition,
            'test_implication': relationship.test_implication
        }

    def _scenario_to_dict(self, scenario: TestScenario) -> Dict:
        return {
            'scenario_id': scenario.scenario_id,
            'name': scenario.name,
            'description': scenario.description,
            'steps': [self._action_to_dict(step) for step in scenario.steps],
            'validation_points': scenario.validation_points,
            'file_path': scenario.file_path,
            'priority': scenario.priority
        }

    def get_extraction_summary(self) -> Dict[str, Any]:
        """Get summary of what was extracted"""
        return {
            'extraction_stats': self.extraction_stats,
            'total_elements': len(self.testable_elements),
            'total_actions': len(self.test_actions),
            'total_relationships': len(self.element_relationships),
            'total_scenarios': len(self.test_scenarios),
            'test_generation_readiness': "HIGH"
        }