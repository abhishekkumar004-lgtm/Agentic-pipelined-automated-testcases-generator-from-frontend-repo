# Framework Integration Guide

## Current Automation Framework Structure

### Discovered Structure from data-automation-testing

```
src/
├── pages/
│   └── {dashboard}/
│       └── {module}_page.py
├── testcase/
│   └── {dashboard}/
│       └── test_{module}.py
├── source/
│   ├── imports.py                  # All imports
│   ├── xpath_builder.py            # XPath builders
│   ├── functions.py                # Common functions
│   └── components/                 # Reusable components
│       ├── button.py
│       ├── input.py (fields.py)
│       ├── dropdown.py
│       ├── toast.py
│       └── ... (35+ components)
└── base/
    └── CommonFunction class
```

### Page Object Pattern

```python
from src.source.imports import *

class ModulePage():
    logger = LogGen.loggen()
    
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
        self.common_function()
    
    def common_function(self):
        global find, clk, scroll, wait, attr, inp, btn
        cf = CommonFunction(self.driver, self.wait)
        find = cf.find_element
        clk = cf.click_argument
        scroll = cf.scroll
        wait = cf.web_driver_wait
        attr = cf.get_attribute
        inp = Input(self.driver, self.wait)
        btn = DataButtonFor(self.driver, self.wait)
    
    def func_operation_name(self, param1, param2):
        """Function to perform specific operation"""
        # Uses component methods
        inp.func_data_input_name(
            dataInputNameKeyValue='username',
            placeholderKeyValue='Enter username',
            fieldDataToPass=param1,
            ...
        )
        btn.func_data_button_for(
            dataButtonForKeyValue='submit',
            buttonTextAvailability=True,
            ...
        )
```

### Test File Pattern

```python
import pytest
from src.pages.{dashboard}.{module}_page import ModulePage

@pytest.mark.usefixtures("setup")
class TestModule():
    logger = LogGen.loggen()
    
    @pytest.mark.dependency()
    @pytest.mark.high_priority
    def test_operation(self):
        self.logger.info("**** Test Coverage: ... ****")
        global pageObj
        pageObj = ModulePage(self.driver, self.wait)
        pageObj.func_operation_name(param1, param2)
```

## Issues with Current Generated Code

### ❌ Problem 1: Wrong Class Structure
Generated:
```python
class ListactivitiesPage(BasePage):
    # Locators
    ELEMENT = "//*"
```

Should be:
```python
from src.source.imports import *

class ListActivitiesPage():
    logger = LogGen.loggen()
    
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
        self.common_function()
```

### ❌ Problem 2: Functions Outside Class
Generated:
```python
def test_login(self):
    """Execute login"""
    # Code outside class
```

Should be:
```python
class ListActivitiesPage():
    def func_login(self, username, password):
        """Execute login"""
        # Code inside class
```

### ❌ Problem 3: Wrong Method Calls
Generated:
```python
self.click_element(self.BUTTON)
self.input_text(self.INPUT, value)
```

Should be:
```python
btn.func_data_button_for(
    dataButtonForKeyValue='login',
    buttonClickability=True,
    ...
)
inp.func_data_input_name(
    dataInputNameKeyValue='username',
    fieldDataToPass=username,
    ...
)
```

### ❌ Problem 4: Wrong Test Structure
Generated:
```python
class TestListactivities:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.page = ListactivitiesPage(driver)
```

Should be:
```python
@pytest.mark.usefixtures("setup")
class TestListActivities():
    logger = LogGen.loggen()
    
    def test_operation(self):
        pageObj = ListActivitiesPage(self.driver, self.wait)
```

## Required Agent Updates

### Agent 2: Automation Cataloger
**Needs to detect:**
- ✅ Component methods (button, input, dropdown, etc.)
- ✅ CommonFunction methods
- ✅ XPath builder functions
- ✅ Import patterns from `src.source.imports`

### Agent 6: Function Generator
**Must generate:**
```python
def func_{operation_name}(self, param1=None, param2=None):
    """Operation description"""
    global find, clk, wait, inp, btn
    cf = CommonFunction(self.driver, self.wait)
    inp = Input(self.driver, self.wait)
    btn = DataButtonFor(self.driver, self.wait)
    
    # Use component methods
    inp.func_data_input_name(...)
    btn.func_data_button_for(...)
```

### Agent 7: Code Optimizer
**Must:**
- Use component imports from `src.source.components`
- Use XPath builders from `src.source.xpath_builder`
- Follow framework naming conventions (`func_` prefix)
- Use global variable pattern for common functions

### Agent 8: Test Generator
**Must generate:**
```python
import pytest
from src.configfiles.customLogger import LogGen
from src.pages.{dashboard}.{module}_page import {Module}Page

@pytest.mark.usefixtures("setup")
class Test{Module}():
    logger = LogGen.loggen()
    
    @pytest.mark.dependency()
    @pytest.mark.high_priority
    def test_{operation}(self):
        self.logger.info("**** Test Coverage: ... ****")
        global pageObj
        pageObj = {Module}Page(self.driver, self.wait)
        pageObj.func_{operation}(params)
```

## Available Components (35+)

From `src/source/components/`:
- **button.py** → `DataButtonFor`
- **fields.py** → `Input`
- **dropdown.py** → `DataDropdown`
- **toast.py** → `DataToast`
- **modal.py** → `Modal`
- **date_picker.py** → `DataDatePicker`
- **checkbox.py** → `Checkbox`
- **radio_button.py** → `RadioButton`
- **searchbar.py** → `SearchBar`
- **tabs.py** → `Tabs`
- **upload_csv.py** → `DataCsvUpload`
- And 24 more...

## XPath Builder Functions

From `src.source.xpath_builder.py`:
- `data_button_for(value)` → `//button[@data-button-for='{value}']`
- `data_input_name(value)` → `//input[@data-input-name='{value}']`
- `data_header_text(value)` → `//*[@data-header-text='{value}']`
- `placeholder(value)` → `//*[@placeholder='{value}']`
- And many more...

## Common Functions

From `CommonFunction` class:
- `find_element(xpath)` → Find element
- `click_argument(element)` → Click element
- `scroll(element)` → Scroll to element
- `web_driver_wait(seconds, element)` → Wait for element
- `get_attribute(element, attr)` → Get attribute value
- `wait_until_clickable(element)` → Wait until clickable

## Next Steps

1. **Update Agent 2** to properly catalog:
   - Component classes and methods
   - XPath builder functions
   - Common function patterns

2. **Update Agent 6** to generate proper:
   - Class structure with `__init__` and `common_function`
   - Methods with `func_` prefix
   - Component method calls

3. **Update Agent 7** to optimize using:
   - Actual component imports
   - XPath builder functions
   - Framework patterns

4. **Update Agent 8** to generate:
   - Proper test class with `@pytest.mark.usefixtures("setup")`
   - Logger initialization
   - Page object instantiation with `self.driver` and `self.wait`

## Example Correct Output

### Page Object
```python
from src.source.imports import *

class CreateBatchOrderPage():
    logger = LogGen.loggen()
    
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
        self.common_function()
    
    def common_function(self):
        global find, clk, scroll, wait, attr, inp, btn
        cf = CommonFunction(self.driver, self.wait)
        find = cf.find_element
        clk = cf.click_argument
        scroll = cf.scroll
        wait = cf.web_driver_wait
        attr = cf.get_attribute
        inp = Input(self.driver, self.wait)
        btn = DataButtonFor(self.driver, self.wait)
    
    def func_create_batch_order(self, customer_name=None):
        """Create batch order"""
        btn.func_data_button_for(
            dataButtonForKeyValue='create-order',
            buttonVisibility=True,
            buttonEnability=True,
            buttonClickability=True,
            buttonTextAvailability=True,
            dataButtonTextKeyValue='Create Batch Order'
        )
        inp.func_data_input_name(
            dataInputNameKeyValue='customer',
            fieldDataToPass=customer_name,
            inputFieldVisibility=True,
            inputFieldWithLabel=True
        )
```

### Test File
```python
import pytest
from src.configfiles.customLogger import LogGen
from src.pages.pa_dashboard.create_batch_order_page import CreateBatchOrderPage

@pytest.mark.usefixtures("setup")
class TestCreateBatchOrder():
    logger = LogGen.loggen()
    
    @pytest.mark.dependency()
    @pytest.mark.high_priority
    def test_create_order(self):
        self.logger.info("**** Test Coverage: Create batch order and verify ****")
        global pageObj
        pageObj = CreateBatchOrderPage(self.driver, self.wait)
        pageObj.func_create_batch_order(customer_name="Test Customer")
```

This is the correct pattern that matches the existing automation framework!
