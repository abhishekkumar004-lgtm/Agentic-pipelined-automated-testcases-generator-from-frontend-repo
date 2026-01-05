#!/usr/bin/env python3
"""
Entity Fields Parser
Specialized parser for ReScript EntityFields.res files
Extracts actual field definitions, types, validation, and structure
"""

import re
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict

logger = logging.getLogger(__name__)


@dataclass
class ParsedField:
    """Parsed field from EntityFields.res"""
    name: str
    label: str
    field_type: str
    is_required: bool
    input_type: str
    validation_rules: Dict[str, Any]
    options: List[str]
    conditional_display: Optional[str]
    description: Optional[str]
    placeholder: Optional[str]
    section: str
    raw_definition: str


class EntityFieldsParser:
    """
    Specialized parser for ReScript EntityFields.res files
    Handles the specific syntax and patterns used in entity field definitions
    """

    def __init__(self):
        # ReScript-specific patterns for field definitions
        self.patterns = {
            # Main field definition pattern
            "field_definition": r'let\s+(\w+)\s*=\s*makeFieldInfo\(\s*~label="([^"]*)"[^~]*~name="([^"]*)"([^)]*)\)',

            # Property patterns within field definitions
            "required": r'~isRequired=(true|false)',
            "input_type": r'~inputType=(\w+)',
            "description": r'~description="([^"]*)"',
            "placeholder": r'~placeholder="([^"]*)"',
            "options": r'~options=\[([^\]]*)\]',
            "show_when": r'~showWhen=\{([^}]*)\}',
            "pattern": r'~pattern="([^"]*)"',
            "min_length": r'~minLength=(\d+)',
            "max_length": r'~maxLength=(\d+)',
            "min_value": r'~min=([0-9.]+)',
            "max_value": r'~max=([0-9.]+)',

            # Custom input patterns
            "custom_input": r'~customInput=([^,)]+)',
            "on_change": r'~onChange=([^,)]+)',

            # Section identification patterns
            "section_comment": r'//\s*([A-Z\s]+)\s*SECTION',
            "section_divider": r'//\s*={3,}',

            # Array field patterns
            "array_field": r'let\s+(\w+Array)\s*=',

            # Function field patterns
            "function_field": r'let\s+(\w+)Field\s*=.*makeFieldInfo'
        }

    def parse_entity_fields_file(self, file_path: str) -> Dict[str, ParsedField]:
        """
        Parse EntityFields.res file and extract all field definitions
        """
        file_path = Path(file_path)

        if not file_path.exists():
            logger.error(f"EntityFields file not found: {file_path}")
            return {}

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            logger.info(f"📋 Parsing EntityFields file: {file_path.name}")

            # Extract field definitions
            fields = self._extract_field_definitions(content)

            # Identify sections
            sections = self._identify_sections(content)

            # Assign sections to fields
            self._assign_field_sections(fields, sections, content)

            logger.info(f"✅ Parsed {len(fields)} field definitions")
            return fields

        except Exception as e:
            logger.error(f"❌ Failed to parse EntityFields file: {e}")
            return {}

    def _extract_field_definitions(self, content: str) -> Dict[str, ParsedField]:
        """
        Extract individual field definitions from content
        """
        fields = {}

        # Find all field definitions
        field_matches = re.finditer(self.patterns["field_definition"], content, re.DOTALL)

        for match in field_matches:
            field_var = match.group(1)
            label = match.group(2)
            name = match.group(3)
            field_body = match.group(4)

            # Extract the complete field definition
            full_match = match.group(0)

            # Parse field properties
            field = self._parse_field_properties(name, label, field_body, full_match)

            if field:
                fields[name] = field
                logger.debug(f"📝 Parsed field: {name} ({field.field_type})")

        return fields

    def _parse_field_properties(self, name: str, label: str, field_body: str, full_definition: str) -> Optional[ParsedField]:
        """
        Parse individual field properties from field body
        """
        try:
            # Extract basic properties
            is_required = self._extract_boolean_property(field_body, "required", False)
            input_type = self._extract_string_property(field_body, "input_type", "Text")
            description = self._extract_string_property(field_body, "description")
            placeholder = self._extract_string_property(field_body, "placeholder")

            # Extract validation rules
            validation_rules = self._extract_validation_rules(field_body)

            # Extract options for select fields
            options = self._extract_options(field_body)

            # Extract conditional display logic
            conditional_display = self._extract_string_property(field_body, "show_when")

            # Determine field type
            field_type = self._determine_field_type(input_type, field_body)

            field = ParsedField(
                name=name,
                label=label,
                field_type=field_type,
                is_required=is_required,
                input_type=input_type,
                validation_rules=validation_rules,
                options=options,
                conditional_display=conditional_display,
                description=description,
                placeholder=placeholder,
                section="unknown",  # Will be assigned later
                raw_definition=full_definition
            )

            return field

        except Exception as e:
            logger.warning(f"⚠️ Failed to parse field {name}: {e}")
            return None

    def _extract_boolean_property(self, field_body: str, property_name: str, default: bool = False) -> bool:
        """Extract boolean property from field body"""
        pattern = self.patterns.get(property_name)
        if not pattern:
            return default

        match = re.search(pattern, field_body)
        if match:
            value = match.group(1).lower()
            return value == "true"

        return default

    def _extract_string_property(self, field_body: str, property_name: str, default: Optional[str] = None) -> Optional[str]:
        """Extract string property from field body"""
        pattern = self.patterns.get(property_name)
        if not pattern:
            return default

        match = re.search(pattern, field_body)
        if match:
            return match.group(1)

        return default

    def _extract_validation_rules(self, field_body: str) -> Dict[str, Any]:
        """Extract validation rules from field body"""
        validation = {}

        # Pattern validation
        pattern_match = re.search(self.patterns["pattern"], field_body)
        if pattern_match:
            validation["pattern"] = pattern_match.group(1)

        # Length validation
        min_length_match = re.search(self.patterns["min_length"], field_body)
        if min_length_match:
            validation["minLength"] = int(min_length_match.group(1))

        max_length_match = re.search(self.patterns["max_length"], field_body)
        if max_length_match:
            validation["maxLength"] = int(max_length_match.group(1))

        # Value validation
        min_value_match = re.search(self.patterns["min_value"], field_body)
        if min_value_match:
            validation["min"] = float(min_value_match.group(1))

        max_value_match = re.search(self.patterns["max_value"], field_body)
        if max_value_match:
            validation["max"] = float(max_value_match.group(1))

        return validation

    def _extract_options(self, field_body: str) -> List[str]:
        """Extract options for select fields"""
        options = []

        options_match = re.search(self.patterns["options"], field_body)
        if options_match:
            options_str = options_match.group(1)
            # Extract individual options (handle both string literals and variables)
            option_patterns = [
                r'"([^"]*)"',  # String literals
                r'(\w+)\.(\w+)',  # Object properties
                r'(\w+)',  # Variables
            ]

            for pattern in option_patterns:
                matches = re.findall(pattern, options_str)
                if matches:
                    if isinstance(matches[0], tuple):
                        # Handle tuples from complex patterns
                        options.extend(['.'.join(match) if isinstance(match, tuple) else match for match in matches])
                    else:
                        options.extend(matches)
                    break

        return options

    def _determine_field_type(self, input_type: str, field_body: str) -> str:
        """Determine semantic field type from input type and context"""
        input_type = input_type.lower()

        type_mapping = {
            "text": "text",
            "number": "number",
            "email": "email",
            "url": "url",
            "tel": "tel",
            "password": "password",
            "search": "search",
            "select": "select",
            "checkbox": "checkbox",
            "radio": "radio",
            "textarea": "textarea",
            "date": "date",
            "datetime": "datetime-local",
            "time": "time",
            "file": "file",
            "hidden": "hidden",
            "range": "range",
            "color": "color"
        }

        # Check for specific patterns in field body
        if "textarea" in field_body.lower():
            return "textarea"
        elif "date" in field_body.lower() and "time" in field_body.lower():
            return "datetime-local"
        elif "checkbox" in field_body.lower():
            return "checkbox"
        elif "select" in field_body.lower() or "dropdown" in field_body.lower():
            return "select"

        return type_mapping.get(input_type, "text")

    def _identify_sections(self, content: str) -> Dict[str, Dict[str, Any]]:
        """Identify logical sections in the EntityFields file"""
        sections = {}

        # Look for section comments
        section_matches = re.finditer(self.patterns["section_comment"], content)

        current_position = 0
        for i, match in enumerate(section_matches):
            section_name = match.group(1).strip().lower().replace(' ', '_')
            section_start = match.start()

            # Find the end of this section (start of next section or end of file)
            next_match = None
            try:
                next_match = next(section_matches)
                section_end = next_match.start()
            except StopIteration:
                section_end = len(content)

            sections[section_name] = {
                "start": section_start,
                "end": section_end,
                "title": match.group(1).strip(),
                "content": content[section_start:section_end]
            }

        # If no explicit sections found, create default sections based on field patterns
        if not sections:
            sections = self._infer_sections_from_field_patterns(content)

        return sections

    def _infer_sections_from_field_patterns(self, content: str) -> Dict[str, Dict[str, Any]]:
        """Infer sections based on field name patterns"""
        sections = {
            "basic": {"start": 0, "end": len(content), "title": "Basic Fields", "content": content},
            "advanced": {"start": 0, "end": len(content), "title": "Advanced Fields", "content": content},
            "payment_methods": {"start": 0, "end": len(content), "title": "Payment Methods", "content": content},
            "mandate": {"start": 0, "end": len(content), "title": "Mandate Fields", "content": content}
        }
        return sections

    def _assign_field_sections(self, fields: Dict[str, ParsedField], sections: Dict[str, Dict[str, Any]], content: str) -> None:
        """Assign each field to the appropriate section"""

        # Section assignment rules based on field names
        section_rules = {
            "basic": [
                "customer_email", "customer_phone", "mobile_country_code",
                "amount", "currency", "payment_page_client_id"
            ],
            "advanced": [
                "order_id", "description", "expiry", "return_url",
                "gateway_id", "gateway_reference_id", "subventionAmount",
                "offer_details", "udf"
            ],
            "payment_methods": [
                "upi", "card", "wallet", "netbanking", "otc",
                "virtual_account", "consumer_finance", "emi"
            ],
            "mandate": [
                "mandate", "customer_id", "options.create_mandate"
            ],
            "notifications": [
                "shouldSend", "notification"
            ]
        }

        for field_name, field in fields.items():
            # Assign based on field name patterns
            field.section = self._determine_field_section(field_name, section_rules)

            # Verify assignment by checking field position in content
            if sections:
                field.section = self._verify_section_assignment(field, sections, content)

    def _determine_field_section(self, field_name: str, section_rules: Dict[str, List[str]]) -> str:
        """Determine field section based on name patterns"""
        field_lower = field_name.lower()

        for section, patterns in section_rules.items():
            for pattern in patterns:
                if pattern in field_lower:
                    return section

        return "basic"  # default

    def _verify_section_assignment(self, field: ParsedField, sections: Dict[str, Dict[str, Any]], content: str) -> str:
        """Verify section assignment based on field position in content"""
        # Find field position in content
        field_match = re.search(re.escape(field.raw_definition[:50]), content)
        if not field_match:
            return field.section

        field_position = field_match.start()

        # Find which section contains this position
        for section_name, section_info in sections.items():
            if section_info["start"] <= field_position <= section_info["end"]:
                return section_name

        return field.section

    def generate_field_summary(self, fields: Dict[str, ParsedField]) -> Dict[str, Any]:
        """Generate summary statistics about parsed fields"""
        summary = {
            "total_fields": len(fields),
            "field_types": {},
            "sections": {},
            "required_fields": [],
            "optional_fields": [],
            "conditional_fields": [],
            "validation_rules": {}
        }

        for field_name, field in fields.items():
            # Count field types
            field_type = field.field_type
            summary["field_types"][field_type] = summary["field_types"].get(field_type, 0) + 1

            # Count sections
            section = field.section
            summary["sections"][section] = summary["sections"].get(section, 0) + 1

            # Categorize fields
            if field.is_required:
                summary["required_fields"].append(field_name)
            else:
                summary["optional_fields"].append(field_name)

            if field.conditional_display:
                summary["conditional_fields"].append(field_name)

            # Count validation rules
            for rule_name in field.validation_rules.keys():
                summary["validation_rules"][rule_name] = summary["validation_rules"].get(rule_name, 0) + 1

        return summary

    def export_field_definitions(self, fields: Dict[str, ParsedField], output_path: str) -> None:
        """Export parsed field definitions to JSON file"""
        export_data = {
            "timestamp": datetime.now().isoformat(),
            "summary": self.generate_field_summary(fields),
            "fields": {name: asdict(field) for name, field in fields.items()}
        }

        with open(output_path, 'w') as f:
            json.dump(export_data, f, indent=2)

        logger.info(f"📁 Exported field definitions to {output_path}")


def main():
    """Test the entity fields parser"""
    from datetime import datetime

    # Test with actual PaymentLinkEntityFields.res file
    repo_path = "/Users/abhishek.kumar.004/Desktop/Rscript_Euler_Dashboard/rescript-euler-dashboard"
    entity_file = f"{repo_path}/src/entityFields/PaymentLinkEntityFields.res"

    parser = EntityFieldsParser()
    fields = parser.parse_entity_fields_file(entity_file)

    if fields:
        print(f"✅ Successfully parsed {len(fields)} fields")

        # Generate summary
        summary = parser.generate_field_summary(fields)
        print(f"📊 Summary:")
        print(f"  - Total fields: {summary['total_fields']}")
        print(f"  - Required fields: {len(summary['required_fields'])}")
        print(f"  - Optional fields: {len(summary['optional_fields'])}")
        print(f"  - Conditional fields: {len(summary['conditional_fields'])}")
        print(f"  - Field types: {summary['field_types']}")
        print(f"  - Sections: {summary['sections']}")

        # Export results
        output_path = "parsed_payment_link_fields.json"
        parser.export_field_definitions(fields, output_path)

        # Print sample fields
        print("\n📋 Sample parsed fields:")
        for i, (name, field) in enumerate(list(fields.items())[:5]):
            print(f"  {i+1}. {name} ({field.field_type}) - {field.section} section")
            if field.is_required:
                print(f"     ⚠️ REQUIRED")
            if field.validation_rules:
                print(f"     ✅ Validation: {field.validation_rules}")

    else:
        print("❌ Failed to parse fields")


if __name__ == "__main__":
    main()