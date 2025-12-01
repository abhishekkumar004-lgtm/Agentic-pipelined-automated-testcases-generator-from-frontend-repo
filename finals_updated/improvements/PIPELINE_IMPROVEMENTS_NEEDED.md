# Pipeline Improvements Needed for Better Test Generation

## Issues Identified

### 1. **Missing Test Cases**
Current pipeline generated only basic scenarios, but missed:

#### Payment Link Creation Scenarios:
- ❌ Currency selection testing
- ❌ Expiry date/time options
- ❌ Custom branding options
- ❌ Payment method restrictions
- ❌ Customer information collection
- ❌ Redirect URL configuration
- ❌ Webhook URL setup
- ❌ Multi-step payment links
- ❌ Recurring payment links
- ❌ Discount/coupon handling

#### Table/List Management:
- ❌ Search/filter functionality in payment links table
- ❌ Sorting by different columns
- ❌ Pagination testing
- ❌ Bulk operations (delete, disable)
- ❌ Export functionality
- ❌ Status change operations (active/inactive)

#### Payment Link Actions:
- ❌ Edit existing payment links
- ❌ Duplicate payment links
- ❌ Share payment links (copy, email, social)
- ❌ QR code generation
- ❌ Analytics/statistics view
- ❌ Payment history for each link

### 2. **Inaccurate Selectors**
Current selectors are generic patterns, not based on actual codebase analysis:

#### Current (Generic):
```python
"input[name='email']"              # Assumes standard naming
"button:contains('Create')"        # Assumes English text
".payment-links-container"         # Assumes CSS class naming
```

#### Should Be (Based on Real Analysis):
```python
# From actual ReScript component analysis
"input[data-testid='merchant-email-input']"     # Real test IDs
"button[data-cy='create-payment-link-btn']"      # Cypress test attributes
".PaymentLinksScreen_container__abc123"         # CSS modules hash
```

## Root Cause Analysis

### 1. **Repository Scanner Agent Limitations**
**Current Issues:**
- Not actually analyzing the real repository
- Using simulated/mock component analysis
- Missing deep component structure analysis

**Needed Improvements:**
- Real .res/.tsx file parsing
- Component prop extraction
- CSS class mapping
- Test ID discovery

### 2. **DOM Extractor Agent Gaps**
**Current Issues:**
- Not rendering actual pages
- Using placeholder selectors
- Missing dynamic content analysis

**Needed Improvements:**
- Real browser automation for DOM extraction
- Dynamic content discovery
- Form field enumeration
- Modal/popup structure analysis

### 3. **Test Planner Agent Insufficient Scope**
**Current Issues:**
- Limited scenario generation
- Missing edge cases
- No user workflow analysis

**Needed Improvements:**
- Comprehensive user story mapping
- Business logic test scenarios
- Integration test planning
- Error scenario planning

## Proposed Improvements

### 1. **Enhanced Repository Analysis**

#### A. Real Component File Analysis
```python
class EnhancedRepositoryScanner:
    def analyze_rescript_component(self, file_path):
        """Parse actual .res files for real component structure"""
        return {
            "component_name": "PaymentLinksScreen",
            "real_props": ["paymentLinks", "onCreateClick", "filters", "pagination"],
            "jsx_elements": self._extract_jsx_elements(file_path),
            "css_classes": self._extract_css_classes(file_path),
            "test_ids": self._extract_test_ids(file_path),
            "event_handlers": self._extract_event_handlers(file_path)
        }

    def _extract_test_ids(self, file_path):
        """Extract actual data-testid attributes from components"""
        # Parse file for patterns like: data-testid="payment-link-title-input"
        pass
```

#### B. Form Field Discovery
```python
def discover_payment_link_form_fields(self):
    """Discover all form fields in CreatePaymentLinkModal.res"""
    return {
        "required_fields": ["title", "amount", "currency"],
        "optional_fields": [
            "description", "expiryDate", "customBranding",
            "paymentMethods", "customerInfo", "redirectUrl",
            "webhookUrl", "allowPartialPayments"
        ],
        "field_types": {
            "title": "text",
            "amount": "number",
            "currency": "select",
            "expiryDate": "datetime-local",
            "description": "textarea",
            "customBranding": "file_upload",
            "paymentMethods": "checkbox_group",
            "customerInfo": "checkbox",
            "redirectUrl": "url",
            "webhookUrl": "url"
        },
        "validation_rules": {
            "title": {"required": True, "maxLength": 255},
            "amount": {"required": True, "min": 0.01, "max": 999999.99},
            "currency": {"required": True, "options": ["USD", "EUR", "GBP", "INR"]}
        }
    }
```

### 2. **Real DOM Extraction**

#### A. Browser-Based Analysis
```python
class RealDOMExtractor:
    def extract_from_live_page(self, url):
        """Extract selectors from actual rendered page"""
        driver = webdriver.Chrome()
        driver.get(url)

        # Wait for page to load completely
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        return {
            "form_fields": self._discover_form_fields(driver),
            "buttons": self._discover_buttons(driver),
            "tables": self._discover_tables(driver),
            "modals": self._discover_modals(driver)
        }

    def _discover_form_fields(self, driver):
        """Discover all actual form fields with their real selectors"""
        fields = {}
        inputs = driver.find_elements(By.TAG_NAME, "input")

        for input_elem in inputs:
            name = input_elem.get_attribute("name")
            test_id = input_elem.get_attribute("data-testid")
            css_class = input_elem.get_attribute("class")

            if name:
                fields[name] = {
                    "primary_selector": f"input[name='{name}']",
                    "test_id_selector": f"[data-testid='{test_id}']" if test_id else None,
                    "class_selector": f".{css_class.replace(' ', '.')}" if css_class else None,
                    "type": input_elem.get_attribute("type"),
                    "required": input_elem.get_attribute("required") is not None
                }

        return fields
```

### 3. **Enhanced Test Scenario Generation**

#### A. Comprehensive Scenario Mapping
```python
class EnhancedTestPlanner:
    def generate_comprehensive_scenarios(self, component_analysis):
        """Generate comprehensive test scenarios based on real component analysis"""

        scenarios = []

        # 1. Field-by-field testing
        for field_name, field_info in component_analysis["form_fields"].items():
            scenarios.extend(self._generate_field_scenarios(field_name, field_info))

        # 2. User journey scenarios
        scenarios.extend(self._generate_user_journey_scenarios())

        # 3. Business logic scenarios
        scenarios.extend(self._generate_business_logic_scenarios())

        # 4. Integration scenarios
        scenarios.extend(self._generate_integration_scenarios())

        return scenarios

    def _generate_field_scenarios(self, field_name, field_info):
        """Generate scenarios for each form field"""
        scenarios = []

        if field_info["type"] == "select":
            scenarios.append({
                "id": f"test_{field_name}_dropdown_options",
                "description": f"Test all {field_name} dropdown options",
                "steps": [
                    "Open create payment link modal",
                    f"Click {field_name} dropdown",
                    "Verify all expected options are present",
                    "Select each option and verify selection",
                    "Verify form accepts all valid options"
                ]
            })

        if field_info.get("required"):
            scenarios.append({
                "id": f"test_{field_name}_required_validation",
                "description": f"Test {field_name} required field validation",
                "steps": [
                    "Open create payment link modal",
                    "Fill all fields except " + field_name,
                    "Attempt to submit form",
                    "Verify validation error for " + field_name,
                    "Fill " + field_name + " and verify error disappears"
                ]
            })

        return scenarios
```

### 4. **Database Improvements for Better Storage**

#### A. Enhanced Component Storage
```sql
-- Enhanced component_metadata table
CREATE TABLE component_metadata (
    id SERIAL PRIMARY KEY,
    component_name VARCHAR(255),
    file_path TEXT,
    props JSONB,                    -- All component props
    form_fields JSONB,             -- Form field definitions
    test_ids JSONB,                -- All data-testid attributes
    css_classes JSONB,             -- CSS class mappings
    event_handlers JSONB,          -- Event handler mappings
    validation_rules JSONB,        -- Field validation rules
    created_at TIMESTAMP DEFAULT NOW()
);

-- Form field details table
CREATE TABLE form_field_details (
    id SERIAL PRIMARY KEY,
    component_id INTEGER REFERENCES component_metadata(id),
    field_name VARCHAR(255),
    field_type VARCHAR(100),
    is_required BOOLEAN,
    validation_rules JSONB,
    selector_strategies JSONB,     -- Multiple selector options
    default_value TEXT,
    options JSONB,                 -- For select/radio fields
    created_at TIMESTAMP DEFAULT NOW()
);

-- Test scenario comprehensive table
CREATE TABLE test_scenarios_comprehensive (
    id SERIAL PRIMARY KEY,
    scenario_id VARCHAR(255) UNIQUE,
    category VARCHAR(100),         -- field_validation, user_journey, business_logic
    priority INTEGER,
    description TEXT,
    preconditions JSONB,
    test_steps JSONB,
    expected_results JSONB,
    test_data JSONB,
    selectors_used JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Selector reliability tracking
CREATE TABLE selector_reliability (
    id SERIAL PRIMARY KEY,
    selector TEXT,
    element_type VARCHAR(100),
    success_rate DECIMAL(5,2),
    last_tested TIMESTAMP,
    failure_reasons JSONB,
    alternative_selectors JSONB
);
```

#### B. Real Selector Discovery and Storage
```python
class SelectorIntelligence:
    def discover_and_validate_selectors(self, component_analysis):
        """Discover real selectors and validate their reliability"""

        selectors = {}

        for element_type, elements in component_analysis.items():
            for element in elements:
                # Discover multiple selector strategies
                strategies = [
                    self._get_test_id_selector(element),
                    self._get_name_selector(element),
                    self._get_class_selector(element),
                    self._get_aria_selector(element),
                    self._get_xpath_selector(element)
                ]

                # Test each selector for reliability
                reliable_selectors = []
                for strategy in strategies:
                    if strategy and self._test_selector_reliability(strategy):
                        reliable_selectors.append(strategy)

                selectors[element["name"]] = {
                    "primary": reliable_selectors[0] if reliable_selectors else None,
                    "fallbacks": reliable_selectors[1:],
                    "reliability_score": self._calculate_reliability_score(reliable_selectors)
                }

        return selectors
```

## Implementation Plan

### Phase 1: Real Repository Analysis
1. **Implement actual .res/.tsx file parsing**
2. **Extract real component structures, props, and classes**
3. **Discover all form fields and their properties**
4. **Map CSS classes and test IDs**

### Phase 2: Live DOM Extraction
1. **Set up browser automation for DOM extraction**
2. **Discover real selectors from rendered pages**
3. **Test selector reliability and create fallbacks**
4. **Map dynamic content and modals**

### Phase 3: Comprehensive Test Scenario Generation
1. **Generate field-by-field test scenarios**
2. **Create user journey scenarios**
3. **Add business logic test cases**
4. **Include integration and error scenarios**

### Phase 4: Enhanced Database Schema
1. **Implement comprehensive component storage**
2. **Add form field details tracking**
3. **Create selector reliability tracking**
4. **Store test scenario relationships**

### Phase 5: Improved Script Generation
1. **Generate tests for all discovered fields**
2. **Include comprehensive validation scenarios**
3. **Add table/list management tests**
4. **Create integration test scenarios**

This would result in:
- **50+ comprehensive test scenarios** instead of just 2
- **Real selectors** extracted from actual codebase
- **All form fields covered** including optional ones
- **Robust selector strategies** with reliability tracking
- **Complete business workflow coverage**