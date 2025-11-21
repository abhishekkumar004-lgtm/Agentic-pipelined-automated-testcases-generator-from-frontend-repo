# Real-Time Output Implementation

## Overview

All AI agents now print their output **in real-time** as they generate it, instead of batching output at the end. This provides immediate visibility into what each agent is doing.

---

## Changes Made

### **Agent 3: Prompt Elaborator** ([agents/agent3_prompt_elaborator.py](agents/agent3_prompt_elaborator.py:51-74))

**Added real-time output during elaboration:**

```python
# Real-time output: Starting elaboration
print(f"\n💭 Elaborating Test Scenario:")
print(f"  Module: {module_name}")
print(f"  Prompt: \"{human_prompt}\"")
print(f"  Calling LLM to generate detailed test flow...")

# ... LLM call and parsing ...

# Real-time output: Display elaborated steps
print(f"\n  ✓ Elaborated into {len(test_flow)} steps:")
print("  " + "─" * 60)
for idx, step in enumerate(test_flow[:10], 1):
    print(f"  {idx}. {step.get('description', 'N/A')}")
if len(test_flow) > 10:
    print(f"  ... and {len(test_flow) - 10} more steps")
print("  " + "─" * 60)
```

**Example Output:**
```
💭 Elaborating Test Scenario:
  Module: Login
  Prompt: "Test user login with valid credentials"
  Calling LLM to generate detailed test flow...

  ✓ Elaborated into 8 steps:
  ────────────────────────────────────────────────────────────
  1. Navigate to login page
  2. Enter valid username
  3. Enter valid password
  4. Click login button
  5. Wait for dashboard to load
  6. Verify user is logged in
  7. Verify dashboard header is visible
  8. Verify user menu is displayed
  ────────────────────────────────────────────────────────────
```

---

### **Agent 4: Test Case Divider** ([agents/agent4_testcase_divider.py](agents/agent4_testcase_divider.py:58-88))

**Added real-time output during test case division:**

```python
# Real-time output: Starting division
print(f"\n🔄 Dividing Into Test Cases:")
print(f"  Analyzing {len(test_flow)} steps...")

# ... division logic ...

print(f"  ✓ Divided into {len(test_cases)} test cases")

# ... mark reusable and identify dependencies ...

# Real-time output: Display test cases
print(f"\n  📋 Test Cases Created:")
print("  " + "─" * 60)
for idx, tc in enumerate(test_cases, 1):
    tc_id = tc.get('id', 'N/A')
    tc_name = tc.get('name', 'N/A')
    tc_reusable = "♻️  Reusable" if tc.get('reusable', False) else "🔄 Flow Test"
    tc_steps = len(tc.get('steps', []))
    tc_deps = len(tc.get('dependencies', []))

    print(f"  {idx}. [{tc_id}] {tc_name}")
    print(f"     Type: {tc_reusable} | Steps: {tc_steps} | Dependencies: {tc_deps}")
print("  " + "─" * 60)
print(f"  Summary: {len(test_cases)} total ({reusable_count} reusable)")
```

**Example Output:**
```
🔄 Dividing Into Test Cases:
  Analyzing 8 steps...
  ✓ Divided into 3 test cases

  📋 Test Cases Created:
  ────────────────────────────────────────────────────────────
  1. [TC001] test_login
     Type: ♻️  Reusable | Steps: 4 | Dependencies: 0
  2. [TC002] test_verify_dashboard
     Type: 🔄 Flow Test | Steps: 3 | Dependencies: 1
  3. [TC003] test_complete_flow
     Type: 🔄 Flow Test | Steps: 0 | Dependencies: 0
  ────────────────────────────────────────────────────────────
  Summary: 3 total (1 reusable)
```

---

### **Agent 5: Step Generator** ([agents/agent5_step_generator.py](agents/agent5_step_generator.py:46-86))

**Added real-time output during detailed step generation:**

```python
# Real-time output: Starting step generation
print(f"\n🔍 Generating Detailed Steps:")
print(f"  Processing {len(test_cases)} test cases...")

for idx, tc in enumerate(test_cases, 1):
    # Skip flow tests
    if 'calls' in tc:
        detailed_test_cases.append(tc)
        continue

    tc_name = tc.get('name', 'N/A')
    print(f"\n  [{idx}] {tc_name}")

    detailed_steps = self._generate_detailed_steps(tc, module)

    # Real-time output: Display step preview
    print(f"      ✓ Generated {len(detailed_steps)} detailed steps")
    if detailed_steps:
        print(f"      Preview:")
        for step_idx, step in enumerate(detailed_steps[:5], 1):
            action = step.get('action', 'N/A')
            desc = step.get('description', 'N/A')
            if len(desc) > 50:
                desc = desc[:47] + "..."
            print(f"        {step_idx}. [{action}] {desc}")
        if len(detailed_steps) > 5:
            print(f"        ... and {len(detailed_steps) - 5} more steps")

# Real-time output: Summary
print(f"\n  " + "─" * 60)
print(f"  ✓ Total detailed steps generated: {total_steps}")
print(f"  " + "─" * 60)
```

**Example Output:**
```
🔍 Generating Detailed Steps:
  Processing 3 test cases...

  [1] test_login
      ✓ Generated 4 detailed steps
      Preview:
        1. [navigate] Navigate to login page
        2. [input] Enter valid username
        3. [input] Enter valid password
        4. [click] Click login button

  [2] test_verify_dashboard
      ✓ Generated 3 detailed steps
      Preview:
        1. [wait] Wait for dashboard to load
        2. [assert] Verify dashboard header is visible
        3. [assert] Verify user menu is displayed

  ────────────────────────────────────────────────────────────
  ✓ Total detailed steps generated: 7
  ────────────────────────────────────────────────────────────
```

---

### **Agent 6: Function Generator** ([agents/agent6_function_generator.py](agents/agent6_function_generator.py:69-106))

**Already implemented - prints each function as generated:**

```python
print("\n⚙️  Generating Python Functions:")
for idx, tc in enumerate(test_cases, 1):
    function_name = tc.get('name', 'test_function')
    print(f"\n  [{idx}] Generating: {function_name}")

    function_code = self._generate_function(tc, module)

    # Print generated code immediately
    print(f"      ✓ Generated {len(function_code.splitlines())} lines")
    print("      " + "─" * 60)
    for line in function_code.splitlines()[:20]:
        print(f"      {line}")
    if len(function_code.splitlines()) > 20:
        print(f"      ... and {len(function_code.splitlines()) - 20} more lines")
    print("      " + "─" * 60)
```

**Example Output:**
```
⚙️  Generating Python Functions:

  [1] Generating: func_login
      ✓ Generated 28 lines
      ────────────────────────────────────────────────────────
      def func_login(self, username=None, password=None):
          """
          Execute login with valid credentials
          """
          # Generate test data if not provided
          import time
          timestamp = int(time.time())

          username = username or f'test_user_{timestamp}'
          password = password or 'Test@1234'

          # Navigate to login page
          self.driver.get(os.environ['environUrl'] + '/login')
          waitUntilNot()

          # Enter username
          # Using graph-based XPath (Score: 85)
          xpath = '//form[@id="login-form"]//input[@name="username"]'
          wait(10, xpath)
          scroll(xpath)
      ... and 8 more lines
      ────────────────────────────────────────────────────────
```

---

### **Agent 7: Code Optimizer** ([agents/agent7_code_optimizer.py](agents/agent7_code_optimizer.py:72-95))

**Already implemented - prints optimization progress and page object:**

```python
print("\n📄  Optimizing & Generating Page Object:")
optimized_functions = []
for idx, func in enumerate(functions, 1):
    func_name = func.get('function_name', 'unknown')
    print(f"  [{idx}] Optimizing: {func_name}")

    optimized_code = self._optimize_function(func)
    optimized_functions.append({**func, "optimized_code": optimized_code})

print(f"\n  ✓ Generating complete page object class...")
page_object_code = self._generate_page_object(module, optimized_functions, locators)

# Print page object preview in real-time
lines = page_object_code.split('\n')
print("  " + "─" * 60)
for line in lines[:25]:
    print(f"  {line}")
if len(lines) > 25:
    print(f"  ... and {len(lines) - 25} more lines")
print("  " + "─" * 60)
```

**Example Output:**
```
📄  Optimizing & Generating Page Object:
  [1] Optimizing: func_login
  [2] Optimizing: func_verify_dashboard

  ✓ Generating complete page object class...
  ────────────────────────────────────────────────────────────
  from src.source.imports import *


  class LoginPage():
      """Page object for Login module"""
      logger = LogGen.loggen()

      def __init__(self, driver, wait):
          """Initialize page object"""
          self.driver = driver
          self.wait = wait
          self.common_function()

      def common_function(self):
          """Initialize common variables"""
          global find, clk, scroll, wait, attr, inp, btn, waitUntilNot
          cf = CommonFunction(self.driver, self.wait)
          find = cf.find_element
          clk = cf.click_argument
          scroll = cf.scroll
          wait = cf.web_driver_wait
  ... and 42 more lines
  ────────────────────────────────────────────────────────────
```

---

### **Agent 8: Test File Generator** ([agents/agent8_test_generator.py](agents/agent8_test_generator.py:48-65))

**Added real-time output during test file generation:**

```python
# Real-time output: Starting test file generation
print(f"\n🧪 Generating Test File:")
print(f"  Module: {module}")
print(f"  Test cases: {len(test_cases)}")

# Generate test file
test_file_code = self._generate_test_file(module, test_cases)

# Real-time output: Display test file preview
lines = test_file_code.split('\n')
print(f"\n  ✓ Generated test file with {len(test_cases)} test methods")
print("  " + "─" * 60)
print("  Preview:")
for line in lines[:30]:
    print(f"  {line}")
if len(lines) > 30:
    print(f"  ... and {len(lines) - 30} more lines")
print("  " + "─" * 60)
```

**Example Output:**
```
🧪 Generating Test File:
  Module: Login
  Test cases: 3

  ✓ Generated test file with 3 test methods
  ────────────────────────────────────────────────────────────
  Preview:
  import pytest
  from src.configfiles.customLogger import LogGen
  from src.pages.dashboard.login_page import LoginPage

  @pytest.mark.usefixtures("setup")
  class TestLogin():
      """Test suite for Login module"""
      logger = LogGen.loggen()


      @pytest.mark.dependency()
      @pytest.mark.high_priority
      def test_login(self):
          """TC001: Verify User Login"""
          self.logger.info("**** Test Coverage : Validate User Login ****")

          global pageObj

          pageObj = LoginPage(self.driver, self.wait)

          pageObj.func_login()

      @pytest.mark.dependency()
      @pytest.mark.high_priority
      def test_verify_dashboard(self):
          """TC002: Verify Dashboard"""
          self.logger.info("**** Test Coverage : Validate Dashboard ****")
  ... and 15 more lines
  ────────────────────────────────────────────────────────────
```

---

### **Pipeline Updates** ([orchestrator/pipeline.py](orchestrator/pipeline.py))

**Removed duplicate printing** since agents now print their own output:

**Before:**
```python
# Agent 3: Elaborate prompt
print("\n→ Agent 3: Elaborating test scenario...")
elaborated = self.agents['prompt_elaborator'].execute({...})

if elaborated:
    step_count = len(elaborated.get('test_flow', []))
    print(f"✓ Elaborated scenario: {step_count} steps identified")

    # Print AI-generated steps
    print("\n📋 AI-Generated Steps:")
    for i, step in enumerate(elaborated.get('test_flow', [])[:], 1):
        print(f"  {i}. {step.get('description', 'N/A')}")
else:
    print("✗ Elaboration failed")
    return {}
```

**After:**
```python
# Agent 3: Elaborate prompt (prints its own output in real-time)
print("\n→ Agent 3: Elaborating test scenario...")
elaborated = self.agents['prompt_elaborator'].execute({...})

if not elaborated:
    print("✗ Elaboration failed")
    return {}
```

Same pattern applied to:
- Agent 4 (lines 160-166)
- Agent 5 (lines 168-178)
- Agent 7 (lines 191-201)
- Agent 8 (lines 203-213)

Agent 6 already had this pattern implemented.

---

## Complete Output Flow

When running the pipeline, the output now streams progressively:

```
================================================================================
STEP 1 & 2: Initializing Catalogs
================================================================================
✓ Loaded catalogs from cache

📊 Catalog Statistics:
  Frontend Catalog:
    • Total modules: 15
    • Total data attributes: 247

  Automation Catalog:
    • Total XPath builders: 12
    • Total common functions: 28
    • Component classes: 8

================================================================================
Generating Tests for Module: Login
================================================================================

📝 Input Prompt: "Test user login with valid credentials"
🎯 Target Module: Login
⚙️  Mode: DRY RUN

→ Agent 3: Elaborating test scenario...

💭 Elaborating Test Scenario:
  Module: Login
  Prompt: "Test user login with valid credentials"
  Calling LLM to generate detailed test flow...

  ✓ Elaborated into 8 steps:
  ────────────────────────────────────────────────────────────
  1. Navigate to login page
  2. Enter valid username
  3. Enter valid password
  4. Click login button
  ... (output continues in real-time)
  ────────────────────────────────────────────────────────────

→ Agent 4: Dividing into test cases...

🔄 Dividing Into Test Cases:
  Analyzing 8 steps...
  ✓ Divided into 3 test cases
  ... (continues)

→ Agent 5: Generating detailed steps...

🔍 Generating Detailed Steps:
  Processing 3 test cases...
  [1] test_login
      ✓ Generated 4 detailed steps
  ... (continues)

→ Agent 6: Generating Python functions...

⚙️  Generating Python Functions:
  [1] Generating: func_login
      ✓ Generated 28 lines
  ... (continues)

→ Agent 7: Optimizing code...

📄  Optimizing & Generating Page Object:
  [1] Optimizing: func_login
  ... (continues)

→ Agent 8: Generating test files...

🧪 Generating Test File:
  Module: Login
  Test cases: 3
  ... (continues)

================================================================================
PIPELINE COMPLETE
================================================================================
```

---

## Benefits

### 1. **Immediate Visibility**
- See what each agent is doing as it happens
- No waiting for batch output at the end

### 2. **Progress Tracking**
- Know which agent is currently running
- See how many items are being processed

### 3. **Early Error Detection**
- Spot issues immediately as they occur
- Don't wait until the end to see failures

### 4. **Better User Experience**
- Feels more responsive and interactive
- Clear indication that work is happening

### 5. **Debugging Assistance**
- Easy to see exactly where problems occur
- Output matches execution order

---

## Testing

To test the real-time output:

```bash
# Run with dry-run mode to see output without creating files
python main.py "Test user login" --module Login

# Watch the output stream progressively through all 8 agents
```

Each agent will print its output **as soon as** it completes its work, not at the end of the pipeline.

---

## Summary

**What Changed:**
- ✅ Agent 3: Prints elaborated test flow immediately
- ✅ Agent 4: Prints test cases as created
- ✅ Agent 5: Prints detailed steps with preview
- ✅ Agent 6: Already implemented (prints functions as generated)
- ✅ Agent 7: Already implemented (prints optimization progress)
- ✅ Agent 8: Prints test file preview immediately
- ✅ Pipeline: Removed duplicate printing - agents handle their own output

**Result:**
Complete **real-time streaming output** across the entire multi-agent pipeline! 🚀
