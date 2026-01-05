#!/usr/bin/env python3
"""
Enhanced Vector DB Integration
Integrates Code Snippet Vector Store with the test generation pipeline
Provides module-specific selector extraction from real code
"""

import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

from code_snippet_vector_store import CodeSnippetVectorStore
from rescript_code_extractor import ReScriptCodeExtractor
from entity_fields_parser import EntityFieldsParser

logger = logging.getLogger(__name__)


class EnhancedVectorDBIntegration:
    """
    Enhanced integration that combines:
    1. Code Snippet Vector Store (real selectors from actual code)
    2. Entity Fields Parser (field definitions)
    3. ReScript Code Extractor (JSX element extraction)

    Provides module-specific, accurate selector strategies
    """

    def __init__(self, repo_path: str, vector_db_path: str = "./enhanced_chroma_db"):
        self.repo_path = Path(repo_path)
        self.vector_db_path = vector_db_path

        # Initialize components
        self.vector_store = CodeSnippetVectorStore(vector_db_path)
        self.code_extractor = ReScriptCodeExtractor(str(repo_path), self.vector_store)
        self.entity_parser = EntityFieldsParser()

        # Cache for processed modules
        self._module_cache = {}
        self._last_extraction_time = {}

        logger.info(f"🚀 Enhanced Vector DB Integration initialized for {repo_path}")

    def initialize_module_data(self, module_name: str, force_refresh: bool = False) -> Dict[str, Any]:
        """
        Initialize/refresh data for a specific module by extracting from real code

        Args:
            module_name: Module to initialize (e.g., "PaymentLinks", "Refunds")
            force_refresh: Force re-extraction even if data exists

        Returns:
            {
                "module_name": "PaymentLinks",
                "extraction_stats": {...},
                "field_definitions": {...},
                "selector_patterns": {...},
                "ready_for_testing": True
            }
        """
        logger.info(f"🔧 Initializing data for module: {module_name}")

        # Check if module needs extraction/refresh
        needs_extraction = (
            force_refresh or
            module_name not in self._module_cache or
            self._is_extraction_stale(module_name)
        )

        if needs_extraction:
            logger.info(f"📊 Extracting fresh data for {module_name}...")

            # Step 1: Extract JSX elements and selectors from actual code
            extraction_stats = self.code_extractor.extract_all_components(module_name)

            # Step 2: Parse entity fields for the module
            field_definitions = self._parse_module_entity_fields(module_name)

            # Step 3: Analyze selector patterns specific to this module
            selector_patterns = self.vector_store.analyze_module_selector_patterns(module_name)

            # Step 4: Cache the results
            module_data = {
                "module_name": module_name,
                "extraction_stats": extraction_stats,
                "field_definitions": field_definitions,
                "selector_patterns": selector_patterns,
                "extraction_timestamp": datetime.now().isoformat(),
                "ready_for_testing": True
            }

            self._module_cache[module_name] = module_data
            self._last_extraction_time[module_name] = datetime.now()

            logger.info(f"✅ Module data initialized for {module_name}")
            logger.info(f"📈 Stats: {extraction_stats['jsx_elements_extracted']} elements, {extraction_stats['form_sections_found']} sections")

        else:
            logger.info(f"📋 Using cached data for {module_name}")

        return self._module_cache[module_name]

    def get_accurate_selectors_for_field(self, field_name: str, module_name: str, field_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Get accurate selectors for a specific field based on real code analysis

        Args:
            field_name: Field name (e.g., "customer_email", "amount")
            module_name: Module context (e.g., "PaymentLinks")
            field_type: Optional field type hint

        Returns:
            {
                "primary_selector": "input[name=\"customer_email\"]",
                "fallback_selectors": ["input[type=\"email\"]", ".email-input"],
                "xpath_selector": "//input[@name=\"customer_email\"]",
                "reliability_score": 0.95,
                "real_examples_found": 3,
                "module_specific": True,
                "selector_strategy": "name_attribute",
                "context_notes": "Based on PaymentLinks CreateModal component"
            }
        """
        # Ensure module data is available
        self.initialize_module_data(module_name)

        # Search for real selectors from extracted code
        real_selectors = self.vector_store.find_selectors_for_field(field_name, module_name)

        if real_selectors:
            # Use real examples from actual code
            best_example = max(real_selectors, key=lambda x: float(x.get("selector_reliability", 0.5)))

            primary_selector = best_example.get("primary_selector", "")
            fallback_selectors = []

            try:
                fallback_selectors = eval(best_example.get("fallback_selectors", "[]"))
            except:
                pass

            return {
                "primary_selector": primary_selector,
                "fallback_selectors": fallback_selectors[:5],  # Limit fallbacks
                "xpath_selector": f'//input[@name="{field_name}"]',
                "reliability_score": float(best_example.get("selector_reliability", 0.8)),
                "real_examples_found": len(real_selectors),
                "module_specific": True,
                "selector_strategy": best_example.get("selector_type", "name_attribute"),
                "context_notes": f"Based on real code from {best_example.get('context', module_name)}",
                "source_file": best_example.get("file_path", ""),
                "source_component": best_example.get("component_name", "")
            }

        else:
            # Fallback: Generate selectors based on field definitions and module patterns
            return self._generate_fallback_selectors(field_name, module_name, field_type)

    def get_module_form_structure(self, module_name: str) -> Dict[str, Any]:
        """
        Get complete form structure for a module based on real code analysis

        Returns:
            {
                "sections": {
                    "basic": {
                        "title": "Customer Information",
                        "collapsible": False,
                        "fields": ["customer_email", "customer_phone"],
                        "toggle_selector": None
                    },
                    "advanced": {
                        "title": "Advanced Payment Options",
                        "collapsible": True,
                        "fields": ["order_id", "description", "gateway_id"],
                        "toggle_selector": "[data-button-text=\"Advance Options\"]"
                    }
                },
                "field_relationships": {...},
                "conditional_logic": {...}
            }
        """
        # Ensure module data is available
        self.initialize_module_data(module_name)

        # Get form sections from vector store
        form_sections = self.vector_store.find_form_sections_by_type("", module_name)

        form_structure = {
            "sections": {},
            "field_relationships": {},
            "conditional_logic": {},
            "total_fields": 0
        }

        # Process each section
        for section in form_sections:
            section_name = section.get("section_name", "unknown")

            try:
                field_names = eval(section.get("field_names", "[]"))
            except:
                field_names = []

            form_structure["sections"][section_name] = {
                "title": section.get("section_title", section_name),
                "collapsible": section.get("is_collapsible", False),
                "fields": field_names,
                "toggle_selector": section.get("toggle_selector", ""),
                "field_count": len(field_names),
                "conditional_logic": section.get("conditional_logic", "")
            }

            form_structure["total_fields"] += len(field_names)

        # If no sections found, create basic structure
        if not form_structure["sections"]:
            form_structure["sections"]["basic"] = {
                "title": f"{module_name} Information",
                "collapsible": False,
                "fields": ["customer_email", "amount", "status"],  # Common fields
                "toggle_selector": "",
                "field_count": 3,
                "conditional_logic": ""
            }

        # Add component patterns
        patterns = self.vector_store.find_component_patterns("multi_field")
        form_structure["component_patterns"] = [
            {
                "pattern_name": p.get("pattern_name", ""),
                "pattern_type": p.get("pattern_type", ""),
                "usage_context": p.get("usage_context", "")
            }
            for p in patterns[:5]  # Limit to 5 most relevant patterns
        ]

        logger.info(f"📋 Retrieved form structure for {module_name}: {len(form_structure['sections'])} sections, {form_structure['total_fields']} total fields")
        return form_structure

    def get_comprehensive_field_analysis(self, module_name: str) -> Dict[str, Any]:
        """
        Get comprehensive field analysis combining entity fields and real code

        Returns:
            {
                "field_definitions": {
                    "customer_email": {
                        "name": "customer_email",
                        "type": "email",
                        "required": False,
                        "validation": {...},
                        "selectors": {...},
                        "real_examples": 3,
                        "section": "basic"
                    }
                },
                "module_statistics": {...},
                "selector_reliability": {...}
            }
        """
        # Ensure module data is available
        module_data = self.initialize_module_data(module_name)

        field_definitions = module_data.get("field_definitions", {})
        comprehensive_analysis = {
            "field_definitions": {},
            "module_statistics": module_data.get("extraction_stats", {}),
            "selector_reliability": module_data.get("selector_patterns", {}),
            "total_fields_analyzed": 0
        }

        # Enhance each field definition with real selector data
        for field_name, field_def in field_definitions.items():
            enhanced_field = dict(field_def)

            # Get real selectors for this field
            selector_data = self.get_accurate_selectors_for_field(field_name, module_name)

            enhanced_field.update({
                "selectors": {
                    "primary": selector_data.get("primary_selector", ""),
                    "fallbacks": selector_data.get("fallback_selectors", []),
                    "xpath": selector_data.get("xpath_selector", ""),
                    "reliability_score": selector_data.get("reliability_score", 0.5)
                },
                "real_examples_found": selector_data.get("real_examples_found", 0),
                "selector_strategy": selector_data.get("selector_strategy", "inferred"),
                "context_notes": selector_data.get("context_notes", "")
            })

            comprehensive_analysis["field_definitions"][field_name] = enhanced_field
            comprehensive_analysis["total_fields_analyzed"] += 1

        logger.info(f"📊 Comprehensive field analysis for {module_name}: {comprehensive_analysis['total_fields_analyzed']} fields")
        return comprehensive_analysis

    def generate_module_test_scenarios(self, module_name: str, user_requirements: str) -> List[Dict[str, Any]]:
        """
        Generate test scenarios for a module using real code analysis

        Args:
            module_name: Module to generate tests for
            user_requirements: User's test requirements/summary

        Returns:
            List of enhanced test scenarios with real selectors
        """
        # Get comprehensive field analysis
        field_analysis = self.get_comprehensive_field_analysis(module_name)
        form_structure = self.get_module_form_structure(module_name)

        scenarios = []

        # 1. Complete workflow scenario
        scenarios.append(self._generate_complete_workflow_scenario(module_name, user_requirements, form_structure))

        # 2. Field-specific validation scenarios
        field_scenarios = self._generate_field_validation_scenarios(field_analysis["field_definitions"])
        scenarios.extend(field_scenarios)

        # 3. Section interaction scenarios
        section_scenarios = self._generate_section_interaction_scenarios(form_structure["sections"])
        scenarios.extend(section_scenarios)

        # 4. Component pattern scenarios
        if "component_patterns" in form_structure:
            pattern_scenarios = self._generate_pattern_testing_scenarios(form_structure["component_patterns"])
            scenarios.extend(pattern_scenarios)

        logger.info(f"🧪 Generated {len(scenarios)} test scenarios for {module_name}")
        return scenarios

    def get_module_selector_summary(self, module_name: str) -> Dict[str, Any]:
        """
        Get summary of selector strategies for a module

        Returns:
            {
                "primary_strategies": {"name_attribute": 65%, "data_testid": 20%, ...},
                "reliability_distribution": {...},
                "common_patterns": [...],
                "recommendations": [...]
            }
        """
        # Ensure module data is available
        module_data = self.initialize_module_data(module_name)
        selector_patterns = module_data.get("selector_patterns", {})

        summary = {
            "primary_strategies": {
                "name_attribute": selector_patterns.get("name_attribute_usage", 0) * 100,
                "data_testid": selector_patterns.get("data_testid_usage", 0) * 100,
                "class_attribute": selector_patterns.get("class_attribute_usage", 0) * 100,
                "id_attribute": selector_patterns.get("id_attribute_usage", 0) * 100
            },
            "most_reliable_selectors": selector_patterns.get("most_reliable_patterns", []),
            "total_elements_analyzed": module_data.get("extraction_stats", {}).get("jsx_elements_extracted", 0),
            "recommendations": []
        }

        # Generate recommendations
        if summary["primary_strategies"]["name_attribute"] > 60:
            summary["recommendations"].append("Use name attributes as primary selector strategy")

        if summary["primary_strategies"]["data_testid"] < 10:
            summary["recommendations"].append("Consider adding data-testid attributes for better test reliability")

        if summary["primary_strategies"]["class_attribute"] > 40:
            summary["recommendations"].append("Be cautious with class-based selectors - may be brittle")

        return summary

    # Helper methods

    def _parse_module_entity_fields(self, module_name: str) -> Dict[str, Any]:
        """Parse entity fields for specific module"""
        entity_file_path = self.repo_path / "src" / "entityFields" / f"{module_name}EntityFields.res"

        if entity_file_path.exists():
            fields = self.entity_parser.parse_entity_fields_file(str(entity_file_path))
            return {name: field.__dict__ for name, field in fields.items()}
        else:
            logger.warning(f"⚠️ Entity fields file not found for {module_name}: {entity_file_path}")
            return {}

    def _is_extraction_stale(self, module_name: str, max_age_hours: int = 24) -> bool:
        """Check if extraction data is stale"""
        if module_name not in self._last_extraction_time:
            return True

        last_extraction = self._last_extraction_time[module_name]
        age_hours = (datetime.now() - last_extraction).total_seconds() / 3600

        return age_hours > max_age_hours

    def _generate_fallback_selectors(self, field_name: str, module_name: str, field_type: Optional[str]) -> Dict[str, Any]:
        """Generate fallback selectors when no real examples exist"""
        primary_selector = f'input[name="{field_name}"]'
        fallback_selectors = []

        # Type-based fallbacks
        if field_type:
            fallback_selectors.append(f'input[type="{field_type}"]')

        # Pattern-based fallbacks
        if "email" in field_name.lower():
            fallback_selectors.extend(['input[type="email"]', 'input[name*="email"]'])
        elif "phone" in field_name.lower():
            fallback_selectors.extend(['input[type="tel"]', 'input[name*="phone"]'])
        elif "amount" in field_name.lower():
            fallback_selectors.extend(['input[type="number"]', 'input[name*="amount"]'])

        return {
            "primary_selector": primary_selector,
            "fallback_selectors": fallback_selectors,
            "xpath_selector": f'//input[@name="{field_name}"]',
            "reliability_score": 0.7,  # Default for generated selectors
            "real_examples_found": 0,
            "module_specific": False,
            "selector_strategy": "generated_fallback",
            "context_notes": f"Generated fallback for {field_name} in {module_name} (no real examples found)"
        }

    def _generate_complete_workflow_scenario(self, module_name: str, user_requirements: str, form_structure: Dict[str, Any]) -> Dict[str, Any]:
        """Generate complete workflow scenario"""
        return {
            "scenario_id": f"{module_name.lower()}_complete_workflow",
            "category": "complete_workflow",
            "priority": "high",
            "description": f"Complete {module_name} workflow based on user requirements",
            "user_requirements": user_requirements,
            "steps": self._generate_workflow_steps(module_name, form_structure),
            "sections_involved": list(form_structure.get("sections", {}).keys()),
            "estimated_duration": 300
        }

    def _generate_workflow_steps(self, module_name: str, form_structure: Dict[str, Any]) -> List[str]:
        """Generate workflow steps based on form structure"""
        steps = [
            f"Navigate to {module_name} section",
            f"Open {module_name} creation form/modal"
        ]

        sections = form_structure.get("sections", {})

        for section_name, section_info in sections.items():
            if section_info.get("collapsible"):
                steps.append(f"Expand {section_info.get('title', section_name)} section")

            for field in section_info.get("fields", []):
                steps.append(f"Fill {field} field")

        steps.extend([
            f"Submit {module_name} form",
            "Verify success confirmation",
            f"Verify {module_name} appears in listing"
        ])

        return steps

    def _generate_field_validation_scenarios(self, field_definitions: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate field validation scenarios"""
        scenarios = []

        for field_name, field_def in field_definitions.items():
            if field_def.get("required"):
                scenarios.append({
                    "scenario_id": f"{field_name}_required_validation",
                    "category": "field_validation",
                    "priority": "high",
                    "description": f"Test {field_name} required validation",
                    "field_name": field_name,
                    "validation_type": "required",
                    "selectors": field_def.get("selectors", {}),
                    "estimated_duration": 60
                })

        return scenarios

    def _generate_section_interaction_scenarios(self, sections: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate section interaction scenarios"""
        scenarios = []

        collapsible_sections = [name for name, info in sections.items() if info.get("collapsible")]

        if collapsible_sections:
            scenarios.append({
                "scenario_id": "section_expand_collapse_interactions",
                "category": "ui_interaction",
                "priority": "medium",
                "description": "Test collapsible section expand/collapse functionality",
                "sections": collapsible_sections,
                "estimated_duration": 120
            })

        return scenarios

    def _generate_pattern_testing_scenarios(self, patterns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate component pattern testing scenarios"""
        scenarios = []

        for pattern in patterns:
            if pattern.get("pattern_type") == "multi_field":
                scenarios.append({
                    "scenario_id": f"{pattern.get('pattern_name', 'unknown')}_pattern_test",
                    "category": "component_pattern",
                    "priority": "medium",
                    "description": f"Test {pattern.get('pattern_name', '')} component pattern",
                    "pattern_info": pattern,
                    "estimated_duration": 90
                })

        return scenarios


def main():
    """Test the Enhanced Vector DB Integration"""
    repo_path = "/Users/abhishek.kumar.004/Desktop/Rscript_Euler_Dashboard/rescript-euler-dashboard"
    integration = EnhancedVectorDBIntegration(repo_path)

    # Initialize PaymentLinks module
    module_data = integration.initialize_module_data("PaymentLinks")
    print(f"✅ Initialized PaymentLinks module")
    print(f"📊 Statistics: {module_data['extraction_stats']['jsx_elements_extracted']} elements extracted")

    # Get accurate selectors for customer_email
    selectors = integration.get_accurate_selectors_for_field("customer_email", "PaymentLinks")
    print(f"\n🎯 Selectors for customer_email:")
    print(f"  Primary: {selectors['primary_selector']}")
    print(f"  Fallbacks: {selectors['fallback_selectors']}")
    print(f"  Reliability: {selectors['reliability_score']}")
    print(f"  Real examples: {selectors['real_examples_found']}")

    # Get form structure
    form_structure = integration.get_module_form_structure("PaymentLinks")
    print(f"\n📋 Form structure: {len(form_structure['sections'])} sections")
    for section_name, section_info in form_structure['sections'].items():
        print(f"  - {section_name}: {section_info['field_count']} fields, collapsible: {section_info['collapsible']}")

    # Generate test scenarios
    scenarios = integration.generate_module_test_scenarios("PaymentLinks", "Create payment link with customer information")
    print(f"\n🧪 Generated {len(scenarios)} test scenarios")
    for scenario in scenarios[:3]:  # Show first 3
        print(f"  - {scenario['scenario_id']}: {scenario['description']}")


if __name__ == "__main__":
    main()