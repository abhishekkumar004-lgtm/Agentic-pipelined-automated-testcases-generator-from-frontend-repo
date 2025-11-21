# Simple XPath Usage with Common Functions

## Overview

The system now generates **simple, direct code** using common functions (`find()`, `clk()`, `wait()`, `scroll()`) with graph-based XPaths, instead of wrapping everything in component methods like `btn.func_data_button_for()`.

---

## Changes Made

### **Selector Mapper - Simplified Code Generation**

**File**: [agents/selector_mapper.py](agents/selector_mapper.py:291-341)

#### **Button Click - NEW Approach**

**Before (Component Method):**
```python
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
    dataButtonTextKeyValue='Submit'
)
```

**After (Direct Common Functions):**
```python
# Using graph-based XPath (Score: 85)
xpath = '//form[@id="login-form"]//button[@type="submit"]'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))
```

✅ **Much simpler!** Only 4 lines instead of 12.

---

#### **Input Field - NEW Approach**

**Before (Component Method):**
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

**After (Direct Common Functions):**
```python
# Using graph-based XPath (Score: 90)
xpath = '//form[@id="login-form"]//input[@name="username"]'
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys(username)
```

✅ **Much cleaner!** Only 5 lines instead of 17.

---

## Complete Example: Login Function

### **Generated Code (NEW Simple Approach)**

```python
def func_login(self, username=None, password=None):
    """
    Execute login with valid credentials

    Args:
        username: Username for login
        password: Password for login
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
    find(xpath).clear()
    find(xpath).send_keys(username)

    # Enter password
    # Using graph-based XPath (Score: 85)
    xpath = '//form[@id="login-form"]//input[@type="password"]'
    wait(10, xpath)
    scroll(xpath)
    find(xpath).clear()
    find(xpath).send_keys(password)

    # Click login button
    # Using graph-based XPath (Score: 85)
    xpath = '//form[@id="login-form"]//button[@type="submit"]'
    wait(10, xpath)
    scroll(xpath)
    clk(find(xpath))

    waitUntilNot()

    # Verify dashboard header
    # Using graph-based XPath (Score: 90)
    xpath = '//div[@id="main-content"]//h1[@class="page-header"]'
    wait(10, xpath)
    scroll(xpath)
    assert find(xpath).is_displayed()
```

---

## Common Functions Used

From `CommonFunction` class (initialized in page object):

| Function | Purpose | Usage |
|----------|---------|-------|
| **find(xpath)** | Find element by XPath | `element = find(xpath)` |
| **clk(element)** | Click element | `clk(find(xpath))` |
| **wait(seconds, xpath)** | Wait for element to be clickable | `wait(10, xpath)` |
| **scroll(xpath)** | Scroll element into view | `scroll(xpath)` |
| **waitUntilNot()** | Wait until loading indicator disappears | `waitUntilNot()` |

### **Standard Pattern for Actions**

#### **Button Click:**
```python
xpath = '<graph-based-xpath>'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))
```

#### **Input Text:**
```python
xpath = '<graph-based-xpath>'
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys(value)
```

#### **Assertion:**
```python
xpath = '<graph-based-xpath>'
wait(10, xpath)
scroll(xpath)
assert find(xpath).is_displayed()
```

---

## Fallback Behavior

When **NO graph-based XPath strategies** are available, the system falls back to XPath builder functions:

```python
# Fallback for button (no strategies available)
xpath = data_button_for('submit')
wait(10, xpath)
scroll(xpath)
clk(find(xpath))

# Fallback for input (no strategies available)
xpath = data_input_name('username')
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys(username)
```

This maintains compatibility with existing XPath builder functions while preferring graph-based XPaths when available.

---

## Benefits

### 1. **Simplicity**
- ✅ 4-5 lines per action instead of 10-17
- ✅ Easy to read and understand
- ✅ Less boilerplate code

### 2. **Direct XPath Usage**
- ✅ XPath used directly with common functions
- ✅ No intermediate component method calls
- ✅ Standard Selenium/WebDriver patterns

### 3. **Graph-Based Robustness**
- ✅ XPaths generated from DOM structure
- ✅ Works for elements without IDs
- ✅ Robustness score displayed in comments

### 4. **Compatibility**
- ✅ Uses existing `find()`, `clk()`, `wait()`, `scroll()` from CommonFunction
- ✅ Falls back to XPath builders when needed
- ✅ No changes required to existing infrastructure

---

## Code Structure

### **Page Object Initialization**
```python
class LoginPage():
    """Page object for Login module"""

    def __init__(self, driver, wait):
        """Initialize page object"""
        self.driver = driver
        self.wait = wait
        self.common_function()

    def common_function(self):
        """Initialize common variables"""
        global find, clk, scroll, wait, attr, waitUntilNot
        cf = CommonFunction(self.driver, self.wait)
        find = cf.find_element
        clk = cf.click_argument
        scroll = cf.scroll
        wait = cf.web_driver_wait
        waitUntilNot = cf.wait_until_not_loading
        attr = cf.get_attribute
```

### **Generated Test Methods**
```python
def func_login(self, username=None, password=None):
    """Login with credentials"""

    # XPath generated from DOM graph
    xpath = '//form[@id="login-form"]//input[@name="username"]'
    wait(10, xpath)
    scroll(xpath)
    find(xpath).clear()
    find(xpath).send_keys(username)

    # ... more actions
```

---

## XPath Strategy Selection

The system automatically selects the **best (highest-scoring) XPath strategy**:

| Score | Strategy | Example |
|-------|----------|---------|
| **85** | Parent ID + path | `//form[@id="login"]//button[@type="submit"]` |
| **75** | Multi-attribute | `//button[@type="submit"][@class="btn-primary"]` |
| **65** | Class-based | `//button[@class="submit-btn"]` |
| **50** | Structural path | `//form/div[2]/button[1]` |

The score is displayed in the comment:
```python
# Using graph-based XPath (Score: 85)
xpath = '//form[@id="login-form"]//button[@type="submit"]'
```

---

## Comparison: Old vs New

### **Old Approach (Component Methods)**
```python
# Button click - 12 lines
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

# Input field - 17 lines
inp.func_data_input_name(
    dataInputNameKeyValue='username',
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

### **New Approach (Direct XPath)**
```python
# Button click - 4 lines
xpath = '//form[@id="login-form"]//button[@type="submit"]'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))

# Input field - 5 lines
xpath = '//form[@id="login-form"]//input[@name="username"]'
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys(username)
```

**Result**: **70% less code**, much more readable!

---

## Summary

**What Changed:**
- ✅ Removed component method wrappers (`btn.func_data_button_for()`, `inp.func_data_input_name()`)
- ✅ Direct usage of common functions (`find()`, `clk()`, `wait()`, `scroll()`)
- ✅ Graph-based XPaths used directly
- ✅ Simple, clean, readable code generation

**Impact:**
- 🎯 Significantly less generated code (70% reduction)
- 🎯 Standard Selenium patterns (`.clear()`, `.send_keys()`, `.click()`)
- 🎯 Still uses graph-based XPaths for robustness
- 🎯 Compatible with existing common function infrastructure

**Example Generated Function:**
```python
def func_login(self, username, password):
    # Enter username
    xpath = '//form[@id="login"]//input[@name="username"]'
    wait(10, xpath)
    scroll(xpath)
    find(xpath).clear()
    find(xpath).send_keys(username)

    # Click login
    xpath = '//form[@id="login"]//button[@type="submit"]'
    wait(10, xpath)
    scroll(xpath)
    clk(find(xpath))
```

Clean, simple, and robust! 🚀
