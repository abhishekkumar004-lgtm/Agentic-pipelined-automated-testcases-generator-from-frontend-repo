# Pipeline Flows - Quick Reference

## Overview

`main.py` supports **2 main pipelines** with **3 execution modes**:

---

## 🔵 Pipeline 1: Standalone Test Generation (Original)

**Purpose:** Generate standalone Playwright/Selenium test files

### Flow

```
User Input (Module + Flow)
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 1: FLOW ANALYSIS                               │
│ - Parse user flow description                        │
│ - Break into steps (LLM)                             │
│ - Extract fields, actions, validations               │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 1.5: TEST CASE GENERATION                      │
│ - Generate 8-15 comprehensive test cases             │
│ - Coverage: happy path, edge cases, errors           │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 2: HYBRID DB QUERY                             │
│ - Vector search (semantic)                           │
│ - Graph traversal (relationships)                    │
│ - Find selectors for fields                          │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 2.5: FLOW VALIDATION                           │
│ - Validate test coverage                             │
│ - Add missing scenarios                              │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 3: INTELLIGENCE ENHANCEMENT (Agents)           │
│ - Navigation Intelligence                            │
│ - Failure Intelligence                               │
│ - Selector Enhancement                               │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 3.5: SELECTOR MAPPING                          │
│ - Map selectors to test cases                        │
│ - Generate missing XPaths from frontend repo         │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 4: TEST CODE GENERATION                        │
│ - Generate Playwright/Selenium code                  │
│ - Use real selectors from DB                         │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 4.5: BACKFEEDING (Quality Loop)                │
│ - Analyze test quality                               │
│ - Improve tests (3 iterations)                       │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 4.7: SELECTOR VERIFICATION                     │
│ - Verify selectors exist in frontend repo            │
│ - Regenerate invalid selectors                       │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 5: SAVE OUTPUTS                                │
│ - PaymentLinks_test.spec.ts                          │
│ - PaymentLinks_test_cases.json                       │
│ - PaymentLinks_fields.json                           │
│ - PaymentLinks_flow_analysis.json                    │
└──────────────────────────────────────────────────────┘
    ↓
OUTPUT: Standalone test files ready to run
```

### Command

```bash
python3 main.py \
  --module PaymentLinks \
  --summary "User creates payment link with amount and description"
```

### Output Files

```
generated_tests/
├── PaymentLinks_test.spec.ts          # Playwright/Selenium test code
├── PaymentLinks_test_cases.json       # Test cases with selectors
├── PaymentLinks_fields.json           # Fields from vector DB
└── PaymentLinks_flow_analysis.json    # Flow breakdown
```

### Time: ~40-70 seconds

---

## 🟢 Pipeline 2: Integrated Test Generation (New)

**Purpose:** Generate tests and integrate into existing data automation repo

### Flow

```
User Input (Module + Flow) OR PR ID
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 0: PR ANALYSIS (if PR mode)                    │
│ - Fetch PR diff from BitBucket                       │
│ - Analyze changes (files, UI elements, components)   │
│ - Detect affected modules                            │
│ - Generate user flow from PR                         │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASES 1-5: Same as Standalone Pipeline              │
│ (Flow analysis → Test generation → Code generation)  │
└──────────────────────────────────────────────────────┘
    ↓
┌──────────────────────────────────────────────────────┐
│ PHASE 6: INTEGRATION INTO AUTOMATION REPO ⭐          │
│                                                       │
│ Step 1: Find Existing Test File                      │
│   - Query automation repo vector DB                  │
│   - Find: src/testcase/ec_dashboard/.../test_*.py    │
│                                                       │
│ Step 2: Find Existing Page Object                    │
│   - Query automation repo vector DB                  │
│   - Find: src/pages/ec_dashboard/.../page.py         │
│                                                       │
│ Step 3: Read Existing Structure                      │
│   - Parse test file (AST)                            │
│   - Extract: class name, methods, dependencies       │
│   - Preserve: login, global variables                │
│                                                       │
│ Step 4: Merge New Tests                              │
│   - Add new test methods after existing              │
│   - Maintain pytest dependencies                     │
│   - Use existing page objects                        │
│   - Follow existing conventions                      │
│                                                       │
│ Step 5: Validate Flow                                │
│   ✓ Syntax check (AST parsing)                       │
│   ✓ Dependency validation                            │
│   ✓ Login method exists                              │
│   ✓ No circular dependencies                         │
│                                                       │
│ Step 6: Write File (with backup)                     │
│   - Create: test_payment_links.py.backup             │
│   - Update: test_payment_links.py                    │
└──────────────────────────────────────────────────────┘
    ↓
OUTPUT: Updated test file in automation repo
```

### Commands

**Manual Mode:**
```bash
python3 main.py \
  --module payment_links \
  --summary "Create payment link with expiry date" \
  --integrate-mode
```

**PR Mode (Automated):**
```bash
python3 main.py \
  --pr-mode \
  --pr-id 1234 \
  --integrate-mode
```

### What Gets Updated

```python
# BEFORE (existing file)
class TestPaymentLinks:
    def test_global_variables(self): ...      # ✅ PRESERVED
    def test_login(self, ...): ...            # ✅ PRESERVED
    def test_navigate_to_payment_link(self): ...  # ✅ PRESERVED
    def test_create_payment_link(self): ...   # ✅ PRESERVED

# AFTER (integrated)
class TestPaymentLinks:
    def test_global_variables(self): ...      # ✅ PRESERVED
    def test_login(self, ...): ...            # ✅ PRESERVED
    def test_navigate_to_payment_link(self): ...  # ✅ PRESERVED
    def test_create_payment_link(self): ...   # ✅ PRESERVED

    # ⭐ NEW TESTS ADDED BELOW ⭐
    @pytest.mark.dependency(depends=["TestPaymentLinks::test_login"])
    def test_create_payment_link_with_expiry_date(self): ...  # 🆕
    def test_verify_expiry_date_validation(self): ...         # 🆕
```

### Time: ~50-90 seconds (includes integration)

---

## 📊 Comparison

| Feature | Standalone | Integration | PR Mode |
|---------|-----------|-------------|---------|
| **Output** | New test files | Updated existing files | Updated existing files |
| **Test Count** | 8-15 (flow) | 8-15 (flow) | **2-50+ (per change)** |
| **Test Type** | Flow-based | Flow-based | **Independent** |
| **Login Logic** | Generate new | Reuse existing | Reuse existing |
| **Page Objects** | Generate new | Reuse existing | Reuse existing |
| **Dependencies** | New chain | Maintain existing | **No dependencies** |
| **Ready to Run** | Needs setup | ✅ Immediate | ✅ Immediate |
| **Repo Structure** | Standalone | Follows conventions | Follows conventions |
| **Backup** | ❌ | ✅ Auto-created | ✅ Auto-created |

---

## 🎯 Execution Modes

### Mode 1: Standalone (Default)

```bash
python3 main.py --module PaymentLinks --summary "..."
```

**Output:** `generated_tests/PaymentLinks_test.spec.ts`

### Mode 2: Integration

```bash
python3 main.py --module payment_links --summary "..." --integrate-mode
```

**Output:** Updates `src/testcase/ec_dashboard/.../test_payment_links.py`

### Mode 3: PR + Integration (Fully Automated)

```bash
python3 main.py --pr-mode --pr-id 1234 --integrate-mode
```

**What Happens:**
1. Fetches PR #1234 from BitBucket
2. Analyzes changes:
   - 3 UI elements added (description-input, expiry-date-picker, save-button)
   - 1 UI element removed (old-submit-button)
   - 1 component added (DatePickerComponent)
3. Detects module: `payment_links`
4. **Generates INDEPENDENT tests (5 tests, one per change)**:
   - TC_DESCRIPTION_INPUT
   - TC_EXPIRY_DATE_PICKER
   - TC_SAVE_BUTTON
   - TC_VERIFY_NO_OLD_SUBMIT_BUTTON
   - TC_DATEPICKERCOMPONENT_INTEGRATION
5. Maps selectors from vector DB
6. Integrates into existing test file

**Output:** Updates automation repo with 5 independent tests

**Key Difference:** PR mode generates **independent tests** (2-50+), not flow-based tests (8-15)

---

## 🔧 Prerequisites

### For Standalone Pipeline

```bash
# Required
export ANTHROPIC_API_KEY=sk-...
export FRONTEND_REPO_PATH=/path/to/frontend

# Build vector DB (one-time)
# (Already done if you built comprehensive_vector_db)
```

### For Integration Pipeline

```bash
# Additional requirements
export DATA_AUTOMATION_REPO_PATH=/Users/.../data-automation-testing

# Build automation repo vector DB (one-time)
python3 build_automation_repo_db.py \
  --repo-path $DATA_AUTOMATION_REPO_PATH
```

### For PR Mode

```bash
# Additional requirements
export BITBUCKET_USERNAME=your_username
export BITBUCKET_TOKEN=your_app_password
export BITBUCKET_WORKSPACE=your_workspace
export BITBUCKET_REPO_SLUG=your_repo
```

---

## 💡 Key Differences

### Standalone Pipeline
- **Goal:** Generate complete test files from scratch
- **Use Case:** New module testing, prototyping, standalone tools
- **Output:** Playwright/Selenium test files
- **Framework:** Playwright (default) or Selenium

### Integration Pipeline
- **Goal:** Enhance existing test suite
- **Use Case:** PR-based testing, continuous testing, team collaboration
- **Output:** Updated pytest files in automation repo
- **Framework:** Selenium (matches automation repo)

---

## 🚀 Quick Start

### First Time Setup

1. **Build automation repo DB:**
```bash
python3 build_automation_repo_db.py \
  --repo-path /Users/.../data-automation-testing
```

2. **Test with dry run:**
```bash
python3 main.py \
  --module payment_links \
  --summary "Test flow" \
  --integrate-mode \
  --dry-run
```

3. **Run for real:**
```bash
python3 main.py \
  --module payment_links \
  --summary "User creates payment link with amount" \
  --integrate-mode
```

---

## 📁 Architecture Summary

```
┌─────────────────────────────────────────────────────────┐
│                      MAIN.PY                             │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  Mode Selection:                                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  Standalone  │  │ Integration  │  │   PR Mode    │  │
│  │   Pipeline   │  │   Pipeline   │  │  (Auto)      │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│         │                 │                  │           │
│         └─────────┬───────┴──────────────────┘           │
│                   ↓                                      │
│  ┌─────────────────────────────────────────────────┐    │
│  │  Core Pipeline (Phases 1-5)                     │    │
│  │  - Flow Analysis                                │    │
│  │  - Hybrid DB Query                              │    │
│  │  - Intelligence Enhancement                     │    │
│  │  - Test Generation                              │    │
│  │  - Quality Validation                           │    │
│  └─────────────────────────────────────────────────┘    │
│                   │                                      │
│         ┌─────────┴─────────┐                            │
│         ↓                   ↓                            │
│  ┌─────────────┐   ┌──────────────────────┐             │
│  │  Save Files │   │  Integration Engine  │             │
│  │  (Phase 5)  │   │     (Phase 6)        │             │
│  └─────────────┘   └──────────────────────┘             │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 📝 Summary

- **One tool (`main.py`)**, **two pipelines**, **three modes**
- Standalone for new test files (Playwright/Selenium)
- Integration for existing automation repo (pytest/Selenium)
- PR mode for fully automated workflow
- All quality features work in both pipelines
- Integration preserves existing structure perfectly
