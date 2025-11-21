# XPath Generator Guide

## Overview

The XPath Generator is now integrated into the main test generation pipeline. It automatically generates comprehensive XPath mappings for all UI elements in your ReScript modules during every test run.

## What It Does

The XPath Generator analyzes ReScript `.res` files and extracts XPath mappings for:

- **Buttons** - Click actions, form submissions
- **Inputs** - Text fields, dropdowns, search boxes
- **Tables** - Data tables with rows and columns
- **Headings** - H1-H6 page titles and section headers
- **Links** - Navigation elements
- **Forms** - Form containers
- **Checkboxes/Radios** - Selection controls
- **Tabs** - Tab navigation
- **Modals** - Dialog boxes
- **Text Elements** - Paragraphs, spans, labels

## XPath Priority Strategy

The generator creates XPaths using a priority system for maximum reliability:

### 1. **ID Attributes** (Highest Confidence)
```xpath
//*[@id='submit-button']
```
- Most reliable and stable
- Direct element targeting
- Confidence: **HIGH**

### 2. **data-testid Attributes** (High Confidence)
```xpath
//*[@data-testid='login-form']
```
- Specifically added for testing
- Reliable and maintainable
- Confidence: **HIGH**

### 3. **Other data-* Attributes** (High Confidence)
```xpath
//*[@data-button='create-campaign']
//*[@data-component='user-profile']
```
- Custom data attributes
- Good for component targeting
- Confidence: **HIGH**

### 4. **Relative Paths** (Medium Confidence)
```xpath
//*[@id='campaign-form']//button[contains(text(), 'Submit')]
```
- Uses nearest ID as anchor point
- More resilient than absolute paths
- Confidence: **MEDIUM**

### 5. **Semantic Paths** (Low-Medium Confidence)
```xpath
//button[contains(text(), 'Create Campaign')]
//input[@aria-label='Username']
```
- Uses text content or aria labels
- Can break with text changes
- Confidence: **LOW-MEDIUM**

### 6. **Attribute-Based** (Low Confidence)
```xpath
//button[@name='submit']
//input[@placeholder='Enter email']
```
- Uses any available attribute
- Least stable
- Confidence: **LOW**

## Integration with Main Pipeline

The XPath Generator runs automatically as **Step 0.5** in the pipeline:

```bash
python3 final/main.py --module Settings --summary "navigate update save"
```

### Pipeline Steps:
1. **Step 0**: Repository Structure Analysis
2. **Step 0.5**: **XPath Generation** ← NEW!
3. **Step 1**: Prompt Elaboration
4. **Step 2**: Testcase Division
5. **Step 3**: Testcase Enhancement
6. **Step 4**: Storage & Parsing

## Output Format

XPaths are saved to: `final/output/xpaths_{module_name}.json`

### Example Output Structure:

```json
{
  "total_elements": 142,
  "by_type": {
    "button": [
      {
        "element_type": "button",
        "identifier": "Create Campaign",
        "xpath": "//*[@data-testid='create-campaign-btn']",
        "xpath_type": "data-testid",
        "confidence": "high",
        "attributes": {
          "id": "campaign-create",
          "data-testid": "create-campaign-btn",
          "className": "btn-primary",
          "onClick": "handleCreate"
        },
        "file_path": "src/screens/merchantobservability/CreateCampaign.res",
        "line_number": 42,
        "alternative_xpaths": [
          "//button[@id='campaign-create']",
          "//button[contains(text(), 'Create Campaign')]"
        ]
      }
    ],
    "input": [...],
    "table": [...]
  },
  "by_confidence": {
    "high": [],
    "medium": [],
    "low": []
  },
  "summary": {
    "total": 142,
    "high_confidence": 1,
    "medium_confidence": 4,
    "low_confidence": 137,
    "by_xpath_type": {
      "id": 1,
      "data-testid": 0,
      "relative": 4,
      "semantic": 22
    }
  }
}
```

## Example Results

### Settings Module (142 XPaths)
```
Element Breakdown:
  - Buttons: 20
  - Inputs: 5
  - Tables: 7
  - Headings: 14
  - Forms: 12
  - Tabs: 11
  - Text: 69
  - Links: 4

Confidence:
  - High: 1 (using ID)
  - Medium: 4 (using relative paths)
  - Low: 137 (using semantic/attributes)
```

### Merchantobservability Module (62 XPaths)
```
Element Breakdown:
  - Buttons: 42
  - Inputs: 6
  - Other: 14

Confidence:
  - High: 0
  - Medium: 0
  - Low: 62
```

## Using Generated XPaths

### In Playwright Tests:
```python
# Load XPath mappings
import json
with open('final/output/xpaths_settings.json') as f:
    xpaths = json.load(f)

# Find specific element
save_button = next(
    x for x in xpaths['by_type']['button']
    if 'save' in x['identifier'].lower()
)

# Use in test
page.locator(save_button['xpath']).click()

# Try alternative if primary fails
try:
    page.locator(save_button['xpath']).click()
except:
    page.locator(save_button['alternative_xpaths'][0]).click()
```

### In Selenium Tests:
```python
from selenium.webdriver.common.by import By

# Use generated XPath
element = driver.find_element(By.XPATH, save_button['xpath'])
element.click()
```

## Standalone Usage

You can also run the XPath Generator independently:

```bash
# Using Python module
python3 -c "
from final.agents import XPathGenerator
from final.core.config import Config

config = Config()
generator = XPathGenerator(
    frontend_repo_path=config.FRONTEND_REPO_PATH,
    output_dir=config.OUTPUT_DIR
)
result = generator.execute('Settings')
"

# Or directly
python3 final/agents/xpath_generator.py Settings
```

## Improving XPath Quality

To get better XPath quality (higher confidence scores):

### 1. Add IDs to UI Elements
```rescript
// In your ReScript components
<button id="submit-profile-btn" onClick={handleSubmit}>
  {React.string("Submit")}
</button>
```

### 2. Add data-testid Attributes
```rescript
<button
  data-testid="profile-submit-button"
  onClick={handleSubmit}>
  {React.string("Submit")}
</button>
```

### 3. Use Semantic HTML
```rescript
<form id="profile-form">
  <input
    name="username"
    aria-label="Username Input"
    placeholder="Enter username"
  />
</form>
```

## Troubleshooting

### Low Confidence XPaths
**Issue**: Most XPaths have low confidence scores

**Solution**:
- Add `id` or `data-testid` attributes to critical UI elements
- Use semantic HTML attributes (`aria-label`, `name`, `role`)
- The generator will automatically pick these up on next run

### Module Not Found
**Issue**: "Module 'X' not found in repository"

**Solution**:
- Check exact module name in `final/output/repo_structure.json`
- Module names are case-sensitive (e.g., `Merchantobservability` not `MerchantObservability`)
- Use `--force-scan` flag to refresh repository structure

### Missing Elements
**Issue**: Expected elements not in XPath output

**Solution**:
- Check if elements are in `.res` files (not `.bs.js`)
- Verify element follows React/ReScript JSX syntax
- Check file is in the module's directory

## Next Steps

The generated XPaths can be used for:

1. **Detailed Step Generation** - Agent 4 can use XPaths to create automation-ready steps
2. **Code Generation** - Agent 5 can generate Playwright/Selenium code with exact selectors
3. **Validation** - Verify XPaths exist in actual DOM during test execution
4. **Maintenance** - Track which XPaths need updating when UI changes

## File Locations

- **Generator Code**: `final/agents/xpath_generator.py`
- **Output Files**: `final/output/xpaths_{module}.json`
- **Integration**: `final/main.py` (Step 0.5)

---

**Status**: ✅ Fully Integrated and Production Ready
**Version**: 1.0.0
**Date**: November 19, 2025
