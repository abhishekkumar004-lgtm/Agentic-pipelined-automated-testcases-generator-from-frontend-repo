#!/usr/bin/env python3
"""
ReScript Code Extractor
Extracts actual JSX elements and selectors from ReScript component files
Populates the Code Snippet Vector Store with real code examples
"""

import re
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
import ast

from improvements.code_snippet_vector_store import CodeSnippetVectorStore

logger = logging.getLogger(__name__)


@dataclass
class ExtractedJSXElement:
    """Extracted JSX element with real selectors"""
    tag: str
    attributes: Dict[str, str]
    raw_jsx: str
    start_line: int
    end_line: int
    context: str
    file_path: str


class ReScriptCodeExtractor:
    """
    Extracts actual JSX elements and selectors from ReScript component files
    Handles module-specific selector variations
    """

    def __init__(self, repo_path: str, vector_store: CodeSnippetVectorStore):
        self.repo_path = Path(repo_path)
        self.vector_store = vector_store

        # Enhanced JSX extraction patterns for ReScript
        self.jsx_patterns = {
            # Self-closing JSX elements
            "self_closing": r'<(\w+)([^>]*?)/\s*>',

            # JSX elements with content
            "with_content": r'<(\w+)([^>]*?)>(.*?)</\1>',

            # JSX attributes (handles ReScript syntax)
            "attributes": r'(\w+)=(?:\{([^}]*)\}|"([^"]*)"|(\w+))',

            # ReScript-specific patterns
            "rescript_string": r'\{?"([^"]*?)"\}?',
            "rescript_expression": r'\{([^}]*)\}',
            "rescript_boolean": r'(\w+)=\{?(true|false)\}?',

            # Form-specific patterns
            "form_elements": r'<(input|select|textarea|button|form)([^>]*?)(?:/>|>.*?</\1>)',

            # Section and container patterns
            "section_containers": r'<(div|section|fieldset)([^>]*?)(?:className="[^"]*section[^"]*"[^>]*?)>',
            "collapsible_sections": r'data-button-text="([^"]*)"',

            # Event handlers
            "event_handlers": r'(on\w+)=\{([^}]*)\}',

            # CSS classes and styling
            "css_classes": r'className=(?:\{([^}]*)\}|"([^"]*)")',
            "css_modules": r'(\w+)\.(\w+)',

            # Data attributes
            "data_attributes": r'(data-[\w-]+)=(?:\{([^}]*)\}|"([^"]*)")',

            # Form validation patterns
            "validation_attrs": r'(required|disabled|readonly|pattern|min|max|minLength|maxLength)=(?:\{([^}]*)\}|"([^"]*)")'
        }

    def extract_all_components(self, module_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Extract JSX elements from all ReScript components

        Args:
            module_name: Optional module filter (e.g., "PaymentLinks")

        Returns:
            {
                "components_processed": 15,
                "jsx_elements_extracted": 143,
                "form_sections_found": 8,
                "patterns_identified": 12,
                "module_statistics": {...}
            }
        """
        logger.info(f"🔍 Starting ReScript code extraction for {module_name or 'all modules'}")

        # Find all ReScript component files
        component_files = self._find_component_files(module_name)
        logger.info(f"📁 Found {len(component_files)} component files")

        extraction_stats = {
            "components_processed": 0,
            "jsx_elements_extracted": 0,
            "form_sections_found": 0,
            "patterns_identified": 0,
            "module_statistics": {},
            "extraction_errors": []
        }

        # Process each component file
        for file_path in component_files:
            try:
                component_stats = self._extract_from_component_file(file_path)
                extraction_stats["components_processed"] += 1
                extraction_stats["jsx_elements_extracted"] += component_stats["jsx_elements"]
                extraction_stats["form_sections_found"] += component_stats["form_sections"]
                extraction_stats["patterns_identified"] += component_stats["patterns"]

                # Update module statistics
                module = self._determine_module_from_path(file_path)
                if module not in extraction_stats["module_statistics"]:
                    extraction_stats["module_statistics"][module] = {"files": 0, "elements": 0}
                extraction_stats["module_statistics"][module]["files"] += 1
                extraction_stats["module_statistics"][module]["elements"] += component_stats["jsx_elements"]

            except Exception as e:
                logger.error(f"❌ Error processing {file_path}: {e}")
                extraction_stats["extraction_errors"].append({
                    "file": str(file_path),
                    "error": str(e)
                })

        logger.info(f"✅ Extraction completed: {extraction_stats['jsx_elements_extracted']} elements from {extraction_stats['components_processed']} components")
        return extraction_stats

    def _extract_from_component_file(self, file_path: Path) -> Dict[str, int]:
        """Extract JSX elements from a single component file"""

        component_name = file_path.stem
        module_name = self._determine_module_from_path(file_path)

        logger.debug(f"📋 Processing: {component_name} ({module_name})")

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            logger.error(f"❌ Could not read {file_path}: {e}")
            return {"jsx_elements": 0, "form_sections": 0, "patterns": 0}

        stats = {"jsx_elements": 0, "form_sections": 0, "patterns": 0}

        # Extract JSX elements
        jsx_elements = self._extract_jsx_elements(content, file_path, component_name, module_name)
        for element in jsx_elements:
            self.vector_store.store_jsx_element(element, module_name, component_name)
            stats["jsx_elements"] += 1

        # Extract form sections
        form_sections = self._extract_form_sections(content, file_path, component_name, module_name)
        for section in form_sections:
            self.vector_store.store_form_section(section, module_name, component_name)
            stats["form_sections"] += 1

        # Extract reusable patterns
        patterns = self._extract_component_patterns(content, file_path, component_name, module_name)
        for pattern in patterns:
            self.vector_store.store_component_pattern(pattern, module_name)
            stats["patterns"] += 1

        # Extract and store selector examples with success rates
        selector_examples = self._extract_selector_examples(jsx_elements, module_name)
        for example in selector_examples:
            self.vector_store.store_selector_example(example, module_name)

        return stats

    def _extract_jsx_elements(self, content: str, file_path: Path, component_name: str, module_name: str) -> List[Dict[str, Any]]:
        """Extract all JSX elements from component content"""
        jsx_elements = []
        lines = content.split('\n')

        # Find self-closing JSX elements
        self_closing_matches = re.finditer(self.jsx_patterns["self_closing"], content, re.MULTILINE | re.DOTALL)
        for match in self_closing_matches:
            element = self._parse_jsx_element(match, content, lines, file_path)
            if element and self._is_relevant_element(element):
                jsx_elements.append(element)

        # Find JSX elements with content
        content_matches = re.finditer(self.jsx_patterns["with_content"], content, re.MULTILINE | re.DOTALL)
        for match in content_matches:
            element = self._parse_jsx_element(match, content, lines, file_path)
            if element and self._is_relevant_element(element):
                jsx_elements.append(element)

        # Special handling for form elements
        form_elements = self._extract_form_elements_specifically(content, lines, file_path)
        jsx_elements.extend(form_elements)

        logger.debug(f"📝 Extracted {len(jsx_elements)} JSX elements from {component_name}")
        return jsx_elements

    def _parse_jsx_element(self, match: re.Match, content: str, lines: List[str], file_path: Path) -> Optional[Dict[str, Any]]:
        """Parse individual JSX element from regex match"""
        try:
            tag = match.group(1)
            attributes_string = match.group(2) if len(match.groups()) >= 2 else ""
            raw_jsx = match.group(0)

            # Parse attributes
            attributes = self._parse_jsx_attributes(attributes_string)

            # Find line numbers
            start_pos = match.start()
            start_line = content[:start_pos].count('\n') + 1
            end_line = start_line + raw_jsx.count('\n')

            # Extract context (surrounding lines)
            context = self._extract_element_context(lines, start_line, end_line)

            # Generate selectors
            selectors = self._generate_element_selectors(tag, attributes, context)

            return {
                "tag": tag,
                "attributes": attributes,
                "raw_jsx": raw_jsx.strip(),
                "selectors": selectors,
                "context": context,
                "start_line": start_line,
                "end_line": end_line,
                "file_path": str(file_path)
            }

        except Exception as e:
            logger.warning(f"⚠️ Error parsing JSX element: {e}")
            return None

    def _parse_jsx_attributes(self, attributes_string: str) -> Dict[str, str]:
        """Parse JSX attributes from attribute string (ReScript-aware)"""
        attributes = {}

        # Handle different attribute patterns
        attribute_patterns = [
            # Standard attributes: name="value"
            r'(\w+)="([^"]*)"',
            # Expression attributes: name={value}
            r'(\w+)=\{([^}]*)\}',
            # Boolean attributes: required={true} or just required
            r'(\w+)=\{?(true|false)\}?',
            # Shorthand boolean: just the attribute name
            r'\b(\w+)(?=\s|>|$)'
        ]

        for pattern in attribute_patterns:
            matches = re.findall(pattern, attributes_string)
            for match in matches:
                if len(match) == 2:
                    attr_name, attr_value = match
                    attributes[attr_name] = attr_value
                elif len(match) == 1:
                    # Boolean attribute
                    attributes[match[0]] = "true"

        # Special handling for className (ReScript specific)
        class_match = re.search(self.jsx_patterns["css_classes"], attributes_string)
        if class_match:
            class_value = class_match.group(1) or class_match.group(2)
            if class_value:
                attributes["className"] = class_value

        # Special handling for data attributes
        data_matches = re.findall(self.jsx_patterns["data_attributes"], attributes_string)
        for data_attr, expr_value, string_value in data_matches:
            attributes[data_attr] = expr_value or string_value

        return attributes

    def _generate_element_selectors(self, tag: str, attributes: Dict[str, str], context: str) -> Dict[str, Any]:
        """Generate real selector strategies for element"""
        selectors = {
            "primary": "",
            "fallbacks": [],
            "xpath": "",
            "css_strategies": []
        }

        # Priority 1: data-testid (if exists)
        if "data-testid" in attributes:
            selectors["primary"] = f'[data-testid="{attributes["data-testid"]}"]'
            selectors["css_strategies"].append("data_testid")

        # Priority 2: name attribute (most reliable for form elements)
        elif "name" in attributes:
            selectors["primary"] = f'{tag}[name="{attributes["name"]}"]'
            selectors["css_strategies"].append("name_attribute")

        # Priority 3: id attribute
        elif "id" in attributes:
            selectors["primary"] = f'#{attributes["id"]}'
            selectors["css_strategies"].append("id_attribute")

        # Priority 4: type + name combination
        elif "type" in attributes and "name" in attributes:
            selectors["primary"] = f'{tag}[type="{attributes["type"]}"][name="{attributes["name"]}"]'
            selectors["css_strategies"].append("type_name_combo")

        # Priority 5: className (if specific enough)
        elif "className" in attributes:
            classes = attributes["className"].split()
            if len(classes) <= 3:  # Avoid overly complex class selectors
                selectors["primary"] = f'{tag}.{".".join(classes)}'
                selectors["css_strategies"].append("class_names")

        # Priority 6: type attribute only
        elif "type" in attributes:
            selectors["primary"] = f'{tag}[type="{attributes["type"]}"]'
            selectors["css_strategies"].append("type_only")

        # Fallback: tag only
        else:
            selectors["primary"] = tag
            selectors["css_strategies"].append("tag_only")

        # Generate fallback strategies
        fallback_strategies = []

        if "name" in attributes and selectors["primary"] != f'{tag}[name="{attributes["name"]}"]':
            fallback_strategies.append(f'{tag}[name="{attributes["name"]}"]')

        if "type" in attributes:
            fallback_strategies.append(f'{tag}[type="{attributes["type"]}"]')

        if "className" in attributes:
            classes = attributes["className"].split()
            if classes:
                fallback_strategies.append(f'{tag}.{classes[0]}')

        # Placeholder-based selector
        if "placeholder" in attributes:
            placeholder = attributes["placeholder"][:20]  # Limit length
            fallback_strategies.append(f'{tag}[placeholder*="{placeholder}"]')

        # Context-based selector
        if "form" in context.lower():
            fallback_strategies.append(f'.form-control[name="{attributes.get("name", "")}"]')

        selectors["fallbacks"] = fallback_strategies[:5]  # Limit fallbacks

        # Generate XPath
        if "name" in attributes:
            selectors["xpath"] = f'//{tag}[@name="{attributes["name"]}"]'
        elif "id" in attributes:
            selectors["xpath"] = f'//{tag}[@id="{attributes["id"]}"]'
        else:
            selectors["xpath"] = f'//{tag}'

        return selectors

    def _extract_form_sections(self, content: str, file_path: Path, component_name: str, module_name: str) -> List[Dict[str, Any]]:
        """Extract form sections with collapsible logic"""
        form_sections = []

        # Find collapsible sections
        collapsible_matches = re.finditer(self.jsx_patterns["collapsible_sections"], content)
        for match in collapsible_matches:
            section_title = match.group(1)
            section_name = section_title.lower().replace(" ", "_").replace("-", "_")

            # Extract section context
            section_start = match.start()
            section_end = min(len(content), section_start + 2000)  # Reasonable section size
            section_jsx = content[section_start:section_end]

            # Find fields in this section
            fields_in_section = self._find_fields_in_jsx(section_jsx)

            form_section = {
                "section_name": section_name,
                "section_title": section_title,
                "raw_jsx": section_jsx,
                "toggle_selector": f'[data-button-text="{section_title}"]',
                "fields": fields_in_section,
                "collapsible": True,
                "conditional_logic": f"visible_when_{section_name}_expanded"
            }

            form_sections.append(form_section)

        logger.debug(f"📁 Found {len(form_sections)} form sections in {component_name}")
        return form_sections

    def _extract_component_patterns(self, content: str, file_path: Path, component_name: str, module_name: str) -> List[Dict[str, Any]]:
        """Extract reusable component patterns"""
        patterns = []

        # Pattern 1: Currency + Amount combination
        currency_amount_pattern = re.search(
            r'<select[^>]*name="currency"[^>]*>.*?<input[^>]*name="amount"[^>]*>',
            content, re.DOTALL
        )
        if currency_amount_pattern:
            patterns.append({
                "pattern_name": "currency_amount_combo",
                "pattern_type": "multi_field",
                "raw_jsx": currency_amount_pattern.group(0),
                "usage_context": "Payment amount input with currency selection",
                "field_relationships": {"currency": "select", "amount": "number"},
                "selector_strategy": "handle_as_combined_input",
                "reusable": True
            })

        # Pattern 2: Country Code + Phone combination
        phone_pattern = re.search(
            r'<select[^>]*name="mobile_country_code"[^>]*>.*?<input[^>]*name="customer_phone"[^>]*>',
            content, re.DOTALL
        )
        if phone_pattern:
            patterns.append({
                "pattern_name": "country_code_phone_combo",
                "pattern_type": "multi_field",
                "raw_jsx": phone_pattern.group(0),
                "usage_context": "International phone number input",
                "field_relationships": {"mobile_country_code": "select", "customer_phone": "tel"},
                "selector_strategy": "handle_as_phone_input",
                "reusable": True
            })

        # Pattern 3: Checkbox with conditional fields
        conditional_pattern = re.search(
            r'<input[^>]*type="checkbox"[^>]*>.*?(?=<div|<section)',
            content, re.DOTALL
        )
        if conditional_pattern and "showWhen" in conditional_pattern.group(0):
            patterns.append({
                "pattern_name": "conditional_checkbox_fields",
                "pattern_type": "conditional_display",
                "raw_jsx": conditional_pattern.group(0),
                "usage_context": "Fields that appear/hide based on checkbox state",
                "field_relationships": {"trigger": "checkbox", "dependent": "various"},
                "selector_strategy": "handle_conditional_visibility",
                "reusable": True
            })

        return patterns

    def _extract_selector_examples(self, jsx_elements: List[Dict[str, Any]], module_name: str) -> List[Dict[str, Any]]:
        """Create selector examples with reliability data"""
        selector_examples = []

        for element in jsx_elements:
            selectors = element.get("selectors", {})
            primary = selectors.get("primary", "")

            if primary:
                # Analyze selector reliability
                reliability = self._analyze_selector_reliability(primary, element)

                selector_example = {
                    "selector_text": primary,
                    "selector_type": self._categorize_selector_type(primary),
                    "target_element": element.get("attributes", {}).get("name", element.get("tag", "unknown")),
                    "context": f"{module_name} {element.get('context', '')}",
                    "success_rate": reliability,
                    "failure_reasons": self._predict_failure_reasons(primary, element),
                    "alternative_selectors": selectors.get("fallbacks", []),
                    "browser_compatibility": self._assess_browser_compatibility(primary),
                    "last_tested": None  # Would be updated when actually tested
                }

                selector_examples.append(selector_example)

        return selector_examples

    def _analyze_selector_reliability(self, selector: str, element: Dict[str, Any]) -> float:
        """Analyze predicted reliability of selector"""
        base_score = 0.5

        # Scoring based on selector type
        if "data-testid" in selector:
            base_score += 0.3
        elif "[name=" in selector:
            base_score += 0.25
        elif "[id=" in selector:
            base_score += 0.15
        elif "[type=" in selector:
            base_score += 0.1

        # Bonus for specific selectors
        if "[name=" in selector and "[type=" in selector:
            base_score += 0.1

        # Penalty for complex selectors
        if selector.count(".") > 2:
            base_score -= 0.1

        # Bonus for form elements
        if element.get("tag", "") in ["input", "select", "textarea", "button"]:
            base_score += 0.05

        return min(max(base_score, 0.1), 1.0)

    def _categorize_selector_type(self, selector: str) -> str:
        """Categorize selector type"""
        if "data-testid" in selector:
            return "data_testid"
        elif "[name=" in selector:
            return "name_attribute"
        elif "[id=" in selector:
            return "id_attribute"
        elif "[type=" in selector:
            return "type_attribute"
        elif "." in selector:
            return "class_selector"
        else:
            return "tag_selector"

    def _predict_failure_reasons(self, selector: str, element: Dict[str, Any]) -> List[str]:
        """Predict potential failure reasons for selector"""
        reasons = []

        if "." in selector and selector.count(".") > 2:
            reasons.append("Complex class selector may be brittle")

        if "[class*=" in selector:
            reasons.append("Partial class matching may match unintended elements")

        if not any(attr in selector for attr in ["name=", "id=", "data-testid="]):
            reasons.append("No stable attributes - may break with UI changes")

        if element.get("tag") == "div" and "class" in selector:
            reasons.append("Generic div with class - may not be unique")

        return reasons

    def _assess_browser_compatibility(self, selector: str) -> Dict[str, str]:
        """Assess browser compatibility for selector"""
        compatibility = {
            "chrome": "excellent",
            "firefox": "excellent",
            "safari": "good",
            "edge": "excellent"
        }

        # Adjust based on selector features
        if ":contains(" in selector:
            compatibility["safari"] = "limited"  # Safari has issues with :contains()

        if "[data-testid=" in selector:
            # Data attributes are well supported
            pass

        return compatibility

    def _find_component_files(self, module_name: Optional[str] = None) -> List[Path]:
        """Find all ReScript component files"""
        component_files = []

        # Common component directories
        search_paths = [
            self.repo_path / "src" / "screens",
            self.repo_path / "src" / "components",
            self.repo_path / "app" / "euler" / "src" / "screens",
            self.repo_path / "app" / "euler" / "src" / "components"
        ]

        for search_path in search_paths:
            if search_path.exists():
                # Find .res files
                res_files = list(search_path.rglob("*.res"))
                component_files.extend(res_files)

        # Filter by module if specified
        if module_name:
            filtered_files = []
            for file_path in component_files:
                if module_name.lower() in file_path.name.lower() or module_name.lower() in str(file_path.parent).lower():
                    filtered_files.append(file_path)
            component_files = filtered_files

        return component_files

    def _determine_module_from_path(self, file_path: Path) -> str:
        """Determine module name from file path"""
        path_parts = file_path.parts

        # Look for module indicators in path
        for part in reversed(path_parts):
            if any(keyword in part.lower() for keyword in ["payment", "refund", "dispute", "settlement", "customer"]):
                if "payment" in part.lower():
                    return "PaymentLinks"
                elif "refund" in part.lower():
                    return "Refunds"
                elif "dispute" in part.lower():
                    return "Disputes"
                elif "settlement" in part.lower():
                    return "Settlements"
                elif "customer" in part.lower():
                    return "Customers"

        # Fallback: use parent directory name
        return file_path.parent.name or "Unknown"

    def _is_relevant_element(self, element: Dict[str, Any]) -> bool:
        """Check if element is relevant for test generation"""
        tag = element.get("tag", "").lower()

        # Include form elements and interactive elements
        relevant_tags = ["input", "select", "textarea", "button", "form", "a"]

        if tag in relevant_tags:
            return True

        # Include divs with specific attributes
        if tag == "div":
            attributes = element.get("attributes", {})
            if any(attr.startswith("data-") for attr in attributes.keys()):
                return True
            if "onClick" in attributes or "className" in attributes:
                return True

        return False

    def _extract_element_context(self, lines: List[str], start_line: int, end_line: int) -> str:
        """Extract context around element (surrounding code)"""
        context_start = max(0, start_line - 3)
        context_end = min(len(lines), end_line + 3)

        context_lines = lines[context_start:context_end]
        context = " ".join(line.strip() for line in context_lines if line.strip())

        # Extract meaningful context keywords
        context_keywords = []
        if "form" in context.lower():
            context_keywords.append("form")
        if "section" in context.lower():
            context_keywords.append("section")
        if "modal" in context.lower():
            context_keywords.append("modal")
        if "payment" in context.lower():
            context_keywords.append("payment")

        return " ".join(context_keywords) if context_keywords else "general"

    def _extract_form_elements_specifically(self, content: str, lines: List[str], file_path: Path) -> List[Dict[str, Any]]:
        """Extract form elements with special handling"""
        form_elements = []

        # Find form elements specifically
        form_matches = re.finditer(self.jsx_patterns["form_elements"], content, re.MULTILINE | re.DOTALL)

        for match in form_matches:
            try:
                tag = match.group(1)
                attributes_string = match.group(2) if len(match.groups()) >= 2 else ""
                raw_jsx = match.group(0)

                # Parse attributes
                attributes = self._parse_jsx_attributes(attributes_string)

                # Only include if it has a name or useful attributes
                if attributes.get("name") or attributes.get("data-testid") or attributes.get("id"):
                    # Find line numbers
                    start_pos = match.start()
                    start_line = content[:start_pos].count('\n') + 1
                    end_line = start_line + raw_jsx.count('\n')

                    # Extract context
                    context = self._extract_element_context(lines, start_line, end_line)

                    # Generate selectors
                    selectors = self._generate_element_selectors(tag, attributes, context)

                    form_element = {
                        "tag": tag,
                        "attributes": attributes,
                        "raw_jsx": raw_jsx.strip(),
                        "selectors": selectors,
                        "context": f"form {context}",
                        "start_line": start_line,
                        "end_line": end_line,
                        "file_path": str(file_path)
                    }

                    form_elements.append(form_element)

            except Exception as e:
                logger.warning(f"⚠️ Error parsing form element: {e}")
                continue

        return form_elements

    def _find_fields_in_jsx(self, jsx_content: str) -> List[Dict[str, str]]:
        """Find form fields within JSX content"""
        fields = []

        # Find input elements
        input_matches = re.findall(r'<input[^>]*name="([^"]*)"[^>]*type="([^"]*)"[^>]*>', jsx_content)
        for name, input_type in input_matches:
            fields.append({"name": name, "type": input_type, "element": "input"})

        # Find select elements
        select_matches = re.findall(r'<select[^>]*name="([^"]*)"[^>]*>', jsx_content)
        for name in select_matches:
            fields.append({"name": name, "type": "select", "element": "select"})

        # Find textarea elements
        textarea_matches = re.findall(r'<textarea[^>]*name="([^"]*)"[^>]*>', jsx_content)
        for name in textarea_matches:
            fields.append({"name": name, "type": "textarea", "element": "textarea"})

        return fields


def main():
    """Test the ReScript Code Extractor"""
    # Initialize vector store
    vector_store = CodeSnippetVectorStore("./test_chroma_db")

    # Initialize extractor
    repo_path = "/Users/abhishek.kumar.004/Desktop/Rscript_Euler_Dashboard/rescript-euler-dashboard"
    extractor = ReScriptCodeExtractor(repo_path, vector_store)

    # Extract PaymentLinks components
    stats = extractor.extract_all_components("PaymentLinks")

    print(f"✅ ReScript Code Extraction Complete!")
    print(f"📊 Statistics:")
    print(f"  - Components processed: {stats['components_processed']}")
    print(f"  - JSX elements extracted: {stats['jsx_elements_extracted']}")
    print(f"  - Form sections found: {stats['form_sections_found']}")
    print(f"  - Patterns identified: {stats['patterns_identified']}")
    print(f"  - Module breakdown: {stats['module_statistics']}")

    if stats['extraction_errors']:
        print(f"⚠️ Errors encountered: {len(stats['extraction_errors'])}")

    # Test selector lookup
    print("\n🔍 Testing selector lookup:")
    email_selectors = vector_store.find_selectors_for_field("customer_email", "PaymentLinks")
    print(f"Found {len(email_selectors)} selector examples for customer_email")

    if email_selectors:
        best_example = email_selectors[0]
        print(f"Best selector: {best_example.get('primary_selector', 'N/A')}")
        print(f"Reliability: {best_example.get('selector_reliability', 'N/A')}")


if __name__ == "__main__":
    main()