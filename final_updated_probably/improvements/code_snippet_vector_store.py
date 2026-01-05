#!/usr/bin/env python3
"""
Code Snippet Vector Store
Stores actual ReScript/JSX code snippets for precise selector extraction
Handles module-specific selector variations through real code analysis
"""

import re
import json
import logging
import hashlib
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import chromadb
from chromadb.config import Settings

logger = logging.getLogger(__name__)


class CodeSnippetVectorStore:
    """
    Enhanced vector store that stores actual code snippets for precise selector extraction

    Collections:
    1. jsx_elements_collection - Individual JSX elements with real selectors
    2. form_sections_collection - Complete form sections with context
    3. component_patterns_collection - Reusable component patterns
    4. selector_examples_collection - Real selector usage examples
    """

    def __init__(self, db_path: str = "./chroma_code_snippets"):
        self.client = chromadb.PersistentClient(
            path=db_path,
            settings=Settings(anonymized_telemetry=False)
        )

        # Initialize collections
        self.jsx_elements = self._get_or_create_collection("jsx_elements")
        self.form_sections = self._get_or_create_collection("form_sections")
        self.component_patterns = self._get_or_create_collection("component_patterns")
        self.selector_examples = self._get_or_create_collection("selector_examples")

        logger.info("🗃️ Code Snippet Vector Store initialized")

    def _get_or_create_collection(self, name: str):
        """Get or create a ChromaDB collection"""
        try:
            return self.client.get_collection(name)
        except:
            return self.client.create_collection(name)

    def store_jsx_element(self, element_data: Dict[str, Any], module_name: str, component_name: str) -> str:
        """
        Store individual JSX element with real selectors extracted from code

        Args:
            element_data: {
                "tag": "input",
                "attributes": {"name": "customer_email", "type": "email", "data-testid": "email-input"},
                "raw_jsx": "<input name=\"customer_email\" type=\"email\" ... />",
                "selectors": {"primary": "input[name=\"customer_email\"]", "fallbacks": [...]},
                "context": "Customer information form section"
            }
        """
        element_id = self._generate_element_id(element_data, module_name, component_name)

        # Extract searchable text content
        searchable_content = self._create_searchable_content(element_data)

        # Enhanced metadata
        metadata = {
            "module_name": module_name,
            "component_name": component_name,
            "element_tag": element_data.get("tag", "unknown"),
            "element_type": self._determine_element_type(element_data),
            "field_name": element_data.get("attributes", {}).get("name", ""),
            "primary_selector": element_data.get("selectors", {}).get("primary", ""),
            "fallback_selectors": json.dumps(element_data.get("selectors", {}).get("fallbacks", [])),
            "has_data_testid": "data-testid" in element_data.get("attributes", {}),
            "has_name_attr": "name" in element_data.get("attributes", {}),
            "has_id_attr": "id" in element_data.get("attributes", {}),
            "has_class_attr": "className" in element_data.get("attributes", {}),
            "is_form_element": element_data.get("tag", "") in ["input", "select", "textarea", "button"],
            "is_interactive": self._is_interactive_element(element_data),
            "section_context": element_data.get("context", ""),
            "raw_jsx_hash": hashlib.md5(element_data.get("raw_jsx", "").encode()).hexdigest(),
            "created_at": datetime.now().isoformat(),
            "selector_reliability": self._calculate_selector_reliability(element_data.get("selectors", {}))
        }

        # Store in vector database
        self.jsx_elements.add(
            documents=[searchable_content],
            metadatas=[metadata],
            ids=[element_id]
        )

        logger.debug(f"📝 Stored JSX element: {element_id}")
        return element_id

    def store_form_section(self, section_data: Dict[str, Any], module_name: str, component_name: str) -> str:
        """
        Store complete form section with context and field relationships

        Args:
            section_data: {
                "section_name": "advanced_options",
                "section_title": "Advanced Payment Options",
                "raw_jsx": "<div className=\"advanced-section\">...</div>",
                "toggle_selector": "[data-button-text=\"Advance Options\"]",
                "fields": [...],
                "collapsible": True,
                "conditional_logic": "visible_when_expanded"
            }
        """
        section_id = f"{module_name}_{component_name}_{section_data.get('section_name', 'unknown')}_section"

        # Create searchable content for section
        searchable_content = self._create_section_searchable_content(section_data)

        metadata = {
            "module_name": module_name,
            "component_name": component_name,
            "section_name": section_data.get("section_name", ""),
            "section_title": section_data.get("section_title", ""),
            "is_collapsible": section_data.get("collapsible", False),
            "toggle_selector": section_data.get("toggle_selector", ""),
            "field_count": len(section_data.get("fields", [])),
            "field_names": json.dumps([f.get("name", "") for f in section_data.get("fields", [])]),
            "has_conditional_logic": bool(section_data.get("conditional_logic")),
            "conditional_logic": section_data.get("conditional_logic", ""),
            "raw_jsx_hash": hashlib.md5(section_data.get("raw_jsx", "").encode()).hexdigest(),
            "created_at": datetime.now().isoformat()
        }

        self.form_sections.add(
            documents=[searchable_content],
            metadatas=[metadata],
            ids=[section_id]
        )

        logger.debug(f"📝 Stored form section: {section_id}")
        return section_id

    def store_component_pattern(self, pattern_data: Dict[str, Any], module_name: str) -> str:
        """
        Store reusable component patterns that appear across modules

        Args:
            pattern_data: {
                "pattern_name": "currency_amount_combo",
                "pattern_type": "multi_field",
                "raw_jsx": "<div><select name=\"currency\">...</select><input name=\"amount\">...</div>",
                "usage_context": "Payment amount input with currency selection",
                "field_relationships": {"currency": "select", "amount": "number"},
                "selector_strategy": "handle_as_combined_input"
            }
        """
        pattern_id = f"{module_name}_{pattern_data.get('pattern_name', 'unknown')}_pattern"

        searchable_content = f"""
        Pattern: {pattern_data.get('pattern_name', '')}
        Type: {pattern_data.get('pattern_type', '')}
        Context: {pattern_data.get('usage_context', '')}
        Fields: {' '.join(pattern_data.get('field_relationships', {}).keys())}
        JSX: {pattern_data.get('raw_jsx', '')}
        """

        metadata = {
            "module_name": module_name,
            "pattern_name": pattern_data.get("pattern_name", ""),
            "pattern_type": pattern_data.get("pattern_type", ""),
            "usage_context": pattern_data.get("usage_context", ""),
            "field_relationships": json.dumps(pattern_data.get("field_relationships", {})),
            "selector_strategy": pattern_data.get("selector_strategy", ""),
            "reusable_across_modules": pattern_data.get("reusable", True),
            "complexity_score": self._calculate_pattern_complexity(pattern_data),
            "created_at": datetime.now().isoformat()
        }

        self.component_patterns.add(
            documents=[searchable_content],
            metadatas=[metadata],
            ids=[pattern_id]
        )

        logger.debug(f"📝 Stored component pattern: {pattern_id}")
        return pattern_id

    def store_selector_example(self, selector_data: Dict[str, Any], module_name: str) -> str:
        """
        Store real selector usage examples with success/failure rates

        Args:
            selector_data: {
                "selector_text": "input[name=\"customer_email\"]",
                "selector_type": "name_attribute",
                "target_element": "customer_email_input",
                "context": "PaymentLinks customer information section",
                "success_rate": 0.95,
                "failure_reasons": ["element not found in older versions"],
                "alternative_selectors": ["input[type=\"email\"]", ".customer-email-input"],
                "browser_compatibility": {"chrome": "excellent", "firefox": "good", "safari": "good"}
            }
        """
        selector_id = hashlib.md5(
            f"{module_name}_{selector_data.get('selector_text', '')}".encode()
        ).hexdigest()

        searchable_content = f"""
        Selector: {selector_data.get('selector_text', '')}
        Type: {selector_data.get('selector_type', '')}
        Target: {selector_data.get('target_element', '')}
        Context: {selector_data.get('context', '')}
        Module: {module_name}
        """

        metadata = {
            "module_name": module_name,
            "selector_text": selector_data.get("selector_text", ""),
            "selector_type": selector_data.get("selector_type", ""),
            "target_element": selector_data.get("target_element", ""),
            "context": selector_data.get("context", ""),
            "success_rate": selector_data.get("success_rate", 0.0),
            "failure_reasons": json.dumps(selector_data.get("failure_reasons", [])),
            "alternative_selectors": json.dumps(selector_data.get("alternative_selectors", [])),
            "browser_compatibility": json.dumps(selector_data.get("browser_compatibility", {})),
            "last_tested": selector_data.get("last_tested", datetime.now().isoformat()),
            "created_at": datetime.now().isoformat()
        }

        self.selector_examples.add(
            documents=[searchable_content],
            metadatas=[metadata],
            ids=[selector_id]
        )

        logger.debug(f"📝 Stored selector example: {selector_id}")
        return selector_id

    def find_similar_elements(self, query: str, module_name: Optional[str] = None, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Find similar JSX elements based on semantic search

        Args:
            query: Search query like "email input field" or "submit button"
            module_name: Optional module filter
            limit: Maximum results to return
        """
        where_filter = {}
        if module_name:
            where_filter["module_name"] = module_name

        results = self.jsx_elements.query(
            query_texts=[query],
            n_results=limit,
            where=where_filter if where_filter else None
        )

        return self._process_query_results(results)

    def find_selectors_for_field(self, field_name: str, module_name: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Find real selectors for a specific field across modules

        Args:
            field_name: Field name like "customer_email", "amount", etc.
            module_name: Optional module filter
        """
        # Search in JSX elements
        jsx_results = self.jsx_elements.query(
            query_texts=[f"field {field_name} input"],
            n_results=5,
            where={"field_name": field_name} if field_name else None
        )

        # Search in selector examples
        selector_results = self.selector_examples.query(
            query_texts=[f"{field_name} selector"],
            n_results=5,
            where={"module_name": module_name} if module_name else None
        )

        combined_results = []
        combined_results.extend(self._process_query_results(jsx_results))
        combined_results.extend(self._process_query_results(selector_results))

        # Sort by relevance and success rate
        combined_results.sort(key=lambda x: x.get("success_rate", 0.5), reverse=True)

        return combined_results

    def find_form_sections_by_type(self, section_type: str, module_name: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Find form sections by type (e.g., "advanced", "payment_methods", "customer_info")
        """
        where_filter = {}
        if module_name:
            where_filter["module_name"] = module_name

        results = self.form_sections.query(
            query_texts=[f"{section_type} section form"],
            n_results=10,
            where=where_filter if where_filter else None
        )

        return self._process_query_results(results)

    def find_component_patterns(self, pattern_type: str) -> List[Dict[str, Any]]:
        """
        Find reusable component patterns (e.g., "multi_field", "conditional_display")
        """
        results = self.component_patterns.query(
            query_texts=[f"{pattern_type} pattern component"],
            n_results=10,
            where={"pattern_type": pattern_type}
        )

        return self._process_query_results(results)

    def get_best_selectors_for_element(self, element_description: str, module_name: str) -> Dict[str, Any]:
        """
        Get best selector strategy for an element based on real examples

        Returns:
            {
                "primary_selector": "input[name=\"customer_email\"]",
                "fallback_selectors": ["input[type=\"email\"]", ".email-input"],
                "reliability_score": 0.95,
                "context_notes": "Works across all modules",
                "alternative_strategies": [...]
            }
        """
        # Find similar elements
        similar_elements = self.find_similar_elements(element_description, module_name, limit=5)

        if not similar_elements:
            return self._generate_fallback_selector_strategy(element_description)

        # Analyze selector patterns from real examples
        primary_selectors = []
        fallback_selectors = []
        reliability_scores = []

        for element in similar_elements:
            if element.get("primary_selector"):
                primary_selectors.append(element["primary_selector"])
                reliability_scores.append(float(element.get("selector_reliability", 0.5)))

            if element.get("fallback_selectors"):
                try:
                    fallbacks = json.loads(element["fallback_selectors"])
                    fallback_selectors.extend(fallbacks)
                except:
                    pass

        # Determine best strategy
        if primary_selectors:
            # Use most reliable primary selector
            best_index = reliability_scores.index(max(reliability_scores))
            primary_selector = primary_selectors[best_index]
            reliability_score = reliability_scores[best_index]
        else:
            primary_selector = self._infer_selector_from_description(element_description)
            reliability_score = 0.7  # Default for inferred selectors

        # Remove duplicates from fallbacks
        unique_fallbacks = list(set(fallback_selectors))

        return {
            "primary_selector": primary_selector,
            "fallback_selectors": unique_fallbacks[:5],  # Limit fallbacks
            "reliability_score": reliability_score,
            "context_notes": f"Based on {len(similar_elements)} real examples from {module_name}",
            "examples_found": len(similar_elements),
            "alternative_strategies": primary_selectors[1:4] if len(primary_selectors) > 1 else []
        }

    def analyze_module_selector_patterns(self, module_name: str) -> Dict[str, Any]:
        """
        Analyze selector patterns specific to a module
        """
        # Get all elements for the module
        module_elements = self.jsx_elements.query(
            query_texts=["form input button select"],
            n_results=100,
            where={"module_name": module_name}
        )

        # Analyze patterns
        selector_patterns = {
            "data_testid_usage": 0,
            "name_attribute_usage": 0,
            "class_attribute_usage": 0,
            "id_attribute_usage": 0,
            "most_reliable_patterns": [],
            "module_specific_conventions": []
        }

        elements = self._process_query_results(module_elements)

        for element in elements:
            if element.get("has_data_testid"):
                selector_patterns["data_testid_usage"] += 1
            if element.get("has_name_attr"):
                selector_patterns["name_attribute_usage"] += 1
            if element.get("has_class_attr"):
                selector_patterns["class_attribute_usage"] += 1
            if element.get("has_id_attr"):
                selector_patterns["id_attribute_usage"] += 1

        # Calculate percentages
        total_elements = len(elements)
        if total_elements > 0:
            for key in ["data_testid_usage", "name_attribute_usage", "class_attribute_usage", "id_attribute_usage"]:
                selector_patterns[key] = selector_patterns[key] / total_elements

        # Find most reliable patterns
        reliable_elements = [e for e in elements if float(e.get("selector_reliability", 0)) > 0.8]
        selector_patterns["most_reliable_patterns"] = [
            e.get("primary_selector", "") for e in reliable_elements[:10]
        ]

        logger.info(f"📊 Analyzed {total_elements} elements for {module_name}")
        return selector_patterns

    # Helper methods

    def _generate_element_id(self, element_data: Dict[str, Any], module_name: str, component_name: str) -> str:
        """Generate unique ID for JSX element"""
        tag = element_data.get("tag", "unknown")
        field_name = element_data.get("attributes", {}).get("name", "unnamed")
        jsx_hash = hashlib.md5(element_data.get("raw_jsx", "").encode()).hexdigest()[:8]
        return f"{module_name}_{component_name}_{tag}_{field_name}_{jsx_hash}"

    def _create_searchable_content(self, element_data: Dict[str, Any]) -> str:
        """Create searchable text content for element"""
        tag = element_data.get("tag", "")
        attributes = element_data.get("attributes", {})
        context = element_data.get("context", "")

        # Create rich searchable content
        content_parts = [
            f"Tag: {tag}",
            f"Type: {attributes.get('type', '')}",
            f"Name: {attributes.get('name', '')}",
            f"Placeholder: {attributes.get('placeholder', '')}",
            f"Class: {attributes.get('className', '')}",
            f"Context: {context}",
            f"JSX: {element_data.get('raw_jsx', '')}"
        ]

        return " ".join([part for part in content_parts if part.split(": ", 1)[1]])

    def _create_section_searchable_content(self, section_data: Dict[str, Any]) -> str:
        """Create searchable content for form section"""
        return f"""
        Section: {section_data.get('section_title', '')}
        Name: {section_data.get('section_name', '')}
        Fields: {' '.join([f.get('name', '') for f in section_data.get('fields', [])])}
        Type: {'collapsible' if section_data.get('collapsible') else 'static'} section
        Context: {section_data.get('conditional_logic', '')}
        JSX: {section_data.get('raw_jsx', '')}
        """

    def _determine_element_type(self, element_data: Dict[str, Any]) -> str:
        """Determine semantic element type"""
        tag = element_data.get("tag", "").lower()
        attributes = element_data.get("attributes", {})

        if tag == "input":
            input_type = attributes.get("type", "text").lower()
            return f"input_{input_type}"
        elif tag in ["select", "textarea", "button"]:
            return tag
        else:
            return "other"

    def _is_interactive_element(self, element_data: Dict[str, Any]) -> bool:
        """Check if element is interactive"""
        interactive_tags = ["input", "select", "textarea", "button", "a"]
        return element_data.get("tag", "").lower() in interactive_tags

    def _calculate_selector_reliability(self, selectors: Dict[str, Any]) -> float:
        """Calculate selector reliability score"""
        primary = selectors.get("primary", "")
        fallbacks = selectors.get("fallbacks", [])

        score = 0.5  # Base score

        # Bonus for specific attributes
        if "name=" in primary:
            score += 0.3
        if "data-testid=" in primary:
            score += 0.2
        if "id=" in primary:
            score += 0.1

        # Bonus for having fallbacks
        if fallbacks:
            score += min(len(fallbacks) * 0.05, 0.15)

        return min(score, 1.0)

    def _calculate_pattern_complexity(self, pattern_data: Dict[str, Any]) -> int:
        """Calculate pattern complexity score"""
        field_count = len(pattern_data.get("field_relationships", {}))
        has_logic = bool(pattern_data.get("conditional_logic"))
        jsx_length = len(pattern_data.get("raw_jsx", ""))

        complexity = field_count
        if has_logic:
            complexity += 2
        if jsx_length > 500:
            complexity += 1

        return complexity

    def _process_query_results(self, results) -> List[Dict[str, Any]]:
        """Process ChromaDB query results into usable format"""
        if not results or not results.get("metadatas"):
            return []

        processed = []
        for i, metadata in enumerate(results["metadatas"][0]):
            result = dict(metadata)
            if results.get("documents") and i < len(results["documents"][0]):
                result["document"] = results["documents"][0][i]
            if results.get("distances") and i < len(results["distances"][0]):
                result["similarity_score"] = 1 - results["distances"][0][i]  # Convert distance to similarity
            processed.append(result)

        return processed

    def _generate_fallback_selector_strategy(self, element_description: str) -> Dict[str, Any]:
        """Generate fallback selector strategy when no examples found"""
        # Basic inference from description
        if "email" in element_description.lower():
            primary = 'input[type="email"]'
            fallbacks = ['input[name*="email"]', '.email-input']
        elif "phone" in element_description.lower():
            primary = 'input[type="tel"]'
            fallbacks = ['input[name*="phone"]', '.phone-input']
        elif "submit" in element_description.lower():
            primary = 'button[type="submit"]'
            fallbacks = ['button:contains("Submit")', '.submit-btn']
        else:
            primary = 'input'
            fallbacks = ['input[type="text"]', '.form-control']

        return {
            "primary_selector": primary,
            "fallback_selectors": fallbacks,
            "reliability_score": 0.6,
            "context_notes": "Generated fallback strategy - no real examples found",
            "examples_found": 0,
            "alternative_strategies": []
        }

    def _infer_selector_from_description(self, description: str) -> str:
        """Infer selector from element description"""
        desc_lower = description.lower()

        if "email" in desc_lower:
            return 'input[name="email"], input[type="email"]'
        elif "phone" in desc_lower:
            return 'input[name="phone"], input[type="tel"]'
        elif "amount" in desc_lower:
            return 'input[name="amount"], input[type="number"]'
        elif "submit" in desc_lower:
            return 'button[type="submit"]'
        else:
            return 'input[type="text"]'


def main():
    """Test the Code Snippet Vector Store"""
    store = CodeSnippetVectorStore()

    # Example: Store PaymentLinks elements
    payment_email_element = {
        "tag": "input",
        "attributes": {
            "name": "customer_email",
            "type": "email",
            "placeholder": "Enter customer email",
            "className": "form-control required-field"
        },
        "raw_jsx": '<input name="customer_email" type="email" placeholder="Enter customer email" className="form-control required-field" />',
        "selectors": {
            "primary": 'input[name="customer_email"]',
            "fallbacks": ['input[type="email"]', '.required-field[placeholder*="email"]']
        },
        "context": "Customer information section in payment link creation form"
    }

    element_id = store.store_jsx_element(payment_email_element, "PaymentLinks", "CreatePaymentLinkModal")
    print(f"✅ Stored element: {element_id}")

    # Example: Find selectors for email field
    email_selectors = store.find_selectors_for_field("customer_email", "PaymentLinks")
    print(f"📊 Found {len(email_selectors)} selector examples for customer_email")

    # Example: Get best selector strategy
    best_strategy = store.get_best_selectors_for_element("email input field", "PaymentLinks")
    print(f"🎯 Best selector strategy: {best_strategy['primary_selector']}")
    print(f"🔄 Fallbacks: {best_strategy['fallback_selectors']}")
    print(f"📈 Reliability: {best_strategy['reliability_score']}")

    # Example: Analyze module patterns
    patterns = store.analyze_module_selector_patterns("PaymentLinks")
    print(f"📋 PaymentLinks selector patterns:")
    print(f"  - Name attribute usage: {patterns['name_attribute_usage']:.1%}")
    print(f"  - Data-testid usage: {patterns['data_testid_usage']:.1%}")
    print(f"  - Most reliable patterns: {len(patterns['most_reliable_patterns'])}")


if __name__ == "__main__":
    main()