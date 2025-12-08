# 🚀 Complete Test Generation Pipeline Guide

## Table of Contents

1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Two Main Operating Modes](#two-main-operating-modes)
4. [Complete Pipeline Flow](#complete-pipeline-flow)
5. [Database Architecture](#database-architecture)
6. [CLI Arguments Reference](#cli-arguments-reference)
7. [Environment Variables](#environment-variables)
8. [Phase-by-Phase Breakdown](#phase-by-phase-breakdown)
9. [Usage Examples](#usage-examples)
10. [Advanced Features](#advanced-features)
11. [Troubleshooting](#troubleshooting)

---

## Overview

This is an intelligent E2E test generation and integration system that:

- **Analyzes** BitBucket PRs or user-provided flows
- **Generates** comprehensive test cases using AI + Vector DB + Graph DB
- **Creates** production-ready Selenium/Playwright tests
- **Integrates** intelligently into existing automation repositories

### Key Capabilities

✅ **Hybrid DB Query**: Vector (semantic) + Neo4j Graph (relationships)
✅ **Agent Pipeline**: 6 specialized AI agents for different tasks
✅ **Smart Integration**: Merges only new tests, avoids duplication
✅ **Multi-Source**: Pulls context from FE repo + automation repo
✅ **2-Tier Architecture**: Testcase files + Page Object files

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                    TEST GENERATION PIPELINE                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌───────────────┐      ┌──────────────────┐                      │
│  │   BitBucket   │      │  User Summary    │                      │
│  │   PR #12345   │      │  "Create deal    │                      │
│  └───────┬───────┘      │   and verify"    │                      │
│          │              └────────┬─────────┘                      │
│          └──────────────┬────────┘                                │
│                         ↓                                          │
│          ┌──────────────────────────────┐                         │
│          │   PR Change Analyzer         │                         │
│          │   • Extracts modules         │                         │
│          │   • Identifies UI changes    │                         │
│          │   • Generates test scenarios │                         │
│          └──────────────┬───────────────┘                         │
│                         ↓                                          │
│  ╔══════════════════════════════════════════════════════════╗     │
│  ║              DATABASE INITIALIZATION                     ║     │
│  ╠══════════════════════════════════════════════════════════╣     │
│  ║                                                          ║     │
│  ║  ┌────────────────────┐    ┌──────────────────────┐    ║     │
│  ║  │ FE Repo Vector DB  │    │ Automation Repo DB   │    ║     │
│  ║  │ 18 collections:    │    │ 3 collections:       │    ║     │
│  ║  │ • JSX elements     │    │ • Test files         │    ║     │
│  ║  │ • Components       │    │ • Page objects       │    ║     │
│  ║  │ • Buttons          │    │ • Common patterns    │    ║     │
│  ║  │ • Forms            │    └──────────────────────┘    ║     │
│  ║  │ • Modals           │                                ║     │
│  ║  └────────────────────┘                                ║     │
│  ║                                                          ║     │
│  ║  ┌────────────────────┐                                 ║     │
│  ║  │ Neo4j Graph DB     │                                 ║     │
│  ║  │ • Component links  │                                 ║     │
│  ║  │ • Navigation paths │                                 ║     │
│  ║  │ • Data flow        │                                 ║     │
│  ║  └────────────────────┘                                 ║     │
│  ╚══════════════════════════════════════════════════════════╝     │
│                         ↓                                          │
│  ╔══════════════════════════════════════════════════════════╗     │
│  ║              6 AI AGENTS (Parallel)                      ║     │
│  ╠══════════════════════════════════════════════════════════╣     │
│  ║ • Test Planner          • Navigation Intelligence        ║     │
│  ║ • Flow Generator        • Failure Intelligence           ║     │
│  ║ • Selector Generator    • Script Generator               ║     │
│  ╚══════════════════════════════════════════════════════════╝     │
│                         ↓                                          │
│          ┌──────────────────────────────┐                         │
│          │   Test Cases + Selectors     │                         │
│          │   + Scripts Generated        │                         │
│          └──────────────┬───────────────┘                         │
│                         ↓                                          │
│            ┌─────────────────────────┐                            │
│            │   OUTPUT MODE?          │                            │
│            └────────┬────────────────┘                            │
│                     │                                              │
│         ┌───────────┴──────────┐                                  │
│         ↓                      ↓                                   │
│  ┌──────────────┐      ┌──────────────────┐                      │
│  │ Standalone   │      │  Integration     │                      │
│  │ Mode         │      │  Mode            │                      │
│  │              │      │                  │                      │
│  │ Save to      │      │  Merge into      │                      │
│  │ ./generated  │      │  automation repo │                      │
│  └──────────────┘      └──────────────────┘                      │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Two Main Operating Modes

### **MODE 1: STANDALONE MODE** (Default)

#### What It Does
Generates **complete, self-contained test files** that can run immediately.

#### When to Use
- Quick test generation
- Prototyping new tests
- Learning/experimenting
- One-off test scenarios
- No existing automation repo

#### Output Structure
```
generated_tests/
├── ModuleName_test.py              # Complete test file (ready to run)
├── ModuleName_flow_analysis.json   # Flow breakdown with steps
├── ModuleName_test_cases.json      # Test case definitions
└── ModuleName_fields.json          # Selector mappings
```

#### Example File Generated
```python
# Deals_test.py - Complete Standalone Test
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestDeals:
    def setup_method(self):
        self.driver = webdriver.Chrome()

    def test_complete_flow(self):
        # Login
        self.driver.get("https://app.example.com")
        self.driver.find_element(By.ID, "username").send_keys("test")
        self.driver.find_element(By.ID, "password").send_keys("pass")
        self.driver.find_element(By.ID, "login-btn").click()

        # Navigate to Deals
        self.driver.find_element(By.XPATH, "//a[text()='Deals']").click()

        # Verify stage
        stage = self.driver.find_element(By.XPATH, "//div[@data-stage='agreement']")
        assert stage.is_displayed()

    def teardown_method(self):
        self.driver.quit()
```

#### Running Standalone Tests
```bash
# Generate
python main.py --pr-mode --pr-id 28106

# Run immediately
cd generated_tests
pytest Deals_test.py -v
```

---

### **MODE 2: INTEGRATION MODE** (--integrate-mode)

#### What It Does
**Intelligently merges** generated tests into existing automation repository files.

#### When to Use
- Extending existing test suites
- Maintaining consistent automation repo
- Following established patterns
- Team collaboration
- Production test suites

#### The Integration Process

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: PRE-GENERATION ANALYSIS (Phase 0.5)                    │
├─────────────────────────────────────────────────────────────────┤
│ • Query automation repo vector DB                              │
│ • Find existing test file for module                           │
│ • Extract existing test methods                                │
│ • Identify what's missing (gaps)                               │
│                                                                 │
│ Example:                                                        │
│   Found: src/testcase/ec_dashboard/deals/test_deals.py        │
│   Existing methods:                                             │
│     - test_login                                                │
│     - test_basic_navigation                                     │
│   Missing (gaps):                                               │
│     - test_agreement_execution_stage                            │
│     - test_move_deal_to_stage                                   │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: SMART GENERATION (Phases 1-5)                          │
├─────────────────────────────────────────────────────────────────┤
│ • Generate ONLY missing test cases                             │
│ • Use FE repo selectors from vector DB                         │
│ • Create complete standalone file first                        │
│                                                                 │
│ Example:                                                        │
│   Generated 2 NEW test cases (filling gaps):                   │
│     ✅ test_agreement_execution_stage                           │
│     ✅ test_move_deal_to_stage                                  │
│   Skipped (already exist):                                     │
│     ⏭️  test_login                                              │
│     ⏭️  test_basic_navigation                                   │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: 2-TIER TRANSFORMATION (Phase 6)                        │
├─────────────────────────────────────────────────────────────────┤
│ • Read standalone generated file                               │
│ • Extract test methods                                         │
│ • Transform to 2-tier architecture:                            │
│                                                                 │
│   TEST FILE (orchestration only):                              │
│   ┌─────────────────────────────────────────────┐            │
│   │ def test_agreement_execution_stage(self):    │            │
│   │     self.logger.info("Test coverage...")     │            │
│   │     deals_page.func_navigate()  ← calls page │            │
│   │     deals_page.func_verify()    ← calls page │            │
│   │     assert deals_page.func_check()           │            │
│   └─────────────────────────────────────────────┘            │
│                                                                 │
│   PAGE FILE (implementation):                                  │
│   ┌─────────────────────────────────────────────┐            │
│   │ def func_navigate(self):                     │            │
│   │     clk(self.driver, "//a[@href='/deals']") │            │
│   │     wait(self.driver, "//h1[text()='Deals']")│            │
│   │                                               │            │
│   │ def func_verify(self):                       │            │
│   │     elem = find(self.driver, "//div[@stage]")│            │
│   │     return elem.is_displayed()                │            │
│   └─────────────────────────────────────────────┘            │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: INTELLIGENT MERGE                                      │
├─────────────────────────────────────────────────────────────────┤
│ • Create backups (.backup files)                               │
│ • Add ONLY new methods to existing files                       │
│ • Preserve existing code (no modifications)                    │
│ • Use existing login/navigation patterns                       │
│ • Validate syntax                                              │
│                                                                 │
│ BEFORE:                          AFTER:                        │
│ ┌──────────────────┐            ┌──────────────────┐          │
│ │ test_deals.py    │            │ test_deals.py    │          │
│ ├──────────────────┤            ├──────────────────┤          │
│ │ test_login       │            │ test_login       │ existing │
│ │ test_navigation  │            │ test_navigation  │ existing │
│ │                  │     →      │ ─────────────────│          │
│ │                  │            │ test_agreement   │ NEW      │
│ │                  │            │ test_move_deal   │ NEW      │
│ └──────────────────┘            └──────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

#### Integration Mode Output

```
automation-repo/
├── src/
│   ├── testcase/
│   │   └── ec_dashboard/
│   │       └── deals/
│   │           ├── test_deals.py           # UPDATED (new methods added)
│   │           └── test_deals.py.backup    # BACKUP created
│   └── pages/
│       └── ec_dashboard/
│           └── deals/
│               ├── deals_page.py           # UPDATED (new functions added)
│               └── deals_page.py.backup    # BACKUP created
```

#### Before & After Comparison

**BEFORE Integration:**
```python
# automation-repo/src/testcase/ec_dashboard/deals/test_deals.py
from src.source.imports import *

@pytest.mark.usefixtures("setup")
class TestDeals:
    logger = LogGen.loggen()

    @pytest.mark.dependency()
    def test_global_variables(self):
        global lp, deals_page, cf
        lp = Login(self.driver, self.wait)
        deals_page = DealsPage(self.driver, self.wait)
        cf = CommonFunction(self.driver, self.wait)

    @pytest.mark.dependency(depends=["TestDeals::test_global_variables"])
    def test_login(self, tenant, entity, access, runenv, customConfig):
        self.logger.info("**** Test Coverage : Login flow ****")
        lp.func_login_using_token(moduleName='deals')

    @pytest.mark.dependency(depends=["TestDeals::test_login"])
    def test_basic_navigation(self):
        self.logger.info("**** Test Coverage : Navigate to deals ****")
        cf.navigate_to_module('Deals')
        assert deals_page.func_verify_page_loaded()
```

**AFTER Integration:**
```python
# automation-repo/src/testcase/ec_dashboard/deals/test_deals.py
from src.source.imports import *

@pytest.mark.usefixtures("setup")
class TestDeals:
    logger = LogGen.loggen()

    @pytest.mark.dependency()
    def test_global_variables(self):
        global lp, deals_page, cf
        lp = Login(self.driver, self.wait)
        deals_page = DealsPage(self.driver, self.wait)
        cf = CommonFunction(self.driver, self.wait)

    @pytest.mark.dependency(depends=["TestDeals::test_global_variables"])
    def test_login(self, tenant, entity, access, runenv, customConfig):
        self.logger.info("**** Test Coverage : Login flow ****")
        lp.func_login_using_token(moduleName='deals')

    @pytest.mark.dependency(depends=["TestDeals::test_login"])
    def test_basic_navigation(self):
        self.logger.info("**** Test Coverage : Navigate to deals ****")
        cf.navigate_to_module('Deals')
        assert deals_page.func_verify_page_loaded()

    # ═══════════════════════════════════════════════════════════
    # NEW METHODS ADDED BY INTEGRATION (from PR #28106)
    # ═══════════════════════════════════════════════════════════

    @pytest.mark.dependency(depends=["TestDeals::test_login"])
    @pytest.mark.high_priority
    def test_verify_agreement_execution_stage(self):
        """Verify agreement execution stage displays correctly"""
        self.logger.info("**** Test Coverage : Agreement execution stage display ****")

        # Use page object methods
        deals_page.func_navigate_to_potential_page()
        deals_page.func_wait_for_sales_funnel_load()

        # Verify stage is visible
        assert deals_page.func_verify_agreement_stage_visible()

        # Verify stage label
        stage_label = deals_page.func_get_agreement_stage_label()
        assert "Agreement Execution" in stage_label

        self.logger.info("✅ Agreement execution stage verified")

    @pytest.mark.dependency(depends=["TestDeals::test_verify_agreement_execution_stage"])
    @pytest.mark.high_priority
    def test_move_deal_to_agreement_stage(self):
        """Move a deal to agreement execution stage"""
        self.logger.info("**** Test Coverage : Move deal to agreement stage ****")

        # Select a deal from proposal stage
        deals_page.func_select_deal_by_stage("Proposal Sent")

        # Open lead editor
        deals_page.func_open_lead_editor()

        # Change stage to Agreement Execution
        deals_page.func_change_deal_stage("Agreement Execution")

        # Verify stage updated
        assert deals_page.func_verify_deal_stage_updated("Agreement Execution")

        # Verify deal appears in agreement column
        assert deals_page.func_verify_deal_in_agreement_column()

        self.logger.info("✅ Deal moved to agreement execution stage")
```

**Page File Also Updated:**
```python
# automation-repo/src/pages/ec_dashboard/deals/deals_page.py
class DealsPage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    # ... existing methods preserved ...

    # ═══════════════════════════════════════════════════════════
    # NEW METHODS ADDED BY INTEGRATION
    # ═══════════════════════════════════════════════════════════

    def func_navigate_to_potential_page(self):
        """Navigate to Potential page in merchant observability"""
        clk(self.driver, "//a[@href='/merchant-observability/potential']")
        wait(self.driver, "//h1[contains(text(), 'Potential')]")

    def func_wait_for_sales_funnel_load(self):
        """Wait for sales funnel to fully load"""
        wait(self.driver, "//div[@data-testid='sales-funnel-container']")
        waitUntilNot(self.driver)  # Wait for loading spinner

    def func_verify_agreement_stage_visible(self):
        """Verify agreement execution stage is visible in funnel"""
        try:
            stage = find(self.driver, "//div[@data-stage='agreement-execution']")
            return stage.is_displayed()
        except:
            return False

    def func_get_agreement_stage_label(self):
        """Get the label text of agreement execution stage"""
        stage_label = find(self.driver, "//div[@data-stage='agreement-execution']//span[@class='stage-label']")
        return stage_label.text

    def func_select_deal_by_stage(self, stage_name):
        """Select first deal from a specific stage"""
        deal = find(self.driver, f"//div[@data-stage='{stage_name}']//div[@class='deal-card'][1]")
        clk(self.driver, deal)

    def func_open_lead_editor(self):
        """Open the lead editor modal"""
        clk(self.driver, "//button[@data-testid='edit-lead-btn']")
        wait(self.driver, "//div[@data-testid='lead-editor-modal']")

    def func_change_deal_stage(self, new_stage):
        """Change deal stage in lead editor"""
        dropdown = find(self.driver, "//select[@data-testid='stage-dropdown']")
        scroll(self.driver, dropdown)
        dropdown.select_by_visible_text(new_stage)
        clk(self.driver, "//button[@data-testid='save-stage-btn']")
        waitUntilNot(self.driver)

    def func_verify_deal_stage_updated(self, expected_stage):
        """Verify deal stage was updated successfully"""
        wait(self.driver, "//div[@class='success-toast']")
        current_stage = find(self.driver, "//span[@data-testid='current-stage']").text
        return expected_stage in current_stage

    def func_verify_deal_in_agreement_column(self):
        """Verify deal appears in agreement execution column"""
        try:
            deal = find(self.driver, "//div[@data-stage='agreement-execution']//div[@class='deal-card']")
            return deal.is_displayed()
        except:
            return False
```

#### Integration Benefits

| Feature | Standalone Mode | Integration Mode |
|---------|----------------|------------------|
| **Speed** | ⚡ Fast | 🐢 Slower (more steps) |
| **Output** | Single file | Multiple files updated |
| **Reusability** | Low | High (uses existing patterns) |
| **Duplication** | Can duplicate | Avoids duplication |
| **Maintenance** | Separate files | Unified codebase |
| **Team Use** | Individual | Collaborative |
| **Safety** | N/A | Creates backups |

---

## Complete Pipeline Flow

### **Full Phase Breakdown**

```
┌─────────────────────────────────────────────────────────────────┐
│ INITIALIZATION                                                  │
├─────────────────────────────────────────────────────────────────┤
│ 1. Parse CLI arguments                                         │
│ 2. Load environment variables                                  │
│ 3. Initialize LLM client (Claude)                              │
│ 4. Connect to FE Repo Vector DB (18 collections)               │
│ 5. Connect to Neo4j Graph DB                                   │
│ 6. Initialize 6 AI agents                                      │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 0: PR ANALYSIS (if --pr-mode)                           │
├─────────────────────────────────────────────────────────────────┤
│ • Fetch PR from BitBucket                                      │
│ • Extract changed files                                        │
│ • Analyze diff for UI changes                                 │
│ • Identify affected modules                                   │
│ • Generate independent test scenarios                         │
│                                                                 │
│ Output:                                                         │
│   - Module: "Deals"                                            │
│   - Test scenarios: ["Verify stage display", "Move deal"]     │
│   - UI changes: 174 code changes detected                     │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 0.5: PRE-GENERATION ANALYSIS (if --integrate-mode)      │
├─────────────────────────────────────────────────────────────────┤
│ • Query automation repo vector DB                             │
│ • Find target test file (similarity search)                   │
│ • Find target page file                                       │
│ • Extract existing test methods                               │
│ • Extract existing page methods                               │
│ • Identify gaps (what's missing)                              │
│                                                                 │
│ Example Output:                                                 │
│   Target test file: src/testcase/ec_dashboard/deals/test_deals.py
│   Existing methods: [test_login, test_navigation]             │
│   Gaps to fill: [test_agreement_stage, test_move_deal]        │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 1: FLOW ANALYSIS                                         │
├─────────────────────────────────────────────────────────────────┤
│ Using: Test Planner Agent + Flow Generator Agent              │
│                                                                 │
│ • Query FE repo hybrid DB for module context                  │
│ • Analyze user flow description                               │
│ • Break down into sequential steps                            │
│ • Extract fields, validations, actions                        │
│                                                                 │
│ Output:                                                         │
│   flow_name: "Verify Agreement Execution Stage"               │
│   steps: [                                                     │
│     {step: 1, action: "navigate", target: "Potential Page"},  │
│     {step: 2, action: "verify", target: "Agreement Stage"}    │
│   ]                                                            │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 1.5+2: PARALLEL EXECUTION                                │
├─────────────────────────────────────────────────────────────────┤
│ Thread 1: Test Case Generation                                │
│   • Use PR scenarios OR flow analysis                         │
│   • Consider existing tests (from Phase 0.5)                  │
│   • Generate ONLY missing test cases                          │
│   • Avoid duplication                                          │
│                                                                 │
│ Thread 2: Database Query (FE Repo)                            │
│   • Hybrid query (Vector + Graph)                             │
│   • Get buttons, forms, fields, selectors                     │
│   • Find JSX elements, modals, components                     │
│                                                                 │
│ Output:                                                         │
│   Test cases: 8 generated (filling gaps)                      │
│   Fields found: 45 with selectors                             │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 2.5: VALIDATE FLOW COMPLETENESS (optional)              │
├─────────────────────────────────────────────────────────────────┤
│ • Compare test cases vs expected flow                         │
│ • Check coverage percentage                                   │
│ • Identify missing scenarios                                  │
│ • Generate additional cases if gaps found                     │
│                                                                 │
│ Output:                                                         │
│   Coverage: 95%                                                │
│   Missing scenarios: 1 edge case                              │
│   Additional cases generated: 2                                │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 3: INTELLIGENCE ENHANCEMENT (PARALLEL)                   │
├─────────────────────────────────────────────────────────────────┤
│ Thread 1: Enhanced Context Builder                            │
│   • Query all 18 FE repo collections                          │
│   • Get components, JSX, modals, buttons                      │
│                                                                 │
│ Thread 2: Navigation Intelligence                             │
│   • Analyze navigation patterns from Graph DB                 │
│   • Get transitions, routes, sidebar items                    │
│                                                                 │
│ Thread 3: Failure Intelligence                                │
│   • Suggest failure scenarios                                 │
│   • Edge cases, error handling                                │
│                                                                 │
│ Then: Selector Generator                                       │
│   • Enhance selectors with confidence scores                  │
│                                                                 │
│ Output:                                                         │
│   Components: 23 found                                         │
│   Navigation steps: 5 identified                              │
│   Failure scenarios: 8 suggested                              │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 3.5: MAP SELECTORS TO TEST CASES                        │
├─────────────────────────────────────────────────────────────────┤
│ PRIORITY 1: Vector DB Stored Selectors (FAST)                 │
│   • Query pre-stored selectors from 18 collections            │
│   • Instant retrieval, no parsing                             │
│                                                                 │
│ PRIORITY 2: Vector DB Code Chunks (MEDIUM)                    │
│   • Search code chunks in vector DB                           │
│   • Extract selectors from JSX/component code                 │
│   • Parse: data-testid, id, className                         │
│                                                                 │
│ PRIORITY 3: File Scanning (SLOW, OPTIONAL)                    │
│   • Scan actual FE repo files                                 │
│   • Only if --frontend-repo-path provided                     │
│   • Fallback when vector DB fails                             │
│                                                                 │
│ Output:                                                         │
│   Selectors mapped: 42/45                                     │
│   From stored: 35                                              │
│   From code chunks: 7                                          │
│   From file scan: 0 (skipped)                                 │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 4: TEST CODE GENERATION                                  │
├─────────────────────────────────────────────────────────────────┤
│ Using: Script Generator Agent                                 │
│                                                                 │
│ • Query FE repo DB for code patterns                          │
│ • Generate Selenium/Playwright code                           │
│ • Use real selectors from vector DB                           │
│ • Follow framework best practices                             │
│                                                                 │
│ Output:                                                         │
│   Framework: Selenium + pytest                                │
│   Lines of code: 450                                           │
│   Test methods: 8                                              │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 4.5: BACKFEEDING (optional, if --enable-backfeed)       │
├─────────────────────────────────────────────────────────────────┤
│ • Analyze test quality                                         │
│ • Find issues (missing selectors, too few steps)              │
│ • Iteratively improve (max 3 iterations)                      │
│ • Re-generate improved version                                │
│                                                                 │
│ Output:                                                         │
│   Iteration 1: Fixed 3 issues                                 │
│   Iteration 2: Fixed 1 issue                                  │
│   Iteration 3: No issues, done                                │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 4.7: VERIFY SELECTORS (optional, if --verify-selectors) │
├─────────────────────────────────────────────────────────────────┤
│ • Check selectors exist in actual FE repo files               │
│ • Regenerate invalid ones                                     │
│ • Requires --frontend-repo-path                               │
│                                                                 │
│ Output:                                                         │
│   Verified: 40/42 selectors                                    │
│   Regenerated: 2 invalid selectors                            │
└─────────────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 5: SAVE STANDALONE FILES                                 │
├─────────────────────────────────────────────────────────────────┤
│ • Save flow_analysis.json                                     │
│ • Save test_cases.json                                        │
│ • Save fields.json                                            │
│ • Save complete standalone test file (.py or .spec.ts)        │
│                                                                 │
│ Output Directory: ./generated_tests/                           │
│   ✅ Deals_test.py                                             │
│   ✅ Deals_flow_analysis.json                                  │
│   ✅ Deals_test_cases.json                                     │
│   ✅ Deals_fields.json                                         │
└─────────────────────────────────────────────────────────────────┘
                         ↓
                    ┌────────┐
                    │  MODE? │
                    └───┬────┘
                        │
         ┌──────────────┴──────────────┐
         ↓                             ↓
    STANDALONE                    INTEGRATION
    (Stop here)                   (Continue to Phase 6)
                                       ↓
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 6: INTEGRATION INTO AUTOMATION REPO                      │
├─────────────────────────────────────────────────────────────────┤
│ STEP 1: Parse Generated File                                  │
│   • Read standalone test file                                 │
│   • Extract test methods (skip test_login, test_global_vars)  │
│                                                                 │
│ STEP 2: Batch LLM Transformation                              │
│   • Send ALL methods to LLM in ONE call                       │
│   • Transform to 2-tier architecture:                         │
│     - Test methods: Only orchestration                        │
│     - Page methods: Full implementation                       │
│                                                                 │
│ STEP 3: Intelligent Merge                                     │
│   • Use target files from Phase 0.5                           │
│   • Create backups (.backup)                                  │
│   • Add ONLY new methods                                      │
│   • Preserve existing code                                    │
│   • Validate syntax                                           │
│                                                                 │
│ Output:                                                         │
│   ✅ Test file updated: test_deals.py                          │
│   ✅ Page file updated: deals_page.py                          │
│   ✅ Backups created                                           │
│   ✅ Methods added: 8 test methods, 12 page methods           │
└─────────────────────────────────────────────────────────────────┘
```

---

## Database Architecture

### **1. Frontend Repo Vector Database**

**Location:** `./comprehensive_vector_db`
**Purpose:** Stores FE repository code, components, selectors

#### Collections (18 total)

| Collection | Contents | Example |
|-----------|----------|---------|
| `jsx_elements_collection` | JSX code chunks | `<button data-testid="save-btn">` |
| `components_collection` | React/ReScript components | `module SaveButton = { ... }` |
| `buttons_collection` | Button elements | `{id: "submit", testid: "submit-btn"}` |
| `forms_collection` | Form elements | `<form data-testid="deal-form">` |
| `fields_collection` | Input fields | `<input data-testid="amount-input">` |
| `modals_collection` | Modal dialogs | `<Modal data-testid="confirm-modal">` |
| `tables_collection` | Table elements | `<table data-testid="deals-table">` |
| `dropdowns_collection` | Select/dropdown elements | `<select data-testid="stage-dropdown">` |
| `links_collection` | Links/navigation | `<a href="/deals">` |
| `api_calls_collection` | API endpoints | `fetchDeals(), updateStage()` |
| `state_management_collection` | State/reducers | `useState, reducer logic` |
| `routes_collection` | Route definitions | `/deals, /merchant-observability` |
| `navigation_patterns_collection` | Navigation logic | Sidebar clicks, page transitions |
| `data_flow_collection` | Data transformations | `mapDealData(), formatStage()` |
| `error_handling_collection` | Error patterns | `try-catch, error boundaries` |
| `test_ids_collection` | data-testid mappings | `save-btn → SaveButton` |
| `class_names_collection` | CSS classes | `.deal-card, .stage-label` |
| `custom_hooks_collection` | React hooks | `useDeals(), useStageUpdater()` |

#### Query Example
```python
# Find button by name
results = vector_system.buttons_collection.query(
    query_texts=["save button"],
    n_results=5
)

# Returns:
# {
#   'documents': ['<button data-testid="save-btn">Save</button>'],
#   'metadatas': [{'data-testid': 'save-btn', 'file': 'Deals.res'}]
# }
```

---

### **2. Neo4j Graph Database**

**URL:** `bolt://localhost:7687`
**Purpose:** Stores relationships between components

#### Nodes
- **Components**: React/ReScript components
- **Pages**: Route pages
- **Actions**: User actions
- **States**: Application states

#### Relationships
- `RENDERS`: Component renders another component
- `NAVIGATES_TO`: Action navigates to page
- `UPDATES`: Action updates state
- `DEPENDS_ON`: Component depends on another

#### Query Example
```cypher
// Find navigation path from Login to Deals
MATCH path = (start:Page {name: "Login"})-[*..5]->(end:Page {name: "Deals"})
RETURN path
```

---

### **3. Automation Repo Vector Database**

**Location:** `./automation_repo_vector_db`
**Purpose:** Stores existing automation repo tests and patterns

#### Collections (3 total)

| Collection | Contents | Example |
|-----------|----------|---------|
| `test_files_collection` | Test file code | `class TestDeals: def test_login...` |
| `page_objects_collection` | Page object code | `class DealsPage: def func_navigate...` |
| `common_patterns_collection` | Common utilities | `conftest.py, common_functions.py` |

#### Query Example
```python
# Find test file for "Deals" module
results = test_files_collection.query(
    query_texts=["Deals module tests"],
    n_results=3
)

# Returns:
# {
#   'metadatas': [{
#     'file_path': 'src/testcase/ec_dashboard/deals/test_deals.py',
#     'class_name': 'TestDeals',
#     'methods': ['test_login', 'test_navigate']
#   }]
# }
```

---

## CLI Arguments Reference

### **Basic Arguments**

```bash
--module TEXT                # Module name (e.g., "Deals", "PaymentLinks")
--summary TEXT               # User flow description
--output PATH                # Output directory (default: ./generated_tests)
--vector-db-path PATH        # FE repo vector DB path (default: ./comprehensive_vector_db)
```

### **Agent & Quality Arguments**

```bash
--use-agents                 # Use AI agent pipeline (default: enabled)
--simple-mode                # Disable agents, use simple LLM (faster, less accurate)
--min-confidence FLOAT       # Min selector confidence (default: 0.7)
--enable-backfeed            # Enable iterative improvement (slower, higher quality)
--max-backfeed-iterations N  # Max backfeed iterations (default: 3)
```

### **Selector Strategy Arguments**

```bash
--frontend-repo-path PATH    # FE repo path for file scanning (OPTIONAL)
                            # Default: reads from FRONTEND_REPO_PATH env
                            # Note: Vector DB is used by default, this is only
                            # for fallback file scanning

--skip-xpath-generation      # Skip file scanning, use Vector DB only (RECOMMENDED)
--verify-selectors          # Verify selectors in repo files (requires --frontend-repo-path)
```

### **PR Mode Arguments**

```bash
--pr-mode                    # Enable PR-based test generation
--pr-id INTEGER              # BitBucket PR ID to analyze (required with --pr-mode)
```

### **Integration Mode Arguments**

```bash
--integrate-mode             # Enable integration into automation repo
                            # When enabled:
                            #   • Runs Phase 0.5 pre-analysis
                            #   • Generates only missing tests
                            #   • Merges into existing files
                            #   • Creates backups

--automation-repo-path PATH  # Automation repo path (default: from DATA_AUTOMATION_REPO_PATH env)
--automation-db-path PATH    # Automation repo vector DB (default: ./automation_repo_vector_db)
--dry-run                    # Show what would be done without modifying files
--enable-test-file-agent     # [LEGACY] Use agent for file identification
                            # (Phase 0.5 pre-analysis is now default)
```

---

## Environment Variables

Create a `.env` file in the project root:

```bash
# ============================================================================
# REQUIRED
# ============================================================================

# Anthropic API Key (for Claude LLM)
ANTHROPIC_API_KEY=sk-ant-api03-...

# ============================================================================
# REQUIRED FOR INTEGRATION MODE
# ============================================================================

# Path to data automation repository
DATA_AUTOMATION_REPO_PATH=/Users/username/PycharmProjects/data-automation-testing

# ============================================================================
# OPTIONAL
# ============================================================================

# Path to frontend repository (only for file scanning fallback)
FRONTEND_REPO_PATH=/Users/username/Desktop/frontend-repo

# Neo4j Graph Database
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password

# Test Framework (selenium or playwright)
TEST_FRAMEWORK=selenium

# Quality Settings
MAX_BACKFEED_ITERATIONS=3

# BitBucket (for PR mode)
BITBUCKET_WORKSPACE=your-workspace
BITBUCKET_REPO_SLUG=your-repo
BITBUCKET_USERNAME=your-username
BITBUCKET_APP_PASSWORD=your-app-password
```

---

## Phase-by-Phase Breakdown

### **Phase 0: PR Analysis** (Optional, only with --pr-mode)

**Input:**
- PR ID from BitBucket

**Process:**
1. Fetch PR details via BitBucket API
2. Get file changes and diff
3. Parse diff for UI changes (added/removed elements)
4. Extract modules affected
5. Generate independent test scenarios

**Output:**
```json
{
  "pr_id": 28106,
  "modules_to_test": ["deals", "merchant_observability"],
  "test_scenarios": [
    {
      "id": "TC001",
      "priority": "high",
      "description": "Verify agreementExecutionStage field displays correctly"
    },
    {
      "id": "TC002",
      "priority": "medium",
      "description": "Verify all agreementExecutionStage values work correctly"
    }
  ],
  "code_changes": 174,
  "ui_changes": {
    "elements_added": ["agreement-execution-stage"],
    "elements_removed": []
  }
}
```

**Time:** ~5-10 seconds

---

### **Phase 0.5: Pre-Generation Analysis** (Only with --integrate-mode)

**Input:**
- Module name
- User summary
- PR changes (if PR mode)

**Process:**
1. Query automation repo vector DB for similar test files
2. Show candidates with confidence scores
3. Prompt user if confidence < 0.7:
   - Option 1: Create new file
   - Option 2: Use best match
   - Option 3: Enter custom path
4. Extract existing test methods
5. Extract existing page methods
6. Identify gaps (missing test scenarios)

**Output:**
```python
{
  'target_test_file': Path('src/testcase/ec_dashboard/deals/test_deals.py'),
  'target_page_file': Path('src/pages/ec_dashboard/deals/deals_page.py'),
  'create_new_test_file': False,
  'create_new_page_file': False,
  'existing_test_methods': ['test_login', 'test_basic_navigation'],
  'existing_page_methods': ['func_navigate', 'func_verify_page_loaded'],
  'gaps_to_fill': ['test_agreement_stage', 'test_move_deal']
}
```

**Time:** ~3-5 seconds

---

### **Phase 1: Flow Analysis**

**Agents Used:**
- Test Planner Agent
- Flow Generator Agent

**Process:**
1. Query FE repo hybrid DB for module context
2. Analyze user flow description
3. Break down into sequential steps
4. Extract fields, validations, actions
5. Identify components from vector DB

**Output:**
```json
{
  "flow_name": "Verify Agreement Execution Stage Display",
  "steps": [
    {
      "step_number": 1,
      "action": "navigate",
      "description": "Navigate to Merchant Observability -> Potential Page",
      "target": "Potential Page",
      "validation": "Page loads with sales funnel"
    },
    {
      "step_number": 2,
      "action": "verify",
      "description": "Verify Agreement Execution stage is visible",
      "target": "Agreement Execution Stage",
      "validation": "Stage column is displayed with correct label"
    }
  ],
  "fields_to_extract": ["agreement-execution-stage", "stage-label"],
  "components_found": 12,
  "buttons_found": 5
}
```

**Time:** ~8-12 seconds

---

### **Phase 1.5+2: Parallel Execution**

**Thread 1: Test Case Generation**

**Process:**
- If PR mode: Use PR test scenarios
- Else: Generate from flow analysis
- Consider existing tests (from Phase 0.5)
- Generate ONLY missing test cases
- Avoid duplication

**Output:**
```json
[
  {
    "testCaseId": "TC001",
    "testType": "functional",
    "priority": "high",
    "description": "Verify agreement execution stage displays correctly in sales funnel",
    "preconditions": ["User logged in", "Has access to merchant observability"],
    "stepsToReproduce": [
      "Navigate to Merchant Observability",
      "Click on Potential Page",
      "Wait for sales funnel to load",
      "Verify 'Agreement Execution' stage is visible",
      "Verify stage label is correct"
    ],
    "expectedResult": "Agreement Execution stage is displayed in funnel with correct label",
    "selectors": []
  }
]
```

**Thread 2: Database Query**

**Process:**
- Hybrid query (Vector semantic + Graph relationships)
- Query all 18 collections
- Find buttons, forms, fields, selectors

**Output:**
```json
[
  {
    "field_name": "agreement-execution-stage",
    "field_type": "div",
    "primary_selector": {
      "selector": "[data-stage='agreement-execution']",
      "confidence": 0.95,
      "from_db": true
    },
    "file_path": "src/screens/merchantObservability/components/Deals.res"
  }
]
```

**Combined Time:** ~10-15 seconds (parallel)

---

### **Phase 2.5: Validate Flow Completeness** (Optional)

**Process:**
1. Compare generated test cases vs expected flow
2. Calculate coverage percentage
3. Identify missing scenarios
4. Generate additional cases if needed

**Output:**
```json
{
  "coverage_percentage": 95,
  "missing_scenarios": ["Error handling when stage update fails"],
  "missing_steps": [],
  "recommendations": ["Add negative test case for permission denied"],
  "additional_cases": [
    {
      "testCaseId": "TC003",
      "description": "Verify error when updating stage without permission"
    }
  ]
}
```

**Time:** ~5-8 seconds

---

### **Phase 3: Intelligence Enhancement** (Parallel)

**Thread 1: Enhanced Context Builder**

**Collections Queried:**
- All 18 FE repo collections

**Output:**
```json
{
  "components": ["Deals", "LeadEditor", "OrganisationTable"],
  "jsx_elements": 45,
  "modals": ["lead-editor-modal", "confirm-modal"],
  "buttons": ["save-stage-btn", "cancel-btn"]
}
```

**Thread 2: Navigation Intelligence**

**Process:**
- Analyze navigation patterns from Graph DB
- Find shortest path from login to target page

**Output:**
```json
{
  "navigation_steps": 5,
  "transitions": 3,
  "path": [
    {"from": "Login", "to": "Dashboard"},
    {"from": "Dashboard", "to": "Merchant Observability"},
    {"from": "Merchant Observability", "to": "Potential Page"}
  ]
}
```

**Thread 3: Failure Intelligence**

**Process:**
- Suggest failure scenarios based on flow

**Output:**
```json
[
  {
    "scenario": "Network timeout while loading funnel",
    "test": "Verify error message displays on timeout"
  },
  {
    "scenario": "Invalid stage value",
    "test": "Verify validation prevents invalid stage selection"
  }
]
```

**Combined Time:** ~12-18 seconds (parallel)

---

### **Phase 3.5: Map Selectors to Test Cases**

**Selector Retrieval Strategy:**

```
PRIORITY 1: Vector DB Stored Selectors
   ↓ (if not found)
PRIORITY 2: Vector DB Code Chunks
   ↓ (if not found)
PRIORITY 3: File Scanning (optional)
```

**Process:**

1. **Priority 1: Stored Selectors**
   ```python
   # Query buttons_collection
   results = buttons_collection.query(
       query_texts=["save button"],
       n_results=1
   )
   # Returns: [data-testid='save-btn']
   ```

2. **Priority 2: Code Chunks**
   ```python
   # Query jsx_elements_collection
   results = jsx_elements_collection.query(
       query_texts=["save button deal"],
       n_results=5
   )
   # Extract selector from code: <button data-testid="save-deal-btn">
   ```

3. **Priority 3: File Scanning** (only if --frontend-repo-path provided)
   ```python
   # Scan actual .res files
   # Parse JSX to extract selectors
   ```

**Output:**
```json
{
  "selectors_mapped": "42/45",
  "from_stored": 35,
  "from_code_chunks": 7,
  "from_file_scan": 0
}
```

**Time:**
- Priority 1: ~2 seconds
- Priority 2: ~5 seconds
- Priority 3: ~30-60 seconds (if enabled)

---

### **Phase 4: Test Code Generation**

**Agent Used:**
- Script Generator Agent

**Process:**
1. Query FE repo DB for code patterns
2. Generate framework-specific code (Selenium/Playwright)
3. Use real selectors from Phase 3.5
4. Follow best practices

**Output (Selenium example):**
```python
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestDeals:
    @pytest.mark.dependency()
    def test_global_variables(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)

    @pytest.mark.dependency(depends=["TestDeals::test_global_variables"])
    def test_verify_agreement_stage(self):
        # Navigate
        self.driver.get("https://app.example.com/merchant-observability/potential")

        # Wait for funnel
        self.wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "[data-testid='sales-funnel']")
        ))

        # Verify stage
        stage = self.driver.find_element(By.CSS_SELECTOR, "[data-stage='agreement-execution']")
        assert stage.is_displayed()
        assert "Agreement Execution" in stage.text
```

**Time:** ~15-25 seconds

---

### **Phase 4.5: Backfeeding** (Optional, if --enable-backfeed)

**Process:**
1. Analyze test quality
2. Find issues:
   - Missing selectors
   - Too few steps
   - No validations
3. Improve iteratively (max 3 iterations)

**Example Iteration:**

**Iteration 1:**
```json
{
  "issues_found": [
    {"testCaseId": "TC001", "issue": "No error handling"},
    {"testCaseId": "TC002", "issue": "Missing cleanup"}
  ],
  "improvements": [
    "Added try-catch for network errors",
    "Added teardown to close browser"
  ]
}
```

**Time:** ~20-30 seconds per iteration

---

### **Phase 4.7: Verify Selectors** (Optional, if --verify-selectors)

**Process:**
1. Scan actual FE repo files
2. Check if selectors exist
3. Regenerate invalid ones

**Output:**
```json
{
  "verified": 40,
  "total": 42,
  "regenerated": 2,
  "failed": 0
}
```

**Time:** ~30-60 seconds

---

### **Phase 5: Save Standalone Files**

**Process:**
1. Create output directory
2. Save flow analysis JSON
3. Save test cases JSON
4. Save fields JSON
5. Save complete test code

**Output Files:**
```
generated_tests/
├── Deals_test.py              # 450 lines, ready to run
├── Deals_flow_analysis.json   # Flow breakdown
├── Deals_test_cases.json      # 8 test cases
└── Deals_fields.json          # 45 fields with selectors
```

**Time:** ~1-2 seconds

---

### **Phase 6: Integration** (Only with --integrate-mode)

**Step 1: Parse Generated File**

**Process:**
- Read standalone test file
- Extract test methods using AST
- Skip `test_login` and `test_global_variables`

**Output:**
```python
[
  {
    'name': 'test_verify_agreement_stage',
    'code': '...',
    'line_number': 45
  },
  {
    'name': 'test_move_deal_to_stage',
    'code': '...',
    'line_number': 78
  }
]
```

**Step 2: Batch LLM Transformation**

**Process:**
- Send ALL methods to LLM in ONE call
- Transform to 2-tier architecture:
  - Test methods: Only orchestration
  - Page methods: Full implementation

**LLM Prompt:**
```
Transform these test methods to Page Object Model:

METHOD 1: test_verify_agreement_stage
```python
def test_verify_agreement_stage(self):
    self.driver.get("https://app.example.com/potential")
    stage = self.driver.find_element(By.CSS_SELECTOR, "[data-stage='agreement']")
    assert stage.is_displayed()
```

Return JSON:
{
  "test_verify_agreement_stage": {
    "test_method": "deals_page.func_navigate()\\nassert deals_page.func_verify_stage()",
    "page_methods": [
      {"name": "func_navigate", "code": "clk(self.driver, '//a[@href=\\"/potential\\"]')"},
      {"name": "func_verify_stage", "code": "stage = find(self.driver, '...')\\nreturn stage.is_displayed()"}
    ]
  }
}
```

**Output:**
```json
{
  "test_verify_agreement_stage": {
    "test_method": "self.logger.info('...')\ndeals_page.func_navigate_to_potential()\nassert deals_page.func_verify_agreement_stage_visible()",
    "page_methods": [
      {
        "name": "func_navigate_to_potential",
        "code": "clk(self.driver, \"//a[@href='/merchant-observability/potential']\")\nwait(self.driver, \"//h1[contains(text(), 'Potential')]\")"
      },
      {
        "name": "func_verify_agreement_stage_visible",
        "code": "stage = find(self.driver, \"//div[@data-stage='agreement-execution']\")\nreturn stage.is_displayed()"
      }
    ]
  }
}
```

**Step 3: Intelligent Merge**

**Process:**
1. Use target files from Phase 0.5
2. Create backups (.backup extension)
3. Check for duplicate methods (skip if exists)
4. Add new methods to class body
5. Validate syntax
6. Write files

**Before Merge:**
```python
# test_deals.py (50 lines, 2 methods)
class TestDeals:
    def test_login(self): ...
    def test_navigation(self): ...
```

**After Merge:**
```python
# test_deals.py (120 lines, 4 methods)
class TestDeals:
    def test_login(self): ...
    def test_navigation(self): ...

    # NEW METHODS ADDED
    def test_verify_agreement_stage(self): ...
    def test_move_deal_to_stage(self): ...
```

**Backups Created:**
```
src/testcase/ec_dashboard/deals/
├── test_deals.py           # Updated
├── test_deals.py.backup    # Original backed up
```

**Output:**
```json
{
  "success": true,
  "test_file": "src/testcase/ec_dashboard/deals/test_deals.py",
  "page_file": "src/pages/ec_dashboard/deals/deals_page.py",
  "methods_added": 8,
  "backup_created": true
}
```

**Time:** ~40-60 seconds (LLM transformation is slowest part)

---

## Usage Examples

### **Example 1: Simple Standalone Generation**

```bash
# Generate standalone tests for a module
python main.py \
  --module Deals \
  --summary "Verify agreement execution stage displays correctly in sales funnel"

# Output:
# ✅ generated_tests/Deals_test.py created
# ✅ 8 test cases generated
# ✅ 45 fields with selectors

# Run the tests
cd generated_tests
pytest Deals_test.py -v
```

---

### **Example 2: PR-Based Standalone Generation**

```bash
# Generate tests from PR changes
python main.py --pr-mode --pr-id 28106

# Output:
# ✅ PR #28106 analyzed
# ✅ Modules: deals, merchant_observability
# ✅ 2 independent test scenarios generated
# ✅ generated_tests/Deals_test.py created
```

---

### **Example 3: PR-Based with Integration** (Most Common)

```bash
# Set env variables first (or use .env file)
export DATA_AUTOMATION_REPO_PATH=~/PycharmProjects/data-automation-testing

# Generate and integrate
python main.py \
  --pr-mode \
  --pr-id 28106 \
  --integrate-mode

# What happens:
# Phase 0   : PR analysis → 2 test scenarios
# Phase 0.5 : Pre-analysis → finds test_deals.py
# Phase 1-5 : Generate 8 test cases (filling gaps)
# Phase 6   : Merge into automation repo

# Output:
# ✅ Integration successful!
# ✅ Test file: src/testcase/ec_dashboard/deals/test_deals.py
# ✅ Page file: src/pages/ec_dashboard/deals/deals_page.py
# ✅ Methods added: 8
# ✅ Backups created
```

---

### **Example 4: Integration with Dry Run** (Preview Changes)

```bash
# See what would be done without modifying files
python main.py \
  --pr-mode \
  --pr-id 28106 \
  --integrate-mode \
  --dry-run

# Output:
# 🔍 DRY RUN MODE - No files will be modified
#
# Would update:
#   src/testcase/ec_dashboard/deals/test_deals.py
#     + test_verify_agreement_stage
#     + test_move_deal_to_stage
#
# Would update:
#   src/pages/ec_dashboard/deals/deals_page.py
#     + func_verify_agreement_stage_visible
#     + func_navigate_to_potential
#
# 🔍 DRY RUN - No files were modified
```

---

### **Example 5: Summary-Based with Integration**

```bash
export DATA_AUTOMATION_REPO_PATH=~/PycharmProjects/data-automation-testing

python main.py \
  --module PaymentLinks \
  --summary "Create payment link with custom amount and verify it appears in list" \
  --integrate-mode

# What happens:
# Phase 0.5 : Find existing payment_links tests
# Phase 1-5 : Generate tests for creating links
# Phase 6   : Merge into existing test_payment_links.py
```

---

### **Example 6: With All Quality Features**

```bash
python main.py \
  --pr-mode \
  --pr-id 28106 \
  --integrate-mode \
  --enable-backfeed \
  --max-backfeed-iterations 3 \
  --verify-selectors

# Enables:
# ✅ Backfeeding (iterative improvement)
# ✅ Selector verification in repo
# ⚠️  Slower but highest quality
```

---

### **Example 7: Fast Mode (Skip Optional Steps)**

```bash
# Fastest generation - skip all optional quality steps
python main.py \
  --pr-mode \
  --pr-id 28106 \
  --integrate-mode \
  --skip-xpath-generation

# Skips:
# ❌ File scanning (uses Vector DB only)
# ❌ Backfeeding
# ❌ Selector verification
#
# Time saved: ~50-80 seconds
```

---

### **Example 8: Simple Mode (No Agents)**

```bash
# Use simple LLM mode without agents
python main.py \
  --module Deals \
  --summary "Verify stage" \
  --simple-mode

# What changes:
# ❌ No agent pipeline
# ❌ No enhanced context
# ❌ No navigation intelligence
# ✅ Just basic LLM generation
# ⚡ Faster but less accurate
```

---

## Advanced Features

### **1. Interactive File Selection**

When integration mode can't find a good test file match (confidence < 0.7):

```
⚠️  No good test file match found (best confidence: 0.65)
   Options:
   1. Create new test file with suggested name
      → src/testcase/ec_dashboard/deals/test_deals.py
   2. Use best match anyway: src/testcase/ec_dashboard/onboarding/test_onboarding.py
   3. Enter custom test file path

   Your choice (1/2/3): _
```

**Auto-Selection in CI/CD:**
- If no terminal (EOFError), automatically selects Option 1
- Safe for automated environments

---

### **2. Backup System**

Every integration creates backups:

```
Before:
  test_deals.py (50 lines)

After integration:
  test_deals.py (120 lines, updated)
  test_deals.py.backup (50 lines, original)
```

**Restore from backup:**
```bash
# If something went wrong, restore
cp test_deals.py.backup test_deals.py
```

---

### **3. Syntax Validation**

Before writing files, validates Python syntax:

```python
try:
    ast.parse(updated_content)
    print("✅ Syntax valid")
except SyntaxError as e:
    print(f"❌ Syntax error: {e}")
    # Rollback, don't write invalid file
```

---

### **4. Dependency Chain Preservation**

Integration preserves pytest dependency chains:

```python
# Original
@pytest.mark.dependency(depends=["TestDeals::test_login"])
def test_navigation(self): ...

# New method added (maintains chain)
@pytest.mark.dependency(depends=["TestDeals::test_navigation"])
def test_verify_stage(self): ...
```

---

### **5. Parallel Execution**

Multiple phases run in parallel for speed:

```python
# Phase 1.5+2: Test cases + DB query (parallel)
with ThreadPoolExecutor(max_workers=2) as executor:
    future_test_cases = executor.submit(generate_test_cases)
    future_fields = executor.submit(query_database)

    test_cases = future_test_cases.result()
    fields = future_fields.result()

# Phase 3: 3 intelligence agents (parallel)
with ThreadPoolExecutor(max_workers=3) as executor:
    future_context = executor.submit(run_context_builder)
    future_nav = executor.submit(run_navigation_intelligence)
    future_fail = executor.submit(run_failure_intelligence)
```

---

### **6. Selector Fallback Chain**

Robust 3-tier selector retrieval:

```python
# Try 1: Stored selectors (fastest)
selector = query_stored_selectors(element)
if selector:
    return selector

# Try 2: Code chunks (fast)
selector = extract_from_code_chunks(element)
if selector:
    return selector

# Try 3: File scanning (slow, optional)
if frontend_repo_path:
    selector = scan_files(element)
    return selector

# Fallback: Generate generic selector
return f"[data-testid='{element.lower()}']"
```

---

## Troubleshooting

### **Issue 1: "Automation repo vector DB not found"**

**Error:**
```
❌ Automation repo vector DB not found at ./automation_repo_vector_db
   Run: python build_automation_repo_db.py first
```

**Solution:**
```bash
# Build the automation repo vector DB
python build_automation_repo_db.py \
  --repo-path ~/PycharmProjects/data-automation-testing \
  --output ./automation_repo_vector_db
```

---

### **Issue 2: "No module named 'improvements'"**

**Error:**
```
ModuleNotFoundError: No module named 'improvements'
```

**Solution:**
```bash
# Ensure you're in the project root
cd /path/to/text-to-sql-powerhouse/finals_updated

# Verify directory structure
ls improvements/
# Should see: test_integration_engine.py, pr_change_analyzer.py, etc.
```

---

### **Issue 3: "Integration failed - no test file found"**

**Error:**
```
❌ Could not find test file for module: Deals
```

**Solution:**

**Option 1: Let it create a new file**
- The system will prompt you to create a new test file
- Choose Option 1

**Option 2: Check automation repo structure**
```bash
# Verify automation repo has expected structure
ls ~/PycharmProjects/data-automation-testing/src/testcase/ec_dashboard/
# Should have module directories: deals/, payment_links/, etc.
```

**Option 3: Rebuild automation repo DB**
```bash
python build_automation_repo_db.py \
  --repo-path ~/PycharmProjects/data-automation-testing \
  --output ./automation_repo_vector_db
```

---

### **Issue 4: "Selectors not found"**

**Error:**
```
⚠️  Selectors mapped: 5/45
```

**Possible Causes:**
1. Frontend repo vector DB is outdated
2. Element names don't match vector DB entries

**Solution:**

**Option 1: Rebuild FE repo vector DB**
```bash
python build_comprehensive_vector_db.py \
  --repo-path ~/Desktop/frontend-repo \
  --output ./comprehensive_vector_db
```

**Option 2: Enable file scanning fallback**
```bash
# Don't use --skip-xpath-generation
python main.py \
  --pr-mode --pr-id 28106 \
  --integrate-mode \
  --frontend-repo-path ~/Desktop/frontend-repo
```

---

### **Issue 5: "LLM transformation timeout"**

**Error:**
```
⏱️  Phase 6 (Integration) taking too long...
```

**Cause:**
- LLM batch transformation can take 40-60 seconds

**Solution:**
- This is normal, just wait
- For faster results, use standalone mode (no integration)

---

### **Issue 6: "Syntax error in merged file"**

**Error:**
```
❌ Validation failed: invalid syntax (line 45)
```

**Cause:**
- LLM generated invalid Python code
- Existing file had syntax issues

**Solution:**
1. Check backup file: `test_deals.py.backup`
2. Restore if needed: `cp test_deals.py.backup test_deals.py`
3. Try regenerating with different prompt
4. Report issue if persistent

---

### **Issue 7: "Neo4j connection failed"**

**Error:**
```
⚠️ Hybrid system not available: Neo4j connection failed
   Falling back to vector-only mode
```

**Cause:**
- Neo4j not running

**Solution:**

**Option 1: Start Neo4j**
```bash
# If using Docker
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password \
  neo4j:latest
```

**Option 2: Continue without Neo4j**
- System automatically falls back to vector-only mode
- Slightly less accurate but still works

---

## Performance Metrics

### **Typical Execution Times**

| Mode | Phases | Time |
|------|--------|------|
| **Standalone (Simple)** | 1, 2, 4, 5 | ~25-35 sec |
| **Standalone (Agent)** | 1, 2, 3, 4, 5 | ~45-60 sec |
| **Integration (Fast)** | 0.5, 1-5, 6 | ~70-90 sec |
| **Integration (Quality)** | 0.5, 1-5, 4.5, 4.7, 6 | ~120-180 sec |

### **Time Breakdown (Integration Mode)**

```
Phase 0   : PR Analysis           →    5 sec
Phase 0.5 : Pre-Analysis          →    4 sec
Phase 1   : Flow Analysis         →   10 sec
Phase 1.5+2: Test Cases (parallel)→   12 sec
Phase 2.5 : Validation            →    6 sec
Phase 3   : Intelligence (parallel)→   15 sec
Phase 3.5 : Selector Mapping      →    5 sec
Phase 4   : Code Generation       →   18 sec
Phase 5   : Save Files            →    1 sec
Phase 6   : Integration           →   50 sec
────────────────────────────────────────────
TOTAL                             →  126 sec (~2 min)
```

---

## Summary

This pipeline provides two powerful modes:

### **Standalone Mode:**
- ⚡ Fast (30-60 sec)
- 🎯 Simple to use
- 📄 Single test file output
- ✅ Ready to run immediately

### **Integration Mode:**
- 🧠 Intelligent (analyzes existing tests)
- 🔄 Gap-filling (generates only what's missing)
- 🏗️ 2-tier architecture (testcase + page objects)
- 🔒 Safe (creates backups)
- 🤝 Team-friendly (unified codebase)

**Choose based on your needs:**
- **Prototyping/Learning?** → Use Standalone
- **Production/Team work?** → Use Integration

---

## Quick Reference Card

```bash
# ═══════════════════════════════════════════════════════════
# QUICK COMMANDS
# ═══════════════════════════════════════════════════════════

# 1. Fastest: Standalone from PR
python main.py --pr-mode --pr-id 28106

# 2. Most Common: Integration from PR
python main.py --pr-mode --pr-id 28106 --integrate-mode

# 3. Preview: Dry run
python main.py --pr-mode --pr-id 28106 --integrate-mode --dry-run

# 4. Summary-based integration
python main.py --module Deals --summary "..." --integrate-mode

# 5. Highest Quality (slower)
python main.py --pr-mode --pr-id 28106 --integrate-mode --enable-backfeed --verify-selectors

# 6. Fastest (skip optional steps)
python main.py --pr-mode --pr-id 28106 --integrate-mode --skip-xpath-generation
```

---

**For more help:**
- Check examples in the repo
- See `INTEGRATION_EXAMPLE.md` for detailed integration flow
- See `INTELLIGENT_INTEGRATION_FLOW.md` for architecture details
