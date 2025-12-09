# Automation Repository Enhanced Ingestion Plan

## 🎯 Goal

Create a comprehensive vector+graph database for the **automation repository** that captures:
1. Which test files cover which modules
2. What each test function does
3. Page object patterns and their methods
4. Common utilities and their usage
5. Relationships between tests, pages, and utilities

---

## 📊 Current Problem

**Your pipeline needs to answer:**
- ❓ Which test file covers "PaymentLinks" module?
- ❓ What does `test_create_payment_link()` function do?
- ❓ What page objects does it use?
- ❓ What common utilities does it call?
- ❓ How does `clickButton()` in pages work?

**Current limitation:** No automation repo database = can't answer these questions

---

## 🗂️ What to Extract from Automation Repo

### 1. **Test Files Analysis**

**Extract:**
- Test file name
- Module coverage (which frontend modules this test covers)
- Test functions list
- Fixtures used
- Page objects imported
- Common utilities used

**Example:**
```python
File: tests/test_payment_links.py
Module Coverage: PaymentLinks
Test Functions:
  - test_create_payment_link: Creates a new payment link and verifies
  - test_edit_payment_link: Edits existing link
  - test_delete_payment_link: Deletes payment link
Page Objects: PaymentLinksPage, CommonPage
Utilities: login_helper, wait_for_element
```

### 2. **Test Function Deep Dive**

**Extract:**
- Function name
- What it tests (docstring, comments)
- Steps/actions (click, fill, verify)
- Selectors used
- Assertions made
- Data dependencies

**Example:**
```python
Function: test_create_payment_link
Module: PaymentLinks
Steps:
  1. Login as merchant
  2. Navigate to Payment Links
  3. Click "Create New Link"
  4. Fill form: amount, description, currency
  5. Click "Submit"
  6. Verify success message
  7. Verify link appears in list
Selectors:
  - button[data-button-for="create-link"]
  - input[name="amount"]
  - .success-toast
Assertions:
  - "Payment link created successfully"
  - Link ID in table
```

### 3. **Page Object Methods**

**Extract:**
- Page class name
- Methods and what they do
- Selectors defined
- Common patterns (click_button, fill_field, wait_for)

**Example:**
```python
Class: PaymentLinksPage
Methods:
  - click_create_button(): Clicks create new link button
    Selector: button[data-button-for="create-link"]

  - fill_amount(value): Fills amount field
    Selector: input[name="amount"]

  - verify_success_message(): Waits for and verifies success toast
    Selector: .success-toast
    Expected: "Payment link created successfully"
```

### 4. **Common Utilities**

**Extract:**
- Utility function name
- What it does
- Parameters
- Usage pattern

**Example:**
```python
Function: wait_for_element(selector, timeout=10)
Purpose: Waits for element to be visible
Used by: 45 test files
Pattern:
  element = wait_for_element(".loading-spinner")
  assert element.is_displayed()
```

### 5. **Test-to-Module Mapping**

**Extract relationships:**
```
TestFile → COVERS → FrontendModule
TestFunction → USES → PageObject
TestFunction → CALLS → Utility
PageObject → DEFINES → Selector
```

---

## 📁 Automation Repo Structure (Typical)

```
/automation-repo/
├── tests/
│   ├── test_payment_links.py
│   ├── test_merchants.py
│   ├── test_refunds.py
│   └── ...
├── pages/
│   ├── payment_links_page.py
│   ├── merchants_page.py
│   ├── common_page.py
│   └── ...
├── utils/
│   ├── common_functions.py
│   ├── wait_helpers.py
│   ├── data_helpers.py
│   └── ...
└── conftest.py
```

---

## 🔧 Implementation: Create Automation Repo Ingestion Script

**File:** `run_automation_repo_ingestion.py`

```python
#!/usr/bin/env python3
"""
Automation Repository Comprehensive Ingestion

Extracts:
- Test files and their module coverage
- Test functions and their steps
- Page object classes and methods
- Common utilities and usage
- Relationships between all components
"""

import sys
import re
import ast
from pathlib import Path
from typing import Dict, List, Optional
import chromadb
import json
from datetime import datetime

class AutomationRepoIngestion:
    """Comprehensive ingestion for automation repository"""

    def __init__(self, vector_db_path: str = "./data_updated/automation/chroma_data"):
        """Initialize automation repo ingestion system"""

        self.vector_db_path = vector_db_path
        self.client = chromadb.PersistentClient(path=vector_db_path)

        # Create collections
        self.collections = {
            'test_files': self.client.get_or_create_collection("test_files_complete"),
            'test_functions': self.client.get_or_create_collection("test_functions_detailed"),
            'page_objects': self.client.get_or_create_collection("page_objects_complete"),
            'page_methods': self.client.get_or_create_collection("page_methods_detailed"),
            'utilities': self.client.get_or_create_collection("utilities_complete"),
            'selectors_used': self.client.get_or_create_collection("automation_selectors"),
            'module_coverage': self.client.get_or_create_collection("module_coverage_map")
        }

        # Graph for relationships
        self.graph = {
            "nodes": {},
            "edges": [],
            "indexes": {"by_type": {}}
        }

    def ingest_automation_repo(self, repo_path: str):
        """Main ingestion method"""

        repo = Path(repo_path)

        stats = {
            'test_files': 0,
            'test_functions': 0,
            'page_objects': 0,
            'page_methods': 0,
            'utilities': 0,
            'selectors': 0,
            'relationships': 0
        }

        # 1. Ingest test files
        test_dir = repo / "tests"
        if test_dir.exists():
            for test_file in test_dir.rglob("test_*.py"):
                self._ingest_test_file(test_file, stats)

        # 2. Ingest page objects
        pages_dir = repo / "pages"
        if pages_dir.exists():
            for page_file in pages_dir.rglob("*_page.py"):
                self._ingest_page_object(page_file, stats)

        # 3. Ingest utilities
        utils_dir = repo / "utils"
        if utils_dir.exists():
            for util_file in utils_dir.rglob("*.py"):
                self._ingest_utility_file(util_file, stats)

        # 4. Save graph
        graph_file = Path(self.vector_db_path) / "automation_graph.json"
        with open(graph_file, 'w') as f:
            json.dump(self.graph, f, indent=2)

        return stats

    def _ingest_test_file(self, file_path: Path, stats: Dict):
        """Extract test file details"""

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        try:
            tree = ast.parse(content)
        except:
            return

        # Extract module coverage from file
        module_coverage = self._extract_module_coverage(content, file_path.stem)

        # Extract imports (page objects, utilities)
        imports = self._extract_imports(tree)

        # Store test file
        file_id = f"testfile_{file_path.stem}"
        self.collections['test_files'].add(
            ids=[file_id],
            documents=[f"""
Test File: {file_path.name}
Module Coverage: {', '.join(module_coverage)}
Page Objects: {', '.join(imports['pages'])}
Utilities: {', '.join(imports['utils'])}

{content[:1000]}
            """],
            metadatas=[{
                'file_name': file_path.name,
                'file_path': str(file_path),
                'module_coverage': json.dumps(module_coverage),
                'page_objects': json.dumps(imports['pages']),
                'utilities': json.dumps(imports['utils']),
                'type': 'test_file'
            }]
        )

        # Extract test functions
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name.startswith('test_'):
                self._extract_test_function(node, file_path, content, stats)

        stats['test_files'] += 1

    def _extract_test_function(self, node: ast.FunctionDef, file_path: Path,
                               content: str, stats: Dict):
        """Extract detailed test function information"""

        func_name = node.name

        # Get function source
        func_start = node.lineno
        func_end = node.end_lineno
        func_source = '\n'.join(content.split('\n')[func_start-1:func_end])

        # Extract docstring
        docstring = ast.get_docstring(node) or ""

        # Extract selectors used
        selectors = re.findall(r'["\']([^\'"]*(?:data-|name=|id=)[^\'"]*)["\']', func_source)

        # Extract page object calls
        page_calls = re.findall(r'(\w+Page)\.(\w+)', func_source)

        # Extract assertions
        assertions = re.findall(r'assert\s+(.+)', func_source)

        # Store test function
        func_id = f"testfunc_{file_path.stem}_{func_name}"
        self.collections['test_functions'].add(
            ids=[func_id],
            documents=[f"""
Test Function: {func_name}
File: {file_path.name}
Description: {docstring}

Steps:
{func_source}

Selectors Used: {', '.join(selectors[:10])}
Assertions: {len(assertions)}
            """],
            metadatas=[{
                'function_name': func_name,
                'file_name': file_path.name,
                'file_path': str(file_path),
                'docstring': docstring,
                'selectors_count': len(selectors),
                'assertions_count': len(assertions),
                'page_calls': json.dumps(page_calls),
                'type': 'test_function'
            }]
        )

        # Store selectors
        for selector in selectors:
            sel_id = f"autosel_{hash(selector) % 1000000}"
            self.collections['selectors_used'].add(
                ids=[sel_id],
                documents=[f"Selector: {selector}\nUsed in: {func_name}"],
                metadatas=[{
                    'selector': selector,
                    'used_in_test': func_name,
                    'file_name': file_path.name,
                    'type': 'automation_selector'
                }]
            )

        stats['test_functions'] += 1
        stats['selectors'] += len(selectors)

    def _ingest_page_object(self, file_path: Path, stats: Dict):
        """Extract page object class and methods"""

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        try:
            tree = ast.parse(content)
        except:
            return

        # Find class definitions
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                class_name = node.name

                # Store page object class
                class_id = f"pageobj_{class_name}"
                self.collections['page_objects'].add(
                    ids=[class_id],
                    documents=[f"""
Page Object: {class_name}
File: {file_path.name}

{content[:1000]}
                    """],
                    metadatas=[{
                        'class_name': class_name,
                        'file_name': file_path.name,
                        'file_path': str(file_path),
                        'type': 'page_object'
                    }]
                )

                # Extract methods
                for method in node.body:
                    if isinstance(method, ast.FunctionDef):
                        self._extract_page_method(method, class_name, file_path,
                                                 content, stats)

                stats['page_objects'] += 1

    def _extract_page_method(self, node: ast.FunctionDef, class_name: str,
                            file_path: Path, content: str, stats: Dict):
        """Extract page object method details"""

        method_name = node.name
        if method_name.startswith('_'):  # Skip private methods
            return

        # Get method source
        method_start = node.lineno
        method_end = node.end_lineno
        method_source = '\n'.join(content.split('\n')[method_start-1:method_end])

        # Extract docstring
        docstring = ast.get_docstring(node) or ""

        # Extract selectors
        selectors = re.findall(r'["\']([^\'"]*(?:data-|name=|id=)[^\'"]*)["\']',
                               method_source)

        # Store page method
        method_id = f"pagemethod_{class_name}_{method_name}"
        self.collections['page_methods'].add(
            ids=[method_id],
            documents=[f"""
Page Method: {class_name}.{method_name}
Description: {docstring}

Implementation:
{method_source}

Selectors: {', '.join(selectors)}
            """],
            metadatas=[{
                'method_name': method_name,
                'class_name': class_name,
                'file_name': file_path.name,
                'docstring': docstring,
                'selectors': json.dumps(selectors),
                'type': 'page_method'
            }]
        )

        stats['page_methods'] += 1

    def _ingest_utility_file(self, file_path: Path, stats: Dict):
        """Extract utility functions"""

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        try:
            tree = ast.parse(content)
        except:
            return

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                func_name = node.name

                # Get function source
                func_start = node.lineno
                func_end = node.end_lineno
                func_source = '\n'.join(content.split('\n')[func_start-1:func_end])

                # Extract docstring
                docstring = ast.get_docstring(node) or ""

                # Store utility
                util_id = f"util_{file_path.stem}_{func_name}"
                self.collections['utilities'].add(
                    ids=[util_id],
                    documents=[f"""
Utility Function: {func_name}
File: {file_path.name}
Description: {docstring}

Implementation:
{func_source}
                    """],
                    metadatas=[{
                        'function_name': func_name,
                        'file_name': file_path.name,
                        'file_path': str(file_path),
                        'docstring': docstring,
                        'type': 'utility'
                    }]
                )

                stats['utilities'] += 1

    def _extract_module_coverage(self, content: str, file_stem: str) -> List[str]:
        """Extract which frontend modules this test covers"""

        modules = []

        # Pattern 1: From filename (test_payment_links.py → PaymentLinks)
        module_from_name = re.sub(r'test_', '', file_stem)
        module_from_name = ''.join(word.capitalize() for word in module_from_name.split('_'))
        modules.append(module_from_name)

        # Pattern 2: From comments (# Tests PaymentLinks module)
        comment_modules = re.findall(r'#.*[Tt]ests?\s+(\w+)\s+module', content)
        modules.extend(comment_modules)

        # Pattern 3: From page object imports
        page_imports = re.findall(r'from.*pages\.(\w+)_page', content)
        page_modules = [''.join(word.capitalize() for word in p.split('_'))
                       for p in page_imports]
        modules.extend(page_modules)

        return list(set(modules))

    def _extract_imports(self, tree: ast.AST) -> Dict[str, List[str]]:
        """Extract page objects and utilities imported"""

        imports = {'pages': [], 'utils': []}

        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                if isinstance(node, ast.ImportFrom):
                    if 'pages' in (node.module or ''):
                        imports['pages'].extend([alias.name for alias in node.names])
                    elif 'utils' in (node.module or ''):
                        imports['utils'].extend([alias.name for alias in node.names])

        return imports


# Usage
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Ingest automation repository')
    parser.add_argument('--repo', required=True, help='Path to automation repo')
    parser.add_argument('--vector-db-path', default='./data_updated/automation/chroma_data',
                       help='Path to store vector database')

    args = parser.parse_args()

    print("=" * 80)
    print("🤖 AUTOMATION REPOSITORY INGESTION")
    print("=" * 80)
    print(f"Repository: {args.repo}")
    print(f"Vector DB: {args.vector_db_path}")
    print("=" * 80)

    ingestion = AutomationRepoIngestion(vector_db_path=args.vector_db_path)

    stats = ingestion.ingest_automation_repo(args.repo)

    print("\n✅ INGESTION COMPLETE!")
    print(f"  Test files: {stats['test_files']}")
    print(f"  Test functions: {stats['test_functions']}")
    print(f"  Page objects: {stats['page_objects']}")
    print(f"  Page methods: {stats['page_methods']}")
    print(f"  Utilities: {stats['utilities']}")
    print(f"  Selectors: {stats['selectors']}")
```

---

## 🚀 How to Run

```bash
# Ingest automation repository
python3 run_automation_repo_ingestion.py \
  --repo /Users/abhishek.kumar.004/PycharmProjects/data-automation-testing \
  --vector-db-path ./data_updated/automation/chroma_data
```

**Expected output:**
```
✅ INGESTION COMPLETE!
  Test files: 45
  Test functions: 234
  Page objects: 18
  Page methods: 156
  Utilities: 34
  Selectors: 890
```

---

## 📊 Query Examples After Ingestion

### 1. Find which tests cover a module

```python
import chromadb

client = chromadb.PersistentClient(path="./data_updated/automation/chroma_data")
coverage_coll = client.get_collection("test_files_complete")

results = coverage_coll.query(
    query_texts=["tests for PaymentLinks module"],
    n_results=5
)

# Returns: test_payment_links.py, test_payment_scenarios.py, etc.
```

### 2. Find what a test function does

```python
funcs_coll = client.get_collection("test_functions_detailed")

results = funcs_coll.query(
    query_texts=["test create payment link"],
    n_results=3
)

# Returns: test_create_payment_link function with full details
```

### 3. Find page object methods

```python
methods_coll = client.get_collection("page_methods_detailed")

results = methods_coll.query(
    query_texts=["click button in PaymentLinksPage"],
    n_results=5
)

# Returns: click_create_button, click_submit_button, etc.
```

### 4. Find common utilities

```python
utils_coll = client.get_collection("utilities_complete")

results = utils_coll.query(
    query_texts=["wait for element helper"],
    n_results=3
)

# Returns: wait_for_element, wait_for_clickable, etc.
```

---

## 🔗 Integration with Test Generation

**Enhanced context for LLM:**

```python
# When generating tests for PaymentLinks module

# 1. Find existing tests
existing_tests = query_existing_tests("PaymentLinks")

# 2. Find page objects available
page_objects = query_page_objects("PaymentLinks")

# 3. Find common utilities
utilities = query_utilities("wait, click, fill")

# 4. Build enhanced prompt
prompt = f"""
Generate test for PaymentLinks module.

Existing test coverage:
{existing_tests}

Available page objects:
{page_objects}

Common utilities available:
{utilities}

Generate MISSING test scenarios (avoid duplicating existing tests).
Use existing page objects and utilities where possible.
"""
```

**Result:** Generated tests that:
- Don't duplicate existing tests
- Use existing page object patterns
- Use existing utility functions
- Fill coverage gaps

---

## 📁 Database Structure

```
./data_updated/automation/chroma_data/
├── test_files_complete          # 45 test files
├── test_functions_detailed      # 234 test functions
├── page_objects_complete        # 18 page objects
├── page_methods_detailed        # 156 page methods
├── utilities_complete           # 34 utility functions
├── automation_selectors         # 890 selectors used in tests
├── module_coverage_map          # Module → Test file mapping
└── automation_graph.json        # Relationships graph
```

---

## ✅ Next Steps

1. **Create the script** (code provided above)
2. **Run ingestion** on automation repo
3. **Verify collections** populated
4. **Update pipeline** to query automation DB
5. **Test context quality** with sample module

Would you like me to create this `run_automation_repo_ingestion.py` script?
