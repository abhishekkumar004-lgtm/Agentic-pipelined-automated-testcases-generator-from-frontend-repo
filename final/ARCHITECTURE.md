# System Architecture 🏗️

## Overview

The Enhanced Test Generation System uses a streamlined 3-agent pipeline with repository-aware enhancement and iterative refinement.

## High-Level Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INPUT                               │
│  • Module Name: "UserManagement"                                │
│  • Summary: "login click create check created"                  │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                  CONFIGURATION LOADING                          │
│  • Load .env file                                               │
│  • Validate paths and API keys                                  │
│  • Initialize directories                                       │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              STEP 0: REPOSITORY ANALYSIS                        │
│                                                                 │
│  RepoStructureAnalyzer                                          │
│  ├─ Scan frontend repository                                   │
│  ├─ Identify modules                                            │
│  ├─ Extract components & pages                                 │
│  ├─ Find data attributes                                       │
│  ├─ Detect framework patterns                                  │
│  └─ Cache results                                              │
│                                                                 │
│  Output: {                                                      │
│    modules: {...},                                              │
│    global_components: [...],                                    │
│    common_patterns: {...}                                       │
│  }                                                              │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              STEP 1: PROMPT ELABORATION                         │
│                                                                 │
│  Agent 1: PromptElaborator                                      │
│  ├─ Input: Module + Brief Summary                              │
│  ├─ Process: AI elaboration                                    │
│  └─ Output: Detailed test scenario                            │
│                                                                 │
│  Example Output:                                                │
│  "This test validates the complete user management flow,       │
│   starting with login authentication, followed by creating     │
│   a new user, verifying the creation was successful..."        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              STEP 2: TESTCASE DIVISION                          │
│                                                                 │
│  Agent 2: TestcaseDivider                                       │
│  ├─ Input: Elaborated scenario                                │
│  ├─ Process: AI division into test cases                      │
│  └─ Output: List of individual test cases                     │
│                                                                 │
│  Example Output:                                                │
│  [                                                              │
│    {                                                            │
│      testcase_id: "TC001",                                     │
│      testcase_name: "User Login",                              │
│      priority: "High",                                         │
│      test_flow: "..."                                          │
│    },                                                           │
│    { testcase_id: "TC002", ... },                              │
│    ...                                                          │
│  ]                                                              │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│         STEP 3: TESTCASE ENHANCEMENT (SELF-LOOP)                │
│                                                                 │
│  Agent 3: TestcaseEnhancer                                      │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  ITERATION 1: Initial Enhancement                        │  │
│  │  ├─ Input: Test cases + Repo structure                  │  │
│  │  ├─ Add repository context                              │  │
│  │  ├─ Add component paths                                 │  │
│  │  ├─ Add data attributes                                 │  │
│  │  ├─ Enhance test flows                                  │  │
│  │  └─ Generate feedback                                   │  │
│  └──────────────────────┬───────────────────────────────────┘  │
│                         │                                       │
│                         ▼                                       │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  ITERATION 2: Refinement                                 │  │
│  │  ├─ Input: Enhanced TCs + Previous feedback             │  │
│  │  ├─ Refine technical details                            │  │
│  │  ├─ Add specific selectors                              │  │
│  │  ├─ Improve step descriptions                           │  │
│  │  ├─ Add edge case handling                              │  │
│  │  └─ Final validation                                    │  │
│  └──────────────────────┬───────────────────────────────────┘  │
│                         │                                       │
│  Final Output: Enhanced testcases with repository context      │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│         STEP 4: STORAGE & PARSING                               │
│                                                                 │
│  TestcaseStorage                                                │
│  ├─ Save to timestamped file                                   │
│  ├─ Parse into detailed list                                   │
│  ├─ Add metadata                                               │
│  └─ Export JSON                                                │
│                                                                 │
│  Output Files:                                                  │
│  • {module}_testcases_{timestamp}.json                         │
│  • {module}_detailed_testcases.json                            │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FINAL OUTPUT                                 │
│                                                                 │
│  Enhanced Testcases JSON:                                       │
│  [                                                              │
│    {                                                            │
│      index: 1,                                                 │
│      module: "UserManagement",                                 │
│      testcase_id: "TC001",                                     │
│      testcase_name: "User Login with Valid Credentials",       │
│      description: "...",                                       │
│      priority: "High",                                         │
│      test_flow: "...",                                         │
│      enhanced: true,                                           │
│      repository_context: {                                     │
│        related_components: ["LoginForm.res"],                  │
│        data_attributes: ["data-testid-username"],              │
│        file_paths: ["src/modules/auth/"]                       │
│      },                                                         │
│      automation_ready: true                                    │
│    }                                                            │
│  ]                                                              │
└─────────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Configuration System

**File**: `core/config.py`

```python
class Config:
    # Singleton pattern
    # Loads from .env
    # Validates required settings
    # Creates output directories
```

**Key Features**:
- Environment variable loading
- Path validation
- Directory creation
- Singleton pattern for global access

### 2. Base Agent

**File**: `core/base_agent.py`

```python
class BaseAgent:
    # Abstract base class
    # Logging setup
    # Cache management
    # Output saving
```

**Key Features**:
- Standardized logging per agent
- Cache load/save functionality
- Output file management
- Abstract execute method

### 3. Repository Structure Analyzer

**File**: `agents/repo_structure_analyzer.py`

**Purpose**: One-time analysis of frontend repository

**Process**:
1. Find src directory
2. Identify module directories
3. Scan for components & pages
4. Extract data-* attributes
5. Detect framework patterns
6. Cache results

**Output**:
```json
{
  "modules": {
    "UserManagement": {
      "path": "src/modules/users",
      "components": ["UserList.res", "UserForm.res"],
      "data_attributes": ["data-testid-user-table"],
      "description": "..."
    }
  },
  "global_components": [...],
  "common_patterns": {...}
}
```

### 4. Agent 1: Prompt Elaborator

**File**: `agents/agent1_prompt_elaborator.py`

**Input**:
```json
{
  "module": "UserManagement",
  "summary": "login click create check"
}
```

**Process**:
- Sends to Claude Sonnet 4.5
- Uses system prompt for elaboration
- Expands keywords into scenarios

**Output**:
```json
{
  "module": "UserManagement",
  "original_summary": "...",
  "elaborated_scenario": "Detailed description..."
}
```

### 5. Agent 2: Testcase Divider

**File**: `agents/agent2_testcase_divider.py`

**Input**: Elaborated scenario

**Process**:
- Sends to Claude Sonnet 4.5
- Requests JSON array of test cases
- Parses response into structured format

**Output**:
```json
{
  "module": "UserManagement",
  "testcases": [
    {
      "testcase_id": "TC001",
      "testcase_name": "...",
      "description": "...",
      "priority": "High",
      "test_flow": "..."
    }
  ]
}
```

### 6. Agent 3: Testcase Enhancer (Self-Loop)

**File**: `agents/agent3_testcase_enhancer.py`

**Input**:
```json
{
  "module": "UserManagement",
  "testcases": [...],
  "repo_structure": {...}
}
```

**Process**:

**Iteration 1**:
1. Receive test cases + repo structure
2. Send to AI with context
3. AI adds repository-specific details
4. Parse enhanced test cases
5. Generate feedback

**Iteration 2**:
1. Receive previous enhanced TCs + feedback
2. Send to AI for refinement
3. AI makes incremental improvements
4. Parse final enhanced test cases
5. No more iterations (configurable)

**Output**:
```json
{
  "module": "UserManagement",
  "enhanced_testcases": [...],
  "iterations": [
    {
      "iteration": 1,
      "testcases": [...],
      "improvements_made": [...]
    },
    {
      "iteration": 2,
      "testcases": [...],
      "improvements_made": [...]
    }
  ]
}
```

### 7. Testcase Storage

**File**: `utils/testcase_storage.py`

**Functions**:
- `save_testcases()` - Save to timestamped file
- `load_testcases()` - Load from file
- `parse_testcases_to_list()` - Parse into detailed list
- `display_testcases_summary()` - Pretty print
- `export_to_json()` - Export to file
- `filter_by_priority()` - Filter by priority
- `get_enhanced_testcases()` - Get only enhanced

## Data Flow

```
Module + Summary
       ↓
Elaborated Scenario (text)
       ↓
Test Cases (array of objects)
       ↓
Enhanced Test Cases (with repo context)
       ↓
Detailed List (JSON array)
       ↓
Next Stage Processing
```

## Caching Strategy

1. **Repository Structure**: Cached indefinitely until `--force-scan`
2. **Agent Outputs**: Optionally saved (controlled by config)
3. **Cache Key**: Based on repo path name

## Error Handling

- Configuration validation before execution
- Try-catch in each agent
- Fallback to original data on parse failures
- Detailed logging at each step
- Graceful degradation

## Logging

Each agent logs to:
- Console (INFO level)
- File (DEBUG level)

Log files: `output/logs/{AgentName}.log`

## Extension Points

1. **Add more agents**: Inherit from `BaseAgent`
2. **Modify iterations**: Change `AGENT3_SELF_LOOP_ITERATIONS`
3. **Custom parsing**: Extend `TestcaseStorage`
4. **Different AI models**: Change `AI_MODEL` in config

## Performance

- Repository scan: ~10-30 seconds (cached after first run)
- Agent 1: ~5-10 seconds
- Agent 2: ~10-15 seconds
- Agent 3 (2 iterations): ~20-30 seconds
- **Total**: ~45-85 seconds for complete pipeline

## Scalability

- Handles repos with 100+ modules
- Processes 10+ test cases per run
- Caching reduces subsequent runs to ~30 seconds
- Parallel agent execution possible (future enhancement)

---

**Version**: 1.0.0
**Last Updated**: November 2025
