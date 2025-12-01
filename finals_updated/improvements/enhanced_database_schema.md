# Enhanced Database Schema for ReScript Code Analysis

## Overview

This document outlines the enhanced database schema for storing ReScript component analysis, precise selectors, and comprehensive test scenarios using Vector DB, Graph DB, and PostgreSQL.

## 1. ChromaDB Vector Store Schema (Enhanced)

### Collection: `rescript_components`
```python
{
    "id": "PaymentLinksScreen_abc123",
    "document": "Full ReScript source code content",  # For semantic search
    "metadata": {
        "component_name": "PaymentLinksScreen",
        "file_path": "src/screens/PaymentLinks/PaymentLinksScreen.res",
        "module_category": "PaymentLinks",
        "last_modified": "2024-01-26T10:30:00Z",
        "file_size_bytes": 4567,
        "lines_of_code": 156,

        # NEW: Enhanced component metadata
        "component_type": "screen|modal|component|utility",
        "has_form_fields": True,
        "has_state_management": True,
        "has_api_calls": True,
        "complexity_score": 8.5,

        # Component structure
        "jsx_elements_count": 23,
        "form_fields_count": 7,
        "event_handlers_count": 12,
        "state_hooks_count": 4,
        "props_count": 6
    }
}
```

### Collection: `jsx_elements`
```python
{
    "id": "PaymentLinksScreen_input_title_xyz789",
    "document": "input element with title field attributes and validation",
    "metadata": {
        "component_id": "PaymentLinksScreen_abc123",
        "component_name": "PaymentLinksScreen",
        "element_tag": "input",
        "element_type": "form_field",

        # Element attributes
        "name": "title",
        "type": "text",
        "required": True,
        "data_testid": "payment-link-title-input",
        "css_classes": ["form-control", "required-field"],
        "placeholder": "Enter payment link title",

        # Selectors (primary and fallbacks)
        "primary_selector": "[data-testid='payment-link-title-input']",
        "fallback_selectors": [
            "input[name='title']",
            "input[placeholder='Enter payment link title']",
            ".form-control.required-field"
        ],
        "xpath_selector": "//input[@name='title']",

        # Validation rules
        "validation_rules": {
            "required": True,
            "maxLength": 255,
            "pattern": null,
            "custom_validation": "validateTitle"
        },

        # Test generation hints
        "test_scenarios": [
            "test_title_required_validation",
            "test_title_max_length",
            "test_title_special_characters"
        ]
    }
}
```

### Collection: `form_fields_comprehensive`
```python
{
    "id": "PaymentLinksScreen_form_complete_def456",
    "document": "Complete form structure with all fields and validation rules",
    "metadata": {
        "component_id": "PaymentLinksScreen_abc123",
        "form_name": "CreatePaymentLinkForm",
        "form_action": "/api/payment-links",
        "form_method": "POST",

        "total_fields": 7,
        "required_fields": ["title", "amount", "currency"],
        "optional_fields": ["description", "expiryDate", "webhookUrl", "customBranding"],

        # Field details
        "fields": {
            "title": {
                "type": "text",
                "required": True,
                "selectors": {
                    "primary": "[data-testid='payment-link-title-input']",
                    "fallbacks": ["input[name='title']", ".title-input"]
                },
                "validation": {"required": True, "maxLength": 255},
                "test_priority": "high"
            },
            "amount": {
                "type": "number",
                "required": True,
                "selectors": {
                    "primary": "[data-testid='payment-link-amount-input']",
                    "fallbacks": ["input[name='amount']", "input[type='number']"]
                },
                "validation": {"required": True, "min": 0.01, "max": 999999.99, "step": 0.01},
                "test_priority": "high"
            },
            "currency": {
                "type": "select",
                "required": True,
                "selectors": {
                    "primary": "[data-testid='currency-dropdown']",
                    "fallbacks": ["select[name='currency']", ".currency-select"]
                },
                "options": ["USD", "EUR", "GBP", "INR", "JPY"],
                "default_value": "USD",
                "test_priority": "high"
            },
            "description": {
                "type": "textarea",
                "required": False,
                "selectors": {
                    "primary": "[data-testid='payment-link-description']",
                    "fallbacks": ["textarea[name='description']", ".description-input"]
                },
                "validation": {"maxLength": 1000},
                "test_priority": "medium"
            }
        }
    }
}
```

## 2. Neo4j Graph Database Schema (Enhanced)

### Nodes

#### Component Node
```cypher
CREATE (c:Component {
    id: "PaymentLinksScreen_abc123",
    name: "PaymentLinksScreen",
    file_path: "src/screens/PaymentLinks/PaymentLinksScreen.res",
    module: "PaymentLinks",
    component_type: "screen",
    has_forms: true,
    complexity_score: 8.5,
    created_at: datetime(),
    last_modified: datetime()
})
```

#### FormField Node
```cypher
CREATE (f:FormField {
    id: "title_field_789",
    name: "title",
    type: "text",
    required: true,
    data_testid: "payment-link-title-input",
    primary_selector: "[data-testid='payment-link-title-input']",
    validation_rules: '{"required": true, "maxLength": 255}',
    test_priority: "high"
})
```

#### TestScenario Node
```cypher
CREATE (t:TestScenario {
    id: "title_required_validation_001",
    scenario_type: "field_validation",
    category: "form_validation",
    priority: "high",
    description: "Test title field required validation",
    test_steps: '["Open form", "Leave title empty", "Fill other fields", "Submit", "Verify error"]',
    estimated_duration: 30
})
```

#### Selector Node
```cypher
CREATE (s:Selector {
    id: "title_selector_primary_001",
    selector_text: "[data-testid='payment-link-title-input']",
    selector_type: "data_testid",
    priority: 1,
    reliability_score: 0.95,
    element_type: "input",
    last_tested: datetime()
})
```

### Relationships

```cypher
// Component contains form fields
(c:Component)-[:CONTAINS_FIELD]->(f:FormField)

// Form field has selectors
(f:FormField)-[:HAS_SELECTOR]->(s:Selector)

// Form field generates test scenarios
(f:FormField)-[:GENERATES_TEST]->(t:TestScenario)

// Component imports other components
(c1:Component)-[:IMPORTS]->(c2:Component)

// Component renders other components
(c1:Component)-[:RENDERS]->(c2:Component)

// Test scenarios use selectors
(t:TestScenario)-[:USES_SELECTOR]->(s:Selector)

// Component has API interactions
(c:Component)-[:CALLS_API]->(a:ApiEndpoint)
```

## 3. PostgreSQL TestStore Schema (Enhanced)

### Table: `components_comprehensive`
```sql
CREATE TABLE components_comprehensive (
    id SERIAL PRIMARY KEY,
    component_id VARCHAR(255) UNIQUE NOT NULL,
    component_name VARCHAR(255) NOT NULL,
    file_path TEXT NOT NULL,
    module_name VARCHAR(255),
    component_type VARCHAR(100), -- screen, modal, component, utility

    -- Source code analysis
    source_code_hash VARCHAR(64), -- For change detection
    lines_of_code INTEGER,
    complexity_score DECIMAL(4,2),

    -- Component structure counts
    jsx_elements_count INTEGER DEFAULT 0,
    form_fields_count INTEGER DEFAULT 0,
    event_handlers_count INTEGER DEFAULT 0,
    state_hooks_count INTEGER DEFAULT 0,
    props_count INTEGER DEFAULT 0,

    -- Analysis flags
    has_form_fields BOOLEAN DEFAULT FALSE,
    has_state_management BOOLEAN DEFAULT FALSE,
    has_api_calls BOOLEAN DEFAULT FALSE,
    has_conditional_rendering BOOLEAN DEFAULT FALSE,

    -- Metadata
    created_at TIMESTAMP DEFAULT NOW(),
    last_analyzed TIMESTAMP DEFAULT NOW(),
    analysis_version VARCHAR(50) DEFAULT '1.0'
);

CREATE INDEX idx_components_module ON components_comprehensive(module_name);
CREATE INDEX idx_components_type ON components_comprehensive(component_type);
CREATE INDEX idx_components_last_analyzed ON components_comprehensive(last_analyzed);
```

### Table: `form_fields_detailed`
```sql
CREATE TABLE form_fields_detailed (
    id SERIAL PRIMARY KEY,
    component_id VARCHAR(255) REFERENCES components_comprehensive(component_id),
    field_name VARCHAR(255) NOT NULL,
    field_type VARCHAR(100) NOT NULL, -- text, number, select, textarea, checkbox, etc.

    -- Field properties
    is_required BOOLEAN DEFAULT FALSE,
    default_value TEXT,
    placeholder_text TEXT,

    -- Selectors (JSON for flexibility)
    primary_selector TEXT NOT NULL,
    fallback_selectors JSONB, -- Array of fallback selectors
    xpath_selector TEXT,

    -- Data attributes
    data_testid VARCHAR(255),
    css_classes JSONB, -- Array of CSS classes
    aria_label VARCHAR(255),

    -- Validation rules (JSON for flexibility)
    validation_rules JSONB, -- {required: true, maxLength: 255, pattern: "...", etc}

    -- Test generation
    test_priority VARCHAR(20) DEFAULT 'medium', -- high, medium, low
    test_scenarios JSONB, -- Array of test scenario IDs

    -- Form context
    form_name VARCHAR(255),
    form_action TEXT,
    field_order INTEGER,

    -- Metadata
    created_at TIMESTAMP DEFAULT NOW(),
    last_updated TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_form_fields_component ON form_fields_detailed(component_id);
CREATE INDEX idx_form_fields_required ON form_fields_detailed(is_required);
CREATE INDEX idx_form_fields_type ON form_fields_detailed(field_type);
CREATE INDEX idx_form_fields_testid ON form_fields_detailed(data_testid);
```

### Table: `test_scenarios_comprehensive`
```sql
CREATE TABLE test_scenarios_comprehensive (
    id SERIAL PRIMARY KEY,
    scenario_id VARCHAR(255) UNIQUE NOT NULL,
    component_id VARCHAR(255) REFERENCES components_comprehensive(component_id),

    -- Scenario classification
    scenario_type VARCHAR(100) NOT NULL, -- field_validation, user_interaction, form_submission, etc.
    category VARCHAR(100) NOT NULL, -- form_validation, business_logic, integration, etc.
    priority VARCHAR(20) NOT NULL, -- high, medium, low

    -- Scenario details
    title VARCHAR(500) NOT NULL,
    description TEXT,
    test_steps JSONB NOT NULL, -- Array of test steps

    -- Test data and selectors
    selectors_used JSONB, -- Map of element_name -> selector_object
    test_data JSONB, -- Test data needed for scenario
    expected_results JSONB, -- Expected outcomes

    -- Execution details
    estimated_duration INTEGER, -- seconds
    framework_specific JSONB, -- Framework-specific test code patterns

    -- Dependencies
    depends_on_scenarios JSONB, -- Array of scenario IDs this depends on
    blocks_scenarios JSONB, -- Array of scenario IDs this blocks

    -- Test context
    requires_authentication BOOLEAN DEFAULT FALSE,
    requires_test_data BOOLEAN DEFAULT FALSE,
    requires_mocking JSONB, -- APIs or services that need mocking

    -- Generation metadata
    generated_by_agent VARCHAR(255),
    generation_timestamp TIMESTAMP DEFAULT NOW(),
    last_updated TIMESTAMP DEFAULT NOW(),

    -- Execution tracking
    last_executed TIMESTAMP,
    execution_count INTEGER DEFAULT 0,
    success_rate DECIMAL(5,2) DEFAULT 0.00
);

CREATE INDEX idx_scenarios_component ON test_scenarios_comprehensive(component_id);
CREATE INDEX idx_scenarios_type ON test_scenarios_comprehensive(scenario_type);
CREATE INDEX idx_scenarios_priority ON test_scenarios_comprehensive(priority);
CREATE INDEX idx_scenarios_category ON test_scenarios_comprehensive(category);
```

### Table: `selectors_reliability`
```sql
CREATE TABLE selectors_reliability (
    id SERIAL PRIMARY KEY,
    selector_id VARCHAR(255) UNIQUE NOT NULL,
    component_id VARCHAR(255) REFERENCES components_comprehensive(component_id),
    field_name VARCHAR(255),

    -- Selector details
    selector_text TEXT NOT NULL,
    selector_type VARCHAR(100) NOT NULL, -- data_testid, css_class, xpath, etc.
    element_type VARCHAR(100), -- input, button, select, etc.
    priority INTEGER DEFAULT 1, -- 1 = highest priority

    -- Reliability metrics
    reliability_score DECIMAL(4,3) DEFAULT 1.000,
    success_count INTEGER DEFAULT 0,
    failure_count INTEGER DEFAULT 0,
    last_tested TIMESTAMP,

    -- Failure analysis
    common_failure_reasons JSONB,
    alternative_selectors JSONB, -- Suggested alternatives

    -- Context
    page_context VARCHAR(255), -- Which page/modal this selector works on
    browser_compatibility JSONB, -- Browser-specific notes

    -- Metadata
    created_at TIMESTAMP DEFAULT NOW(),
    last_updated TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_selectors_component ON selectors_reliability(component_id);
CREATE INDEX idx_selectors_reliability_score ON selectors_reliability(reliability_score);
CREATE INDEX idx_selectors_type ON selectors_reliability(selector_type);
```

### Table: `test_generation_sessions`
```sql
CREATE TABLE test_generation_sessions (
    id SERIAL PRIMARY KEY,
    session_id VARCHAR(255) UNIQUE NOT NULL,

    -- Request details
    target_module VARCHAR(255) NOT NULL,
    user_summary TEXT NOT NULL,
    repository_path TEXT,

    -- Processing details
    total_agents_involved INTEGER,
    processing_start TIMESTAMP NOT NULL,
    processing_end TIMESTAMP,
    processing_duration_seconds INTEGER,

    -- Results summary
    components_analyzed INTEGER DEFAULT 0,
    form_fields_discovered INTEGER DEFAULT 0,
    test_scenarios_generated INTEGER DEFAULT 0,
    test_scripts_created INTEGER DEFAULT 0,

    -- Agent performance
    agent_execution_log JSONB, -- Detailed log of agent execution times

    -- Output details
    output_directory TEXT,
    files_generated JSONB, -- List of generated files

    -- Quality metrics
    selector_reliability_avg DECIMAL(4,3),
    test_coverage_score DECIMAL(5,2),

    -- Metadata
    created_at TIMESTAMP DEFAULT NOW(),
    created_by VARCHAR(255) -- User identifier
);

CREATE INDEX idx_test_sessions_module ON test_generation_sessions(target_module);
CREATE INDEX idx_test_sessions_date ON test_generation_sessions(created_at);
```

## 4. Data Flow Example

### Step 1: Component Storage
```python
# ReScript component gets stored across all three databases

# ChromaDB - For semantic search
chroma_client.add(
    documents=["@react.component let make = (~title, ~amount) => { ... }"],
    metadatas=[{
        "component_name": "PaymentLinksScreen",
        "has_form_fields": True,
        "form_fields_count": 7
    }],
    ids=["PaymentLinksScreen_abc123"]
)

# Neo4j - For relationships
CREATE (c:Component {name: "PaymentLinksScreen", module: "PaymentLinks"})
CREATE (f:FormField {name: "title", type: "text", required: true})
CREATE (c)-[:CONTAINS_FIELD]->(f)

# PostgreSQL - For detailed analysis
INSERT INTO components_comprehensive (
    component_id, component_name, module_name,
    form_fields_count, has_form_fields
) VALUES (
    'PaymentLinksScreen_abc123', 'PaymentLinksScreen', 'PaymentLinks',
    7, TRUE
)
```

### Step 2: Query for Test Generation
```python
# When user requests PaymentLinks tests:

# 1. ChromaDB search for relevant components
components = chroma_client.query(
    query_texts=["PaymentLinks payment link creation form"],
    n_results=10,
    where={"module_category": "PaymentLinks"}
)

# 2. Neo4j query for component relationships
relationships = neo4j_session.run("""
    MATCH (c:Component {module: 'PaymentLinks'})-[:CONTAINS_FIELD]->(f:FormField)
    RETURN c.name, f.name, f.type, f.required
""")

# 3. PostgreSQL query for detailed test scenarios
scenarios = postgres_cursor.execute("""
    SELECT scenario_id, title, test_steps, selectors_used
    FROM test_scenarios_comprehensive
    WHERE component_id IN (
        SELECT component_id FROM components_comprehensive
        WHERE module_name = 'PaymentLinks'
    )
""")
```

This enhanced schema provides:
- **Complete component analysis** storage
- **Precise selector tracking** with reliability metrics
- **Comprehensive test scenario** management
- **Performance monitoring** and optimization data
- **Relationship mapping** between components and tests