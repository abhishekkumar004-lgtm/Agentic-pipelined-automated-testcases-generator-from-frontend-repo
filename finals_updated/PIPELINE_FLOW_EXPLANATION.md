# 🚀 Enhanced Test Generation Pipeline - Complete Flow Explanation

## 📊 VISUAL FLOW DIAGRAM

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         USER INPUT                                          │
│                 Module: "PaymentLinks"                                      │
│          User Flow: "Click Create Link, fill amount 100"                   │
└────────────────────────────────┬────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                     INITIALIZATION PHASE                                    │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────────────────────────┐  │
│  │ Config       │  │ LLM Client   │  │ Hybrid Database System          │  │
│  │ (.env vars)  │  │ (Claude API) │  │ - ChromaDB (18 collections)     │  │
│  └──────────────┘  └──────────────┘  │ - Neo4j Graph DB                │  │
│                                       │ - PostgreSQL TestStore          │  │
│                                       └─────────────────────────────────┘  │
└────────────────────────────────┬────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                     AGENT INITIALIZATION                                    │
│                                                                             │
│  Creates 6 Specialized Agents (all connected to Hybrid DB):                │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐  │
│  │ 1. TestPlannerAgent        (LLM + Hybrid DB)                        │  │
│  │ 2. FlowGeneratorAgent      (LLM + Navigation + Hybrid DB)           │  │
│  │ 3. NavigationIntelligence  (Graph DB)                               │  │
│  │ 4. FailureIntelligence     (Rule-based)                             │  │
│  │ 5. SelectorGeneratorAgent  (Vector DB + Hybrid DB)                  │  │
│  │ 6. ScriptGeneratorAgent    (LLM + Hybrid DB)                        │  │
│  └─────────────────────────────────────────────────────────────────────┘  │
└────────────────────────────────┬────────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║                      PHASE 1: FLOW ANALYSIS                                 ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
        ┌────────────────────────┴────────────────────────┐
        ▼                                                 ▼
┌──────────────────────────────────┐         ┌──────────────────────────────┐
│  AGENT 1: TestPlannerAgent       │         │  Hybrid DB Query             │
│  ────────────────────────────    │◄────────┤  - Query 18 collections      │
│  INPUT:                          │         │  - Find components           │
│  - module_name: "PaymentLinks"   │         │  - Find fields               │
│  - requirements: user_summary    │         │  - Find JSX elements         │
│                                  │         └──────────────────────────────┘
│  PROCESS:                        │                      │
│  - Queries hybrid DB for context │                      │
│  - Analyzes complexity           │◄─────────────────────┘
│  - Estimates test steps          │         (Returns: 10 components,
│                                  │          50 fields, 30 JSX elements)
│  OUTPUT:                         │
│  {                               │
│    "estimated_steps": 5,         │
│    "complexity": "medium",       │
│    "components_found": 10,       │
│    "fields_found": 50            │
│  }                               │
└────────────────┬─────────────────┘
                 │
                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  AGENT 2: FlowGeneratorAgent                                             │
│  ────────────────────────────                                            │
│  INPUT:                                                                  │
│  - module_name: "PaymentLinks"                                           │
│  - user_flow: user_summary                                               │
│  - test_plan: (from Agent 1) ◄───────────────────────────────────────┐  │
│                                                                       │  │
│  USES:                                                                │  │
│  - NavigationIntelligenceAgent (Agent 3)                              │  │
│  - Hybrid DB for UI patterns                                          │  │
│  - LLM for step generation                                            │  │
│                                                                       │  │
│  PROCESS:                                   ┌─────────────────────────┐ │
│  1. Queries hybrid DB for buttons/forms     │  Hybrid DB Query        │ │
│  2. Gets navigation patterns from Agent 3   │  - JSX elements         │ │
│  3. Uses LLM to generate flow steps         │  - Buttons              │ │
│  4. Enriches with DB context                │  - Forms                │ │
│                                              │  - Navigation patterns  │ │
│  OUTPUT:                                     └───────────┬─────────────┘ │
│  {                                                       │               │
│    "flow_name": "PaymentLinks Flow",                    │               │
│    "steps": [                                            │               │
│      {                                  ◄────────────────┘               │
│        "step_number": 1,                                                 │
│        "action": "click",                                                │
│        "description": "Click Create Link button",                        │
│        "target": "Create Link button"                                    │
│      },                                                                  │
│      {                                                                   │
│        "step_number": 2,                                                 │
│        "action": "fill",                                                 │
│        "description": "Fill amount with 100",                            │
│        "target": "amount"                                                │
│      }                                                                   │
│    ],                                                                    │
│    "jsx_elements_found": 30                                              │
│  }                                                                       │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║              PHASE 1.5: HIGH-QUALITY TEST CASE GENERATION                   ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  FUNCTION: generate_high_quality_test_cases()                            │
│  ─────────────────────────────────────────────────────                   │
│  INPUT:                                                                  │
│  - llm: LLMClient                                                        │
│  - module_name: "PaymentLinks"                                           │
│  - user_flow: user_summary                                               │
│  - flow_data: (from Agent 2) ◄───────────────────────────────────────┐  │
│  - vector_system: hybrid_system                                       │  │
│                                                                       │  │
│  PROCESS:                                   ┌─────────────────────────┐ │
│  1. Query vector DB for module context      │  Vector DB Query        │ │
│  2. Get components, buttons, forms          │  - Components           │ │
│  3. Use LLM to generate 8-15 test cases     │  - Buttons              │ │
│  4. Cover: functional, UI, edge cases       │  - Forms                │ │
│                                              │  - Modals               │ │
│  OUTPUT:                                     └───────────┬─────────────┘ │
│  [                                                       │               │
│    {                                        ◄────────────┘               │
│      "testCaseId": "TC001",                                              │
│      "testType": "functional",                                           │
│      "priority": "critical",                                             │
│      "description": "Verify payment link creation...",                  │
│      "preconditions": [...],                                             │
│      "stepsToReproduce": [...],                                          │
│      "expectedResult": "...",                                            │
│      "selectors": []  // Empty initially                                 │
│    },                                                                    │
│    { ... TC002 ... },                                                    │
│    ... total 15 test cases                                              │
│  ]                                                                       │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║             PHASE 2: HYBRID DATABASE QUERY (Vector + Graph)                 ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  CLASS: HybridVectorGraphQuery                                           │
│  METHOD: query_fields_with_relationships()                               │
│  ──────────────────────────────────────────                              │
│                                                                          │
│  INPUT:                                                                  │
│  - module_name: "PaymentLinks"                                           │
│  - min_confidence: 0.7                                                   │
│                                                                          │
│  STEP 1: VECTOR SEMANTIC SEARCH                                          │
│  ┌────────────────────────────────────────────────────────────────┐     │
│  │  ChromaDB Query on 18 Collections:                             │     │
│  │  - components_collection                                        │     │
│  │  - jsx_elements_collection                                      │     │
│  │  - forms_collection                                             │     │
│  │  - buttons_collection                                           │     │
│  │  - modals_collection                                            │     │
│  │  - tables_collection                                            │     │
│  │  - fields_collection                                            │     │
│  │  ... (18 total)                                                 │     │
│  │                                                                 │     │
│  │  Result: 200 fields found                                       │     │
│  └────────────────────────────────────────────────────────────────┘     │
│                                 │                                        │
│                                 ▼                                        │
│  STEP 2: GRAPH RELATIONSHIP TRAVERSAL                                    │
│  ┌────────────────────────────────────────────────────────────────┐     │
│  │  Neo4j Cypher Query:                                            │     │
│  │  MATCH (c:Component {name: "PaymentLinks"})                     │     │
│  │  OPTIONAL MATCH (c)-[:IMPORTS|USES*1..2]-(related:Component)    │     │
│  │  RETURN related components                                      │     │
│  │                                                                 │     │
│  │  Result: 0 related components (relationship missing in graph)   │     │
│  └────────────────────────────────────────────────────────────────┘     │
│                                 │                                        │
│                                 ▼                                        │
│  STEP 3: EXPAND TO RELATED FIELDS                                        │
│  (Skipped - no related components found)                                 │
│                                 │                                        │
│                                 ▼                                        │
│  STEP 4: GET SELECTORS FOR ALL FIELDS                                    │
│  ┌────────────────────────────────────────────────────────────────┐     │
│  │  For each field:                                                │     │
│  │  - Extract data-testid                                          │     │
│  │  - Extract id attribute                                         │     │
│  │  - Extract name attribute                                       │     │
│  │  - Calculate confidence score                                   │     │
│  └────────────────────────────────────────────────────────────────┘     │
│                                 │                                        │
│                                 ▼                                        │
│  STEP 5: DEDUPLICATE AND RANK                                            │
│  ┌────────────────────────────────────────────────────────────────┐     │
│  │  - Remove duplicates by field_name                              │     │
│  │  - Sort by confidence score (desc)                              │     │
│  │  - Filter by min_confidence >= 0.7                              │     │
│  │                                                                 │     │
│  │  Final Result: 154 unique fields                                │     │
│  └────────────────────────────────────────────────────────────────┘     │
│                                                                          │
│  OUTPUT:                                                                 │
│  [                                                                       │
│    {                                                                     │
│      "field_name": "PaymentAmount",                                      │
│      "field_type": "input",                                              │
│      "primary_selector": {                                               │
│        "selector": "input[name='PaymentAmount']",                        │
│        "confidence": 0.95                                                │
│      },                                                                  │
│      "component_name": "PaymentLinkForm",                                │
│      "file_path": "src/components/PaymentLinks/..."                      │
│    },                                                                    │
│    { ... 153 more fields ... }                                           │
│  ]                                                                       │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║              PHASE 2.5: VALIDATE FLOW COMPLETENESS                          ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  FUNCTION: validate_flow_completeness()                                  │
│  ────────────────────────────────────────                                │
│  INPUT:                                                                  │
│  - test_cases: [15 test cases from Phase 1.5]                            │
│  - expected_flow: user_summary                                           │
│  - flow_data: (from Agent 2)                                             │
│                                                                          │
│  PROCESS:                                                                │
│  1. LLM analyzes test cases vs expected flow                             │
│  2. Calculates coverage percentage                                       │
│  3. Identifies missing scenarios                                         │
│  4. Identifies missing validation steps                                  │
│  5. Generates recommendations                                            │
│  6. If gaps found, generate additional test cases                        │
│                                                                          │
│  OUTPUT:                                                                 │
│  validation_result = {                                                   │
│    "coverage_percentage": 78,                                            │
│    "missing_scenarios": [                                                │
│      "Verify form displayed after click",                                │
│      "Test keyboard navigation",                                         │
│      "Test leading zeros in amount"                                      │
│      ... 11 total                                                        │
│    ],                                                                    │
│    "missing_steps": [                                                    │
│      "Explicit form validation",                                         │
│      "Amount field verification"                                         │
│      ... 7 total                                                         │
│    ],                                                                    │
│    "recommendations": [15 items],                                        │
│    "additional_cases": [                                                 │
│      { testCaseId: "TC_PAYMENT_LINK_001", ... },                         │
│      { testCaseId: "TC_PAYMENT_LINK_002", ... },                         │
│      ... 5 additional test cases                                         │
│    ]                                                                     │
│  }                                                                       │
│                                                                          │
│  test_cases = test_cases + additional_cases  (15 → 20 test cases)       │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║              PHASE 3: INTELLIGENCE ENHANCEMENT                              ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
        ┌────────────────────────┼────────────────────────┐
        ▼                        ▼                        ▼
┌──────────────────┐  ┌──────────────────────┐  ┌────────────────────┐
│ Enhanced Context │  │ Navigation Intel     │  │ Failure Intel      │
│ Builder          │  │ (Agent 3)            │  │ (Agent 4)          │
└──────────────────┘  └──────────────────────┘  └────────────────────┘
        │                        │                        │
        ▼                        ▼                        ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  CLASS: EnhancedContextBuilder                                           │
│  ────────────────────────────                                            │
│  INPUT: module_name, flow_description                                    │
│                                                                          │
│  PROCESS: Queries all 18 ChromaDB collections                            │
│  - components (10 found)                                                 │
│  - jsx_elements (30 found)                                               │
│  - modals (0 found)                                                      │
│  - buttons (0 found)                                                     │
│  - forms, tables, inputs, etc.                                           │
│                                                                          │
│  OUTPUT:                                                                 │
│  enhanced_context = {                                                    │
│    "components": [10 components],                                        │
│    "jsx_elements": [30 elements],                                        │
│    "modals": [],                                                         │
│    "buttons": []                                                         │
│  }                                                                       │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  AGENT 3: NavigationIntelligenceAgent                                    │
│  ────────────────────────────────────────                                │
│  INPUT: flow_data, module_name                                           │
│                                                                          │
│  PROCESS:                                                                │
│  - Analyzes flow steps for navigation patterns                           │
│  - Queries Graph DB for page relationships                               │
│  - Identifies page transitions                                           │
│  - Maps navigation paths                                                 │
│                                                                          │
│  OUTPUT:                                                                 │
│  navigation_insights = {                                                 │
│    "navigation_steps": 3,                                                │
│    "transitions": 2,                                                     │
│    "page_sequence": ["PaymentLinks", "CreateLinkModal"]                  │
│  }                                                                       │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  AGENT 4: FailureIntelligenceAgent                                       │
│  ─────────────────────────────────────                                   │
│  INPUT: flow_data, fields (154 fields)                                   │
│                                                                          │
│  PROCESS:                                                                │
│  - Analyzes each step for potential failures                             │
│  - Identifies validation requirements                                    │
│  - Suggests error scenarios                                              │
│  - Maps field-specific failures                                          │
│                                                                          │
│  OUTPUT:                                                                 │
│  failure_scenarios = [                                                   │
│    {                                                                     │
│      "scenario": "Amount field accepts invalid characters",              │
│      "type": "validation_failure",                                       │
│      "field": "amount"                                                   │
│    },                                                                    │
│    {                                                                     │
│      "scenario": "Create button not clickable",                          │
│      "type": "element_interaction_failure"                               │
│    }                                                                     │
│    ... 4 total scenarios                                                 │
│  ]                                                                       │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  AGENT 5: SelectorGeneratorAgent                                         │
│  ────────────────────────────────────                                    │
│  METHOD: enhance_selectors()                                             │
│                                                                          │
│  INPUT:                                                                  │
│  - fields: [154 fields from Phase 2]                                     │
│  - navigation_context: (from Agent 3)                                    │
│  - module_name: "PaymentLinks"                                           │
│                                                                          │
│  PROCESS:                                                                │
│  For each field:                                                         │
│  1. Add confidence scores                                                │
│  2. Add fallback selectors                                               │
│  3. Enhance with navigation context                                      │
│  4. Add xpath alternatives                                               │
│  5. Rank by reliability                                                  │
│                                                                          │
│  OUTPUT:                                                                 │
│  fields = [154 enhanced fields with confidence scores]                   │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║           PHASE 3.5: MAP SELECTORS TO TEST CASES                            ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  FUNCTION: map_selectors_to_test_cases()                                 │
│  ─────────────────────────────────────────                               │
│                                                                          │
│  INPUT:                                                                  │
│  - test_cases: [20 test cases]                                           │
│  - fields: [154 fields]                                                  │
│  - vector_system: hybrid_system                                          │
│  - module_name: "PaymentLinks"                                           │
│                                                                          │
│  PROCESS:                                                                │
│  For each test case:                                                     │
│    For each step in test case:                                           │
│      1. Extract UI elements from step description                        │
│         ("Click Create Link button" → "Create Link button")              │
│      2. Query vector DB for selector                                     │
│      3. If found: add selector to test case                              │
│      4. If not found: mark needs_generation = true                       │
│                                                                          │
│  EXAMPLE:                                                                │
│  Step: "Click on 'Create Link' button"                                   │
│  Extracted: "Create Link button"                                         │
│  Query Vector DB → Found: "[data-testid='create-payment-link-btn']"      │
│                                                                          │
│  OUTPUT:                                                                 │
│  test_cases = [                                                          │
│    {                                                                     │
│      "testCaseId": "TC001",                                              │
│      "stepsToReproduce": [...],                                          │
│      "selectors": [                                                      │
│        {                                                                 │
│          "element": "Create Link Button",                                │
│          "selector": "[data-testid='create-payment-link-btn']",          │
│          "needs_generation": false,                                      │
│          "from_db": true                                                 │
│        },                                                                │
│        {                                                                 │
│          "element": "Payment Amount Field",                              │
│          "selector": "input[name='PaymentAmount']",                      │
│          "needs_generation": false,                                      │
│          "from_db": true                                                 │
│        }                                                                 │
│      ]                                                                   │
│    },                                                                    │
│    ... 19 more test cases                                               │
│  ]                                                                       │
│                                                                          │
│  STATS: Selectors mapped: 40/45                                          │
│  (40 found in DB, 5 need generation from repo)                           │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  FUNCTION: generate_missing_xpaths_from_repo()                           │
│  ───────────────────────────────────────────                             │
│                                                                          │
│  INPUT:                                                                  │
│  - test_cases: [20 test cases with 5 missing selectors]                  │
│  - frontend_repo_path: (from .env)                                       │
│  - module_name: "PaymentLinks"                                           │
│                                                                          │
│  PROCESS:                                                                │
│  For each selector with needs_generation=true:                           │
│    1. Extract element name                                               │
│    2. Search repo using grep:                                            │
│       grep -r 'data-testid="element"' /repo/path                         │
│       grep -r "data-testid='element'" /repo/path                         │
│       grep -r 'id="element"' /repo/path                                  │
│    3. If found: extract selector, mark generated_from_repo=true          │
│    4. If not found: keep needs_generation=true                           │
│                                                                          │
│  EXAMPLE:                                                                │
│  Missing: "Submit Button"                                                │
│  Grep: grep -r 'data-testid="submit-payment-link-btn"' repo/            │
│  Found in: src/components/PaymentLinks/CreateLinkModal.res               │
│  Generated: "[data-testid='submit-payment-link-btn']"                    │
│                                                                          │
│  OUTPUT:                                                                 │
│  test_cases with updated selectors (5 generated from repo)               │
│                                                                          │
│  STATS: Generated 5 XPaths from repo                                     │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║              PHASE 4: TEST CODE GENERATION                                  ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  AGENT 6: ScriptGeneratorAgent                                           │
│  ─────────────────────────────────────                                   │
│  METHOD: generate_script()                                               │
│                                                                          │
│  INPUT:                                                                  │
│  - module_name: "PaymentLinks"                                           │
│  - flow_data: (from Agent 2)                                             │
│  - fields: [top 50 fields for LLM context]                               │
│  - framework: "playwright"                                               │
│  - navigation_insights: (from Agent 3)                                   │
│  - failure_scenarios: (from Agent 4)                                     │
│  - enhanced_context: (from context builder)                              │
│                                                                          │
│  PROCESS:                                                                │
│  1. Query hybrid DB for code patterns                                    │
│  2. Build comprehensive prompt with:                                     │
│     - Flow steps                                                         │
│     - Field selectors                                                    │
│     - Navigation paths                                                   │
│     - Failure scenarios                                                  │
│     - Enhanced context                                                   │
│  3. Use LLM to generate Playwright test code                             │
│  4. Include all validations and waits                                    │
│  5. Add error handling                                                   │
│                                                                          │
│  OUTPUT:                                                                 │
│  test_code = "                                                           │
│    import { test, expect } from '@playwright/test';                      │
│                                                                          │
│    test('Payment Link Creation with Amount 100', async ({ page }) => {   │
│      await page.goto('/payment-links');                                  │
│      await page.click('[data-testid=\"create-payment-link-btn\"]');      │
│      await page.waitForSelector('[data-testid=\"payment-link-form\"]');  │
│      await page.fill('input[name=\"PaymentAmount\"]', '100');            │
│      await expect(page.locator('input[name=\"PaymentAmount\"]'))         │
│        .toHaveValue('100');                                              │
│      await page.click('[data-testid=\"submit-payment-link-btn\"]');      │
│      await expect(page.locator('.success-message')).toBeVisible();       │
│    });                                                                   │
│  "                                                                       │
│  (12,543 characters total)                                               │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║         PHASE 4.5: BACKFEEDING & ITERATIVE IMPROVEMENT                      ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  BACKFEEDING LOOP (3 iterations max from .env)                           │
│  ──────────────────────────────────────────────                          │
│                                                                          │
│  ITERATION 1:                                                            │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  FUNCTION: analyze_test_quality()                                  │ │
│  │  ─────────────────────────────                                     │ │
│  │  INPUT: test_cases, test_code                                      │ │
│  │                                                                    │ │
│  │  CHECKS:                                                           │ │
│  │  1. Are selectors defined for all test cases?                     │ │
│  │  2. Are any selectors missing?                                    │ │
│  │  3. Do test cases have sufficient steps?                          │ │
│  │                                                                    │ │
│  │  OUTPUT:                                                           │ │
│  │  issues = [                                                        │ │
│  │    {                                                               │ │
│  │      "testCaseId": "TC003",                                        │ │
│  │      "issue": "2 missing selectors",                              │ │
│  │      "elements": ["close button", "modal"]                        │ │
│  │    },                                                              │ │
│  │    {                                                               │ │
│  │      "testCaseId": "TC005",                                        │ │
│  │      "issue": "1 missing selectors",                              │ │
│  │      "elements": ["error message"]                                │ │
│  │    }                                                               │ │
│  │  ]                                                                 │ │
│  │  Total: 3 quality issues                                          │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                 │                                        │
│                                 ▼                                        │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  FUNCTION: improve_with_backfeed()                                 │ │
│  │  ───────────────────────────                                       │ │
│  │  INPUT: test_cases, test_code, issues, flow_data, fields          │ │
│  │                                                                    │ │
│  │  PROCESS:                                                          │ │
│  │  1. Send issues to LLM                                             │ │
│  │  2. LLM analyzes issues                                            │ │
│  │  3. LLM suggests fixes                                             │ │
│  │  4. Update test cases with fixes                                   │ │
│  │  5. Regenerate missing selectors                                   │ │
│  │                                                                    │ │
│  │  OUTPUT:                                                           │ │
│  │  improved_test_cases, improved_test_code                           │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                 │                                        │
│                                 ▼                                        │
│  ITERATION 2: ✅ (1 issue found, fixed)                                  │
│  ITERATION 3: ✅ (0 issues - early exit)                                 │
│                                                                          │
│  RESULT: Test cases improved, all selectors present                      │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║          PHASE 4.7: VERIFY SELECTORS IN REPO                                ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  FUNCTION: verify_selectors_in_repo()                                    │
│  ──────────────────────────────────────                                  │
│                                                                          │
│  INPUT:                                                                  │
│  - test_cases: [20 test cases with selectors]                            │
│  - frontend_repo_path: (from .env)                                       │
│  - module_name: "PaymentLinks"                                           │
│                                                                          │
│  PROCESS:                                                                │
│  For each selector in all test cases:                                    │
│    1. Extract selector string                                            │
│    2. Verify in repo using grep:                                         │
│       grep -r "selector_string" /repo/path                               │
│    3. If found: mark verified_in_repo = true                             │
│    4. If NOT found: regenerate selector from repo                        │
│    5. If regeneration fails: mark as failed                              │
│                                                                          │
│  EXAMPLE:                                                                │
│  Selector: "[data-testid='create-payment-link-btn']"                     │
│  Grep: grep -r "create-payment-link-btn" repo/                           │
│  Found: ✅ src/components/PaymentLinks/index.res                         │
│  Result: verified_in_repo = true                                         │
│                                                                          │
│  STATS:                                                                  │
│  stats = {                                                               │
│    "total": 45,                                                          │
│    "verified": 43,                                                       │
│    "regenerated": 2,                                                     │
│    "failed": 0                                                           │
│  }                                                                       │
│                                                                          │
│  OUTPUT:                                                                 │
│  test_cases with all selectors verified/regenerated                      │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
╔═════════════════════════════════════════════════════════════════════════════╗
║                    PHASE 5: SAVE OUTPUTS                                    ║
╚═════════════════════════════════════════════════════════════════════════════╝
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  SAVE 4 FILES:                                                           │
│                                                                          │
│  1. PaymentLinks_test_cases.json                                         │
│     ─────────────────────────────────                                    │
│     {                                                                    │
│       "module": "PaymentLinks",                                          │
│       "total_test_cases": 20,                                            │
│       "coverage_percentage": 78,                                         │
│       "quality_features_enabled": {                                      │
│         "backfeeding": true,                                             │
│         "selector_verification": true,                                   │
│         "dynamic_xpath": true                                            │
│       },                                                                 │
│       "test_cases": [20 complete test cases with verified selectors],    │
│       "validation_result": {...}                                         │
│     }                                                                    │
│                                                                          │
│  2. PaymentLinks_test.spec.ts                                            │
│     ────────────────────────────                                         │
│     Complete Playwright test code (12,543 characters)                    │
│                                                                          │
│  3. PaymentLinks_flow_analysis.json                                      │
│     ──────────────────────────────────                                   │
│     {                                                                    │
│       "module": "PaymentLinks",                                          │
│       "user_flow": "...",                                                │
│       "analysis": flow_data,                                             │
│       "fields_found": 154,                                               │
│       "agents_used": true,                                               │
│       "hybrid_query_used": true                                          │
│     }                                                                    │
│                                                                          │
│  4. PaymentLinks_fields.json                                             │
│     ───────────────────────────                                          │
│     {                                                                    │
│       "module": "PaymentLinks",                                          │
│       "total_fields": 154,                                               │
│       "fields": [154 fields with selectors and metadata]                 │
│     }                                                                    │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                            ✅ PIPELINE COMPLETE                             │
│                                                                             │
│  Final Statistics:                                                          │
│  - Flow Steps: 3                                                            │
│  - Test Cases: 20                                                           │
│  - Flow Coverage: 78%                                                       │
│  - Fields Found: 154                                                        │
│  - Navigation Steps: 3                                                      │
│  - Failure Scenarios: 4                                                     │
│  - Selectors Verified: 43/45 (95%)                                          │
│  - Backfeed Iterations: 2 (stopped early, max 3)                            │
│                                                                             │
│  Quality Assurance: ✅ Full QA Pipeline                                     │
│  Pipeline Mode: Agent + Hybrid DB                                           │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 📝 TEXT EXPLANATION: DETAILED AGENT FLOW

### **INITIALIZATION**

**1. Config & LLM Setup**
- Loads `.env` file (FRONTEND_REPO_PATH, MAX_BACKFEED_ITERATIONS, etc.)
- Creates `Config` object
- Initializes `LLMClient` (Claude via Juspay Grid API)

**2. Hybrid Database Initialization**
- Creates `HybridVectorGraphQuery` instance
- Connects to **ChromaDB** (18 vector collections)
- Connects to **Neo4j** Graph DB (relationship data)
- Connects to **PostgreSQL** (test metadata storage)

**3. Agent Initialization** (6 agents created)
All agents get reference to `hybrid_system` for database access:

```
Agent 1: TestPlannerAgent(llm, hybrid_system)
Agent 2: FlowGeneratorAgent(llm, navigation_agent, hybrid_system)
Agent 3: NavigationIntelligenceAgent(graph_db)
Agent 4: FailureIntelligenceAgent()
Agent 5: SelectorGeneratorAgent(vector_store, hybrid_system)
Agent 6: ScriptGeneratorAgent(llm, hybrid_system)
```

---

### **PHASE 1: FLOW ANALYSIS**

**Agent 1 → Test Planner**
- **Input**: `module_name="PaymentLinks"`, `requirements=user_summary`
- **Process**:
  1. Queries hybrid DB for module context
  2. Finds components, fields, JSX elements
  3. Estimates complexity and steps
- **Output**: `test_plan` with 5 steps, medium complexity, 10 components, 50 fields
- **Data Passed To**: Agent 2 (FlowGeneratorAgent)

**Agent 2 → Flow Generator**
- **Input**: `module_name`, `user_flow`, `test_plan` (from Agent 1)
- **Uses**: Agent 3 (NavigationIntelligence)
- **Process**:
  1. Queries hybrid DB for UI patterns (buttons, forms)
  2. Gets navigation patterns from Agent 3
  3. Uses LLM to generate step-by-step flow
  4. Enriches with DB context (30 JSX elements)
- **Output**: `flow_data` with 3 steps (click, fill, verify)
- **Data Passed To**: Phase 1.5 (Test Case Generation)

---

### **PHASE 1.5: HIGH-QUALITY TEST CASE GENERATION**

**Function: generate_high_quality_test_cases()**
- **Input**: `llm`, `module_name`, `user_flow`, `flow_data` (from Agent 2), `vector_system`
- **Process**:
  1. Queries vector DB for module context
  2. Gets components, buttons, forms from DB
  3. Uses LLM to generate 8-15 comprehensive test cases
  4. Covers: functional, UI, edge cases, regression
- **Output**: 15 test cases (empty selectors initially)
- **Data Passed To**: Phase 2.5 (Validation)

---

### **PHASE 2: HYBRID DATABASE QUERY**

**Class: HybridVectorGraphQuery**
**Method: query_fields_with_relationships()**

**Step 1: Vector Semantic Search**
- Queries 18 ChromaDB collections
- Searches for module "PaymentLinks"
- **Output**: 200 fields found

**Step 2: Graph Relationship Traversal**
- Queries Neo4j for related components
- Uses Cypher: `MATCH (c:Component)-[:IMPORTS|USES*1..2]-(related)`
- **Output**: 0 related components (relationship missing)

**Step 3: Expand Fields**
- (Skipped - no related components)

**Step 4: Get Selectors**
- Extracts data-testid, id, name attributes
- Calculates confidence scores

**Step 5: Deduplicate & Rank**
- Removes duplicates by field_name
- Filters by confidence >= 0.7
- **Output**: 154 unique fields with selectors
- **Data Passed To**: Phase 2.5 (Validation)

---

### **PHASE 2.5: VALIDATE FLOW COMPLETENESS**

**Function: validate_flow_completeness()**
- **Input**: 15 test cases, `expected_flow`, `flow_data`
- **Process**:
  1. LLM compares test cases vs expected flow
  2. Calculates coverage: 78%
  3. Identifies 11 missing scenarios
  4. Generates 5 additional test cases to fill gaps
- **Output**: 20 test cases, validation result
- **Data Passed To**: Phase 3 (Intelligence Enhancement)

---

### **PHASE 3: INTELLIGENCE ENHANCEMENT**

**Enhanced Context Builder**
- Queries all 18 ChromaDB collections
- **Output**: 10 components, 30 JSX elements, 0 modals, 0 buttons

**Agent 3 → Navigation Intelligence**
- **Input**: `flow_data`, `module_name`
- **Process**: Analyzes navigation patterns, queries graph DB
- **Output**: `navigation_insights` (3 steps, 2 transitions)
- **Data Passed To**: Agent 5 (SelectorGenerator), Agent 6 (ScriptGenerator)

**Agent 4 → Failure Intelligence**
- **Input**: `flow_data`, 154 fields
- **Process**: Identifies potential failures, validation errors
- **Output**: 4 failure scenarios
- **Data Passed To**: Agent 6 (ScriptGenerator)

**Agent 5 → Selector Generator**
- **Input**: 154 fields, `navigation_context` (from Agent 3)
- **Process**: Enhances selectors with confidence scores, fallbacks
- **Output**: 154 enhanced fields
- **Data Passed To**: Phase 3.5 (Selector Mapping)

---

### **PHASE 3.5: MAP SELECTORS TO TEST CASES**

**Function: map_selectors_to_test_cases()**
- **Input**: 20 test cases, 154 fields, `vector_system`
- **Process**:
  1. For each test case step:
  2. Extract UI elements ("Click Create Link" → "Create Link button")
  3. Query vector DB for selector
  4. Add to test case or mark needs_generation
- **Output**: Test cases with 40/45 selectors mapped
- **Data Passed To**: XPath Generation

**Function: generate_missing_xpaths_from_repo()**
- **Input**: Test cases with 5 missing selectors, `frontend_repo_path`
- **Process**: Uses grep to search repo for selectors
- **Output**: 5 XPaths generated from repo
- **Data Passed To**: Phase 4 (Code Generation)

---

### **PHASE 4: TEST CODE GENERATION**

**Agent 6 → Script Generator**
- **Input**:
  - `module_name`, `flow_data`, top 50 fields
  - `navigation_insights` (from Agent 3)
  - `failure_scenarios` (from Agent 4)
  - `enhanced_context` (from context builder)
- **Process**:
  1. Queries hybrid DB for code patterns
  2. Builds comprehensive LLM prompt
  3. Generates Playwright test code
- **Output**: 12,543 character test script
- **Data Passed To**: Phase 4.5 (Backfeeding)

---

### **PHASE 4.5: BACKFEEDING LOOP**

**Iteration 1:**
- `analyze_test_quality()`: Finds 3 issues (missing selectors)
- `improve_with_backfeed()`: LLM fixes issues
- **Output**: Improved test cases

**Iteration 2:**
- `analyze_test_quality()`: Finds 1 issue
- `improve_with_backfeed()`: LLM fixes
- **Output**: Further improved

**Iteration 3:**
- `analyze_test_quality()`: 0 issues found
- **Early exit** (no need for max 3rd iteration)
- **Data Passed To**: Phase 4.7 (Verification)

---

### **PHASE 4.7: VERIFY SELECTORS IN REPO**

**Function: verify_selectors_in_repo()**
- **Input**: 20 test cases with 45 selectors
- **Process**:
  1. For each selector, grep repo
  2. If found: mark verified
  3. If not found: regenerate from repo
- **Output**: 43 verified, 2 regenerated, 0 failed
- **Data Passed To**: Phase 5 (Save)

---

### **PHASE 5: SAVE OUTPUTS**

Saves 4 JSON/TS files with complete test suite.

---

## 🔄 DATA FLOW SUMMARY

```
User Input
    │
    ▼
Agent 1 (Test Planner) → test_plan
    │
    ▼
Agent 2 (Flow Generator) → flow_data
    │ (uses Agent 3 for navigation)
    ▼
generate_high_quality_test_cases() → 15 test cases
    │
    ▼
HybridVectorGraphQuery → 154 fields
    │
    ▼
validate_flow_completeness() → 20 test cases (78% coverage)
    │
    ▼
Agent 3 (Navigation) → navigation_insights
Agent 4 (Failure) → failure_scenarios
Agent 5 (Selector) → enhanced fields
    │
    ▼
map_selectors_to_test_cases() → test cases with 40 selectors
generate_missing_xpaths_from_repo() → 5 more selectors
    │
    ▼
Agent 6 (Script Generator) → test_code
    │
    ▼
Backfeeding Loop (3 iterations) → improved test_code & test_cases
    │
    ▼
verify_selectors_in_repo() → verified test_cases
    │
    ▼
Save 4 Files
```

---

## 🎯 KEY INSIGHTS

1. **Agent 1 feeds Agent 2**: Test plan with complexity → Flow with steps
2. **Agent 2 uses Agent 3**: Flow data + Navigation patterns → Enriched flow
3. **Phase 1.5 uses Agent 2 output**: Flow → 15 test cases
4. **Phase 2 is standalone**: Direct DB query → 154 fields
5. **Phase 2.5 enhances Phase 1.5**: 15 cases → 20 cases (gap filling)
6. **Phase 3 uses multiple agents**: Context + Agent 3 + Agent 4 + Agent 5 → Enhanced data
7. **Phase 3.5 combines everything**: Test cases + Fields → Mapped selectors
8. **Agent 6 uses all previous outputs**: Flow + Fields + Navigation + Failures → Test code
9. **Phase 4.5 is iterative**: Test cases → Quality check → Improved cases → Repeat
10. **Phase 4.7 validates reality**: Selectors → Repo verification → Verified selectors

**Every phase feeds the next, creating a comprehensive quality-assured pipeline.**
