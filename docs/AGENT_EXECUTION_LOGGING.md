# Agent Execution Logging

## Automatic Input/Output Recording

Every agent execution is now automatically recorded to individual JSON files with complete input and output data.

---

## How It Works

### 1. **Automatic Recording**
- Every time an agent executes, its input and output are saved to a file
- Files are numbered sequentially for each agent
- Each execution creates a new file

### 2. **File Naming Convention**
```
<AgentName>_<ExecutionNumber>_<Timestamp>.json
```

**Examples:**
```
PromptElaborator_1_20251113_192453.json
PromptElaborator_2_20251113_194521.json
TestCaseDivider_1_20251113_192455.json
TestCaseDivider_2_20251113_194523.json
FunctionGenerator_1_20251113_192458.json
FunctionGenerator_2_20251113_194526.json
FunctionGenerator_3_20251113_194845.json
```

### 3. **Storage Location**
```
output/agent_logs/
├── PromptElaborator_1_20251113_192453.json
├── PromptElaborator_2_20251113_194521.json
├── TestCaseDivider_1_20251113_192455.json
├── TestCaseDivider_2_20251113_194523.json
├── StepGenerator_1_20251113_192456.json
├── FunctionGenerator_1_20251113_192458.json
├── FunctionGenerator_2_20251113_194526.json
├── FunctionGenerator_3_20251113_194845.json
├── CodeOptimizer_1_20251113_192501.json
├── TestFileGenerator_1_20251113_192503.json
└── CodeValidator_1_20251113_192505.json
```

---

## File Format

Each JSON file contains:

```json
{
  "agent": "PromptElaborator",
  "execution_number": 1,
  "timestamp": "2025-11-13T19:24:53.123456",
  "input": {
    "prompt": "login verify dashboard",
    "module": "UserLogin"
  },
  "output": {
    "module": "UserLogin",
    "original_prompt": "login verify dashboard",
    "elaborated_scenario": "...",
    "test_flow": [
      {
        "id": "step_001",
        "description": "Navigate to login page",
        "action": "navigate",
        "expected": "Page loads successfully"
      },
      {
        "id": "step_002",
        "description": "Enter username",
        "action": "input",
        "expected": "Username is entered"
      }
    ]
  }
}
```

---

## Example Execution Logs

### Agent 3: Prompt Elaborator - Execution 1

**File:** `PromptElaborator_1_20251113_192453.json`

```json
{
  "agent": "PromptElaborator",
  "execution_number": 1,
  "timestamp": "2025-11-13T19:24:53.456789",
  "input": {
    "prompt": "login verify dashboard",
    "module": "UserLogin"
  },
  "output": {
    "module": "UserLogin",
    "original_prompt": "login verify dashboard",
    "elaborated_scenario": "User login test flow with dashboard verification",
    "test_flow": [
      {
        "id": "step_001",
        "description": "Navigate to application login page",
        "action": "navigate",
        "expected": "Login page loads successfully"
      },
      {
        "id": "step_002",
        "description": "Verify username field is visible",
        "action": "verify",
        "expected": "Username input field is present"
      },
      {
        "id": "step_003",
        "description": "Enter valid username",
        "action": "input",
        "selector": "username",
        "expected": "Username is entered correctly"
      }
    ]
  }
}
```

### Agent 4: Test Case Divider - Execution 1

**File:** `TestCaseDivider_1_20251113_192455.json`

```json
{
  "agent": "TestCaseDivider",
  "execution_number": 1,
  "timestamp": "2025-11-13T19:24:55.123456",
  "input": {
    "module": "UserLogin",
    "original_prompt": "login verify dashboard",
    "test_flow": [...]
  },
  "output": {
    "module": "UserLogin",
    "total_test_cases": 4,
    "reusable_count": 3,
    "test_cases": [
      {
        "id": "TC001",
        "name": "test_navigate_to_login",
        "reusable": true,
        "priority": "high",
        "steps": [...]
      },
      {
        "id": "TC002",
        "name": "test_verify_login_elements",
        "reusable": true,
        "priority": "high",
        "steps": [...]
      }
    ]
  }
}
```

### Agent 6: Function Generator - Execution 1

**File:** `FunctionGenerator_1_20251113_192458.json`

```json
{
  "agent": "FunctionGenerator",
  "execution_number": 1,
  "timestamp": "2025-11-13T19:24:58.789012",
  "input": {
    "test_cases": [...],
    "module": "UserLogin"
  },
  "output": {
    "module": "UserLogin",
    "total_functions": 3,
    "functions": [
      {
        "function_name": "func_navigate_to_login",
        "code": "def func_navigate_to_login(self, url=None):\n    ...",
        "reusable": true,
        "lines_of_code": 12,
        "parameters": [
          {
            "name": "url",
            "type": "str",
            "default": "None"
          }
        ]
      }
    ]
  }
}
```

### Agent 6: Function Generator - Execution 2 (Feedback Loop)

**File:** `FunctionGenerator_2_20251113_192526.json`

```json
{
  "agent": "FunctionGenerator",
  "execution_number": 2,
  "timestamp": "2025-11-13T19:25:26.345678",
  "input": {
    "test_cases": [...],
    "module": "UserLogin",
    "feedback": {
      "page_object_feedback": "Add missing decorators",
      "test_file_feedback": "Fix import statements",
      "page_object_issues": [],
      "test_file_issues": [
        {
          "rule_id": "TEST_001",
          "message": "Missing @pytest.mark.usefixtures decorator"
        }
      ]
    }
  },
  "output": {
    "module": "UserLogin",
    "total_functions": 3,
    "functions": [...]
  }
}
```

---

## Use Cases

### 1. **Debugging**
Review exact input/output for each agent when issues occur:
```bash
cat output/agent_logs/FunctionGenerator_1_*.json | jq '.output.functions[0].code'
```

### 2. **Understanding Data Flow**
Trace how data transforms through the pipeline:
```bash
# See what Agent 3 produced
cat output/agent_logs/PromptElaborator_1_*.json | jq '.output.test_flow'

# See what Agent 4 did with it
cat output/agent_logs/TestCaseDivider_1_*.json | jq '.input.test_flow'
```

### 3. **Feedback Loop Analysis**
See how code improves across iterations:
```bash
# First attempt
cat output/agent_logs/FunctionGenerator_1_*.json | jq '.output'

# After feedback
cat output/agent_logs/FunctionGenerator_2_*.json | jq '.output'
```

### 4. **Performance Monitoring**
Track execution times and iterations:
```bash
# Count how many times each agent ran
ls output/agent_logs/ | grep FunctionGenerator | wc -l
```

### 5. **AI Output Analysis**
Extract actual AI-generated code for review:
```bash
# Get all function code from first execution
cat output/agent_logs/FunctionGenerator_1_*.json | jq '.output.functions[].code'
```

---

## Terminal Output

When agents execute, you'll see:

```
→ Agent 3: Elaborating test scenario...

💭 Elaborating Test Scenario:
  Module: UserLogin
  Prompt: "login verify dashboard"
  Calling LLM to generate detailed test flow...

  ✓ Elaborated into 22 steps:
  ────────────────────────────────────────────────────────────────
  1. Navigate to application login page
  2. Verify login page loads successfully
  ...
  ────────────────────────────────────────────────────────────────

2025-11-13 19:24:53 - PromptElaborator - INFO - Elaboration complete: 22 steps identified
2025-11-13 19:24:53 - PromptElaborator - INFO - 📝 Recorded execution to: output/agent_logs/PromptElaborator_1_20251113_192453.json
✓ Elaborated scenario: 22 steps identified
```

---

## Benefits

### ✅ **Complete Traceability**
- Every agent execution is recorded
- No data loss between pipeline runs
- Full audit trail of AI decisions

### ✅ **Easy Debugging**
- Inspect exact input that caused issues
- See what agent actually produced
- Track data transformations

### ✅ **Feedback Loop Transparency**
- See original attempt (execution 1)
- See feedback applied (execution 2)
- See final result (execution 3)

### ✅ **AI Quality Monitoring**
- Review AI-generated code quality
- Compare different executions
- Identify patterns in AI behavior

### ✅ **Development Insights**
- Understand how agents work
- Optimize prompts based on output
- Improve agent implementations

---

## File Cleanup

Logs accumulate over time. Clean old logs periodically:

```bash
# Remove logs older than 7 days
find output/agent_logs/ -name "*.json" -mtime +7 -delete

# Remove all logs
rm -rf output/agent_logs/*.json

# Keep only last execution of each agent
cd output/agent_logs/
for agent in PromptElaborator TestCaseDivider StepGenerator FunctionGenerator CodeOptimizer TestFileGenerator CodeValidator; do
    ls -t ${agent}_*.json | tail -n +2 | xargs rm -f
done
```

---

## Configuration

Logging is enabled by default. To disable:

```python
# In agents/base_agent.py, modify _record_execution() to return early:

def _record_execution(self, input_data: Any, output_data: Any, execution_num: int):
    """Record agent execution input and output to files"""
    # Disable logging
    return

    # ... rest of the method
```

Or set a config flag:

```yaml
# config.yaml
agent_logging:
  enabled: true
  directory: ./output/agent_logs
  max_files_per_agent: 10  # Keep only last 10 executions
```

---

## Summary

**Every agent execution is now automatically logged!**

- 📝 Input recorded
- 📝 Output recorded
- 📝 Timestamp recorded
- 📝 Execution number tracked
- 📝 JSON format for easy parsing

**Files saved to:** `output/agent_logs/`

**Naming:** `<Agent>_<Number>_<Timestamp>.json`

**Example:** If Agent 6 runs 3 times during a pipeline execution with feedback loop:
- `FunctionGenerator_1_20251113_192458.json` - Initial generation
- `FunctionGenerator_2_20251113_192526.json` - After feedback iteration 1
- `FunctionGenerator_3_20251113_192845.json` - After feedback iteration 2

🎯 **Now you can see exactly what each AI agent receives and produces!**
