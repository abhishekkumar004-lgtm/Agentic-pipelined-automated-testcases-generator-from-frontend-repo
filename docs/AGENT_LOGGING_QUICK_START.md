# Agent Logging - Quick Start

## What Was Implemented

✅ **Automatic recording of every agent execution**

Every time an agent runs, it saves:
- Input data
- Output data
- Timestamp
- Execution number

---

## File Location

```
output/agent_logs/
```

---

## File Naming

```
<AgentName>_<ExecutionNumber>_<Timestamp>.json
```

**Examples:**
```
PromptElaborator_1_20251113_192453.json
FunctionGenerator_1_20251113_192458.json
FunctionGenerator_2_20251113_192526.json  ← 2nd execution (feedback loop)
FunctionGenerator_3_20251113_192845.json  ← 3rd execution (feedback loop)
```

---

## What You'll See

### Run Your Command:
```bash
python3 main.py --module UserLogin --input "login verify dashboard" --no-dry-run
```

### Terminal Output Includes:
```
→ Agent 3: Elaborating test scenario...
2025-11-13 19:24:53 - PromptElaborator - INFO - 📝 Recorded execution to: output/agent_logs/PromptElaborator_1_20251113_192453.json

→ Agent 4: Dividing into test cases...
2025-11-13 19:24:55 - TestCaseDivider - INFO - 📝 Recorded execution to: output/agent_logs/TestCaseDivider_1_20251113_192455.json

→ Agent 6: Generating Python functions...
2025-11-13 19:24:58 - FunctionGenerator - INFO - 📝 Recorded execution to: output/agent_logs/FunctionGenerator_1_20251113_192458.json

→ Validation Iteration 1/3
  Overall Score: 72/100

→ Regenerating code with feedback...
2025-11-13 19:25:26 - FunctionGenerator - INFO - 📝 Recorded execution to: output/agent_logs/FunctionGenerator_2_20251113_192526.json
```

---

## File Contents Example

**PromptElaborator_1_20251113_192453.json:**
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
    "test_flow": [
      {
        "id": "step_001",
        "description": "Navigate to login page"
      },
      {
        "id": "step_002",
        "description": "Enter username"
      }
    ]
  }
}
```

---

## Quick Commands

### View Agent Output
```bash
# See what Agent 3 (PromptElaborator) produced
cat output/agent_logs/PromptElaborator_1_*.json | jq '.output'

# See what Agent 6 (FunctionGenerator) generated on first attempt
cat output/agent_logs/FunctionGenerator_1_*.json | jq '.output.functions'

# See what Agent 6 generated after feedback
cat output/agent_logs/FunctionGenerator_2_*.json | jq '.output.functions'
```

### Count Executions
```bash
# How many times did FunctionGenerator run?
ls output/agent_logs/FunctionGenerator_*.json | wc -l
```

### View All Agent Logs
```bash
ls -lht output/agent_logs/
```

---

## Use Cases

### 1. **Debugging**
If something goes wrong, check the exact input/output:
```bash
cat output/agent_logs/FunctionGenerator_1_*.json
```

### 2. **Understanding Feedback Loop**
See how code improves:
```bash
# Before feedback
cat output/agent_logs/FunctionGenerator_1_*.json | jq '.output.functions[0].code'

# After feedback
cat output/agent_logs/FunctionGenerator_2_*.json | jq '.output.functions[0].code'
```

### 3. **Extract Generated Code**
Get the actual AI-generated code:
```bash
cat output/agent_logs/FunctionGenerator_1_*.json | jq -r '.output.functions[].code'
```

---

## Merchant Observability Campaign Example

When you run:
```bash
python3 main.py \
  --module MerchantObservabilityCampaign \
  --input "login pulse navigate merchant observability campaigns create campaign add email channel add conditional nodes upload csv file start now save verify created" \
  --no-dry-run
```

You'll get files like:
```
output/agent_logs/
├── PromptElaborator_1_20251113_194521.json
├── TestCaseDivider_1_20251113_194523.json
├── StepGenerator_1_20251113_194524.json
├── FunctionGenerator_1_20251113_194526.json
├── CodeOptimizer_1_20251113_194528.json
├── TestFileGenerator_1_20251113_194530.json
├── CodeValidator_1_20251113_194532.json
├── FunctionGenerator_2_20251113_194535.json  ← Feedback iteration 1
├── CodeOptimizer_2_20251113_194537.json      ← Feedback iteration 1
├── TestFileGenerator_2_20251113_194539.json  ← Feedback iteration 1
├── CodeValidator_2_20251113_194541.json      ← Validation iteration 2
```

Each file contains the complete input and output for that agent execution!

---

## Summary

✅ **All agents now log their input/output automatically**

✅ **Files saved to:** `output/agent_logs/`

✅ **Naming:** `<Agent>_<Number>_<Timestamp>.json`

✅ **Feedback loops tracked:** Multiple executions numbered sequentially

✅ **Complete transparency:** See exactly what each AI agent does

🎯 **Run your command and check `output/agent_logs/` to see all the agent execution data!**
