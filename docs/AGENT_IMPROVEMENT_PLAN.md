# Agent Improvement Plan - Based on Real Code Analysis

## Current vs Real Code Comparison

### ✅ What's Working (75/100 for Page Object)
1. Correct import: `from src.source.imports import *`
2. Correct class structure: `class SidenavbarvisibilityPage():`
3. Logger: `logger = LogGen.loggen()`
4. Required methods: `__init__`, `common_function`
5. Component initialization in common_function

### ❌ What's Still Wrong (25 points lost)

#### 1. Method Names (FUNC_002 violations)
```python
# Current (WRONG)
def test_login(self):

# Should be
def func_login(self):
```

#### 2. Method Calls (COMP_001 violations)
```python
# Current (WRONG)
self.click_element(self.BUTTON)
self.input_text(self.INPUT_FIELD, "test_value")
self.assert_element_present(self.ELEMENT)

# Should be
btn.func_data_button_for(
    dataButtonForKeyValue='login-button',
    buttonVisibility=True,
    buttonEnability=True,
    buttonClickability=True,
    iconAvailabilty=False,
    buttonTextAvailability=True,
    dataBadgeValue=False,
    dataButtonTextKeyValue='Login'
)

inp.func_data_input_name(
    dataInputNameKeyValue='username',
    placeholderKeyValue='Enter Username',
    dataFormLabelKeyValue='Username',
    fieldDataToPass=username,
    validationCase='alphanumeric',
    inputFieldVisibility=True,
    inputFieldWithLabel=True,
    inputFieldEnabled=True
)
```

---

## Root Cause: Agent 6 (Function Generator)

Agent 6 generates the initial function code with wrong patterns. Agent 7 tries to fix it but doesn't have enough context.

### Agent 6 Current Code
```python
def _generate_step_code(self, step: Dict[str, Any], params: List[Dict[str, str]]) -> str:
    action = step.get('action')

    if action == 'click':
        code_lines.append(f'self.click_element("{selector}")')  # ❌ WRONG

    elif action == 'input':
        code_lines.append(f'self.input_text("{selector}", {param_name})')  # ❌ WRONG
```

### Agent 6 Should Generate
```python
def _generate_step_code(self, step, params, use_framework=True) -> str:
    action = step.get('action')
    description = step.get('description', '')

    if use_framework:
        # Use selector mapper to generate component calls
        component_type, xpath_builder, config = self.selector_mapper.map_action_to_component(
            action, description
        )

        if action == 'click':
            # Generate button component call
            return self.selector_mapper.generate_component_method_call(
                'button',
                action,
                selector_value='button-id',
                test_data=None
            )

        elif action == 'input':
            # Generate input component call
            return self.selector_mapper.generate_component_method_call(
                'input',
                action,
                selector_value='field-name',
                test_data=param_name
            )
```

---

## Detailed Improvement Steps

### Step 1: Update Agent 6 to Use Selector Mapper

**File**: `agents/agent6_function_generator.py`

**Changes Needed**:

1. **Import SelectorMapper**:
```python
from .selector_mapper import SelectorMapper
from storage import VectorStore
```

2. **Initialize in setup()**:
```python
def setup(self):
    # Load catalogs
    try:
        vector_store = VectorStore(self.config)
        self.frontend_catalog = vector_store.get_frontend_catalog()
        self.automation_catalog = vector_store.get_automation_catalog()

        if self.frontend_catalog and self.automation_catalog:
            self.selector_mapper = SelectorMapper(
                self.frontend_catalog,
                self.automation_catalog
            )
            self.log_progress("Selector mapper initialized")
    except Exception as e:
        self.log_progress(f"Could not init selector mapper: {e}", "warning")
        self.selector_mapper = None
```

3. **Update _generate_function() to add func_ prefix**:
```python
def _generate_function(self, test_case, module):
    function_name = test_case.get('name', 'test_function')

    # Add func_ prefix if not present
    if not function_name.startswith('func_'):
        function_name = 'func_' + function_name

    # Remove test_ prefix if present
    function_name = function_name.replace('test_', 'func_')
```

4. **Update _generate_step_code() to use component methods**:
```python
def _generate_step_code(self, step, params):
    action = step.get('action')
    description = step.get('description', '')

    # Check if selector mapper is available
    if hasattr(self, 'selector_mapper') and self.selector_mapper:
        return self._generate_framework_step_code(step, params)
    else:
        return self._generate_generic_step_code(step, params)

def _generate_framework_step_code(self, step, params):
    """Generate code using framework components"""
    action = step.get('action')
    description = step.get('description', '')

    # Map action to component
    component_type, xpath_builder, config = self.selector_mapper.map_action_to_component(
        action, description
    )

    # Extract selector value from description (simplified)
    selector_value = self._extract_selector_from_description(description)

    if action == 'click':
        return self.selector_mapper.generate_component_method_call(
            'button',
            action,
            selector_value,
            None
        )

    elif action == 'input':
        # Find matching parameter
        test_data = None
        for param in params:
            if param['name'] in description.lower():
                test_data = param['name']
                break

        return self.selector_mapper.generate_component_method_call(
            'input',
            action,
            selector_value,
            test_data
        )

    elif action == 'assert':
        # Use XPath builder
        xpath_call = self.selector_mapper.generate_xpath_builder_call(
            'data-header-text',
            selector_value
        )
        return f"headerXpath = {xpath_call}\nwait(10, headerXpath)\nassert find(headerXpath).is_displayed()"

def _extract_selector_from_description(self, description):
    """Extract selector value from step description"""
    # Look for quoted text
    import re
    match = re.search(r'"([^"]+)"', description)
    if match:
        return match.group(1)

    # Look for common keywords
    keywords = ['login', 'username', 'password', 'submit', 'save', 'cancel']
    for kw in keywords:
        if kw in description.lower():
            return kw

    return 'element'
```

### Step 2: Update Agent 8 to Generate Proper Test Structure

**File**: `agents/agent8_test_generator.py`

**Changes Needed**:

1. **Update _generate_test_method() to add global variables**:
```python
def _generate_test_method(self, test_case, use_framework_pattern=False, test_number=1):
    tc_id = test_case.get('id', f'TC{test_number:03d}')
    name = test_case.get('name', 'test_function')

    # Generate decorators
    decorators = []
    if use_framework_pattern:
        decorators.append("    @pytest.mark.dependency()")
        decorators.append("    @pytest.mark.high_priority")

    # Method definition
    method_def = f"    def {name}(self):"

    # Docstring
    docstring = f'        """{tc_id}: {self._generate_test_description(name)}"""'

    # Logger statement
    test_coverage = self._generate_test_coverage_description(test_case)
    logger_stmt = f'        self.logger.info("**** Test Coverage : {test_coverage} ****")'

    # Global declarations
    global_vars = "        global pageObj"  # Add more as needed

    # Page object initialization
    page_class = f"{self._to_pascal_case(self.module)}Page"
    page_init = f"        pageObj = {page_class}(self.driver, self.wait)"

    # Method body
    body = self._generate_test_body(test_case)

    # Combine
    decorators_str = '\n'.join(decorators) if decorators else ""
    method_code = f"""{decorators_str}
{method_def}
{docstring}
{logger_stmt if use_framework_pattern else ""}
{global_vars if use_framework_pattern else ""}
{page_init if use_framework_pattern else ""}
{body}
"""
    return method_code

def _generate_test_coverage_description(self, test_case):
    """Generate detailed test coverage description"""
    name = test_case.get('name', '')
    description = test_case.get('description', '')

    if description:
        return description

    # Generate from name
    return f"Validate {name.replace('_', ' ').title()}"
```

### Step 3: Add Helper Methods to SelectorMapper

**File**: `agents/selector_mapper.py`

**Add**:

```python
def extract_selector_from_frontend(self, module_name: str, element_type: str) -> Optional[str]:
    """
    Extract actual selector from frontend catalog for a module

    Args:
        module_name: Module name
        element_type: Type of element (button, input, etc.)

    Returns:
        Actual selector value or None
    """
    module_info = self.find_module_in_frontend(module_name)
    if not module_info:
        return None

    selectors = module_info.get('selectors', {})

    # Map element type to selector type
    selector_map = {
        'button': 'data-button-for',
        'input': 'data-input-name',
        'dropdown': 'data-dropdown'
    }

    selector_type = selector_map.get(element_type)
    if selector_type and selector_type in selectors:
        values = selectors[selector_type]
        if values:
            return values[0]  # Return first match

    return None
```

### Step 4: Create Enhanced Prompts for Agent 3

**File**: `agents/agent3_prompt_elaborator.py`

**Update prompt to include**:

```python
def _build_elaboration_prompt(self, prompt, module):
    prompt_template = f'''
You are a test automation expert. Elaborate the following test scenario into detailed steps.

Module: {module}
Scenario: {prompt}

IMPORTANT CONTEXT:
- This is for a ReScript frontend application
- Automation uses Python pytest framework
- Uses data attributes like data-button-for, data-input-name
- Components: DataButtonFor, Input, DataDropdown, DataIcon, SideNavBar, DataTabs
- XPath builders: data_button_for(), data_input_name(), data_header_text()

REQUIREMENTS:
1. Each step should specify the EXACT data attribute value
2. Use realistic element identifiers (login-button, username, password, etc.)
3. Include verification steps with specific headers/messages
4. Specify component types clearly (button, input, dropdown, icon, etc.)
5. Include URL validation steps
6. Add logger-worthy milestones

EXAMPLE GOOD OUTPUT:
Step 1: Click hamburger icon (data-icon="hyperpg-sidebar-hamburger")
Step 2: Navigate to Users sidebar section (data-sidebar-section="Users")
Step 3: Verify "User Management" header is displayed
Step 4: Validate URL contains "/users"

Now elaborate the scenario with these guidelines.
'''
    return prompt_template
```

---

## Expected Results After Improvements

### Page Object Methods
```python
def func_login(self, username=None, password=None):
    """Execute login flow"""
    # Generate test data
    import time
    timestamp = int(time.time())
    username = username or os.environ.get('test_username', f'test_user_{timestamp}')
    password = password or os.environ.get('test_password', 'Test@1234')

    # Enter username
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

    # Enter password
    inp.func_data_input_name(
        dataInputNameKeyValue='password',
        placeholderKeyValue='Enter Password',
        dataFormLabelKeyValue='Password',
        typeAttributeKeyValue='password',
        fieldDataToPass=password,
        validationCase='alphanumeric',
        inputFieldVisibility=True,
        inputFieldWithLabel=True
    )

    # Click login button
    btn.func_data_button_for(
        dataButtonForKeyValue='login-button',
        buttonVisibility=True,
        buttonEnability=True,
        buttonClickability=True,
        iconAvailabilty=False,
        buttonTextAvailability=True,
        dataBadgeValue=False,
        dataButtonTextKeyValue='Login'
    )

    # Wait for navigation
    waitUntilNot()

    return {'username': username, 'password': password}

def func_navigate_to_users_module(self):
    """Navigate to Users module from sidebar"""
    # Check sidebar state
    sidebarExpandedState = snb.cmp_issidebarexpanded_state(
        byDefaultsidebarExpandedStateTesting=False
    )

    # Click Users sidebar section
    snb.func_data_sidebar_section(
        dataSidebarSectionKeyValue='Users',
        moduleName='Users',
        sidebarHamburgerDataIcon='hyperpg-sidebar-hamburger',
        byDefaultSideBarStateTesting=True,
        subModuleList=False
    )

    # Verify navigation
    userManagementHeader = data_header_text(idValue='User Management')
    wait(10, userManagementHeader)
    scroll(userManagementHeader)
    assert find(userManagementHeader).is_displayed()
    assert self.driver.current_url == (os.environ['environUrl'] + '/users')
```

### Test File
```python
from src.source.imports import *
from src.pages.dashboard.side_nav_bar_visibility_page import SidenavbarvisibilityPage

@pytest.mark.usefixtures("setup")
class TestsSideNavBarVisibility():
    logger = LogGen.loggen()

    @pytest.mark.dependency()
    @pytest.mark.high_priority
    def test_login_to_dashboard(self):
        self.logger.info("**** Test Coverage : Validate user login and redirection to dashboard ****")
        global pageObj
        pageObj = SidenavbarvisibilityPage(self.driver, self.wait)

        result = pageObj.func_login(
            username=os.environ.get('test_username'),
            password=os.environ.get('test_password')
        )

    @pytest.mark.dependency(depends=["TestsSideNavBarVisibility::test_login_to_dashboard"])
    @pytest.mark.high_priority
    def test_navigate_to_users_module(self):
        self.logger.info("**** Test Coverage : Navigate to Users module and validate visibility ****")
        global pageObj
        pageObj.func_navigate_to_users_module()
```

---

## Implementation Priority

### High Priority (Do First)
1. ✅ Agent 6: Add func_ prefix to method names
2. ✅ Agent 6: Integrate SelectorMapper
3. ✅ Agent 6: Generate component method calls
4. ✅ Agent 8: Add global variables
5. ✅ Agent 8: Add logger statements

### Medium Priority
1. ⏳ Agent 3: Enhanced prompts with component context
2. ⏳ Agent 6: Extract real selectors from frontend
3. ⏳ Agent 8: Add dependency chains
4. ⏳ Agent 8: Add environment variable usage

### Low Priority
1. ⏸️ URL validation in page objects
2. ⏸️ Conditional logic based on context
3. ⏸️ Golden sample comparisons

---

## Success Metrics

### Current State
- Overall Score: **60-80/100**
- Page Object: **75/100** (4 issues)
- Test File: **45-85/100** (3-7 issues)

### Target State
- Overall Score: **95+/100**
- Page Object: **95+/100** (0-1 issues)
- Test File: **95+/100** (0-1 issues)

### Key Indicators
- ✅ All methods have `func_` prefix
- ✅ All actions use component methods
- ✅ All tests have logger statements
- ✅ All tests declare global variables
- ✅ Component method calls have full parameters
- ✅ Uses environment variables for test data
- ✅ XPath builders used for element location
