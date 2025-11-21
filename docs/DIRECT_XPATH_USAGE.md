# Direct XPath Usage in Generated Code

## Overview

The system now uses **graph-based XPaths directly** in the generated automation code, rather than just storing them as fallback comments. This means the AI-generated test code will automatically use the most robust XPath strategy available.

---

## Changes Made

### 1. **Selector Mapper Enhancement** ([agents/selector_mapper.py](agents/selector_mapper.py))

#### **Added `module_name` parameter to `generate_component_method_call()`**

**Before:**
```python
def generate_component_method_call(self, component_type, action, selector_value, test_data=None):
    # Only used data attribute approach
    return "btn.func_data_button_for(dataButtonForKeyValue='submit', ...)"
```

**After:**
```python
def generate_component_method_call(self, component_type, action, selector_value, test_data=None, module_name=None):
    # NEW: Get XPath strategies
    strategies = self._get_xpath_strategies(module_name, selector_value)

    if strategies and len(strategies) > 0:
        # Use best strategy directly
        best_strategy = strategies[0]
        xpath_str = best_strategy.get('xpath', '')

        return f"""# Using graph-based XPath (Score: {best_strategy.get('robustness_score', 0)})
xpath = '{xpath_str}'
btn.func_data_button_for(
    xpathExpression=xpath,
    ...
)"""
```

#### **Button Component Code Generation**

**Generated Code (with graph-based XPath):**
```python
# Using graph-based XPath (Score: 85)
xpath = '//div[@id="user-form"]//button[@type="submit"]'
btn.func_data_button_for(
    xpathExpression=xpath,
    buttonVisibility=True,
    buttonEnability=True,
    buttonClickability=True,
    iconAvailabilty=False,
    buttonTextAvailability=True,
    dataBadgeValue=False,
    dataButtonTextKeyValue='Submit'
)
```

**Fallback Code (when no strategies available):**
```python
btn.func_data_button_for(
    dataButtonForKeyValue='submit',
    buttonVisibility=True,
    buttonEnability=True,
    buttonClickability=True,
    iconAvailabilty=False,
    buttonTextAvailability=True,
    dataBadgeValue=False,
    dataButtonTextKeyValue='Submit'
)
```

#### **Input Field Code Generation**

**Generated Code (with graph-based XPath):**
```python
# Using graph-based XPath (Score: 90)
xpath = '//form[@id="login-form"]//input[@name="username"]'
inp.func_data_input_name(
    xpathExpression=xpath,
    placeholderKeyValue='Enter Username',
    dataFormLabelKeyValue='Username',
    mandatoryFieldLabel=False,
    typeAttributeKeyValue='text',
    fieldDataToPass=username,
    validationCase='alphanumeric',
    inputFieldVisibility=True,
    inputFieldWithLabel=True,
    inputFieldWithHint=False,
    fieldEnabled=True,
    inputFieldWithFieldIcon=False,
    inputFieldWithHelpIcon=False,
    charLengthValidationCheck=False
)
```

---

### 2. **Agent 6 Function Generator Enhancement** ([agents/agent6_function_generator.py](agents/agent6_function_generator.py))

#### **Button Click Actions**

**Change at Line 323-331:**
```python
if action == 'click':
    # Generate button component call with module context for XPath strategies
    component_code = self.selector_mapper.generate_component_method_call(
        'button',
        action,
        selector_value,
        test_data=None,
        module_name=getattr(self, 'current_module', None)  # NEW: Pass module name
    )
    code_lines.append(component_code)
```

#### **Input Actions**

**Change at Line 354-362:**
```python
# Generate input component call with module context for XPath strategies
component_code = self.selector_mapper.generate_component_method_call(
    'input',
    action,
    selector_value,
    test_data=test_data,
    module_name=getattr(self, 'current_module', None)  # NEW: Pass module name
)
code_lines.append(component_code)
```

#### **Assertion Actions**

**Change at Line 383-428:**
```python
if 'header' in description.lower() or 'text' in description.lower():
    # NEW: Get XPath strategies and use directly
    strategies = self.selector_mapper._get_xpath_strategies(
        getattr(self, 'current_module', None),
        selector_value
    )

    if strategies and len(strategies) > 0:
        # Use best strategy directly
        best_strategy = strategies[0]
        xpath_str = best_strategy.get('xpath', '')
        score = best_strategy.get('robustness_score', 0)

        code_lines.append(f"# Using graph-based XPath (Score: {score})")
        code_lines.append(f"xpath = '{xpath_str}'")
    else:
        # Fallback to data attribute approach
        code_lines.append(f"xpath = data_header_text('{selector_value}')")

    code_lines.append("wait(10, xpath)")
    code_lines.append("scroll(xpath)")
    code_lines.append("assert find(xpath).is_displayed()")
```

---

## Example: Complete Generated Function

### **Input Test Scenario**
```
User prompt: "Test login with valid credentials"
Module: Login
```

### **Generated Function (BEFORE changes)**
```python
def func_test_login_valid_credentials(self, username=None, password=None):
    """
    Test login with valid credentials

    Args:
        username: Username to login with
        password: Password to login with
    """
    # Navigate to login page
    self.driver.get(os.environ['environUrl'] + '/login')
    waitUntilNot()

    # Enter username
    inp.func_data_input_name(
        dataInputNameKeyValue='username',
        fieldDataToPass=username,
        ...
    )

    # Enter password
    inp.func_data_input_name(
        dataInputNameKeyValue='password',
        fieldDataToPass=password,
        ...
    )

    # Click login button
    btn.func_data_button_for(
        dataButtonForKeyValue='login',
        ...
    )
    waitUntilNot()

    # Assert dashboard header visible
    headerXpath = data_header_text('Dashboard')
    assert find(headerXpath).is_displayed()
```

### **Generated Function (AFTER changes - with graph-based XPaths)**
```python
def func_test_login_valid_credentials(self, username=None, password=None):
    """
    Test login with valid credentials

    Args:
        username: Username to login with
        password: Password to login with
    """
    # Navigate to login page
    self.driver.get(os.environ['environUrl'] + '/login')
    waitUntilNot()

    # Enter username
    # Using graph-based XPath (Score: 85)
    xpath = '//form[@id="login-form"]//input[@name="username"]'
    inp.func_data_input_name(
        xpathExpression=xpath,
        fieldDataToPass=username,
        placeholderKeyValue='Enter Username',
        dataFormLabelKeyValue='Username',
        mandatoryFieldLabel=False,
        typeAttributeKeyValue='text',
        validationCase='alphanumeric',
        inputFieldVisibility=True,
        inputFieldWithLabel=True,
        inputFieldWithHint=False,
        fieldEnabled=True,
        inputFieldWithFieldIcon=False,
        inputFieldWithHelpIcon=False,
        charLengthValidationCheck=False
    )

    # Enter password
    # Using graph-based XPath (Score: 85)
    xpath = '//form[@id="login-form"]//input[@type="password"]'
    inp.func_data_input_name(
        xpathExpression=xpath,
        fieldDataToPass=password,
        placeholderKeyValue='Enter Password',
        dataFormLabelKeyValue='Password',
        mandatoryFieldLabel=False,
        typeAttributeKeyValue='password',
        validationCase='alphanumeric',
        inputFieldVisibility=True,
        inputFieldWithLabel=True,
        inputFieldWithHint=False,
        fieldEnabled=True,
        inputFieldWithFieldIcon=False,
        inputFieldWithHelpIcon=False,
        charLengthValidationCheck=False
    )

    # Click login button
    # Using graph-based XPath (Score: 85)
    xpath = '//form[@id="login-form"]//button[@type="submit"]'
    btn.func_data_button_for(
        xpathExpression=xpath,
        buttonVisibility=True,
        buttonEnability=True,
        buttonClickability=True,
        iconAvailabilty=False,
        buttonTextAvailability=True,
        dataBadgeValue=False,
        dataButtonTextKeyValue='Login'
    )
    waitUntilNot()

    # Assert dashboard header visible
    # Using graph-based XPath (Score: 90)
    xpath = '//div[@id="main-content"]//h1[@class="page-header"]'
    wait(10, xpath)
    scroll(xpath)
    assert find(xpath).is_displayed()
```

---

## Key Benefits

### 1. **Direct XPath Usage**
- XPaths are used directly in component method calls via `xpathExpression` parameter
- No need for data attributes if structural XPath is more reliable

### 2. **Automatic Best Strategy Selection**
- System automatically chooses highest-scoring (most robust) XPath
- Score displayed in comment for transparency

### 3. **Graceful Fallback**
- If no graph-based strategies available, falls back to data attribute approach
- Ensures code generation never fails

### 4. **Element-Specific Strategies**
- Each button, input, dropdown gets its own optimized XPath
- Based on actual DOM structure from ReScript repository

### 5. **Works for Elements WITHOUT IDs**
- Can handle buttons/inputs that lack `data-testid` or `id` attributes
- Uses parent-child relationships, sibling positions, multi-attribute combinations

---

## XPath Strategy Scoring

The system uses these strategies in order of robustness:

| Strategy | Score | Example XPath | Use Case |
|----------|-------|---------------|----------|
| **data_attribute** | 100 | `//*[@data-testid="submit-btn"]` | Element has data attribute |
| **id_based** | 95 | `//*[@id="submit-button"]` | Element has unique ID |
| **id_parent_path** | 85 | `//form[@id="login"]//button[@type="submit"]` | Parent has ID |
| **multi_attribute** | 75 | `//button[@type="submit"][@class="btn-primary"]` | Multiple attributes |
| **class_based** | 65 | `//button[@class="submit-btn"]` | CSS class |
| **structural_path** | 50 | `//form/div[2]/button[1]` | DOM position |
| **text_based** | 25 | `//button[contains(text(), 'Submit')]` | Text content (fragile) |

---

## Testing the Changes

### 1. **Run with Force Refresh**
```bash
python main.py "Test user login" --module Login --force-refresh
```

### 2. **Check Generated Code**
Look for XPath usage in the output:
```python
# Using graph-based XPath (Score: 85)
xpath = '//div[@id="user-form"]//button[@type="submit"]'
btn.func_data_button_for(
    xpathExpression=xpath,
    ...
)
```

### 3. **Verify XPath Quality**
- Higher scores (80+) = More robust
- Check comment shows strategy type and score
- Verify XPath matches actual DOM structure

---

## Configuration

No additional configuration needed! The system automatically:
1. ✅ Scans ReScript repository during catalog building
2. ✅ Builds DOM graphs with parent-child relationships
3. ✅ Generates ranked XPath strategies
4. ✅ Uses best strategy in generated code
5. ✅ Falls back to data attributes if needed

---

## Summary

**What Changed:**
- Graph-based XPaths are now used **directly** in generated code
- Not just comments - actual `xpathExpression` parameter passed to component methods
- Automatic best-strategy selection based on robustness score
- Works seamlessly with existing data attribute approach as fallback

**Impact:**
- More robust tests that handle elements without IDs
- XPaths based on actual DOM structure from ReScript repository
- Transparent scoring system shows XPath quality
- Graceful degradation to data attributes when needed

**Result:**
Your automation code now uses intelligent, graph-based XPaths for all button clicks, input fields, and assertions! 🎉
