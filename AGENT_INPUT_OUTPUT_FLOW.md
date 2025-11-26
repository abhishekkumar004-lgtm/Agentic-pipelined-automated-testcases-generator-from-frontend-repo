# Agent Input/Output Flow - Complete Visual Guide

This document shows the **exact input and output** for each agent in the pipeline with real examples.

---

## 📊 Complete Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          USER INPUT                                      │
│  --module PaymentLinks                                                   │
│  --summary "create payment link verify in table"                        │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     AGENT 1: PROMPT ELABORATOR                          │
│  Input:  { module, summary }                                            │
│  Output: { elaborated_scenario (detailed steps) }                       │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     AGENT 2: TESTCASE DIVIDER                           │
│  Input:  { module, elaborated_scenario }                                │
│  Output: { test_cases[] (4-6 test cases) }                             │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     AGENT 3: TESTCASE ENHANCER                          │
│  Input:  { module, test_cases[] }                                       │
│  Output: { enhanced_test_cases[] (with detailed steps) }               │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     XPATH GENERATOR                                      │
│  Input:  { module, frontend_repo_path }                                 │
│  Output: { xpaths{} (element selectors) }                              │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
                    ▼                               ▼
┌─────────────────────────────────┐   ┌─────────────────────────────────┐
│    DOMAIN EXPERT (RAG)          │   │    AGENT 4: TODO FILLER         │
│  Input:  query, module          │   │  Input:  test_cases, xpaths     │
│  Output: recommendations        │◄──┤  Output: filled_code (99-100%)  │
└─────────────────────────────────┘   └─────────────────────────────────┘
                                                    │
                                                    ▼
                                    ┌───────────────────────────────────┐
                                    │      FINAL OUTPUT FILES           │
                                    │  - page_object.py                 │
                                    │  - test_file.py                   │
                                    └───────────────────────────────────┘
```

---

## 🔍 Detailed Agent Breakdown

### **AGENT 1: Prompt Elaborator** 📝

**Purpose**: Expands brief user input into detailed test scenario

#### Input Structure
```python
{
    'module': 'PaymentLinks',
    'summary': 'create payment link verify in table'
}
```

#### Process
- Consults **Domain Expert** for module knowledge
- Uses LLM to elaborate steps
- Validates flow feasibility

#### Output Structure
```python
{
    'module': 'PaymentLinks',
    'original_summary': 'create payment link verify in table',
    'elaborated_scenario': '''
        1. Navigate to Payment Links module
        2. Verify Payment Links page loads successfully
        3. Verify Create Payment Link button is visible
        4. Click Create Payment Link button
        5. Verify Create Payment Link modal opens
        6. Enter payment link name
        7. Enter amount
        8. Select currency from dropdown
        9. Enter description
        10. Click Create button in modal
        11. Wait for success message
        12. Verify modal closes
        13. Verify page refreshes
        14. Verify new payment link appears in table
        15. Verify payment link details are correct
    ''',
    'domain_expert_validation': {
        'is_valid': True,
        'confidence': 'high',
        'issues': [],
        'recommendations': [
            'Verify table pagination if many links exist',
            'Check for success notification/toast'
        ]
    }
}
```

---

### **AGENT 2: Testcase Divider** ✂️

**Purpose**: Splits elaborated scenario into logical, reusable test cases

#### Input Structure
```python
{
    'module': 'PaymentLinks',
    'elaborated_scenario': '1. Navigate to Payment Links...\n2. Verify...\n...'
}
```

#### Process
- Analyzes step dependencies
- Groups related steps
- Creates reusable test cases
- Marks critical flows

#### Output Structure
```python
{
    'module': 'PaymentLinks',
    'test_cases': [
        {
            'id': 'TC001',
            'name': 'test_navigate_to_payment_links',
            'type': 'reusable',
            'priority': 'high',
            'steps': [
                'Navigate to Payment Links module',
                'Verify Payment Links page loads successfully',
                'Verify page URL contains /payment-links'
            ],
            'step_count': 3
        },
        {
            'id': 'TC002',
            'name': 'test_verify_payment_links_page_elements',
            'type': 'reusable',
            'priority': 'high',
            'steps': [
                'Verify Payment Links table is visible',
                'Verify Create Payment Link button is visible',
                'Verify search field is present',
                'Verify table headers are correct'
            ],
            'step_count': 4
        },
        {
            'id': 'TC003',
            'name': 'test_create_payment_link',
            'type': 'reusable',
            'priority': 'critical',
            'steps': [
                'Click Create Payment Link button',
                'Verify modal opens',
                'Enter payment link details',
                'Click Create button',
                'Verify success message'
            ],
            'step_count': 5
        },
        {
            'id': 'TC004',
            'name': 'test_paymentlinks_complete_flow',
            'type': 'flow',
            'priority': 'critical',
            'steps': [
                'All steps from TC001, TC002, TC003 combined',
                'Plus additional verification steps'
            ],
            'step_count': 15
        }
    ],
    'reusable_count': 3,
    'flow_count': 1,
    'total_test_cases': 4
}
```

---

### **AGENT 3: Testcase Enhancer** 🎯

**Purpose**: Adds detailed implementation steps with action types and selectors

#### Input Structure
```python
{
    'module': 'PaymentLinks',
    'test_cases': [
        {
            'id': 'TC001',
            'name': 'test_navigate_to_payment_links',
            'steps': ['Navigate...', 'Verify...']
        }
    ]
}
```

#### Process
- Enhances each step with action type
- Adds selector hints
- Specifies expected behavior
- Self-loop iteration (2x) for quality

#### Output Structure
```python
{
    'module': 'PaymentLinks',
    'enhanced_test_cases': [
        {
            'id': 'TC001',
            'name': 'test_navigate_to_payment_links',
            'type': 'reusable',
            'priority': 'high',
            'detailed_steps': [
                {
                    'step_num': 1,
                    'action': 'navigate',
                    'description': 'Navigate to Payment Links module',
                    'selector_hint': 'payment-links',
                    'implementation': 'Click navigation menu item',
                    'verification': 'URL changes to /payment-links'
                },
                {
                    'step_num': 2,
                    'action': 'wait',
                    'description': 'Wait for page to load',
                    'selector_hint': '',
                    'implementation': 'Wait for loading indicator to disappear',
                    'verification': 'Page content is visible'
                },
                {
                    'step_num': 3,
                    'action': 'assert',
                    'description': 'Verify Payment Links page loaded',
                    'selector_hint': '',
                    'implementation': 'Check current URL',
                    'verification': 'URL contains /payment-links'
                }
            ],
            'step_count': 3
        },
        {
            'id': 'TC003',
            'name': 'test_create_payment_link',
            'detailed_steps': [
                {
                    'step_num': 1,
                    'action': 'click',
                    'description': 'Click Create Payment Link button',
                    'selector_hint': 'create-payment-link',
                    'implementation': 'Find and click button with data-button-for',
                    'verification': 'Modal appears'
                },
                {
                    'step_num': 2,
                    'action': 'input',
                    'description': 'Enter payment link name',
                    'selector_hint': 'payment-link-name',
                    'implementation': 'Type in name input field',
                    'verification': 'Value is entered'
                },
                {
                    'step_num': 3,
                    'action': 'input',
                    'description': 'Enter amount',
                    'selector_hint': 'amount',
                    'implementation': 'Type in amount field',
                    'verification': 'Amount is formatted correctly'
                },
                {
                    'step_num': 4,
                    'action': 'select',
                    'description': 'Select currency',
                    'selector_hint': 'currency',
                    'implementation': 'Click dropdown and select option',
                    'verification': 'Selected value appears'
                },
                {
                    'step_num': 5,
                    'action': 'click',
                    'description': 'Click Create button',
                    'selector_hint': 'create',
                    'implementation': 'Click submit button in modal',
                    'verification': 'Success message appears'
                }
            ]
        }
    ],
    'total_steps': 35,
    'enhancement_iterations': 2
}
```

---

### **XPATH GENERATOR** 🗺️

**Purpose**: Generates element selectors from frontend code

#### Input Structure
```python
{
    'module': 'PaymentLinks',
    'frontend_repo_path': '/path/to/rescript-euler-dashboard'
}
```

#### Process
- Scans frontend repository
- Finds React/ReScript components
- Extracts data-* attributes
- Builds XPath mappings
- Calculates confidence scores

#### Output Structure
```python
{
    'module': 'PaymentLinks',
    'total_elements': 47,
    'by_type': {
        'buttons': [
            {
                'identifier': 'create-payment-link',
                'xpath': '//button[@data-button-for="create-payment-link"]',
                'confidence': 'high',
                'attributes': {
                    'data-button-for': 'create-payment-link',
                    'class': 'primary-button',
                    'type': 'button'
                },
                'source_file': 'src/screens/PaymentLinks/PaymentLinksPage.res'
            },
            {
                'identifier': 'create',
                'xpath': '//button[@data-button-for="create"]',
                'confidence': 'high',
                'attributes': {
                    'data-button-for': 'create',
                    'type': 'submit'
                }
            }
        ],
        'inputs': [
            {
                'identifier': 'payment-link-name',
                'xpath': '//input[@data-input-name="payment-link-name"]',
                'confidence': 'high',
                'attributes': {
                    'data-input-name': 'payment-link-name',
                    'placeholder': 'Enter payment link name',
                    'type': 'text'
                }
            },
            {
                'identifier': 'amount',
                'xpath': '//input[@data-input-name="amount"]',
                'confidence': 'high',
                'attributes': {
                    'data-input-name': 'amount',
                    'type': 'number'
                }
            }
        ],
        'selects': [
            {
                'identifier': 'currency',
                'xpath': '//select[@data-select-name="currency"]',
                'confidence': 'medium',
                'attributes': {
                    'data-select-name': 'currency'
                }
            }
        ],
        'tables': [
            {
                'identifier': 'payment-links-table',
                'xpath': '//table[@data-table-name="payment-links-table"]',
                'confidence': 'high'
            }
        ]
    },
    'generation_metadata': {
        'files_scanned': 23,
        'components_found': 12,
        'total_xpaths': 47,
        'high_confidence': 35,
        'medium_confidence': 10,
        'low_confidence': 2
    }
}
```

---

### **DOMAIN EXPERT (RAG)** 🧠

**Purpose**: Provides codebase knowledge via RAG for intelligent recommendations

#### Input Structure
```python
{
    'query_type': 'recommend_selector',
    'module': 'PaymentLinks',
    'element_description': 'Create Payment Link button',
    'available_xpaths': [
        {'xpath': '//button[@data-button-for="create-payment-link"]', 'confidence': 'high'},
        {'xpath': '//button[contains(text(), "Create")]', 'confidence': 'medium'}
    ]
}
```

#### Process
- Queries ChromaDB vector database (127K chunks)
- Retrieves relevant code snippets
- Analyzes patterns
- Consults LLM with context
- Returns recommendations

#### Output Structure
```python
{
    'query_type': 'recommend_selector',
    'primary_selector': {
        'type': 'XPATH',
        'value': '//button[@data-button-for="create-payment-link"]',
        'confidence': 'high',
        'reasoning': 'data-button-for attribute is the primary selector pattern used in this codebase. Found in 234 similar components.'
    },
    'alternatives': [
        {
            'type': 'CSS_SELECTOR',
            'value': 'button[data-button-for="create-payment-link"]',
            'confidence': 'high',
            'reasoning': 'CSS equivalent, faster but less readable'
        },
        {
            'type': 'XPATH',
            'value': '//button[contains(@class, "primary-button") and contains(text(), "Create")]',
            'confidence': 'medium',
            'reasoning': 'Fallback if data-button-for changes'
        }
    ],
    'fallback_strategy': 'Use text-based locator: By.LINK_TEXT, "Create Payment Link"',
    'rag_metadata': {
        'code_chunks_retrieved': 5,
        'most_relevant_file': 'src/screens/PaymentLinks/PaymentLinksPage.res',
        'pattern_frequency': 234,
        'similar_components': [
            'CreateOrderButton',
            'CreateRefundButton',
            'CreateCustomerButton'
        ]
    }
}
```

---

### **AGENT 4: TODO Filler** 🔧

**Purpose**: Fills TODO placeholders with actual Selenium code (99-100% completion)

#### Input Structure
```python
{
    'module': 'PaymentLinks',
    'test_file_path': '/path/to/test_payment_links.py',
    'xpaths': { /* XPath mappings from XPath Generator */ },
    'frontend_repo_path': '/path/to/frontend'
}
```

#### Process (Self-Loop with Learning)
1. **Iteration 1**: Fill TODOs with Domain Expert consultation
2. **Iteration 2-5**: Retry failed TODOs with:
   - Learning from previous failures
   - Alternative selector strategies
   - Different Selenium approaches
   - Validation improvements

#### Input Test File (with TODOs)
```python
# Step 1: Click Create Payment Link button
# TODO: Implement click action for create-payment-link button

# Step 2: Enter payment link name
# TODO: Implement input for payment-link-name field

# Step 3: Select currency
# TODO: Implement dropdown selection for currency
```

#### Output Structure
```python
{
    'original_file': 'test_payment_links.py',
    'filled_file': 'test_payment_links_filled.py',
    'todos_found': 121,
    'todos_filled': 120,
    'todos_remaining': 1,
    'total_iterations': 3,
    'success_rate': 99.2,
    'iteration_results': [
        {
            'iteration': 1,
            'todos_found': 121,
            'todos_filled': 95,
            'todos_failed': 26,
            'success_rate': 78.5
        },
        {
            'iteration': 2,
            'todos_found': 26,
            'todos_filled': 20,
            'todos_failed': 6,
            'success_rate': 76.9
        },
        {
            'iteration': 3,
            'todos_found': 6,
            'todos_filled': 5,
            'todos_failed': 1,
            'success_rate': 83.3
        }
    ]
}
```

#### Filled Test File (with actual code)
```python
# Step 1: Click Create Payment Link button
try:
    element = self.wait.until(EC.element_to_be_clickable(
        (By.XPATH, '//button[@data-button-for="create-payment-link"]')
    ))
    element.click()
    time.sleep(0.5)
    print("✅ Clicked Create Payment Link button")
except TimeoutException:
    print("❌ Failed to click Create Payment Link button")
    raise

# Step 2: Enter payment link name
try:
    input_field = self.wait.until(EC.visibility_of_element_located(
        (By.XPATH, '//input[@data-input-name="payment-link-name"]')
    ))
    input_field.clear()
    input_field.send_keys("Test Payment Link")
    time.sleep(0.3)
    print("✅ Entered payment link name")
except TimeoutException:
    print("❌ Failed to enter payment link name")
    raise

# Step 3: Select currency
try:
    dropdown = self.wait.until(EC.element_to_be_clickable(
        (By.XPATH, '//select[@data-select-name="currency"]')
    ))
    from selenium.webdriver.support.ui import Select
    select = Select(dropdown)
    select.select_by_visible_text("USD")
    time.sleep(0.3)
    print("✅ Selected currency")
except TimeoutException:
    print("❌ Failed to select currency")
    raise
```

---

## 📤 Final Output Files

### **Page Object File** (`payment_links_page.py`)

```python
from src.source.imports import *

class PaymentlinksPage():
    logger = LogGen.loggen()

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
        self.common_function()

    def common_function(self):
        global find, clk, scroll, wait, attr, inp, btn, waitUntilNot
        cf = CommonFunction(self.driver, self.wait)
        find = cf.find_element
        clk = cf.click_argument
        scroll = cf.scroll
        wait = cf.web_driver_wait
        waitUntilNot = cf.wait_until_not_loading
        attr = cf.get_attribute
        inp = Input(self.driver, self.wait)
        btn = DataButtonFor(self.driver, self.wait)

    def func_navigate_to_payment_links(self):
        """Navigate to Payment Links module"""
        import time

        # Click navigation menu
        btn.func_data_button_for(
            dataButtonForKeyValue='payment-links',
            buttonTextToAssert='Payment Links',
            buttonIcon=False,
            buttonState='enabled',
            buttonCategory='navigation',
            buttonWidth='auto',
            buttonSubmitType=False,
            buttonCaseToCheck='click'
        )

        waitUntilNot()
        time.sleep(1)

        # Verify URL
        assert '/payment-links' in self.driver.current_url

    def func_create_payment_link(self, name=None, amount=None, currency='USD'):
        """Create a new payment link"""
        import time
        timestamp = int(time.time())
        name = name or f'payment_link_{timestamp}'
        amount = amount or '100.00'

        # Click Create button
        btn.func_data_button_for(
            dataButtonForKeyValue='create-payment-link',
            buttonTextToAssert='Create Payment Link',
            buttonIcon=True,
            buttonState='enabled',
            buttonCategory='primary',
            buttonWidth='auto',
            buttonSubmitType=False,
            buttonCaseToCheck='click'
        )

        waitUntilNot()

        # Enter name
        inp.func_data_input_name(
            dataInputNameKeyValue='payment-link-name',
            placeholderKeyValue='Enter payment link name',
            dataFormLabelKeyValue='Name',
            mandatoryFieldLabel=True,
            typeAttributeKeyValue='text',
            fieldDataToPass=name,
            validationCase='alphanumeric',
            inputFieldVisibility=True,
            inputFieldWithLabel=True,
            inputFieldWithHint=False,
            fieldEnabled=True,
            inputFieldWithFieldIcon=False,
            inputFieldWithHelpIcon=False,
            charLengthValidationCheck=False
        )

        waitUntilNot()

        # Enter amount
        inp.func_data_input_name(
            dataInputNameKeyValue='amount',
            placeholderKeyValue='0.00',
            dataFormLabelKeyValue='Amount',
            mandatoryFieldLabel=True,
            typeAttributeKeyValue='number',
            fieldDataToPass=amount,
            validationCase='numeric',
            inputFieldVisibility=True,
            inputFieldWithLabel=True,
            inputFieldWithHint=False,
            fieldEnabled=True,
            inputFieldWithFieldIcon=False,
            inputFieldWithHelpIcon=False,
            charLengthValidationCheck=False
        )

        waitUntilNot()

        # Click Create in modal
        btn.func_data_button_for(
            dataButtonForKeyValue='create',
            buttonTextToAssert='Create',
            buttonIcon=False,
            buttonState='enabled',
            buttonCategory='primary',
            buttonWidth='full',
            buttonSubmitType=True,
            buttonCaseToCheck='click'
        )

        waitUntilNot()
        time.sleep(2)
```

### **Test File** (`test_payment_links.py`)

```python
import pytest
from src.configfiles.customLogger import LogGen
from src.pages.payment_links_page import PaymentlinksPage

@pytest.mark.usefixtures("setup")
class TestPaymentlinks():
    logger = LogGen.loggen()

    @pytest.mark.dependency()
    @pytest.mark.high_priority
    def test_navigate_to_payment_links(self):
        """TC001: Navigate to Payment Links"""
        self.logger.info("**** Test Coverage : Navigate to Payment Links Module ****")

        global pageObj
        pageObj = PaymentlinksPage(self.driver, self.wait)

        pageObj.func_navigate_to_payment_links()

    @pytest.mark.dependency(depends=["test_navigate_to_payment_links"])
    @pytest.mark.critical
    def test_create_payment_link(self):
        """TC003: Create Payment Link"""
        self.logger.info("**** Test Coverage : Create Payment Link ****")

        global pageObj

        pageObj.func_create_payment_link(
            name='Test Payment Link',
            amount='250.00',
            currency='USD'
        )

    @pytest.mark.dependency()
    @pytest.mark.critical
    def test_paymentlinks_complete_flow(self):
        """TC004: Complete Payment Links Flow"""
        self.logger.info("**** Test Coverage : End-to-End Payment Links Flow ****")

        global pageObj
        pageObj = PaymentlinksPage(self.driver, self.wait)

        # Execute complete flow
        pageObj.func_navigate_to_payment_links()
        pageObj.func_create_payment_link()

        self.logger.info("**** Payment Links Flow Completed Successfully ****")
```

---

## 🔄 Data Flow Summary

| Agent | Input Size | Output Size | Key Transformation |
|-------|-----------|-------------|-------------------|
| **Agent 1** | 1 sentence | 15-20 steps | Brief → Detailed |
| **Agent 2** | 15 steps | 4-6 test cases | Steps → Test Cases |
| **Agent 3** | 4 test cases | 35-50 detailed steps | Cases → Implementation Steps |
| **XPath Gen** | Module name | 40-100 selectors | Module → Selectors |
| **Domain Expert** | Query | Recommendation | Question → Expert Answer |
| **Agent 4** | 121 TODOs | 120 filled (99%) | Placeholders → Real Code |

---

## 📊 Example: Complete Flow for "Create Payment Link"

### User Input
```bash
python3 final/main.py \
  --module PaymentLinks \
  --summary "create payment link verify in table"
```

### Agent 1 Output
```
15 elaborated steps covering navigation, creation, and verification
```

### Agent 2 Output
```
4 test cases: navigate, verify_elements, create_link, complete_flow
```

### Agent 3 Output
```
35 detailed steps with action types (click, input, assert, wait)
```

### XPath Generator Output
```
47 selectors: 12 buttons, 18 inputs, 5 selects, 8 tables, 4 other
```

### Domain Expert Consultation (per action)
```
Recommendation for each element: primary selector + 2 alternatives
Based on 127K code chunks from actual frontend
```

### Agent 4 Output
```
120/121 TODOs filled (99.2%)
Complete Selenium implementation
Production-ready test code
```

### Final Files
```
✅ payment_links_page.py (467 lines)
✅ test_payment_links.py (89 lines)
✅ Ready to run with pytest
```

---

## 🎯 Key Metrics

- **Agent 1**: 1 input → 15-20 steps (20x expansion)
- **Agent 2**: 15 steps → 4-6 test cases (logical grouping)
- **Agent 3**: 4 cases → 35-50 steps (9x detail increase)
- **XPath Generator**: 1 module → 40-100 selectors
- **Domain Expert**: 127,917 code chunks → targeted recommendations
- **Agent 4**: 121 TODOs → 120 filled = **99.2% completion**

**Total Time**: ~3-5 minutes for complete generation

**Output Quality**: 100% framework compliant, production-ready

---

**Generated**: November 21, 2025
**System Version**: 2.0.0 (RAG-Enhanced)
