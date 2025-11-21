# Multi-Agent Testing Automation Solution

## Overview
Automated test case generation system that converts human-readable test descriptions into structured Python automation code for a ReScript frontend application.

## Problem Statement
- **Frontend Repo**: ReScript-based application with multiple modules
- **Testing Repo**: Python-based automation framework
- **Goal**: Generate automation test code from natural language descriptions

### Example Input
```
login click create check created and check the filter and edit check filter then delete, check refresh deleted
```

### Expected Output
- Multiple structured test cases
- Python functions in appropriate page objects
- Test files that call these functions
- Optimized code reusing common functions

---

## Architecture: 7-Agent Pipeline

### Agent 1: Frontend Navigation Tree Builder
**Purpose**: Create hierarchical structure of frontend repository

**Input**:
- Frontend ReScript repository

**Output**:
- High-level navigation tree (JSON/structured format)
- Module-specific navigation trees
- Component paths mapping
- XPath/selector catalog per module

**Storage**: Vector database or structured JSON for fast retrieval

**Example Output Structure**:
```json
{
  "modules": {
    "UserManagement": {
      "navigation_path": ["Dashboard", "Users"],
      "components": {
        "LoginPage": {
          "selectors": {
            "username_input": "//input[@data-testid='username']",
            "password_input": "//input[@data-testid='password']",
            "login_button": "//button[@type='submit']"
          }
        },
        "UserListPage": {
          "selectors": {
            "create_button": "//button[text()='Create']",
            "filter_input": "//input[@placeholder='Filter']",
            "edit_button": "//button[@data-action='edit']",
            "delete_button": "//button[@data-action='delete']"
          }
        }
      }
    }
  }
}
```

---

### Agent 2: Automation Repo Function Cataloger
**Purpose**: Map existing automation framework capabilities

**Input**:
- Python automation repository

**Output**:
- Common functions catalog
- XPath builder utilities
- Reusable module functions
- Framework structure and patterns

**Storage**: Vector database or structured JSON

**Example Output Structure**:
```json
{
  "common_functions": {
    "click_element": "common.actions.click",
    "input_text": "common.actions.input_text",
    "assert_text": "common.assertions.assert_text_present",
    "wait_for_element": "common.waits.wait_for_element"
  },
  "xpath_builders": {
    "button_by_text": "common.xpath.button_by_text",
    "input_by_placeholder": "common.xpath.input_by_placeholder"
  },
  "existing_modules": {
    "login": {
      "functions": ["login_user", "logout_user"],
      "file": "pages/auth_page.py"
    }
  }
}
```

---

### Agent 3: Human Prompt Elaborator
**Purpose**: Convert casual test description into detailed test scenario

**Input**:
```
login click create check created and check the filter and edit check filter then delete, check refresh deleted
```

**Output**:
```
Test Scenario: User Management CRUD Operations

Preconditions:
- User should be logged out
- Test user credentials available

Test Flow:
1. Navigate to login page
2. Perform login with valid credentials
3. Verify successful login (dashboard visible)
4. Navigate to User Management module
5. Click on Create User button
6. Fill in user creation form
7. Submit the form
8. Verify user is created and appears in the list
9. Apply filter to search for the created user
10. Verify filtered results show the created user
11. Click Edit button for the user
12. Modify user details
13. Save changes
14. Verify filter still works with updated information
15. Click Delete button for the user
16. Confirm deletion
17. Refresh the page
18. Verify user no longer appears in the list
```

---

### Agent 4: Test Case Divider
**Purpose**: Split elaborated scenario into discrete, reusable test cases

**Input**: Elaborated test scenario from Agent 3

**Output**: Multiple independent test cases with sequence and reusability markers

**Example Output**:
```json
{
  "test_suite": "UserManagement",
  "test_cases": [
    {
      "id": "TC001",
      "name": "test_user_login",
      "reusable": true,
      "dependencies": [],
      "steps": [
        "Navigate to login page",
        "Enter valid credentials",
        "Click login button",
        "Verify dashboard is visible"
      ]
    },
    {
      "id": "TC002",
      "name": "test_create_user",
      "reusable": true,
      "dependencies": ["TC001"],
      "steps": [
        "Navigate to User Management",
        "Click Create User button",
        "Fill user form",
        "Submit form",
        "Verify user in list"
      ]
    },
    {
      "id": "TC003",
      "name": "test_filter_user",
      "reusable": true,
      "dependencies": ["TC002"],
      "steps": [
        "Enter filter text",
        "Verify filtered results"
      ]
    },
    {
      "id": "TC004",
      "name": "test_edit_user",
      "reusable": true,
      "dependencies": ["TC002"],
      "steps": [
        "Click edit button",
        "Modify user details",
        "Save changes",
        "Verify changes reflected"
      ]
    },
    {
      "id": "TC005",
      "name": "test_delete_user",
      "reusable": false,
      "dependencies": ["TC002"],
      "steps": [
        "Click delete button",
        "Confirm deletion",
        "Refresh page",
        "Verify user not in list"
      ]
    },
    {
      "id": "TC006",
      "name": "test_user_crud_complete_flow",
      "reusable": false,
      "dependencies": [],
      "calls": ["TC001", "TC002", "TC003", "TC004", "TC005"]
    }
  ]
}
```

---

### Agent 5: Detailed Test Step Generator
**Purpose**: Convert each test case into detailed implementation steps with selectors

**Input**:
- Single test case from Agent 4
- Frontend navigation tree (Agent 1)

**Output**: Highly detailed step-by-step implementation guide

**Example for TC002**:
```json
{
  "test_case": "test_create_user",
  "detailed_steps": [
    {
      "step": 1,
      "action": "click",
      "description": "Click on Users menu item",
      "selector": "//a[@href='/users']",
      "wait_condition": "element_clickable",
      "assertion_after": null
    },
    {
      "step": 2,
      "action": "click",
      "description": "Click Create User button",
      "selector": "//button[text()='Create User']",
      "wait_condition": "element_clickable",
      "assertion_after": "modal_visible"
    },
    {
      "step": 3,
      "action": "input",
      "description": "Enter username",
      "selector": "//input[@name='username']",
      "value": "test_user_{{timestamp}}",
      "wait_condition": "element_visible",
      "assertion_after": null
    },
    {
      "step": 4,
      "action": "input",
      "description": "Enter email",
      "selector": "//input[@name='email']",
      "value": "test_{{timestamp}}@example.com",
      "wait_condition": "element_visible",
      "assertion_after": null
    },
    {
      "step": 5,
      "action": "click",
      "description": "Click Submit button",
      "selector": "//button[@type='submit']",
      "wait_condition": "element_clickable",
      "assertion_after": "modal_closed"
    },
    {
      "step": 6,
      "action": "assert",
      "description": "Verify user appears in list",
      "selector": "//td[contains(text(), 'test_user_')]",
      "wait_condition": "element_visible",
      "assertion_type": "element_present"
    }
  ]
}
```

---

### Agent 6: Python Function Generator
**Purpose**: Generate Python page object functions from detailed steps

**Input**: Detailed steps from Agent 5

**Output**: Python function code

**Example Output**:
```python
def create_user(self, username=None, email=None):
    """
    Create a new user in the system

    Args:
        username (str): Username for new user (auto-generated if None)
        email (str): Email for new user (auto-generated if None)

    Returns:
        dict: Created user details
    """
    # Generate test data if not provided
    timestamp = int(time.time())
    username = username or f"test_user_{timestamp}"
    email = email or f"test_{timestamp}@example.com"

    # Navigate to Users section
    self.click_element("//a[@href='/users']")

    # Click Create User button
    self.click_element("//button[text()='Create User']")
    self.wait_for_modal_visible()

    # Fill in user details
    self.input_text("//input[@name='username']", username)
    self.input_text("//input[@name='email']", email)

    # Submit form
    self.click_element("//button[@type='submit']")
    self.wait_for_modal_closed()

    # Verify user created
    self.assert_element_present(f"//td[contains(text(), '{username}')]")

    return {"username": username, "email": email}
```

---

### Agent 7: Code Optimizer & Integrator
**Purpose**: Optimize code using existing common functions and integrate into framework

**Input**:
- Generated Python functions (Agent 6)
- Automation repo catalog (Agent 2)

**Output**: Optimized code with proper imports and framework integration

**Example Optimized Output**:
```python
# File: pages/user_management_page.py

from pages.base_page import BasePage
from common.actions import click, input_text
from common.assertions import assert_element_present
from common.waits import wait_for_element, wait_for_modal
from common.xpath import button_by_text, input_by_name
import time


class UserManagementPage(BasePage):
    """Page object for User Management module"""

    # Locators
    USERS_MENU = "//a[@href='/users']"
    CREATE_USER_MODAL = "//div[@id='create-user-modal']"
    USER_TABLE = "//table[@id='users-table']"

    def navigate_to_users(self):
        """Navigate to Users section"""
        click(self.driver, self.USERS_MENU)
        wait_for_element(self.driver, self.USER_TABLE)

    def create_user(self, username=None, email=None):
        """Create a new user - reuses common framework functions"""
        timestamp = int(time.time())
        username = username or f"test_user_{timestamp}"
        email = email or f"test_{timestamp}@example.com"

        # Reuse common functions
        click(self.driver, button_by_text("Create User"))
        wait_for_modal(self.driver, self.CREATE_USER_MODAL)

        input_text(self.driver, input_by_name("username"), username)
        input_text(self.driver, input_by_name("email"), email)

        click(self.driver, button_by_text("Submit"))
        wait_for_modal(self.driver, self.CREATE_USER_MODAL, should_close=True)

        assert_element_present(self.driver, f"//td[contains(text(), '{username}')]")

        return {"username": username, "email": email}
```

---

### Agent 8: Test File Generator
**Purpose**: Create test files that properly call page object functions

**Input**:
- Optimized page object code (Agent 7)
- Test case structure (Agent 4)
- Automation repo organization patterns

**Output**: Test files following framework conventions

**Example Output**:
```python
# File: tests/test_user_management.py

import pytest
from pages.auth_page import AuthPage
from pages.user_management_page import UserManagementPage
from common.test_data import get_test_credentials


class TestUserManagement:
    """Test suite for User Management module"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup for each test"""
        self.driver = driver
        self.auth_page = AuthPage(driver)
        self.user_page = UserManagementPage(driver)

    def test_user_login(self):
        """TC001: Verify user can login successfully"""
        credentials = get_test_credentials()
        self.auth_page.login(credentials['username'], credentials['password'])
        self.auth_page.verify_login_successful()

    def test_create_user(self):
        """TC002: Verify user can be created"""
        # Prerequisite: Login
        self.test_user_login()

        # Navigate and create user
        self.user_page.navigate_to_users()
        user_data = self.user_page.create_user()

        # Store for cleanup
        self.created_user = user_data

    def test_filter_user(self):
        """TC003: Verify user filtering works"""
        self.test_create_user()
        self.user_page.filter_users(self.created_user['username'])
        self.user_page.verify_filter_results(self.created_user['username'])

    def test_edit_user(self):
        """TC004: Verify user can be edited"""
        self.test_create_user()
        updated_data = self.user_page.edit_user(
            self.created_user['username'],
            new_email="updated@example.com"
        )
        self.user_page.verify_user_updated(updated_data)

    def test_delete_user(self):
        """TC005: Verify user can be deleted"""
        self.test_create_user()
        self.user_page.delete_user(self.created_user['username'])
        self.user_page.refresh_page()
        self.user_page.verify_user_not_present(self.created_user['username'])

    def test_user_crud_complete_flow(self):
        """TC006: Complete CRUD flow for user management"""
        # Login
        self.test_user_login()

        # Create
        self.user_page.navigate_to_users()
        user_data = self.user_page.create_user()

        # Filter
        self.user_page.filter_users(user_data['username'])
        self.user_page.verify_filter_results(user_data['username'])

        # Edit
        updated_data = self.user_page.edit_user(
            user_data['username'],
            new_email="updated@example.com"
        )
        self.user_page.verify_filter_results(updated_data['email'])

        # Delete
        self.user_page.delete_user(updated_data['username'])
        self.user_page.refresh_page()
        self.user_page.verify_user_not_present(updated_data['username'])
```

---

## Implementation Plan

### Phase 1: Repository Analysis
- [ ] Set up vector database (ChromaDB, Pinecone, or FAISS)
- [ ] Implement Agent 1: Frontend repo scanner
- [ ] Implement Agent 2: Automation repo cataloger
- [ ] Store both catalogs in vector DB

### Phase 2: NLP & Test Planning
- [ ] Implement Agent 3: Prompt elaborator (using LLM)
- [ ] Implement Agent 4: Test case divider (using LLM with structured output)
- [ ] Create test case dependency resolver

### Phase 3: Code Generation
- [ ] Implement Agent 5: Detailed step generator
- [ ] Implement Agent 6: Python function generator
- [ ] Implement Agent 7: Code optimizer
- [ ] Implement Agent 8: Test file generator

### Phase 4: Integration & Orchestration
- [ ] Build main orchestrator to chain all agents
- [ ] Add error handling and validation
- [ ] Implement dry-run mode for review
- [ ] Add configuration management

### Phase 5: Testing & Refinement
- [ ] Test with sample modules
- [ ] Refine prompts and outputs
- [ ] Add code quality checks (linting, formatting)
- [ ] Documentation generation

---

## Technology Stack Recommendations

### Vector Database Options
- **ChromaDB**: Lightweight, Python-native, good for local dev
- **Pinecone**: Managed service, scalable
- **FAISS**: Facebook's library, fast similarity search

### LLM Integration
- **OpenAI GPT-4**: Best for complex reasoning (Agents 3-8)
- **Claude**: Strong code generation capabilities
- **Local Models**: Llama 3, CodeLlama for cost efficiency

### Framework
```
project/
├── agents/
│   ├── agent1_frontend_scanner.py
│   ├── agent2_automation_cataloger.py
│   ├── agent3_prompt_elaborator.py
│   ├── agent4_testcase_divider.py
│   ├── agent5_step_generator.py
│   ├── agent6_function_generator.py
│   ├── agent7_code_optimizer.py
│   └── agent8_test_generator.py
├── storage/
│   ├── vector_db.py
│   └── cache_manager.py
├── orchestrator/
│   ├── pipeline.py
│   └── config.py
├── utils/
│   ├── code_parser.py
│   ├── rescript_analyzer.py
│   └── python_formatter.py
├── prompts/
│   ├── agent3_prompts.txt
│   ├── agent4_prompts.txt
│   └── ...
└── main.py
```

---

## Configuration Example

```yaml
# config.yaml
llm:
  provider: openai
  model: gpt-4-turbo
  temperature: 0.2

repositories:
  frontend:
    path: /path/to/rescript/repo
    type: rescript
  automation:
    path: /path/to/python/tests
    type: python
    framework: pytest

vector_db:
  provider: chromadb
  persist_directory: ./vector_store

output:
  pages_directory: pages/
  tests_directory: tests/
  dry_run: true
  auto_format: true
```

---

## Usage Example

```bash
# Run the pipeline
python main.py --module UserManagement --input "login click create check created and check the filter and edit check filter then delete, check refresh deleted"

# Output:
# ✓ Agent 1: Loaded frontend navigation tree from cache
# ✓ Agent 2: Loaded automation catalog from cache
# ✓ Agent 3: Elaborated test scenario (15 steps identified)
# ✓ Agent 4: Divided into 6 test cases (4 reusable)
# ✓ Agent 5: Generated detailed steps for 6 test cases
# ✓ Agent 6: Generated 12 Python functions
# ✓ Agent 7: Optimized code (reused 8 common functions)
# ✓ Agent 8: Created test file with 6 test methods
#
# Files created:
# - pages/user_management_page.py
# - tests/test_user_management.py
#
# Review changes in dry-run mode? (y/n)
```

---

## Next Steps

1. **Confirm architecture**: Review the 8-agent design
2. **Choose tech stack**: Decide on LLM provider and vector DB
3. **Set up repositories**: Provide paths to frontend and automation repos
4. **Start with Agent 1**: Begin with frontend navigation tree builder
5. **Iterate and refine**: Test each agent individually before chaining

---

## Notes & Decisions Log

- **Date**: 2025-11-13
- **Initial Design**: 7-agent pipeline designed
- **Correction**: Extended to 8 agents (separated optimizer from test generator)

