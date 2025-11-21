# Direct XPath Usage - No Builder Functions

## Change Summary

Removed all XPath builder function calls (like `data_button_for()`, `data_input_name()`, `data_header_text()`) from generated code. Now using **direct XPath strings** everywhere.

---

## What Changed

### **Before** (Using XPath Builder Functions)

```python
# Fallback when no graph-based strategies available
xpath = data_button_for('submit')
wait(10, xpath)
scroll(xpath)
clk(find(xpath))
```

### **After** (Using Direct XPath Strings)

```python
# Fallback: Use direct XPath with data attribute
xpath = '//*[@data-button-for="submit"]'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))
```

---

## Files Modified

### 1. **agents/selector_mapper.py**

#### **Button Click Code (Lines 306-314)**

**Before:**
```python
else:
    # Fallback to data attribute XPath builder
    xpath_func = f"data_button_for('{selector_value}')"
    code = f"""xpath = {xpath_func}
wait(10, xpath)
scroll(xpath)
clk(find(xpath))"""
    return code
```

**After:**
```python
else:
    # Fallback: Use direct XPath with data attribute
    xpath_str = f"//*[@data-button-for='{selector_value}']"
    code = f"""# Using data attribute XPath
xpath = '{xpath_str}'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))"""
    return code
```

#### **Input Field Code (Lines 334-343)**

**Before:**
```python
else:
    # Fallback to data attribute XPath builder
    xpath_func = f"data_input_name('{selector_value}')"
    code = f"""xpath = {xpath_func}
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys({field_data})"""
    return code
```

**After:**
```python
else:
    # Fallback: Use direct XPath with data attribute
    xpath_str = f"//*[@data-input-name='{selector_value}']"
    code = f"""# Using data attribute XPath
xpath = '{xpath_str}'
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys({field_data})"""
    return code
```

### 2. **agents/agent6_function_generator.py**

#### **Assertion Code (Lines 429-433)**

**Before:**
```python
else:
    # Fallback to data attribute approach
    code_lines.append(f"xpath = data_header_text('{selector_value}')")
```

**After:**
```python
else:
    # Fallback: Use direct XPath with data attribute
    xpath_str = f"//*[@data-header-text='{selector_value}']"
    code_lines.append(f"# Using data attribute XPath")
    code_lines.append(f"xpath = '{xpath_str}'")
```

---

## Code Generation Examples

### **Example 1: Button Click (With Graph-Based XPath)**

```python
# Using graph-based XPath (Score: 85)
xpath = '//form[@id="login-form"]//button[@type="submit"]'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))
```

**No change** - graph-based XPaths already use direct strings.

### **Example 2: Button Click (Fallback - No Graph Data)**

**Before:**
```python
xpath = data_button_for('submit')
wait(10, xpath)
scroll(xpath)
clk(find(xpath))
```

**After:**
```python
# Using data attribute XPath
xpath = '//*[@data-button-for="submit"]'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))
```

### **Example 3: Input Field (With Graph-Based XPath)**

```python
# Using graph-based XPath (Score: 90)
xpath = '//form[@id="login-form"]//input[@name="username"]'
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys(username)
```

**No change** - graph-based XPaths already use direct strings.

### **Example 4: Input Field (Fallback - No Graph Data)**

**Before:**
```python
xpath = data_input_name('username')
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys(username)
```

**After:**
```python
# Using data attribute XPath
xpath = '//*[@data-input-name="username"]'
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys(username)
```

### **Example 5: Assertion (With Graph-Based XPath)**

```python
# Using graph-based XPath (Score: 90)
xpath = '//div[@id="main-content"]//h1[@class="page-header"]'
wait(10, xpath)
scroll(xpath)
assert find(xpath).is_displayed()
```

**No change** - graph-based XPaths already use direct strings.

### **Example 6: Assertion (Fallback - No Graph Data)**

**Before:**
```python
xpath = data_header_text('Dashboard')
wait(10, xpath)
scroll(xpath)
assert find(xpath).is_displayed()
```

**After:**
```python
# Using data attribute XPath
xpath = '//*[@data-header-text="Dashboard"]'
wait(10, xpath)
scroll(xpath)
assert find(xpath).is_displayed()
```

---

## Benefits

### 1. **Simpler Code**
- ✅ No function imports needed
- ✅ Direct XPath strings are easier to understand
- ✅ No dependency on XPath builder modules

### 2. **Consistency**
- ✅ All XPaths use the same format (string literals)
- ✅ Whether graph-based or fallback, the pattern is consistent

### 3. **Standard Selenium**
- ✅ Direct XPath strings are standard Selenium practice
- ✅ Easier for manual testing and debugging
- ✅ Can copy-paste XPaths into browser dev tools

### 4. **No Black Box**
- ✅ XPath is visible in the code
- ✅ No hidden logic inside builder functions
- ✅ Easier to troubleshoot failures

---

## XPath Fallback Hierarchy

The system now follows this hierarchy:

1. **Graph-Based XPath** (Best - Score 50-100)
   ```python
   xpath = '//form[@id="login"]//button[@type="submit"]'
   ```

2. **Data Attribute XPath** (Fallback)
   ```python
   xpath = '//*[@data-button-for="submit"]'
   ```

3. **Generic XPath** (Last Resort - if selector not identified)
   ```python
   xpath = '//*[@type="button"]'
   ```

---

## Complete Generated Function Example

### **With Graph-Based XPaths (Ideal)**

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

    return {'username': username, 'password': password}
```

### **With Fallback XPaths (When No Graph Data)**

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
    # Using data attribute XPath
    xpath = '//*[@data-input-name="username"]'
    wait(10, xpath)
    scroll(xpath)
    find(xpath).clear()
    find(xpath).send_keys(username)

    # Enter password
    # Using data attribute XPath
    xpath = '//*[@data-input-name="password"]'
    wait(10, xpath)
    scroll(xpath)
    find(xpath).clear()
    find(xpath).send_keys(password)

    # Click login button
    # Using data attribute XPath
    xpath = '//*[@data-button-for="login"]'
    wait(10, xpath)
    scroll(xpath)
    clk(find(xpath))

    waitUntilNot()

    # Verify dashboard header
    # Using data attribute XPath
    xpath = '//*[@data-header-text="Dashboard"]'
    wait(10, xpath)
    scroll(xpath)
    assert find(xpath).is_displayed()

    return {'username': username, 'password': password}
```

---

## Summary

**What Changed:**
- ❌ Removed all XPath builder function calls (`data_button_for()`, `data_input_name()`, etc.)
- ✅ Using direct XPath strings everywhere
- ✅ Fallback XPaths use data attribute syntax: `//*[@data-button-for="value"]`
- ✅ Graph-based XPaths unchanged (already using direct strings)

**Impact:**
- 🎯 Cleaner, more standard code
- 🎯 No XPath builder dependencies
- 🎯 Easier to debug and understand
- 🎯 Direct XPath strings visible in code

**Result:**
All generated code now uses **direct XPath strings** with no function wrappers! 🚀
