# 🚀 FULL END-TO-END ARCHITECTURE
## Test Intelligence Platform Architecture

> **Complete architecture for turning ReScript frontend repo + QA natural language flow → perfectly sequenced, navigable, executable end-to-end testcases with relative XPath, navigation correction, and feedback learning.**

---

## 🧱 1. SYSTEM OVERVIEW

```
┌──────────────────────────────────────────────────────────────┐
│                    Test Intelligence System                  │
├──────────────────────────────────────────────────────────────┤
│  A: Ingestion Layer                                           │
│  B: Core Knowledge Stores (Vector DB + Graph DB + Test DB)   │
│  C: Multi-Agent Test Generator Pipeline                       │
│  D: Navigation + XPath Engine                                 │
│  E: Feedback Loop (QA + Runtime + LLM Critic)                 │
└──────────────────────────────────────────────────────────────┘
```

This is divided into 5 major layers.

---

## 🧩 2. INGESTION LAYER (Frontend Repo → Knowledge)

*This runs once, and auto-updates on pushes.*

### 2.1 Hierarchical Chunking Engine
Breaks repo into smart chunks, not naive lines:

| Chunk Type | Example | Component |
|------------|---------|-----------|
| Sidebar.res | UI section | `<CreateForm>` block |
| Table definitions | columns, filters | |
| Hooks | data fetching logic | |
| Navigation routes | router config | |
| DOM extraction | JSX-like → semantic DOM | |

**Why hierarchical?**
The LLM can retrieve correct UI context for any module.

### 2.2 Component Import Graph Extraction
Build a graph of all connections:
```
LoginPage → Sidebar
Sidebar → MerchantMenu
MerchantMenu → TransactionsPage
TransactionsPage → Table
Table → RowActions
```

Stored in Neo4j.

**Why?**
To guarantee correct sequencing before validating XPath or interactions.

### 2.3 DOM Semantics Extraction
Extract all DOM elements:
- element type
- class names
- inner text
- onclick handlers
- conditions (when a button appears)
- nested hierarchy

Stored in Vector DB as:
```json
{
  "dom_label": "Create button inside Transactions table header",
  "selector_hints": [".create-btn", "button[text=Create]"],
  "appears_after": ["fetch_table_data"]
}
```

This supports semantic XPath generation later.

---

## 🧠 3. DATABASES REQUIRED

You need three DBs.

### 📌 3.1 Vector DB — Pinecone / Weaviate / Chroma
Stores:
- Chunked repo files
- Components
- DOM elements
- Navigation flows
- Generated testcases
- QA feedback embeddings
- Failure case embeddings

**Usage:**
LLMs use this to "understand the repo".

### 📌 3.2 Graph DB — Neo4j
Stores:
- Component import graph
- Navigation graph
- UI dependency graph ("button appears only after X")
- Route → Component graph

**Usage:**
Ensures that tests:
- follow the correct order
- don't click elements before they exist
- understand UI transitions

**Solves your main issue.**

### 📌 3.3 TestStore DB — Postgres
Stores:
- final testcases
- run results
- replay info
- feedback history
- selector reliability scoring

**Usage:**
The learning agent improves future tests.

---

## 🤖 4. MULTI-AGENT ARCHITECTURE (15 Agents Working Together)

### **Mode 1: Fresh Module Generation (Agents 1-10)**
```
User Input
 → Agent 1: Flow Understanding
   → Agent 2: Component Retriever
     → Agent 3: Navigation Sequencer
       → Agent 4: XPath Generator
         → Agent 5: Negative Test Generator
           → Agent 6: Test Composer
             → Agent 7: Test Script Generator
               → Agent 8: Coverage Analyzer
                 → Agent 9: Critic Agent
                   → Agent 10: Feedback Learner
```

### **Mode 2: PR-Based Evolution (Agents 11-15 + Core Agents)**
```
PR Input → Agent 11: PR Analyzer
        → Agent 12: Diff Processor
          → Agent 2: Component Retriever (updated)
            → Agent 13: Test Impact Analyzer
              → Agent 6: Test Composer (incremental)
                → Agent 14: Test Migrator
                  → Agent 7: Script Generator (delta changes)
                    → Agent 15: Regression Validator
                      → Agent 10: Feedback Learner
```

## 🧩 AGENT DETAILS (FULL)

### 🔹 Agent 1 — Flow Understanding Agent
Turns messy user flow into structured machine format.

**Input:**
```
"login → merchant → sidebar → open module → create → verify table…"
```

**Output:**
```json
{
  "module": "Transactions",
  "tasks": [
    "login_as_merchant",
    "navigate_sidebar:Transactions",
    "verify_table",
    "click_create",
    "enter_invalid_data",
    "validate_button_disabled",
    "enter_valid_data",
    "submit_form",
    "table_should_refresh"
  ]
}
```

### 🔹 Agent 2 — Component Retriever (Vector DB + Neo4j)
Finds all components, DOM structure, imports, and interactions.

**Output:**
```json
{
  "components": [
    "LoginForm", "Sidebar", "TransactionsTable",
    "CreateTransactionForm", "EditForm", "RowActions"
  ]
}
```

### 🔹 Agent 3 — Navigation Sequencer (Critical)
This solves your biggest issue:

> **Testcases expecting future elements before navigation happens.**

It creates valid ordered UI steps, based on:
- navigation graph
- route loader logic
- component loading conditions

**Example output:**
```json
[
  "open('/merchant')",
  "wait_for(LoginForm)",
  "enter username",
  "enter password",
  "click login",
  "wait_for_redirect('/dashboard')",
  "wait_for(Sidebar)",
  "click_sidebar('Transactions')",
  "wait_for(TransactionsTable)"
]
```

### 🔹 Agent 4 — Semantic XPath Generator
Generates robust relative XPath (since no data-ids).

**Input:**
```
"Create button inside Transactions module"
```

**Output:**
```json
{
  "primary": "//button[contains(., 'Create')]",
  "alt": "//div[contains(@class, 'header')]//button[1]",
  "semantic_label": "transactions_create_button"
}
```

Fallback hierarchy is stored in DB.

### 🔹 Agent 5 — Negative Scenario Generator
Expands based on domain knowledge + repo code.

**Outputs:**
```json
{
  "invalid_cases": ["empty fields", "wrong types", "max length exceed"],
  "ui_cases": ["button disabled until valid"],
  "api_cases": ["500", "400", "timeout"]
}
```

### 🔹 Agent 6 — Test Composer
Creates structured testcases:
- TC1: Login
- TC2: Navigation to Module
- TC3: Table Verification
- TC4: Create invalid
- TC5: Create valid
- TC6: Edit
- TC7: Delete

### 🔹 Agent 7 — Script Generator (Playwright/Selenium)
Produces runnable code with correct order + waits + relative XPaths.

### 🔹 Agent 8 — Coverage Analyzer
From Graph DB → detects missing flows.

### 🔹 Agent 9 — Critic Agent
Fixes flaky tests, incorrect waits, missing assertions.

### 🔹 Agent 10 — QA Feedback Learning Agent
Takes feedback such as:
```
Test failing: edit form loads slower; need extra wait.
```

Updates:
- Navigation graph
- XPath priority
- Test generator heuristics

Stored in Vector DB.

---

## 🎯 5. NAVIGATION SYSTEM (Critical Component)

This system guarantees correct realism of tests.

It uses:
- ✔ **Navigation Graph (Neo4j)** - Maps all pages → components → required flows.
- ✔ **Appearance Conditions** - Every DOM element gets: `appears_after: ["login_success", "module_loaded"]`
- ✔ **Sequencing Rules Engine** - Checks:
  - ❌ You cannot click Create before table loads
  - ❌ You cannot verify row before creating
  - ❌ You cannot edit before selecting
  - ✔ You must load sidebar before using it
  - ✔ You must login before navigating to modules
  - ✔ Table must refresh before verifying new rows

**100% deterministic**

---

## 🧭 6. RELATIVE XPATH ENGINE

Works even when modules have no IDs.

It uses:
- ✔ Text content
- ✔ Position in DOM
- ✔ Parent/child hierarchy
- ✔ CSS class heuristics
- ✔ Component graph context

**Example (Create):**
```html
<button class="primary create-btn">Create</button>
```

Generated hierarchy:
- primary selector
- alt selector
- fallback (position-based)

Stored as:
```json
{
  "label": "transactions_create_button",
  "selectors": [
    "//button[contains(., 'Create')]",
    "//button[contains(@class, 'create')]",
    "(//button)[3]"
  ],
  "confidence": 0.91
}
```

---

## 🔄 7. FEEDBACK LOOP (LEARNING SYSTEM)

- **QA Feedback** → Vector DB
- **Runtime Failures** → Graph DB
- **DOM Changes** → Auto re-indexing

**Flow:**
```
Test Run → Fail → Captured Screenshot → DOM Extracted
→ Agent 10 Repairs Selector → Updates Vector DB & Test DB
→ Next generation uses corrected path
```

This builds self-healing testcases.

---

## 🏛️ 8. FULL DEPLOYMENT ARCHITECTURE

```
Backend (FastAPI / Node)
├── Agent Orchestrator
├── Repo Ingestion Service
├── Test Generator Service
├── Feedback Service
│
├── Databases
│   ├── VectorDB
│   ├── GraphDB
│   ├── TestStoreDB
│
└── Frontend Dashboard (test runs, flows, coverage)
```

Each runs as a microservice.

---

## 📦 9. FILE/FOLDER STRUCTURE

```
/ingestion
    chunker.py
    dom_extractor.py
    repo_parser.py
    graph_builder.py

/agents
    # Core Agents (1-10)
    flow_understanding.py
    component_retriever.py
    navigation_sequencer.py
    xpath_generator.py
    negative_cases.py
    test_composer.py
    test_generator.py
    coverage_analyzer.py
    critic_agent.py
    feedback_agent.py

    # PR-Mode Agents (11-15)
    pr_analyzer.py
    diff_processor.py
    test_impact_analyzer.py
    test_migrator.py
    regression_validator.py

/databases
    vector/
    graph/
    teststore/

/runtime
    playwright_runner.py
    logs/
    screenshots/

/dashboard
    ui for flows, testcases, feedback

/github_integration
    pr_fetcher.py
    github_api.py
    change_tracker.py
```

---

## 🎭 10. TWO OPERATION MODES

The system supports two distinct operation modes:

### 🆕 Mode 1: Fresh Module Generation
**"Generate whole flow for module from scratch"**

**Input:** QA describes a complete user flow
```
"login → merchant → sidebar → open Transactions module → create → verify table → edit → delete"
```

**Flow:**
1. QA describes a flow for any module
2. Agents build complete structure from zero
3. Navigation agent ensures correct order
4. XPath agent generates stable selectors
5. Complete testcases generated covering entire module
6. Run tests
7. Failures feed learning agent
8. System improves next batch
9. Coverage agent suggests missing flows

**Output:** Complete E2E test suite for the entire module

---

### 🔄 Mode 2: PR-Based Test Evolution
**"QA provides PR number → analyze changes → update existing tests"**

**Input:** QA provides PR number
```
"PR #1234: Added validation to Create Transaction form + new bulk upload feature"
```

**Enhanced Agent Flow:**
```
PR Input → Agent 11: PR Analyzer → Agent 12: Diff Processor
  → Agent 2: Component Retriever (updated) → Agent 13: Test Impact Analyzer
    → Agent 6: Test Composer (incremental) → Agent 14: Test Migrator
      → Agent 7: Script Generator (delta changes)
        → Agent 15: Regression Validator
```

**New Specialized Agents:**

#### 🔹 Agent 11 — PR Analyzer
Fetches PR data and understands code changes.

**Input:**
```
"PR #1234"
```

**Process:**
- Fetches PR diff via GitHub API
- Identifies changed files/components
- Extracts new features/modifications
- Maps changes to existing test flows

**Output:**
```json
{
  "pr_number": "1234",
  "changed_components": ["CreateTransactionForm", "ValidationRules"],
  "new_features": ["bulk_upload", "enhanced_validation"],
  "modified_flows": ["create_transaction", "form_validation"],
  "impact_scope": ["transactions_module", "validation_system"]
}
```

#### 🔹 Agent 12 — Diff Processor
Analyzes code diffs to understand functional changes.

**Output:**
```json
{
  "new_ui_elements": ["bulk-upload-button", "progress-indicator"],
  "modified_selectors": ["form validation messages"],
  "new_api_endpoints": ["/bulk-upload"],
  "changed_business_logic": ["validation rules updated"]
}
```

#### 🔹 Agent 13 — Test Impact Analyzer
Determines which existing tests need updates.

**Output:**
```json
{
  "tests_to_update": [
    "TC_Create_Transaction_Invalid_Data",
    "TC_Form_Validation"
  ],
  "tests_to_add": [
    "TC_Bulk_Upload_Success",
    "TC_Bulk_Upload_Validation"
  ],
  "tests_still_valid": [
    "TC_Login", "TC_Navigation"
  ]
}
```

#### 🔹 Agent 14 — Test Migrator
Updates existing test cases with new changes.

**Process:**
- Takes existing tests from TestStore DB
- Identifies outdated selectors/flows
- Updates navigation sequences
- Preserves test data and assertions
- Adds new test steps for new features

#### 🔹 Agent 15 — Regression Validator
Ensures changes don't break existing functionality.

**Output:**
- Updated test suite with both old and new tests
- Regression test recommendations
- Coverage gap analysis

**PR Mode Flow:**
1. **PR Analysis:** Get code changes and feature additions
2. **Impact Assessment:** Determine test update scope
3. **Test Retrieval:** Fetch existing tests from TestStore DB
4. **Incremental Updates:** Modify existing tests + add new tests
5. **Validation:** Ensure no functionality regressions
6. **Test Suite Evolution:** Deliver updated comprehensive test suite

**Key Benefits of PR Mode:**
- ✅ **Preserves existing test investments**
- ✅ **Only updates what's needed**
- ✅ **Maintains test history and context**
- ✅ **Faster than complete regeneration**
- ✅ **Catches regressions from changes**

---

## 🧩 11. HOW EVERYTHING WORKS TOGETHER

### **Mode 1 (Fresh):** Complete module testing from scratch
### **Mode 2 (PR-Based):** Intelligent test evolution with change analysis

**You get an intelligent, self-improving system that handles both greenfield testing and evolutionary updates.**

---

## 🔄 12. PR-BASED TEST UPDATING DETAILED FLOW

### **Enhanced Input Architecture:**
```
             ┌─────────────────────────────────────────┐
             │                 INPUT                    │
┌────────────┴────────────┬────────────────────────────┴───────────────┐
│  Mode A: Module + Flow  │   Mode B: PR Number (Diff-Based Updates)   │
└────────────┬────────────┴────────────────────────────┬───────────────┘
             ▼                                           ▼
   ┌────────────────────┐                     ┌────────────────────────┐
   │  Agent 1A: Flow     │                     │ Agent 1B: PR & Diff    │
   │ Understanding Agent │                     │ Analyzer Agent         │
   └────────────┬────────┘                     └─────────────┬──────────┘
                ▼                                            ▼
       (Agents 2–10 Proceed the Same for Both Modes) → Multi-Agent Pipeline
```

### **🔍 Agent 1B — PR & Diff Analyzer Agent (Detailed)**

**🎯 Purpose:**
Given a PR number, this agent:
- Fetches changed files using GitHub/GitLab/Bitbucket API
- Diffs the old vs new code
- Determines which components/DOM/navigation/routes/props/classes changed
- Fetches existing testcases for this module from TestStore DB
- Determines what needs updating vs generating

**🧠 Flow of PR & Diff Analyzer Agent:**

**Input Example:**
```
PR: #3291
```

**Process:**
1. **Fetch PR diff**
2. **Parse changed files**
3. **Update Graph DB component tree**
4. **Update Vector DB embeddings for changed chunks**
5. **Compare existing testcases with new structure**
6. **Decide update strategy**

**Output Example:**
```json
{
  "module": "Transactions",
  "changed_components": [
    "CreateTransactionForm",
    "RowActions"
  ],
  "breaking_changes": [
    "Create button moved to new parent div",
    "RowActions now uses dropdown menu"
  ],
  "affected_tests": [
    "TC4_Create_Invalid",
    "TC5_Create_Valid",
    "TC6_Edit",
    "TC7_Delete"
  ],
  "new_tests_required": [
    "Verify new dropdown icon appears",
    "Verify tooltip appears on hover"
  ]
}
```

### **🎭 Mode B: Test Updating Logic (Step by Step)**

After Agent 1B processes the PR:

#### **Agent 2 — Component Retriever (Updated Mode)**
- Pulls updated components based on PR diff
- Maps new component structure to existing tests

#### **Agent 3 — Navigation Sequencer (Update Mode)**
Checks navigation changes caused by PR.

**Example:**
```
PR moved Create button into a dropdown

Navigation Sequencer updates:

Before:
click("//button[contains(., 'Create')]")

After:
open("//div[contains(@class,'menu-icon')]")
click("//a[contains(., 'Create')]")
```

#### **Agent 4 — XPath Generator (Repair Mode)**
Checks which previous XPaths break:

**Example result:**
```json
{
  "invalid_xpath": "//button[contains(., 'Create')]",
  "suggested_replacement": "//a[contains(., 'Create')]",
  "confidence": 0.95,
  "fallback": "(//div[@class='dropdown']//a)[1]"
}
```

#### **Agent 6 — Test Composer (Update Mode)**
Updates testcases by:
- Patching changed steps
- Updating selectors
- Reordering navigation if needed
- Marking tests as deprecated
- Generating new tests for new features

#### **Agent 9 — Critic Agent (Validation Mode)**
Validates the changed tests so no regressions are introduced.

#### **Agent 10 — Feedback Learner (Evolution Mode)**
Stores the update so future PRs don't break the same tests.

### **🧪 Complete Example: PR Makes UI Changes**

**PR Changes:**
- Create button moved into a dropdown
- Edit form loads via modal instead of navigating

**System Automatically Updates:**

**Before:**
```javascript
click("//button[text()='Create']")
fill_form()
submit()
```

**After:**
```javascript
click("//div[@aria-label='Actions']")
click("//span[text()='Create']")
fill_form_modal()
submit_modal()
```

**Result:** System notices old tests fail → updates them automatically.

---

## 🗄️ 13. UPDATED DATABASE REQUIREMENTS

### **1. Vector DB (Enhanced)**
Now stores:
- Past testcases (for patching)
- PR diffs and change embeddings
- Updated component embeddings
- Test update history

### **2. Graph DB (Enhanced)**
Now stores:
- Versioned component relationships
- Test impact analysis graph
- PR change propagation paths

**Example:**
```
Component C changed → affects 4 tests → updates 2 navigation flows
```

### **3. TestStore DB (Enhanced)**
Stores:
- Testcase origins (flow-based or PR-based)
- Testcase version history
- Patched vs regenerated metadata
- PR-to-test mapping

**Schema Example:**
```sql
CREATE TABLE test_versions (
    test_id UUID,
    pr_number INTEGER,
    version INTEGER,
    change_type ENUM('generated', 'updated', 'repaired'),
    original_xpath TEXT,
    updated_xpath TEXT,
    confidence_score FLOAT
);
```

---

## 🧭 14. COMPLETE FLOW FOR PR-BASED TEST GENERATION

```
QA gives PR # →
    Agent 1B loads diff →
        Update Vector DB & Graph DB →
            Identify affected modules →
                Retrieve existing tests →
                    Regenerate only needed ones →
                        Update selectors/navigation →
                            Critic Agent validates →
                                Save updated tests →
                                    Run tests automatically
```

**Result = Self-maintaining test suite**

### **🎯 Key Benefits of PR-Based Mode:**
- ✅ **Automatic test maintenance** - Tests update themselves
- ✅ **Preserve test investment** - Only update what's needed
- ✅ **Zero test debt** - No broken tests accumulating
- ✅ **Faster feedback** - QA gets updated tests immediately
- ✅ **Regression protection** - Changes validated against existing flows
- ✅ **Smart evolution** - System learns from each PR

---

## 🚀 What's Next?

I can now generate:
- ✔ **Full architecture diagram (visual)**
- ✔ **PR-based agent pseudocode**
- ✔ **Updated folder structure**
- ✔ **Database schema for storing PR diffs & testcase versions**
- ✔ **The entire orchestrated multi-agent workflow code**
- ✔ **GitHub API integration modules**
- ✔ **Complete test migration and update algorithms**

Just say: **"Generate full code architecture"**