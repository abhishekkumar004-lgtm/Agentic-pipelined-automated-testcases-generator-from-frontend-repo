# 🎯 Main Python Files - Complete Reference

## ✅ All Essential Files Present and Verified

---

## 1️⃣ DATABASE SETUP & INGESTION

### **setup_comprehensive_database.py** (10 KB)
**Purpose:** Initial setup of Vector DB + Graph DB structure

**What it does:**
- Creates 18 ChromaDB collections
- Initializes Neo4j Graph DB schema
- Sets up PostgreSQL TestStore
- Prepares database for ingestion

**Usage:**
```bash
python3 setup_comprehensive_database.py
```

**When to use:** Run ONCE before first-time ingestion

---

### **run_comprehensive_ingestion.py** (7.4 KB)
**Purpose:** Ingest frontend repository into Vector DB + Graph DB

**What it does:**
- Scans frontend repository files (.res, .tsx, .ts, .jsx, .js)
- Extracts components, functions, fields, JSX elements
- Stores in 18 ChromaDB collections (multi-level storage)
- Builds relationship graph in Neo4j
- Generates 10 selector candidates per field
- Saves relationship graph to disk

**Usage:**
```bash
# Full repository ingestion
python3 run_comprehensive_ingestion.py \
  --repo /path/to/rescript-euler-dashboard

# Module-specific ingestion
python3 run_comprehensive_ingestion.py \
  --repo /path/to/repo \
  --module PaymentLinks
```

**When to use:**
- After setup_comprehensive_database.py
- When frontend code changes significantly
- To update Vector DB with new components/fields

**Output:**
- `comprehensive_vector_db/` folder populated (2.9 GB)
- `comprehensive_vector_db/relationship_graph.json` created
- Statistics logged (files, components, fields extracted)

---

## 2️⃣ MAIN AGENTIC PIPELINES

### **main.py** (39 KB) ⭐ PRIMARY ENTRY POINT
**Purpose:** Main test generation pipeline (User Flow based)

**What it does:**
- **INPUT:** User provides module name + flow description
- **PROCESS:**
  - Hybrid DB Query (Vector + Graph combined)
  - 8 Phases with quality assurance
  - 6 specialized agents (optional)
  - High-quality test case generation (8-15 cases)
  - Flow completeness validation
  - Selector retrieval and verification
  - Backfeeding loop (3 iterations)
  - Dynamic XPath generation from repo
- **OUTPUT:**
  - Playwright test code (.spec.ts)
  - Test cases JSON with verified selectors
  - Flow analysis JSON
  - Fields catalog JSON

**Usage:**
```bash
# Simple mode (default, fast)
python3 main.py \
  --module PaymentLinks \
  --summary "Click Create Link button and fill amount with 100"

# Agent mode (maximum quality)
python3 main.py \
  --module PaymentLinks \
  --summary "Complex workflow with validation" \
  --use-agents

# With custom settings
python3 main.py \
  --module PaymentLinks \
  --summary "Your flow description" \
  --output ./my_tests \
  --min-confidence 0.8 \
  --use-agents
```

**Environment Variables Used (from .env):**
- `FRONTEND_REPO_PATH` - For XPath generation and selector verification
- `MAX_BACKFEED_ITERATIONS` - Number of backfeed iterations (default: 3)

**Phases:**
1. Flow Analysis (Agent 1, 2)
2. Hybrid DB Query (Vector + Graph)
3. High-Quality Test Case Generation
4. Flow Completeness Validation
5. Intelligence Enhancement (Agents 3, 4, 5)
6. Selector Mapping
7. Dynamic XPath Generation
8. Test Code Generation (Agent 6)
9. Backfeeding & Improvement (3 iterations)
10. Selector Verification in Repo

**When to use:**
- Primary test generation method
- When you know the user flow
- For manual test creation

---

### **pr_test_generator_simple.py** (32 KB) ⭐ PR-BASED ENTRY POINT
**Purpose:** Generate tests from Pull Request changes

**What it does:**
- **INPUT:** User provides BitBucket PR number
- **PROCESS:**
  - Fetches PR diff from BitBucket
  - Analyzes code changes (added/modified lines)
  - Detects features added (fields, buttons, forms, etc.)
  - Generates targeted test cases based on changes
  - Small changes (<50 lines): 3-5 focused tests
  - Large changes (50+ lines): 10-20 comprehensive tests
- **OUTPUT:**
  - Test cases tailored to PR changes
  - Playwright test code
  - Change analysis report

**Usage:**
```bash
# Using environment variables (from .env)
python3 pr_test_generator_simple.py \
  --pr-number 1234

# With explicit credentials
python3 pr_test_generator_simple.py \
  --pr-number 1234 \
  --username "Your Name" \
  --token "YOUR_BITBUCKET_TOKEN" \
  --repo-slug "your-repo" \
  --workspace "your-workspace"
```

**Environment Variables Used (from .env):**
- `BITBUCKET_USERNAME` - BitBucket username
- `BITBUCKET_TOKEN` - BitBucket app password/token
- `FRONTEND_REPO_PATH` - For selector verification

**When to use:**
- CI/CD pipeline integration
- Automated test generation from PRs
- When you want tests specific to code changes

**Key Features:**
- Smart change detection (small vs large changes)
- Feature-based test generation
- Automatic test prioritization
- Integration with BitBucket API

---

## 3️⃣ UTILITY FILE

### **verify_tests.py** (6.8 KB)
**Purpose:** Verify generated test selectors exist in actual code

**What it does:**
- Reads generated test cases JSON
- Extracts all selectors
- Searches frontend repository using grep
- Reports which selectors are found/missing
- Suggests fixes for missing selectors

**Usage:**
```bash
python3 verify_tests.py \
  --test-cases ./generated_tests/PaymentLinks_test_cases.json \
  --repo /path/to/frontend/repo
```

**When to use:**
- After test generation
- To validate selector accuracy
- Before running Playwright tests

---

## 4️⃣ DATABASE SYSTEM FILES (Core Infrastructure)

### **improvements/comprehensive_vector_graph_system.py** (77 KB)
**Purpose:** Core database system - Vector DB + Graph DB management

**What it implements:**
- **18 ChromaDB Collections:**
  1. files_complete - Whole files
  2. components_detailed - React components
  3. functions_granular - Functions/methods
  4. blocks_precise - Code blocks
  5. lines_contextual - Individual lines
  6. ast_nodes_complete - AST nodes
  7. fields_catalog_exhaustive - Form fields
  8. selectors_verified_scored - Selectors with confidence
  9. jsx_elements_complete - JSX elements
  10. imports_complete_graph - Import statements
  11. patterns_library_complete - Reusable patterns
  12. sections_structure_detailed - Form sections
  13. validation_rules_complete - Validation logic
  14. event_handlers_complete - Event handlers
  15. state_patterns_complete - State management
  16. api_interactions_complete - API calls
  17. dom_snapshots_mapped - DOM snapshots
  18. relationships_index - Relationship metadata

- **In-Memory Graph Database:**
  - Nodes: File, Component, Function, FormField, JSXElement, Selector
  - Relationships: CONTAINS, IMPORTS, USES, HAS_FIELD, HAS_SELECTOR, etc.
  - Persisted to: `comprehensive_vector_db/relationship_graph.json`

**Key Methods:**
- `ingest_repository_comprehensive()` - Main ingestion
- `query_fields_for_module()` - Query fields by module
- `_generate_all_selector_candidates()` - Generate 10 selectors per field
- `_build_complete_relationship_graph()` - Build Neo4j-style graph

**Used by:**
- run_comprehensive_ingestion.py
- main.py
- pr_test_generator_simple.py

---

### **improvements/hybrid_vector_graph_query.py** (6.4 KB)
**Purpose:** Hybrid query system combining Vector + Graph DB

**What it does:**
- **Step 1:** Vector semantic search (finds similar fields)
- **Step 2:** Graph relationship traversal (finds related components)
- **Step 3:** Expand to related component fields
- **Step 4:** Get selectors for all fields
- **Step 5:** Deduplicate and rank by confidence

**Key Method:**
```python
query_fields_with_relationships(
    module_name: str,
    min_confidence: float = 0.7
) -> List[Dict]
```

**Example:**
- Input: "PaymentLinks"
- Vector search: 200 fields
- Graph traversal: 5 related components
- Expand: 60 more fields
- Deduplicate: 154 unique fields with selectors

**Used by:**
- main.py (Phase 2 - Hybrid DB Query)
- All agents that need field data

---

## 📊 Complete Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    ONE-TIME SETUP                               │
├─────────────────────────────────────────────────────────────────┤
│  1. setup_comprehensive_database.py                             │
│     └─ Creates DB structure (18 collections)                    │
│                                                                 │
│  2. run_comprehensive_ingestion.py                              │
│     └─ Ingests frontend repo → Vector DB + Graph DB            │
│     └─ Output: comprehensive_vector_db/ (2.9 GB)                │
└─────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                 TEST GENERATION (Choose one)                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Option A: main.py (User Flow based) ⭐ PRIMARY                 │
│  ────────────────────────────────────                           │
│  Input: Module name + Flow description                          │
│  Process:                                                       │
│    - Hybrid DB Query (Vector + Graph)                           │
│    - 6 Agents (optional)                                        │
│    - 8 Phases with QA                                           │
│    - Backfeeding (3 iterations)                                 │
│    - Selector verification                                      │
│  Output:                                                        │
│    - PaymentLinks_test.spec.ts                                  │
│    - PaymentLinks_test_cases.json (with selectors)              │
│    - PaymentLinks_flow_analysis.json                            │
│    - PaymentLinks_fields.json                                   │
│                                                                 │
│  OR                                                             │
│                                                                 │
│  Option B: pr_test_generator_simple.py (PR based)               │
│  ──────────────────────────────────────────────                 │
│  Input: PR number                                               │
│  Process:                                                       │
│    - Fetch PR diff from BitBucket                               │
│    - Analyze code changes                                       │
│    - Detect features added                                      │
│    - Generate targeted tests                                    │
│  Output:                                                        │
│    - Test cases specific to PR changes                          │
│    - Playwright test code                                       │
└─────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                      VERIFICATION                               │
├─────────────────────────────────────────────────────────────────┤
│  verify_tests.py                                                │
│  └─ Verifies selectors exist in actual code                     │
└─────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                    RUN TESTS                                    │
├─────────────────────────────────────────────────────────────────┤
│  npx playwright test generated_tests/PaymentLinks_test.spec.ts  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎯 Quick Command Reference

### **1. Setup (One-time)**
```bash
# Step 1: Create DB structure
python3 setup_comprehensive_database.py

# Step 2: Ingest frontend repo
python3 run_comprehensive_ingestion.py \
  --repo /path/to/rescript-euler-dashboard
```

### **2. Generate Tests - User Flow Method**
```bash
# Simple mode (fast, default)
python3 main.py \
  --module PaymentLinks \
  --summary "Click Create Link and fill amount 100"

# Agent mode (maximum quality)
python3 main.py \
  --module PaymentLinks \
  --summary "Complex workflow" \
  --use-agents
```

### **3. Generate Tests - PR Method**
```bash
# From PR changes
python3 pr_test_generator_simple.py \
  --pr-number 1234
```

### **4. Verify Tests**
```bash
python3 verify_tests.py \
  --test-cases ./generated_tests/PaymentLinks_test_cases.json \
  --repo /path/to/frontend/repo
```

### **5. Run Tests**
```bash
npx playwright test generated_tests/PaymentLinks_test.spec.ts
```

---

## ✅ Summary

**All 7 essential Python files are present:**

1. ✅ `setup_comprehensive_database.py` - DB setup
2. ✅ `run_comprehensive_ingestion.py` - DB ingestion
3. ✅ `main.py` - Main pipeline (user flow) ⭐
4. ✅ `pr_test_generator_simple.py` - PR-based pipeline ⭐
5. ✅ `verify_tests.py` - Verification utility
6. ✅ `improvements/comprehensive_vector_graph_system.py` - DB core
7. ✅ `improvements/hybrid_vector_graph_query.py` - Hybrid query

**Two entry points for test generation:**
- **main.py** → For manual test creation from user flow descriptions
- **pr_test_generator_simple.py** → For automated test creation from PRs

**Both use the same underlying infrastructure:**
- Hybrid DB Query (Vector + Graph)
- 18 ChromaDB collections
- Selector verification
- Dynamic XPath generation

**Ready for production use!** 🚀
