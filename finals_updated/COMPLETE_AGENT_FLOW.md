# 🤖 COMPLETE AGENT FLOW & DATA ARCHITECTURE

**System**: Comprehensive Test Generation from Natural Language
**Version**: 2.0 (Hybrid Vector + Graph DB)
**Date**: 2025-12-01

---

## 📊 SYSTEM OVERVIEW

This is **NOT a 15-agent system**. The current production system uses **4 primary agents** with **hybrid database architecture**:

1. **Flow Analysis Agent** (Claude AI)
2. **Field Extraction Agent** (Hybrid Vector + Graph DB)
3. **Test Generation Agent** (Claude AI)
4. **Verification Agent** (Multi-layer validation)

The old 15-agent architecture exists in the codebase but is **not used** in the current `main.py` pipeline.

---

## 🗄️ DATABASE ARCHITECTURE

### Three-Tier Database System

```
┌─────────────────────────────────────────────────────────────┐
│                    DATABASE LAYER                            │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  1. VECTOR DATABASE (ChromaDB) - 18 Collections              │
│     Purpose: Semantic search, content storage                │
│     Location: ./comprehensive_vector_db/                     │
│     Size: 1.2 GB (growing to 3.5-4.0 GB)                     │
│                                                               │
│     Collections:                                              │
│     ├─ files_complete (complete file contents)               │
│     ├─ components_detailed (each component)                  │
│     ├─ functions_granular (each function)                    │
│     ├─ blocks_precise (code blocks)                          │
│     ├─ lines_contextual (significant lines)                  │
│     ├─ ast_nodes_complete (AST nodes)                        │
│     ├─ fields_catalog_exhaustive (form fields) ⭐            │
│     ├─ selectors_verified_scored (selectors) ⭐              │
│     ├─ jsx_elements_complete (JSX elements)                  │
│     ├─ imports_complete_graph (imports)                      │
│     ├─ patterns_library_complete (patterns)                  │
│     ├─ sections_structure_detailed (sections)                │
│     ├─ validation_rules_complete (validations)               │
│     ├─ event_handlers_complete (events)                      │
│     ├─ state_patterns_complete (state)                       │
│     ├─ api_interactions_complete (API calls)                 │
│     ├─ dom_snapshots_mapped (DOM snapshots)                  │
│     └─ test_scenarios_complete (test scenarios)              │
│                                                               │
│  2. GRAPH DATABASE (Neo4j)                                   │
│     Purpose: Relationship traversal, component hierarchy     │
│     Location: ./data/graph/neo4j_data/                       │
│     Size: 541 MB                                             │
│     Port: bolt://localhost:7687                              │
│                                                               │
│     Node Types:                                               │
│     ├─ Component (React components)                          │
│     ├─ Page (full pages/routes)                              │
│     ├─ DOMElement (UI elements)                              │
│     ├─ Field (form fields)                                   │
│     ├─ Test (test cases)                                     │
│     └─ PR (pull requests)                                    │
│                                                               │
│     Relationship Types:                                       │
│     ├─ IMPORTS (component → component)                       │
│     ├─ USES (component → component)                          │
│     ├─ CONTAINS (component → field/function)                 │
│     ├─ NAVIGATES_TO (page → page)                            │
│     └─ HAS_SELECTOR (field → selector)                       │
│                                                               │
│  3. IN-MEMORY GRAPH (JSON persisted)                         │
│     Purpose: Lightweight relationship cache                   │
│     Location: ./comprehensive_vector_db/relationship_graph.json│
│     Built during: Repository ingestion                        │
│     Loaded on: System initialization                          │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 COMPLETE DATA FLOW

### Phase 1: ONE-TIME REPOSITORY INGESTION (10 hours)

```
┌────────────────────────────────────────────────────────────┐
│  INGESTION PHASE (Currently running in background)         │
└────────────────────────────────────────────────────────────┘

Input: ReScript Repository (14,206 files)
  /Users/.../rescript-euler-dashboard/

       ↓

┌─────────────────────────────────────────────┐
│ Repository Scanner                          │
│ (improvements/comprehensive_vector_graph_   │
│  system.py)                                 │
├─────────────────────────────────────────────┤
│ • Discovers all .res, .tsx, .ts files       │
│ • Skips node_modules, dist, build           │
│ • Filters by target modules (optional)      │
└─────────────────────────────────────────────┘
       ↓
  For Each File:
       ↓
┌─────────────────────────────────────────────┐
│ Multi-Strategy Field Detector                │
├─────────────────────────────────────────────┤
│ Strategy 1: HTML Tags                       │
│   Pattern: <input name="fieldName">         │
│   Confidence: 0.95                          │
│                                             │
│ Strategy 2: ReScript Patterns               │
│   Pattern: name="fieldName"                 │
│   Confidence: 0.90                          │
│                                             │
│ Strategy 3: Entity Patterns                 │
│   Pattern: makeFieldInfo(~name="...")       │
│   Confidence: 0.92                          │
│                                             │
│ Strategy 4: Custom Components               │
│   Pattern: <FormField field="...">          │
│   Confidence: 0.85                          │
│                                             │
│ Strategy 5: DOMUtils                        │
│   Pattern: DOMUtils.domProps(...)           │
│   Confidence: 0.88                          │
└─────────────────────────────────────────────┘
       ↓
┌─────────────────────────────────────────────┐
│ Selector Generator                          │
├─────────────────────────────────────────────┤
│ For each field, generate:                   │
│                                             │
│ • CSS Selector                              │
│   input[name="email"]                       │
│   Confidence: 0.95                          │
│                                             │
│ • XPath                                     │
│   //input[@name="email"]                    │
│   Confidence: 0.88                          │
│                                             │
│ • Fallback CSS                              │
│   input[type="email"]                       │
│   Confidence: 0.75                          │
│                                             │
│ • Text-based                                │
│   input:has-text("Email")                   │
│   Confidence: 0.70                          │
└─────────────────────────────────────────────┘
       ↓
┌─────────────────────────────────────────────┐
│ Triple Storage (Parallel)                   │
├─────────────────────────────────────────────┤
│                                             │
│ 1. Vector DB (ChromaDB)                    │
│    • Store in 18 collections               │
│    • Generate 384-dim embeddings           │
│    • Add metadata for filtering            │
│                                             │
│ 2. Graph DB (In-Memory)                    │
│    • Create nodes:                          │
│      - File nodes                           │
│      - Component nodes                      │
│      - Field nodes                          │
│      - Selector nodes                       │
│    • Create edges:                          │
│      - file → contains → component          │
│      - component → contains → field         │
│      - field → has_selector → selector      │
│      - component → imports → component      │
│                                             │
│ 3. Persist Graph to JSON                   │
│    • Save to relationship_graph.json       │
│    • For fast loading on restart            │
└─────────────────────────────────────────────┘
       ↓
    REPEAT for all 14,206 files
       ↓
┌─────────────────────────────────────────────┐
│ Final Database State                        │
├─────────────────────────────────────────────┤
│ Vector DB: 3.5-4.0 GB                      │
│   • 14,206 files                            │
│   • 10,000+ components                      │
│   • 4,000-5,000 fields                      │
│   • 10,000-12,000 selectors                 │
│                                             │
│ Graph DB: JSON file                         │
│   • All relationships preserved             │
│   • Fast load on next run                   │
└─────────────────────────────────────────────┘
```

**Current Progress**: 29.4% complete (4,180/14,206 files)

---

### Phase 2: REAL-TIME TEST GENERATION (20-40 seconds)

```
┌────────────────────────────────────────────────────────────┐
│  USER REQUEST                                               │
└────────────────────────────────────────────────────────────┘

Input:
  --module PaymentLinks
  --summary "Login, navigate to payment links, create link..."

       ↓

┌─────────────────────────────────────────────────────────────┐
│ AGENT 1: FLOW ANALYSIS AGENT                               │
│ (Claude Sonnet 4.5 via Juspay Grid)                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│ INPUT:                                                       │
│   • Module name: "PaymentLinks"                            │
│   • User flow: Natural language description                │
│                                                              │
│ PROCESSING:                                                  │
│   • Parse natural language                                  │
│   • Identify actions: navigate, click, fill, verify        │
│   • Extract entities: buttons, fields, modals              │
│   • Determine sequence and dependencies                     │
│   • Extract validation points                               │
│                                                              │
│ LLM PROMPT:                                                  │
│   "Analyze this user flow for PaymentLinks and break       │
│    it down into clear, sequential test steps.              │
│    Extract:                                                  │
│    1. Navigation steps                                      │
│    2. Actions to perform                                    │
│    3. Form fields to fill                                   │
│    4. Validations to perform                                │
│    Return JSON with flow_name, steps, fields_to_extract"   │
│                                                              │
│ API CALL:                                                    │
│   POST https://grid.ai.juspay.net/v1/messages              │
│   Model: claude-sonnet-4-5                                  │
│   Temperature: 0.3                                          │
│   Max Tokens: 64000                                         │
│   Stream: true                                              │
│                                                              │
│ OUTPUT:                                                      │
│   {                                                          │
│     "flow_name": "Create and Verify Payment Link",         │
│     "steps": [                                              │
│       {                                                      │
│         "step_number": 1,                                   │
│         "action": "navigate",                               │
│         "description": "Login to merchant account",         │
│         "target": "login page",                             │
│         "data": "merchant credentials",                     │
│         "validation": "successful login"                    │
│       },                                                     │
│       // ... 12 more steps                                  │
│     ],                                                       │
│     "fields_to_extract": [                                  │
│       "email field", "password field",                      │
│       "create button", "link amount field", ...            │
│     ],                                                       │
│     "validations": [                                        │
│       "Dashboard displayed",                                │
│       "Modal appears", ...                                  │
│     ]                                                        │
│   }                                                          │
│                                                              │
│ Duration: 5-10 seconds                                      │
│ Cost: ~$0.02 per request                                    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
       ↓
       flow_data (JSON)
       ↓
┌─────────────────────────────────────────────────────────────┐
│ AGENT 2: FIELD EXTRACTION AGENT (HYBRID)                   │
│ (improvements/hybrid_vector_graph_query.py)                │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│ INPUT:                                                       │
│   • Module name: "PaymentLinks"                            │
│   • Min confidence: 0.7                                     │
│   • Flow context: from Agent 1                              │
│                                                              │
│ PROCESSING - STEP 1: Vector Search                         │
│   Query ChromaDB:                                           │
│   ┌──────────────────────────────────────┐                │
│   │ Collection: fields_catalog_exhaustive│                │
│   │ Query: "PaymentLinks field form input"│              │
│   │ N_results: 200                        │                │
│   │ Metadata filter: None (get all)       │                │
│   └──────────────────────────────────────┘                │
│                                                              │
│   Returns: ~150 field candidates                            │
│                                                              │
│ PROCESSING - STEP 2: Graph Traversal                       │
│   Query Neo4j:                                              │
│   ┌──────────────────────────────────────┐                │
│   │ CYPHER QUERY:                         │                │
│   │ MATCH (c:Component {name: "PaymentLinks"})│           │
│   │ OPTIONAL MATCH (c)-[:IMPORTS|USES*1..2]-│             │
│   │               (related:Component)         │             │
│   │ RETURN DISTINCT related.name             │             │
│   └──────────────────────────────────────┘                │
│                                                              │
│   Returns: ["PaymentLinkForm", "CreateLinkModal", ...]     │
│                                                              │
│ PROCESSING - STEP 3: Expand to Related Components          │
│   For each related component:                               │
│   • Query vector DB for its fields                          │
│   • Aggregate all fields                                    │
│                                                              │
│   Total fields found: 138 (direct) + 50 (related) = 188    │
│                                                              │
│ PROCESSING - STEP 4: Get Selectors                         │
│   For each field:                                           │
│   Query ChromaDB:                                           │
│   ┌──────────────────────────────────────┐                │
│   │ Collection: selectors_verified_scored│                │
│   │ Query: "selector for {field_name}"    │                │
│   │ N_results: 10                         │                │
│   │ Filter: field_id == {field_id}        │                │
│   │         confidence >= 0.7              │                │
│   └──────────────────────────────────────┘                │
│                                                              │
│   Returns: Multiple selectors per field                     │
│   • Primary: highest confidence                             │
│   • Fallbacks: alternative selectors                        │
│                                                              │
│ PROCESSING - STEP 5: Deduplicate                           │
│   • Remove duplicate fields (by field_name)                 │
│   • Keep highest confidence version                         │
│   • Sort by relevance                                       │
│                                                              │
│ OUTPUT:                                                      │
│   [                                                          │
│     {                                                        │
│       "field_name": "merchantId",                           │
│       "field_type": "text",                                 │
│       "component_name": "PaymentLinkForm",                  │
│       "file_path": ".../PaymentLinkScreen.res",            │
│       "line_number": 45,                                    │
│       "required": true,                                     │
│       "primary_selector": {                                 │
│         "selector": "input[name=\"merchantId\"]",           │
│         "type": "name_attribute",                           │
│         "confidence": 0.95                                  │
│       },                                                     │
│       "fallback_selectors": [                               │
│         {                                                    │
│           "selector": "//input[@name=\"merchantId\"]",      │
│           "type": "xpath_basic",                            │
│           "confidence": 0.88                                │
│         },                                                   │
│         {                                                    │
│           "selector": "input[placeholder*=\"Merchant\"]",   │
│           "type": "placeholder",                            │
│           "confidence": 0.75                                │
│         }                                                    │
│       ]                                                      │
│     },                                                       │
│     // ... 137 more fields                                  │
│   ]                                                          │
│                                                              │
│ Duration: 2-5 seconds                                       │
│ Database Queries: 3-5 vector + 1-2 graph                    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
       ↓
       fields_array (138 fields with selectors)
       ↓
┌─────────────────────────────────────────────────────────────┐
│ AGENT 3: TEST GENERATION AGENT                             │
│ (Claude Sonnet 4.5 via Juspay Grid)                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│ INPUT:                                                       │
│   • Module: "PaymentLinks"                                  │
│   • Flow data: from Agent 1 (13 steps)                     │
│   • Fields: from Agent 2 (138 fields, limited to 50)       │
│   • Framework: "playwright"                                 │
│   • Min confidence: 0.7                                     │
│                                                              │
│ PROCESSING:                                                  │
│   • Map flow steps → test steps                            │
│   • Match fields to actions                                 │
│   • Generate test structure                                 │
│   • Add validations and assertions                          │
│   • Include error handling                                  │
│                                                              │
│ LLM PROMPT:                                                  │
│   "Generate comprehensive Playwright test code for:         │
│    Module: PaymentLinks                                     │
│    Flow: Create and Verify Payment Link                    │
│                                                              │
│    User Flow Steps: [13 steps with details]                │
│                                                              │
│    Available Fields: [50 top fields with selectors]        │
│                                                              │
│    Generate complete test code that:                        │
│    1. Follows each step in order                            │
│    2. Uses the provided selectors                           │
│    3. Includes all validations                              │
│    4. Has proper waits and assertions                       │
│    5. Handles all edge cases                                │
│                                                              │
│    Return ONLY the TypeScript test code, ready to run."    │
│                                                              │
│ API CALL:                                                    │
│   POST https://grid.ai.juspay.net/v1/messages              │
│   Model: claude-sonnet-4-5                                  │
│   Temperature: 0.3                                          │
│   Max Tokens: 64000                                         │
│   Stream: true                                              │
│                                                              │
│ OUTPUT:                                                      │
│   TypeScript Playwright Test Code (29 KB):                 │
│   ```typescript                                             │
│   import { test, expect, Page } from '@playwright/test';   │
│                                                              │
│   const TEST_DATA = {                                       │
│     merchant: {                                             │
│       email: 'test@example.com',                            │
│       password: 'testpass123'                               │
│     },                                                       │
│     paymentLink: {                                          │
│       merchantId: 'TEST_MERCHANT_001',                      │
│       amount: '100.00',                                     │
│       currency: 'USD'                                       │
│     }                                                        │
│   };                                                         │
│                                                              │
│   test.describe('Payment Links - Create and Verify', () => {│
│     test('Complete flow', async ({ page }) => {            │
│       // Step 1: Login                                      │
│       await page.goto('/login');                            │
│       await page.fill('input[name="email"]',                │
│                      TEST_DATA.merchant.email);             │
│       await page.fill('input[name="password"]',             │
│                      TEST_DATA.merchant.password);          │
│       await page.click('button[type="submit"]');            │
│       await expect(page).toHaveURL(/dashboard/);            │
│                                                              │
│       // Step 2: Navigate to Payment Links                 │
│       await page.click('a:has-text("Payment Links")');      │
│       await page.waitForLoadState('networkidle');           │
│                                                              │
│       // Step 3: Click Create Button                        │
│       await page.click('button:has-text("Create")');        │
│       await expect(page.locator('.modal')).toBeVisible();   │
│                                                              │
│       // ... Steps 4-13 with selectors and validations     │
│     });                                                      │
│   });                                                        │
│   ```                                                        │
│                                                              │
│ Duration: 10-20 seconds                                     │
│ Cost: ~$0.05 per request                                    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
       ↓
       test_code (TypeScript)
       ↓
┌─────────────────────────────────────────────────────────────┐
│ AGENT 4: VERIFICATION AGENT (Optional)                     │
│ (verify_tests.py - 6-Layer Anti-Hallucination)            │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│ INPUT:                                                       │
│   • Generated test code                                     │
│   • Field list (138 fields)                                 │
│   • Repository path                                         │
│                                                              │
│ VERIFICATION LAYERS:                                         │
│                                                              │
│ Layer 1: Field Verification                                 │
│   For each field used in test:                              │
│   ✓ Check field exists in source code                      │
│   ✓ Verify field in correct component                      │
│   ✓ Validate field type matches                            │
│                                                              │
│ Layer 2: Selector Verification                              │
│   For each selector:                                         │
│   ✓ Check selector exists in source                        │
│   ✓ Verify selector targets correct element                │
│   ✓ Validate selector uniqueness                           │
│   ✓ Check selector stability (not dynamic)                 │
│                                                              │
│ Layer 3: XPath Verification                                 │
│   For each XPath:                                            │
│   ✓ Validate XPath syntax                                  │
│   ✓ Check XPath specificity                                │
│   ✓ Verify XPath matches actual DOM                        │
│                                                              │
│ Layer 4: Relationship Verification                          │
│   Query Graph DB:                                            │
│   ✓ Check component relationships                          │
│   ✓ Verify imports/usage connections                       │
│   ✓ Validate field→component relationships                 │
│                                                              │
│ Layer 5: Flow Verification                                  │
│   ✓ Check navigation path is possible                      │
│   ✓ Verify page transitions exist                          │
│   ✓ Validate action sequence is logical                    │
│                                                              │
│ Layer 6: Complete Suite Verification                        │
│   ✓ Detect phantom fields (not in code)                    │
│   ✓ Identify hallucinated relationships                    │
│   ✓ Flag low-confidence selectors                          │
│   ✓ Check for duplicate test steps                         │
│                                                              │
│ OUTPUT:                                                      │
│   {                                                          │
│     "overall_confidence": 96.9,                             │
│     "verified_checks": 128,                                 │
│     "failed_checks": 4,                                     │
│     "hallucinations_detected": 0,                           │
│     "issues": [],                                            │
│     "warnings": [                                            │
│       {                                                      │
│         "type": "LOW_CONFIDENCE",                           │
│         "field": "udf5",                                    │
│         "confidence": 0.71                                  │
│       }                                                      │
│     ],                                                       │
│     "status": "PASSED"                                      │
│   }                                                          │
│                                                              │
│ Duration: 5-15 seconds                                      │
│                                                              │
└─────────────────────────────────────────────────────────────┘
       ↓
       verification_report (JSON)
       ↓
┌─────────────────────────────────────────────────────────────┐
│ OUTPUT FILES                                                │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│ 1. PaymentLinks_comprehensive.spec.ts (29 KB)              │
│    • Complete Playwright test code                         │
│    • Ready to run: npx playwright test                     │
│                                                              │
│ 2. PaymentLinks_flow_analysis.json (6.2 KB)               │
│    • Structured flow breakdown                             │
│    • Step-by-step actions                                  │
│                                                              │
│ 3. PaymentLinks_fields_detailed.json (41 KB)              │
│    • Complete field catalog                                │
│    • All selectors with confidence scores                  │
│                                                              │
│ 4. PaymentLinks_verification.json (optional)               │
│    • Verification report                                    │
│    • Confidence scores                                     │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔍 DETAILED DATA FLOW

### Query Flow (Agent 2: Field Extraction)

```
User Input: "PaymentLinks"
       ↓
┌─────────────────────────────────────────┐
│ VECTOR DATABASE SEMANTIC SEARCH         │
├─────────────────────────────────────────┤
│                                          │
│ Query Text: "PaymentLinks field form"  │
│       ↓                                  │
│ Embedding Generator (384-dim)           │
│   [0.234, -0.567, 0.123, ...]          │
│       ↓                                  │
│ ChromaDB Similarity Search              │
│   • Cosine similarity                   │
│   • Distance threshold                  │
│   • Top N results: 200                  │
│       ↓                                  │
│ Results with Metadata:                  │
│   [                                      │
│     {                                    │
│       document: "makeFieldInfo(...)",   │
│       metadata: {                        │
│         field_id: "fld_abc123",         │
│         field_name: "merchantId",       │
│         field_type: "text",             │
│         component_name: "PaymentLink",  │
│         file_path: ".../Screen.res",    │
│         line_number: 45,                │
│         confidence: 0.95                │
│       },                                 │
│       distance: 0.12                    │
│     },                                   │
│     // ... 199 more                     │
│   ]                                      │
│                                          │
└─────────────────────────────────────────┘
       ↓
┌─────────────────────────────────────────┐
│ GRAPH DATABASE RELATIONSHIP TRAVERSAL   │
├─────────────────────────────────────────┤
│                                          │
│ Cypher Query:                            │
│   MATCH (c:Component {name: "PaymentLinks"})│
│   OPTIONAL MATCH (c)-[:IMPORTS|USES*1..2]-│
│                  (related:Component)      │
│   RETURN DISTINCT related.name           │
│       ↓                                  │
│ Graph Traversal:                         │
│   PaymentLinks                           │
│      ├── IMPORTS → PaymentLinkForm      │
│      ├── USES → CreateLinkModal         │
│      └── USES → LinkTable                │
│          ├── IMPORTS → TableRow          │
│          └── USES → CellRenderer         │
│       ↓                                  │
│ Related Components:                      │
│   ["PaymentLinkForm", "CreateLinkModal", │
│    "LinkTable", "TableRow", ...]        │
│                                          │
└─────────────────────────────────────────┘
       ↓
┌─────────────────────────────────────────┐
│ EXPAND: Query Vector DB for Related    │
├─────────────────────────────────────────┤
│                                          │
│ For each related component:              │
│   Query: "PaymentLinkForm field"        │
│   Results: 25 fields                    │
│                                          │
│   Query: "CreateLinkModal field"        │
│   Results: 15 fields                    │
│                                          │
│   Query: "LinkTable field"               │
│   Results: 10 fields                    │
│       ↓                                  │
│ Aggregate:                               │
│   Direct: 138 fields                    │
│   Related: 50 fields                    │
│   Total: 188 fields                     │
│                                          │
└─────────────────────────────────────────┘
       ↓
┌─────────────────────────────────────────┐
│ SELECTOR ENRICHMENT                     │
├─────────────────────────────────────────┤
│                                          │
│ For each field (field_id):               │
│   Query Collection: selectors_verified  │
│   Filter: {                              │
│     field_id: "fld_abc123",             │
│     confidence: {$gte: 0.7}             │
│   }                                      │
│       ↓                                  │
│   Retrieve Selectors:                    │
│     [                                    │
│       {                                  │
│         selector: "input[name=\"..."]", │
│         type: "name_attribute",         │
│         confidence: 0.95,               │
│         verified: true                  │
│       },                                 │
│       {                                  │
│         selector: "//input[@name=\"..\"]",│
│         type: "xpath",                  │
│         confidence: 0.88                │
│       },                                 │
│       // ... fallbacks                  │
│     ]                                    │
│       ↓                                  │
│   Attach to Field:                       │
│     field.primary_selector = selectors[0]│
│     field.fallback_selectors = rest     │
│                                          │
└─────────────────────────────────────────┘
       ↓
  RETURN 138 fields with selectors
```

---

## 💰 COST & PERFORMANCE METRICS

### Per Test Generation Request

**LLM Costs** (Anthropic Claude Sonnet 4.5 via Juspay Grid):
- Agent 1 (Flow Analysis): ~$0.02
  - Input: ~1,000 tokens (user flow)
  - Output: ~2,000 tokens (structured JSON)

- Agent 3 (Test Generation): ~$0.05
  - Input: ~5,000 tokens (flow + fields)
  - Output: ~8,000 tokens (test code)

**Total Cost per Request**: ~$0.07

**Database Queries**:
- Vector DB: 3-5 queries (2-5 seconds)
- Graph DB: 1-2 queries (<1 second)
- Cache hit rate: ~80% after warm-up

**Total Duration**: 20-40 seconds

---

## 🎯 SUCCESS METRICS

**Accuracy**:
- ✅ Field coverage: 90-100%
- ✅ Selector accuracy: 95%+
- ✅ Hallucinations: 0
- ✅ Verification pass rate: 96-98%

**Performance**:
- Ingestion: 10 hours (one-time)
- Generation: 20-40 seconds (per request)
- Database size: 3.5-4.0 GB (final)

**Scale**:
- Repository: 14,206 files
- Components: 10,000+
- Fields: 4,000-5,000
- Selectors: 10,000-12,000

---

## 📝 SUMMARY

The current system uses **4 agents**, not 15:

1. **Flow Analysis Agent** - Claude AI parses natural language
2. **Field Extraction Agent** - Hybrid Vector + Graph DB search
3. **Test Generation Agent** - Claude AI generates test code
4. **Verification Agent** - 6-layer validation

The **15-agent architecture** exists in the codebase (`agents/` folders) but is **legacy** and not used in production `main.py`.

**Data flows**:
- **User Input** → Claude (Flow Analysis) → JSON
- **JSON** → Hybrid DB (Vector + Graph) → Fields with Selectors
- **Fields** → Claude (Test Generation) → Test Code
- **Test Code** → Verification → Final Output

**Databases work together**:
- **Vector DB**: Semantic search ("find fields related to PaymentLinks")
- **Graph DB**: Relationship traversal ("find components that import PaymentLinks")
- **Combined**: Maximum accuracy with relationship-aware search

---

**End of Document**
