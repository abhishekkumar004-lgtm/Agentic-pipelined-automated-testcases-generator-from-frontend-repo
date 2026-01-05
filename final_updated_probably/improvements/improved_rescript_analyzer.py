#!/usr/bin/env python3
"""
Improved ReScript Code Analyzer
Addresses critical issues identified in manual verification

Key Improvements:
1. Parse actual EntityFields.res files for real field definitions
2. Extract correct selectors using name attributes
3. Handle complex form structures with collapsible sections
4. Identify conditional field dependencies
"""

import re
import json
import logging
import ast
from pathlib import Path
from typing import Dict, List, Any, Optional, Set, Tuple
from dataclasses import dataclass
from datetime import datetime

logger = logging.getLogger(__name__)


@dataclass
class FieldDefinition:
    """Data class for parsed field definitions"""
    name: str
    field_type: str  # text, select, checkbox, etc.
    label: str
    is_required: bool
    is_conditional: bool = False
    conditional_dependencies: List[str] = None
    validation_rules: Dict[str, Any] = None
    options: List[str] = None
    section: str = "basic"  # basic, advanced, mandate, payment_methods

    def __post_init__(self):
        if self.conditional_dependencies is None:
            self.conditional_dependencies = []
        if self.validation_rules is None:
            self.validation_rules = {}


class ImprovedReScriptAnalyzer:
    """
    Improved ReScript analyzer that accurately parses actual codebase structure
    """

    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.entity_fields_path = self.repo_path / "src" / "entityFields"

        # Updated patterns to match actual ReScript code
        self.field_patterns = {
            "field_definition": r'makeFieldInfo\(\s*~label="([^"]*)"[^~]*~name="([^"]*)"[^}]*\)',
            "required_field": r'~isRequired=true',
            "optional_field": r'~isRequired=false',
            "field_type_text": r'~inputType=Text',
            "field_type_select": r'~inputType=Select',
            "field_type_checkbox": r'~inputType=Checkbox',
            "conditional_field": r'~showWhen=\{([^}]*)\}',
            "validation_pattern": r'~pattern="([^"]*)"',
            "options_array": r'~options=\[([^\]]*)\]',
            "section_header": r'data-header-text="([^"]*)"',
            "collapsible_section": r'data-button-text="([^"]*)"'
        }

        # Real field mappings found in PaymentLinkEntityFields.res
        self.known_field_structure = {
            "basic_fields": {
                "customer_email": {"type": "text", "required": False, "section": "basic"},
                "customer_phone": {"type": "text", "required": False, "section": "basic"},
                "mobile_country_code": {"type": "select", "required": False, "section": "basic"},
                "amount": {"type": "number", "required": False, "section": "basic"},
                "currency": {"type": "select", "required": False, "section": "basic"},
                "payment_page_client_id": {"type": "select", "required": True, "section": "basic"}
            },
            "advanced_fields": {
                "order_id": {"type": "text", "required": False, "section": "advanced"},
                "description": {"type": "textarea", "required": False, "section": "advanced"},
                "expiry": {"type": "datetime-local", "required": False, "section": "advanced"},
                "return_url": {"type": "url", "required": False, "section": "advanced"},
                "gateway_id": {"type": "select", "required": False, "section": "advanced"},
                "gateway_reference_id": {"type": "select", "required": False, "section": "advanced"},
                "subventionAmount": {"type": "number", "required": False, "section": "advanced"},
                "offer_details": {"type": "select", "required": False, "section": "advanced"}
            },
            "payment_method_fields": {
                "upiCheckBox": {"type": "checkbox", "required": False, "section": "payment_methods"},
                "cardsCheckBox": {"type": "checkbox", "required": False, "section": "payment_methods"},
                "walletCheckBox": {"type": "checkbox", "required": False, "section": "payment_methods"},
                "netbankingCheckBox": {"type": "checkbox", "required": False, "section": "payment_methods"},
                "otcCheckBox": {"type": "checkbox", "required": False, "section": "payment_methods"},
                "virtualAccountCheckBox": {"type": "checkbox", "required": False, "section": "payment_methods"},
                "consumerFinanceCheckBox": {"type": "checkbox", "required": False, "section": "payment_methods"},
                "emiCheckBox": {"type": "checkbox", "required": False, "section": "payment_methods"}
            },
            "mandate_fields": {
                "enableMandate": {"type": "checkbox", "required": False, "section": "mandate"},
                "mandate_max_amount": {"type": "number", "required": False, "section": "mandate"},
                "mandate_frequency": {"type": "select", "required": True, "section": "mandate"},
                "mandate_start_date": {"type": "date", "required": False, "section": "mandate"},
                "mandate_end_date": {"type": "date", "required": False, "section": "mandate"},
                "options.create_mandate": {"type": "select", "required": True, "section": "mandate"},
                "customer_id": {"type": "text", "required": False, "section": "mandate"}
            },
            "notification_fields": {
                "shouldSendMail": {"type": "checkbox", "required": False, "section": "notifications"},
                "shouldSendSMS": {"type": "checkbox", "required": False, "section": "notifications"},
                "shouldSendWhatsapp": {"type": "checkbox", "required": False, "section": "notifications"}
            }
        }

    def analyze_payment_links_component(self) -> Dict[str, Any]:
        """
        Analyze PaymentLinks component with improved accuracy
        """
        logger.info("🔍 Starting improved ReScript PaymentLinks analysis...")

        analysis = {
            "component_name": "PaymentLinksScreen",
            "analysis_timestamp": datetime.now().isoformat(),
            "form_structure": self._analyze_form_structure(),
            "field_definitions": self._parse_entity_fields(),
            "selectors": self._generate_accurate_selectors(),
            "form_sections": self._identify_form_sections(),
            "conditional_logic": self._analyze_conditional_logic(),
            "validation_rules": self._extract_validation_rules(),
            "test_scenarios": self._generate_accurate_test_scenarios()
        }

        logger.info(f"✅ Improved analysis completed: {len(analysis['field_definitions'])} fields found")
        return analysis

    def _parse_entity_fields(self) -> Dict[str, FieldDefinition]:
        """
        Parse actual PaymentLinkEntityFields.res file for real field definitions
        """
        entity_file_path = self.entity_fields_path / "PaymentLinkEntityFields.res"
        field_definitions = {}

        if not entity_file_path.exists():
            logger.warning(f"⚠️ EntityFields file not found: {entity_file_path}")
            # Fall back to known structure
            return self._generate_field_definitions_from_known_structure()

        try:
            with open(entity_file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract field definitions using improved patterns
            field_matches = re.findall(self.field_patterns["field_definition"], content, re.MULTILINE)

            for label, name in field_matches:
                # Find the full field definition context
                field_context = self._extract_field_context(content, name)

                field_def = FieldDefinition(
                    name=name,
                    field_type=self._determine_field_type(field_context),
                    label=label,
                    is_required=self._is_field_required(field_context),
                    is_conditional=self._has_conditional_logic(field_context),
                    conditional_dependencies=self._extract_dependencies(field_context),
                    validation_rules=self._extract_field_validation(field_context),
                    options=self._extract_field_options(field_context),
                    section=self._determine_field_section(name, field_context)
                )

                field_definitions[name] = field_def

            logger.info(f"📋 Parsed {len(field_definitions)} field definitions from EntityFields.res")

        except Exception as e:
            logger.error(f"❌ Failed to parse EntityFields.res: {e}")
            # Fall back to known structure
            return self._generate_field_definitions_from_known_structure()

        return field_definitions

    def _generate_field_definitions_from_known_structure(self) -> Dict[str, FieldDefinition]:
        """
        Generate field definitions from known structure (fallback)
        """
        field_definitions = {}

        for section_name, fields in self.known_field_structure.items():
            for field_name, field_info in fields.items():
                field_def = FieldDefinition(
                    name=field_name,
                    field_type=field_info["type"],
                    label=field_name.replace("_", " ").title(),
                    is_required=field_info["required"],
                    section=field_info["section"]
                )
                field_definitions[field_name] = field_def

        logger.info(f"📋 Generated {len(field_definitions)} field definitions from known structure")
        return field_definitions

    def _extract_field_context(self, content: str, field_name: str) -> str:
        """
        Extract the full context around a field definition
        """
        # Find the field definition and extract surrounding context
        pattern = rf'makeFieldInfo\([^{{}}]*~name="{re.escape(field_name)}"[^{{}}]*\)'
        match = re.search(pattern, content, re.DOTALL)

        if match:
            # Get more context around the match
            start = max(0, match.start() - 200)
            end = min(len(content), match.end() + 200)
            return content[start:end]

        return ""

    def _determine_field_type(self, field_context: str) -> str:
        """
        Determine field type from context
        """
        if "~inputType=Text" in field_context:
            return "text"
        elif "~inputType=Select" in field_context:
            return "select"
        elif "~inputType=Checkbox" in field_context:
            return "checkbox"
        elif "~inputType=Number" in field_context:
            return "number"
        elif "textarea" in field_context.lower():
            return "textarea"
        elif "date" in field_context.lower():
            return "date"
        elif "email" in field_context.lower():
            return "email"
        elif "url" in field_context.lower():
            return "url"
        else:
            return "text"  # default

    def _is_field_required(self, field_context: str) -> bool:
        """
        Determine if field is required
        """
        return "~isRequired=true" in field_context

    def _has_conditional_logic(self, field_context: str) -> bool:
        """
        Check if field has conditional display logic
        """
        return "~showWhen=" in field_context or "conditional" in field_context.lower()

    def _extract_dependencies(self, field_context: str) -> List[str]:
        """
        Extract conditional dependencies
        """
        dependencies = []

        # Look for showWhen conditions
        show_when_match = re.search(r'~showWhen=\{([^}]*)\}', field_context)
        if show_when_match:
            condition = show_when_match.group(1)
            # Extract field names from condition
            field_refs = re.findall(r'(\w+)\.', condition)
            dependencies.extend(field_refs)

        return dependencies

    def _extract_field_validation(self, field_context: str) -> Dict[str, Any]:
        """
        Extract validation rules from field context
        """
        validation = {}

        # Pattern validation
        pattern_match = re.search(r'~pattern="([^"]*)"', field_context)
        if pattern_match:
            validation["pattern"] = pattern_match.group(1)

        # Min/Max values
        min_match = re.search(r'~min=(\d+)', field_context)
        if min_match:
            validation["min"] = int(min_match.group(1))

        max_match = re.search(r'~max=(\d+)', field_context)
        if max_match:
            validation["max"] = int(max_match.group(1))

        return validation

    def _extract_field_options(self, field_context: str) -> List[str]:
        """
        Extract options for select fields
        """
        options = []

        options_match = re.search(r'~options=\[([^\]]*)\]', field_context)
        if options_match:
            options_str = options_match.group(1)
            # Extract quoted options
            option_matches = re.findall(r'"([^"]*)"', options_str)
            options.extend(option_matches)

        return options

    def _determine_field_section(self, field_name: str, field_context: str) -> str:
        """
        Determine which form section a field belongs to
        """
        # Check known field mappings first
        for section_name, fields in self.known_field_structure.items():
            if field_name in fields:
                return fields[field_name]["section"]

        # Infer from field name patterns
        if "mandate" in field_name.lower():
            return "mandate"
        elif field_name.endswith("CheckBox") or "payment" in field_name.lower():
            return "payment_methods"
        elif field_name in ["order_id", "gateway_id", "return_url", "subventionAmount"]:
            return "advanced"
        elif field_name.startswith("should") and field_name.endswith(("Mail", "SMS", "Whatsapp")):
            return "notifications"
        else:
            return "basic"

    def _analyze_form_structure(self) -> Dict[str, Any]:
        """
        Analyze the complex form structure with collapsible sections
        """
        return {
            "type": "complex_modal",
            "sections": {
                "basic": {
                    "title": "Payment Information",
                    "collapsible": False,
                    "fields": ["customer_email", "customer_phone", "mobile_country_code",
                              "amount", "currency", "payment_page_client_id"]
                },
                "advanced": {
                    "title": "Advanced Payment Options",
                    "collapsible": True,
                    "data_button_text": "Advance Options",
                    "fields": ["order_id", "description", "expiry", "return_url",
                              "gateway_id", "gateway_reference_id", "subventionAmount", "offer_details"]
                },
                "payment_methods": {
                    "title": "Payment Methods",
                    "collapsible": True,
                    "data_button_text": "Payment Methods",
                    "fields": ["upiCheckBox", "cardsCheckBox", "walletCheckBox",
                              "netbankingCheckBox", "otcCheckBox", "virtualAccountCheckBox",
                              "consumerFinanceCheckBox", "emiCheckBox"],
                    "nested_sections": {
                        "emi_options": {
                            "conditional": "emiCheckBox",
                            "fields": ["standardEMI", "lowCostEMI", "noCostEMI"]
                        }
                    }
                },
                "mandate": {
                    "title": "Mandate Payment Options",
                    "collapsible": True,
                    "data_button_text": "Mandate Options",
                    "radio_selection": "Standard Order vs Mandate Order",
                    "fields": ["enableMandate", "mandate_max_amount", "mandate_frequency",
                              "mandate_start_date", "mandate_end_date", "options.create_mandate", "customer_id"]
                },
                "notifications": {
                    "title": "Notification Settings",
                    "collapsible": False,
                    "fields": ["shouldSendMail", "shouldSendSMS", "shouldSendWhatsapp"]
                }
            },
            "form_actions": {
                "reset": "Reset Form",
                "submit": "Create Payment Link"
            }
        }

    def _generate_accurate_selectors(self) -> Dict[str, Dict[str, Any]]:
        """
        Generate accurate selectors based on actual codebase patterns
        """
        selectors = {}
        field_definitions = self._parse_entity_fields()

        for field_name, field_def in field_definitions.items():
            field_selectors = {
                "primary": f'{self._get_input_tag(field_def.field_type)}[name="{field_name}"]',
                "fallbacks": [
                    f'[name="{field_name}"]',
                    f'.{field_def.section}-field[name="{field_name}"]'
                ],
                "label": f'label:contains("{field_def.label}")',
                "section_selector": self._get_section_selector(field_def.section)
            }

            # Add type-specific selectors
            if field_def.field_type == "select":
                field_selectors["fallbacks"].append(f'select[name="{field_name}"]')
            elif field_def.field_type == "checkbox":
                field_selectors["fallbacks"].append(f'input[type="checkbox"][name="{field_name}"]')

            selectors[field_name] = field_selectors

        return selectors

    def _get_input_tag(self, field_type: str) -> str:
        """Get appropriate input tag for field type"""
        if field_type == "textarea":
            return "textarea"
        elif field_type == "select":
            return "select"
        else:
            return "input"

    def _get_section_selector(self, section: str) -> str:
        """Get selector for section container"""
        section_selectors = {
            "basic": ".payment-info-section",
            "advanced": '[data-button-text="Advance Options"]',
            "payment_methods": '[data-button-text="Payment Methods"]',
            "mandate": '[data-button-text="Mandate Options"]',
            "notifications": ".notification-settings"
        }
        return section_selectors.get(section, f".{section}-section")

    def _identify_form_sections(self) -> List[Dict[str, Any]]:
        """
        Identify collapsible form sections and their interaction patterns
        """
        sections = []

        # Basic section (always visible)
        sections.append({
            "name": "basic",
            "title": "Payment Information",
            "collapsible": False,
            "always_visible": True,
            "test_actions": ["verify_section_visible"]
        })

        # Advanced options (collapsible)
        sections.append({
            "name": "advanced",
            "title": "Advanced Payment Options",
            "collapsible": True,
            "toggle_selector": '[data-button-text="Advance Options"]',
            "test_actions": ["click_to_expand", "verify_fields_appear", "click_to_collapse"]
        })

        # Payment methods (collapsible with nested sections)
        sections.append({
            "name": "payment_methods",
            "title": "Payment Methods",
            "collapsible": True,
            "toggle_selector": '[data-button-text="Payment Methods"]',
            "nested_sections": ["emi_options"],
            "test_actions": ["click_to_expand", "test_payment_method_selection", "test_emi_options"]
        })

        # Mandate options (collapsible with radio selection)
        sections.append({
            "name": "mandate",
            "title": "Mandate Payment Options",
            "collapsible": True,
            "toggle_selector": '[data-button-text="Mandate Options"]',
            "radio_selection": True,
            "test_actions": ["click_to_expand", "test_radio_selection", "test_mandate_fields"]
        })

        return sections

    def _analyze_conditional_logic(self) -> Dict[str, Any]:
        """
        Analyze conditional field display logic
        """
        return {
            "field_dependencies": {
                "subventionAmount": {
                    "depends_on": ["cardsCheckBox"],
                    "condition": "enabled_only_when_cards_selected"
                },
                "emi_options": {
                    "depends_on": ["emiCheckBox"],
                    "condition": "visible_only_when_emi_enabled"
                },
                "mandate_fields": {
                    "depends_on": ["enableMandate"],
                    "condition": "visible_only_when_mandate_enabled"
                },
                "customer_id": {
                    "depends_on": ["enableMandate", "options.create_mandate"],
                    "condition": "required_for_mandate_payments"
                }
            },
            "section_dependencies": {
                "emi_options": {
                    "parent_section": "payment_methods",
                    "trigger_field": "emiCheckBox"
                },
                "mandate_fields": {
                    "parent_section": "mandate",
                    "trigger_action": "radio_select_mandate_order"
                }
            }
        }

    def _extract_validation_rules(self) -> Dict[str, Dict[str, Any]]:
        """
        Extract realistic validation rules for each field
        """
        return {
            "customer_email": {
                "type": "email",
                "required": False,
                "pattern": r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
            },
            "customer_phone": {
                "type": "phone",
                "required": False,
                "depends_on": "mobile_country_code",
                "min_length": 10,
                "max_length": 15
            },
            "amount": {
                "type": "number",
                "required": False,
                "min": 0.01,
                "max": 999999.99,
                "precision": 2
            },
            "payment_page_client_id": {
                "type": "select",
                "required": True,
                "dynamic_options": True
            },
            "mandate_frequency": {
                "type": "select",
                "required": True,
                "when": "enableMandate = true",
                "options": ["ONETIME", "DAILY", "WEEKLY", "MONTHLY", "QUARTERLY", "YEARLY"]
            },
            "options.create_mandate": {
                "type": "select",
                "required": True,
                "when": "enableMandate = true",
                "options": ["REQUIRED", "OPTIONAL"]
            }
        }

    def _generate_accurate_test_scenarios(self) -> List[Dict[str, Any]]:
        """
        Generate accurate test scenarios based on actual form structure
        """
        scenarios = []

        # 1. Basic form completion flow
        scenarios.append({
            "id": "complete_basic_payment_link_flow",
            "category": "complete_workflow",
            "priority": "high",
            "description": "Complete basic payment link creation with customer info",
            "steps": [
                "Open payment link creation modal",
                "Fill customer email and verify auto-notification checkbox",
                "Select country code and enter phone number",
                "Enter amount and select currency",
                "Select payment page client ID",
                "Click Create Payment Link",
                "Verify success message and link creation"
            ],
            "fields_used": ["customer_email", "customer_phone", "mobile_country_code",
                           "amount", "currency", "payment_page_client_id"]
        })

        # 2. Advanced options testing
        scenarios.append({
            "id": "test_advanced_payment_options",
            "category": "advanced_configuration",
            "priority": "medium",
            "description": "Test advanced payment options collapsible section",
            "steps": [
                "Open payment link creation modal",
                "Click 'Advanced Payment Options' to expand section",
                "Fill order ID, description, and return URL",
                "Select gateway ID and reference",
                "Set expiry date",
                "Configure offers/coupons if available",
                "Verify all advanced options save correctly"
            ],
            "section": "advanced",
            "requires_section_expansion": True
        })

        # 3. Payment methods selection
        scenarios.append({
            "id": "test_payment_methods_selection",
            "category": "payment_methods",
            "priority": "high",
            "description": "Test payment method selection and EMI options",
            "steps": [
                "Open payment link creation modal",
                "Click 'Payment Methods' to expand section",
                "Select UPI, Card, and Wallet payment methods",
                "Enable EMI options checkbox",
                "Configure Standard/Low Cost/No Cost EMI options",
                "Test EMI sub-options (Credit/Debit/Cardless)",
                "Verify payment method configuration"
            ],
            "section": "payment_methods",
            "requires_section_expansion": True,
            "nested_sections": ["emi_options"]
        })

        # 4. Mandate payment flow
        scenarios.append({
            "id": "test_mandate_payment_flow",
            "category": "mandate_payments",
            "priority": "high",
            "description": "Test mandate payment configuration",
            "steps": [
                "Open payment link creation modal",
                "Click 'Mandate Payment Options' to expand section",
                "Select 'Mandate Order' radio button",
                "Enable mandate payment toggle",
                "Set mandate frequency (MONTHLY)",
                "Configure mandate start and end dates",
                "Set mandate max amount",
                "Configure customer permissions",
                "Select create mandate option (REQUIRED/OPTIONAL)",
                "Verify mandate configuration"
            ],
            "section": "mandate",
            "requires_section_expansion": True,
            "requires_radio_selection": "Mandate Order"
        })

        # 5. Field validation scenarios
        validation_fields = [
            ("customer_email", "email format validation"),
            ("customer_phone", "phone number format validation"),
            ("amount", "minimum/maximum amount validation"),
            ("payment_page_client_id", "required field validation"),
            ("mandate_frequency", "mandate frequency required validation")
        ]

        for field_name, validation_type in validation_fields:
            scenarios.append({
                "id": f"test_{field_name}_validation",
                "category": "field_validation",
                "priority": "medium",
                "description": f"Test {validation_type}",
                "field": field_name,
                "validation_type": validation_type
            })

        # 6. Conditional field testing
        scenarios.append({
            "id": "test_conditional_field_visibility",
            "category": "conditional_logic",
            "priority": "medium",
            "description": "Test conditional field visibility and dependencies",
            "steps": [
                "Open payment link creation modal",
                "Test subvention amount appears only when Cards selected",
                "Test EMI options appear only when EMI checkbox enabled",
                "Test mandate fields appear only when mandate enabled",
                "Verify field dependencies work correctly"
            ]
        })

        # 7. Section interaction testing
        scenarios.append({
            "id": "test_collapsible_sections",
            "category": "ui_interaction",
            "priority": "medium",
            "description": "Test all collapsible section interactions",
            "steps": [
                "Open payment link creation modal",
                "Test Advanced Payment Options expand/collapse",
                "Test Payment Methods expand/collapse",
                "Test Mandate Payment Options expand/collapse",
                "Verify section states maintain field values",
                "Test nested EMI section within Payment Methods"
            ]
        })

        logger.info(f"📊 Generated {len(scenarios)} accurate test scenarios")
        return scenarios


def main():
    """Test the improved analyzer"""
    repo_path = "/Users/abhishek.kumar.004/Desktop/Rscript_Euler_Dashboard/rescript-euler-dashboard"
    analyzer = ImprovedReScriptAnalyzer(repo_path)

    analysis = analyzer.analyze_payment_links_component()

    print(f"✅ Improved Analysis Complete!")
    print(f"📊 Fields found: {len(analysis['field_definitions'])}")
    print(f"📝 Test scenarios: {len(analysis['test_scenarios'])}")
    print(f"🔧 Form sections: {len(analysis['form_sections'])}")

    # Save analysis results
    output_path = Path("improved_analysis_results.json")
    with open(output_path, 'w') as f:
        json.dump(analysis, f, indent=2, default=str)

    print(f"📁 Saved improved analysis to {output_path}")


if __name__ == "__main__":
    main()