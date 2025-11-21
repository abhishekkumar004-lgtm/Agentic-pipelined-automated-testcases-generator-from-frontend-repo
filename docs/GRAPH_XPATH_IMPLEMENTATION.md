# Graph-Based XPath Generation System

## Overview

This document explains the graph-based XPath generation system that has been integrated into the text-to-sql-powerhouse project. This system solves the critical problem of **fragile XPath selectors when HTML elements lack IDs or data attributes**.

## Problem Statement

### Original Limitations

**Before the graph-based approach:**

1. **Only 3 attribute types extracted**: `data-testid`, `data-test`, `id`
2. **Simple XPath generation**: `//[@data-testid="value"]`
3. **No DOM hierarchy information**
4. **Fragile fallbacks**: Text-based XPaths like `//button[contains(text(), 'Create')]`
5. **Breaks easily**: Internationalization, dynamic text, element repositioning

### When Elements Have NO IDs

**Original fallback chain:**
1. Look for `data-testid`, `data-test`, or `id` → **Fails if not present**
2. Use text-based XPath → **Breaks with i18n or text changes**
3. Use type-based XPath → **Matches multiple elements**
4. Give up → **Test fails**

---

## Solution: Graph-Based XPath Strategies

### Architecture

```
┌─────────────────────────────────────────────────────────┐
│  Agent 1: Frontend Scanner                              │
│  ├── Scans ReScript .res files                          │
│  ├── Extracts JSX structure                             │
│  └── NEW: Builds DOM Graph                              │
│      ├── Nodes: Elements (button, input, div)           │
│      ├── Edges: Parent-child relationships              │
│      └── Attributes: ALL attributes captured            │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  DOM Graph Builder (NEW MODULE)                         │
│  File: agents/dom_graph_builder.py                      │
│  ├── Tokenizes JSX from ReScript                        │
│  ├── Parses into tree structure                         │
│  ├── Tracks parent-child relationships                  │
│  ├── Records sibling positions                          │
│  └── Outputs: graph with nodes & edges                  │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  XPath Strategy Builder (NEW MODULE)                    │
│  File: agents/xpath_strategy_builder.py                 │
│  Generates 9 ranked strategies per element:             │
│  1. data_attribute (score: 100) - Most robust           │
│  2. id_based (score: 95) - Very robust                  │
│  3. id_parent_path (score: 85) - Robust                 │
│  4. multi_attribute (score: 75) - Moderately robust     │
│  5. class_based (score: 65) - Moderately robust         │
│  6. structural_path (score: 50) - Fragile               │
│  7. relative_sibling (score: 40) - Fragile              │
│  8. text_based (score: 25) - Very fragile               │
│  9. type_position (score: 15) - Very fragile            │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  Agent 2: Automation Cataloger (ENHANCED)               │
│  File: agents/agent2_automation_cataloger.py            │
│  ├── Receives frontend scan output                      │
│  ├── Processes DOM graphs from Agent 1                  │
│  ├── Builds XPath strategy catalog                      │
│  └── Stores in Vector DB                                │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  Vector DB Storage (ENHANCED)                           │
│  File: storage/vector_db.py                             │
│  ├── New collection: "xpath_strategies"                 │
│  ├── Stores ranked strategies per element               │
│  ├── Supports semantic search                           │
│  └── Fallback: JSON file storage                        │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  Selector Mapper (ENHANCED)                             │
│  File: agents/selector_mapper.py                        │
│  ├── Loads XPath strategies from catalog                │
│  ├── generate_xpath_builder_call() enhanced             │
│  └── Generates code with multiple fallback strategies   │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  Agent 6: Function Generator (ENHANCED)                 │
│  File: agents/agent6_function_generator.py              │
│  ├── Loads XPath strategies on startup                  │
│  ├── Passes module name to selector mapper              │
│  └── Generated code includes intelligent fallbacks      │
└─────────────────────────────────────────────────────────┘
```

---

## Key Files and Changes

### 1. **DOM Graph Builder** (NEW)
**File**: `agents/dom_graph_builder.py`

**Key Classes**:
- `DOMNode`: Represents a single DOM element
  - Attributes: `id`, `tag`, `attributes`, `parent_id`, `children_ids`, `sibling_index`, `depth`
- `DOMGraphBuilder`: Parses JSX and builds graph
  - `build_graph()`: Main entry point
  - `_extract_jsx_blocks()`: Finds JSX in ReScript files
  - `_tokenize_jsx()`: Converts JSX to tokens
  - `_parse_tokens()`: Builds tree structure
  - Helper methods: `get_parent()`, `get_children()`, `get_siblings()`, `get_ancestors()`

**Example Graph Output**:
```json
{
  "nodes": {
    "node_0": {
      "id": "node_0",
      "tag": "form",
      "attributes": {"id": "user-form", "class": "form-container"},
      "parent_id": null,
      "children_ids": ["node_1", "node_2", "node_3"],
      "sibling_index": 0,
      "depth": 0
    },
    "node_1": {
      "id": "node_1",
      "tag": "input",
      "attributes": {"type": "text", "name": "username"},
      "parent_id": "node_0",
      "children_ids": [],
      "sibling_index": 0,
      "depth": 1
    },
    "node_2": {
      "id": "node_2",
      "tag": "input",
      "attributes": {"type": "password", "name": "password"},
      "parent_id": "node_0",
      "children_ids": [],
      "sibling_index": 1,
      "depth": 1
    },
    "node_3": {
      "id": "node_3",
      "tag": "button",
      "attributes": {"type": "submit"},
      "parent_id": "node_0",
      "children_ids": [],
      "sibling_index": 2,
      "depth": 1
    }
  },
  "root_nodes": ["node_0"],
  "metadata": {
    "file_path": "/path/to/Login.res",
    "total_nodes": 4,
    "max_depth": 1
  }
}
```

---

### 2. **XPath Strategy Builder** (NEW)
**File**: `agents/xpath_strategy_builder.py`

**Key Classes**:
- `XPathStrategy`: Single strategy with metadata
  - `xpath`: The XPath expression
  - `strategy_type`: Type of strategy (e.g., "id_parent_path")
  - `robustness_score`: Score 0-100
  - `is_unique`: Whether XPath uniquely identifies element
  - `description`: Human-readable description

- `XPathStrategyBuilder`: Generates ranked strategies
  - `generate_strategies(node_id, max_strategies=5)`: Main method
  - Returns list of strategies sorted by robustness score

**Strategy Generation Methods**:
1. `_generate_data_attribute_strategies()`: Uses data-* attributes
2. `_generate_id_strategy()`: Uses ID attribute
3. `_generate_parent_id_path_strategies()`: Parent with ID + path
4. `_generate_multi_attribute_strategies()`: Combines multiple attributes
5. `_generate_class_strategies()`: Uses class attributes
6. `_generate_structural_path_strategies()`: Full path from root
7. `_generate_sibling_relative_strategies()`: Relative to siblings
8. `_generate_text_based_strategies()`: Text content (last resort)
9. `_generate_type_position_strategy()`: Tag + position (very last resort)

**Example Strategies for a Button with NO ID**:
```python
[
  {
    "xpath": "//div[@id='user-form']/button[@type='submit']",
    "strategy_type": "id_parent_path",
    "robustness_score": 85,
    "is_unique": True,
    "description": "Uses parent ID + 1 level path"
  },
  {
    "xpath": "//button[@type='submit'][3]",
    "strategy_type": "multi_attribute",
    "robustness_score": 75,
    "is_unique": False,
    "description": "Uses tag + type attribute"
  },
  {
    "xpath": "//form/button[3]",
    "strategy_type": "structural_path",
    "robustness_score": 50,
    "is_unique": True,
    "description": "Full structural path with positions"
  }
]
```

---

### 3. **Agent 1: Frontend Scanner** (ENHANCED)
**File**: `agents/agent1_frontend_scanner.py`

**Changes**:
- Added imports: `DOMGraphBuilder`, `XPathStrategyBuilder`
- `setup()`: Initialize `self.graph_builder = DOMGraphBuilder()`
- `_scan_components()`: Build DOM graph and call `_extract_selectors_with_graph()`
- **NEW**: `_extract_selectors_with_graph()`: Extract selectors with strategies
- **NEW**: `_dict_to_node()`: Convert dict back to DOMNode

**Enhanced Selector Output**:
```python
{
  "submit_button": {
    "type": "element",
    "value": "",
    "tag": "button",
    "xpath": "//div[@id='user-form']/button[@type='submit']",
    "xpath_strategies": [
      # 5 ranked strategies here
    ],
    "node_id": "node_3",
    "parent_id": "node_0",
    "depth": 1,
    "attributes": {"type": "submit"}
  }
}
```

---

### 4. **Agent 2: Automation Cataloger** (ENHANCED)
**File**: `agents/agent2_automation_cataloger.py`

**Changes**:
- `execute()`: Now accepts `input_data` with `frontend_scan_output`
- Calls `_build_xpath_strategy_catalog()` to process DOM graphs
- **NEW**: `_build_xpath_strategy_catalog()`: Build catalog from frontend scan
- **NEW**: `_generate_usage_hint()`: Generate usage hints for code generation

**XPath Strategy Catalog Output**:
```python
{
  "Login.submit_button": {
    "module": "Login",
    "selector_name": "submit_button",
    "element_type": "button",
    "primary_xpath": "//div[@id='user-form']/button[@type='submit']",
    "strategies": [
      # List of 5 ranked strategies
    ],
    "attributes": {"type": "submit"},
    "usage_hint": "Use for click actions (fallback strategies available)"
  }
}
```

---

### 5. **Vector DB Storage** (ENHANCED)
**File**: `storage/vector_db.py`

**Changes**:
- `store_automation_catalog()`: Calls `_store_xpath_strategies()`
- **NEW**: `_store_xpath_strategies()`: Store strategies in dedicated collection
- **NEW**: `get_xpath_strategies()`: Retrieve with filtering (module, selector, element type)
- **NEW**: `search_xpath_strategies()`: Semantic search for strategies
- **NEW**: `_filter_strategies()`: Manual filtering for file-based fallback

**Vector DB Collections**:
1. `frontend_catalog`: Frontend modules and components
2. `automation_catalog`: Common functions and page objects
3. **NEW**: `xpath_strategies`: Graph-based XPath strategies

---

### 6. **Selector Mapper** (ENHANCED)
**File**: `agents/selector_mapper.py`

**Changes**:
- `__init__()`: Load `self.xpath_strategies` from automation catalog
- `generate_xpath_builder_call()`: Added parameters:
  - `module_name`: Module to search strategies in
  - `include_fallbacks`: Whether to generate fallback code
- **NEW**: `_get_xpath_strategies()`: Get strategies for a selector
- **NEW**: `_generate_xpath_with_fallbacks()`: Generate code with fallback logic

**Enhanced Code Generation**:
```python
# PRIMARY XPath strategy
xpath = data_button_for('submit')

# Fallback 2: Uses parent ID + 1 level path (Score: 85)
fallback_xpath_2 = '//div[@id="user-form"]/button[@type="submit"]'

# Fallback 3: Uses tag + type attribute (Score: 75)
fallback_xpath_3 = '//button[@type="submit"]'

# Fallback 4: Full structural path with positions (Score: 50)
fallback_xpath_4 = '//form/button[3]'
```

---

### 7. **Agent 6: Function Generator** (ENHANCED)
**File**: `agents/agent6_function_generator.py`

**Changes**:
- `setup()`: Load `self.xpath_strategies` from vector store
- `_generate_function()`: Store `self.current_module` for use in step generation
- `_generate_framework_step_code()`: Pass module name and enable fallbacks when calling `generate_xpath_builder_call()`

**Before (without graph)**:
```python
headerXpath = data_header_text('Dashboard')
assert find(headerXpath).is_displayed()
```

**After (with graph and fallbacks)**:
```python
# Generate XPath with fallback strategies
# Primary XPath strategy
xpath = data_header_text('Dashboard')

# Fallback 2: Uses parent ID + 1 level path (Score: 85)
fallback_xpath_2 = '//div[@id="main"]/h1[@class="header"]'

# Fallback 3: Uses tag + class attribute (Score: 65)
fallback_xpath_3 = '//h1[@class="page-header dashboard-header"]'

wait(10, xpath)
scroll(xpath)
assert find(xpath).is_displayed()
```

---

### 8. **Pipeline Orchestrator** (ENHANCED)
**File**: `orchestrator/pipeline.py`

**Changes**:
- `initialize_catalogs()`: Pass `frontend_catalog` to Agent 2
  ```python
  automation_catalog = self.agents['automation_cataloger'].execute({
      'frontend_scan_output': frontend_catalog
  })
  ```
- Display XPath strategy count in catalog statistics

---

## How It Works: Step-by-Step Flow

### Phase 1: Catalog Building (Agents 1 & 2)

```
User runs: python main.py --force-refresh

1. Agent 1 scans Rescript repository
   ├── Finds all .res files
   ├── Extracts JSX blocks
   ├── Builds DOM graph for each file
   │   ├── node_0: form#user-form
   │   ├── node_1: input[name="username"]
   │   ├── node_2: input[name="password"]
   │   └── node_3: button[type="submit"]
   └── For each element:
       ├── Generate 5-9 XPath strategies
       └── Rank by robustness score

2. Agent 2 receives DOM graphs
   ├── Processes each module's graph
   ├── Builds XPath strategy catalog
   │   ├── Login.username_input
   │   ├── Login.password_input
   │   └── Login.submit_button
   └── Stores in Vector DB
```

### Phase 2: Test Generation (Agents 3-8)

```
User runs: python main.py "Test login with valid credentials" --module Login

Agent 3-5: Generate test steps (unchanged)

Agent 6: Function Generator
├── Loads XPath strategies from Vector DB
├── For each test step:
│   ├── Maps action to selector
│   ├── Calls selector_mapper.generate_xpath_builder_call()
│   │   ├── Looks up strategies for Login.submit_button
│   │   ├── Primary: data_button_for('submit')
│   │   └── Fallbacks: 3-4 graph-based strategies
│   └── Generates code with fallback XPaths
└── Output: Python functions with intelligent fallbacks

Agent 7-8: Optimize and generate test files (unchanged)
```

---

## Strategy Scoring System

### Robustness Scores (0-100)

| Strategy Type | Score | Stability | Use Case |
|--------------|-------|-----------|----------|
| **data_attribute** | 100 | Excellent | Elements with `data-testid`, `data-*` |
| **id_based** | 95 | Excellent | Elements with unique `id` |
| **id_parent_path** | 85 | Good | Parent has ID, build path to child |
| **multi_attribute** | 75 | Good | Combine `type`, `name`, `class` |
| **class_based** | 65 | Moderate | CSS classes (can change) |
| **structural_path** | 50 | Moderate | Full DOM path (breaks on restructure) |
| **relative_sibling** | 40 | Fragile | Position relative to sibling |
| **text_based** | 25 | Fragile | Text content (i18n breaks) |
| **type_position** | 15 | Very Fragile | Tag + position only |

### Example: Button with NO data attributes

**DOM Structure**:
```html
<div id="actions-panel">
  <div class="button-group">
    <button class="btn btn-primary">Cancel</button>
    <button class="btn btn-success">Submit</button>
  </div>
</div>
```

**Generated Strategies for "Submit" button**:
```python
[
  # Strategy 1: Parent with ID + path (Score: 85)
  {
    "xpath": "//div[@id='actions-panel']//button[@class='btn btn-success']",
    "description": "Uses parent ID + class attribute"
  },

  # Strategy 2: Multi-attribute (Score: 75)
  {
    "xpath": "//button[@class='btn btn-success']",
    "description": "Uses class attributes"
  },

  # Strategy 3: Structural path (Score: 50)
  {
    "xpath": "//div[@id='actions-panel']/div[1]/button[2]",
    "description": "Full structural path with positions"
  },

  # Strategy 4: Text-based (Score: 25)
  {
    "xpath": "//button[contains(text(), 'Submit')]",
    "description": "Uses text content (fragile)"
  }
]
```

---

## Benefits

### 1. **Robustness**
- **Multiple fallback strategies** if primary XPath fails
- **Intelligent ranking** by stability
- **Structural information** preserved

### 2. **Handles Missing IDs**
- **Parent-child relationships** used when element lacks ID
- **Sibling positions** tracked
- **Multi-attribute combinations** generated

### 3. **Maintainability**
- **Clear strategy descriptions** in generated code
- **Robustness scores** help prioritize fixes
- **Semantic search** in vector DB

### 4. **Automation**
- **No manual XPath writing** required
- **Consistent strategy** across all tests
- **Automatically adapts** to DOM structure

---

## Usage Example

### Before (Original System)

**Rescript Element**:
```rescript
<button onClick={handleSubmit}>
  {React.string("Submit Form")}
</button>
```

**Generated XPath** (fragile):
```python
# Falls back to text-based XPath
xpath = "//button[contains(text(), 'Submit Form')]"
# Breaks if text changes or gets internationalized
```

---

### After (Graph-Based System)

**Rescript Element** (same):
```rescript
<form id="user-form">
  <button type="submit" onClick={handleSubmit}>
    {React.string("Submit Form")}
  </button>
</form>
```

**DOM Graph Generated**:
```
node_0 (form#user-form)
└── node_1 (button[type="submit"])
```

**Generated XPath Strategies**:
```python
# Primary XPath strategy
xpath = data_button_for('submit')

# Fallback 2: Parent ID + attribute (Score: 85)
fallback_xpath_2 = '//form[@id="user-form"]//button[@type="submit"]'

# Fallback 3: Type + position (Score: 50)
fallback_xpath_3 = '//form[@id="user-form"]/button[1]'

# Fallback 4: Text-based (Score: 25)
fallback_xpath_4 = '//button[contains(text(), "Submit Form")]'
```

**Runtime Behavior**:
1. Try primary XPath (`data_button_for('submit')`)
2. If fails, try fallback_xpath_2 (parent ID + type)
3. If fails, try fallback_xpath_3 (structural path)
4. If all fail, error with all attempted XPaths

---

## Testing the Implementation

### 1. **Run with Force Refresh**
```bash
python main.py "Test user login" --module Login --force-refresh
```

**Expected Output**:
```
→ Agent 1: Scanning frontend repository...
✓ Frontend catalog created: 15 modules

→ Agent 2: Cataloging automation repository...
✓ Automation catalog created: 42 functions, 87 xpath strategies

→ Agent 6: Generating Python functions...
✓ Generated 3 Python functions
```

### 2. **Check Generated Code**
Look for XPath fallback comments in generated functions:
```python
# Primary XPath strategy
xpath = data_button_for('login')

# Fallback 2: Uses parent ID + 1 level path (Score: 85)
fallback_xpath_2 = '//div[@id="auth-panel"]//button[@type="submit"]'
```

### 3. **Verify Vector DB**
```python
from storage import VectorStore

config = {...}
store = VectorStore(config)

# Get all XPath strategies
strategies = store.get_xpath_strategies()
print(f"Total strategies: {len(strategies)}")

# Search for login button strategies
results = store.search_xpath_strategies("login button", n_results=3)
for result in results:
    print(result['primary_xpath'])
    print(result['strategies'])
```

---

## Configuration

No additional configuration required! The system automatically:
- Detects ReScript files
- Builds DOM graphs
- Generates strategies
- Stores in Vector DB

### Optional: Adjust Strategy Count

In `agents/agent6_function_generator.py`:
```python
# Generate up to 5 strategies (default)
strategies = strategy_builder.generate_strategies(node_id, max_strategies=5)

# Generate more strategies for critical elements
strategies = strategy_builder.generate_strategies(node_id, max_strategies=8)
```

---

## Troubleshooting

### Issue: No XPath strategies generated

**Cause**: DOM graph building failed

**Solution**:
1. Check if ReScript files have valid JSX
2. Verify file paths in config
3. Check logs for parsing errors

### Issue: Only primary XPath, no fallbacks

**Cause**: `include_fallbacks=False` or no strategies in catalog

**Solution**:
1. Run with `--force-refresh` to rebuild catalog
2. Check `generate_xpath_builder_call()` has `include_fallbacks=True`
3. Verify vector DB has xpath_strategies collection

### Issue: Strategies not matching elements

**Cause**: Module name mismatch

**Solution**:
1. Ensure module name passed to Agent 6 matches frontend module name
2. Check catalog keys: `{module}.{selector_name}`
3. Use semantic search as fallback

---

## Future Enhancements

1. **Machine Learning Scoring**: Train model on test failure rates to adjust robustness scores
2. **Dynamic Strategy Selection**: Runtime feedback loop to prefer strategies that work
3. **Cross-Browser Compatibility**: Different strategies for different browsers
4. **Visual Regression**: Use screenshots to validate XPath correctness
5. **Auto-Healing**: Automatically update XPaths when DOM changes detected

---

## Summary

The graph-based XPath generation system transforms fragile, text-based selectors into robust, multi-strategy XPath expressions. By leveraging DOM hierarchy and parent-child relationships, the system generates intelligent fallbacks that handle cases where elements lack IDs or data attributes.

**Key Achievement**: Eliminates the "no ID present" problem by using structural information from the DOM graph to create reliable, maintainable XPath selectors.
