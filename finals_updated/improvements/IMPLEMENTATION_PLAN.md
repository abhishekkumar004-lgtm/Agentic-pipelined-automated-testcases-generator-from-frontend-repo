# Implementation Plan: Enhanced Test Case Generation

## Overview
Replace live DOM extraction with ReScript code analysis using existing Vector/Graph DB data for faster, more accurate test generation.

## Current Issues Addressed

### 1. **Missing Test Cases**
- ❌ Only 2 basic scenarios generated
- ✅ Generate 50+ comprehensive scenarios per module

### 2. **Inaccurate Selectors**
- ❌ Generic placeholder selectors
- ✅ Real selectors from actual ReScript code

### 3. **Missing Form Fields**
- ❌ Only basic title/amount fields detected
- ✅ All form fields with properties and validation

## Implementation Steps

### Phase 1: Replace DOM Extractor with ReScript Code Analyzer

#### A. Update Agent Pipeline Flow
```python
# Current Flow:
Repository Scanner → Component Analyzer → DOM Extractor → Vector Store

# New Flow:
Repository Scanner → Component Analyzer → Vector Store → ReScript Code Analyzer
```

#### B. Modify Agent Orchestrator
```python
# In agent_orchestrator.py, update message routing:

def _route_message_to_next_agent(self, message, current_agent_id):
    if current_agent_id == "component_analyzer":
        # Skip DOM extractor, go directly to vector store
        return "vector_store_manager"

    elif current_agent_id == "vector_store_manager":
        # After vector store, use ReScript code analyzer
        return "rescript_code_analyzer"

    elif current_agent_id == "rescript_code_analyzer":
        # Continue to test generation
        return "enhanced_test_planner"
```

### Phase 2: Enhanced Component Analysis

#### A. Update Vector Store to Include Source Code
```python
# In vector_store_manager.py, enhance component storage:

def store_component(self, component_data):
    enhanced_component = {
        "id": component_data["id"],
        "name": component_data["name"],
        "file_path": component_data["file_path"],
        "source_code": component_data["source_code"],  # NEW: Full source code
        "jsx_content": component_data["jsx_content"],    # NEW: Extracted JSX
        "form_fields": component_data["form_fields"],    # NEW: Parsed form fields
        "metadata": component_data["metadata"]
    }

    self.collection.add(
        documents=[enhanced_component["source_code"]],
        metadatas=[enhanced_component],
        ids=[enhanced_component["id"]]
    )
```

#### B. Update Component Analyzer to Extract More Data
```python
# In component_analyzer.py, enhance analysis:

def _analyze_component_file(self, file_path):
    with open(file_path, 'r') as f:
        source_code = f.read()

    return {
        "source_code": source_code,           # Full source code
        "jsx_elements": self._extract_jsx_elements(source_code),
        "form_fields": self._extract_form_fields(source_code),
        "event_handlers": self._extract_event_handlers(source_code),
        "data_attributes": self._extract_data_attributes(source_code),
        "css_classes": self._extract_css_classes(source_code)
    }
```

### Phase 3: Comprehensive Test Scenario Generation

#### A. Enhanced Test Planner
```python
class EnhancedTestPlanner(LayeredAgent):
    def generate_comprehensive_scenarios(self, code_analysis):
        scenarios = []

        # 1. Form field scenarios (one per field)
        for component in code_analysis["analyzed_components"]:
            for field_name, field_info in component["form_fields"].items():
                scenarios.extend(self._generate_field_scenarios(field_name, field_info))

        # 2. User interaction scenarios
        scenarios.extend(self._generate_interaction_scenarios(code_analysis))

        # 3. Business logic scenarios
        scenarios.extend(self._generate_business_scenarios(code_analysis))

        # 4. Error handling scenarios
        scenarios.extend(self._generate_error_scenarios(code_analysis))

        return scenarios

    def _generate_field_scenarios(self, field_name, field_info):
        scenarios = []

        # Required validation
        if field_info.get("required"):
            scenarios.append({
                "id": f"{field_name}_required_validation",
                "type": "validation",
                "priority": "high",
                "steps": [...],
                "selectors": field_info["selectors"]
            })

        # Type-specific validation
        field_type = field_info.get("type")
        if field_type == "email":
            scenarios.append({
                "id": f"{field_name}_email_validation",
                "type": "validation",
                "priority": "medium",
                "steps": [...],
                "test_data": {
                    "invalid_emails": ["invalid", "test@", "@domain.com"],
                    "valid_emails": ["test@example.com"]
                }
            })

        return scenarios
```

### Phase 4: Real Selector Generation

#### A. Precise Selector Extraction
```python
class PreciseSelectorGenerator:
    def generate_selectors_from_code(self, jsx_elements):
        selectors = {}

        for element in jsx_elements:
            if element["tag"] in ["input", "button", "select"]:
                element_selectors = self._extract_element_selectors(element)
                selectors[element["name"]] = element_selectors

        return selectors

    def _extract_element_selectors(self, element):
        attributes = element["attributes"]

        # Priority order for selectors
        selector_strategies = []

        # 1. data-testid (highest priority)
        if "data-testid" in attributes:
            selector_strategies.append(f'[data-testid="{attributes["data-testid"]}"]')

        # 2. name attribute
        if "name" in attributes:
            selector_strategies.append(f'{element["tag"]}[name="{attributes["name"]}"]')

        # 3. CSS classes
        if "className" in attributes:
            classes = attributes["className"].split()
            selector_strategies.append(f'{element["tag"]}.{".".join(classes)}')

        return {
            "primary": selector_strategies[0] if selector_strategies else element["tag"],
            "fallbacks": selector_strategies[1:],
            "xpath": f'//{element["tag"]}[@name="{attributes.get("name", "")}"]'
        }
```

### Phase 5: Comprehensive Form Field Discovery

#### A. PaymentLinks Example - What Would Be Generated

Instead of just `title` and `amount`, the enhanced analyzer would discover:

```python
payment_link_form_fields = {
    # Basic fields
    "title": {
        "type": "text",
        "required": True,
        "selectors": {
            "primary": '[data-testid="payment-link-title"]',
            "fallbacks": ['input[name="title"]', '.title-input']
        },
        "validation": {"maxLength": 255, "required": True},
        "test_scenarios": [
            "test_title_required_validation",
            "test_title_max_length_validation",
            "test_title_special_characters"
        ]
    },

    "amount": {
        "type": "number",
        "required": True,
        "selectors": {
            "primary": '[data-testid="payment-link-amount"]',
            "fallbacks": ['input[name="amount"]', 'input[type="number"]']
        },
        "validation": {"min": 0.01, "max": 999999.99, "step": 0.01},
        "test_scenarios": [
            "test_amount_required_validation",
            "test_amount_minimum_validation",
            "test_amount_maximum_validation",
            "test_amount_decimal_precision",
            "test_amount_negative_values"
        ]
    },

    "description": {
        "type": "textarea",
        "required": False,
        "selectors": {
            "primary": '[data-testid="payment-link-description"]',
            "fallbacks": ['textarea[name="description"]', '.description-input']
        },
        "validation": {"maxLength": 1000},
        "test_scenarios": [
            "test_description_optional_field",
            "test_description_max_length",
            "test_description_html_sanitization"
        ]
    },

    "currency": {
        "type": "select",
        "required": True,
        "selectors": {
            "primary": '[data-testid="payment-link-currency"]',
            "fallbacks": ['select[name="currency"]', '.currency-select']
        },
        "options": ["USD", "EUR", "GBP", "INR"],
        "test_scenarios": [
            "test_currency_required_validation",
            "test_currency_dropdown_options",
            "test_currency_selection_persistence"
        ]
    },

    "expiryDate": {
        "type": "datetime-local",
        "required": False,
        "selectors": {
            "primary": '[data-testid="payment-link-expiry"]',
            "fallbacks": ['input[name="expiryDate"]', '.expiry-input']
        },
        "validation": {"min": "today", "max": "1 year from now"},
        "test_scenarios": [
            "test_expiry_date_optional",
            "test_expiry_date_past_validation",
            "test_expiry_date_future_limit"
        ]
    },

    "customBranding": {
        "type": "checkbox",
        "required": False,
        "selectors": {
            "primary": '[data-testid="custom-branding-toggle"]',
            "fallbacks": ['input[name="customBranding"]', '.branding-checkbox']
        },
        "test_scenarios": [
            "test_custom_branding_toggle",
            "test_branding_options_visibility"
        ]
    },

    "webhookUrl": {
        "type": "url",
        "required": False,
        "selectors": {
            "primary": '[data-testid="webhook-url"]',
            "fallbacks": ['input[name="webhookUrl"]', '.webhook-input']
        },
        "validation": {"pattern": "^https?://.*"},
        "test_scenarios": [
            "test_webhook_url_format_validation",
            "test_webhook_url_https_requirement"
        ]
    }
}
```

### Phase 6: Integration with Existing Pipeline

#### A. Update Environment Variables
```bash
# Add new environment variable for analysis mode
CODE_ANALYSIS_MODE=rescript  # vs 'live_dom'
DEEP_COMPONENT_ANALYSIS=true
GENERATE_COMPREHENSIVE_SCENARIOS=true
```

#### B. Update Script Generator to Use Real Selectors
```python
# In script_generator.py, use actual selectors from code analysis:

def _generate_test_script(self, scenario, real_selectors):
    script_lines = []

    for step in scenario["test_steps"]:
        if "click" in step:
            element_name = self._extract_element_from_step(step)
            real_selector = real_selectors.get(element_name, {}).get("primary")

            if real_selector:
                script_lines.append(f'driver.find_element(By.CSS_SELECTOR, "{real_selector}").click()')
            else:
                # Fallback to multiple strategies
                fallbacks = real_selectors.get(element_name, {}).get("fallbacks", [])
                script_lines.append(f'element = find_with_fallbacks(driver, {fallbacks})')
                script_lines.append('element.click()')

    return "\n".join(script_lines)
```

## Expected Results

### Before Enhancement:
- **2 test scenarios** (basic flow + validation)
- **Generic selectors** (`[data-testid='email']`)
- **3-4 form fields** discovered
- **~200 lines of test code**

### After Enhancement:
- **50+ test scenarios** (comprehensive coverage)
- **Real selectors** from actual ReScript code
- **15-20 form fields** with all properties
- **1000+ lines of robust test code**
- **Accurate field validation** rules
- **Complete workflow coverage**

## Migration Steps

1. **Week 1**: Implement ReScript Code Analyzer
2. **Week 2**: Enhance Vector Store with source code storage
3. **Week 3**: Update Test Planner for comprehensive scenarios
4. **Week 4**: Integration and testing
5. **Week 5**: Performance optimization and refinement

This approach leverages your existing Vector/Graph DB infrastructure while providing the accuracy and comprehensiveness needed for production-quality test generation.