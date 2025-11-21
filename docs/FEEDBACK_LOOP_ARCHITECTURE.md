# Feedback Loop Architecture with Agent 9

## Overview

Added **Agent 9: Code Validator** that creates a feedback loop to ensure generated code matches the automation framework patterns.

## Architecture Flow

```
Input → Agents 3-8 → Agent 9 (Validator) → ✓ Valid? → Output
                            ↓ ✗ Invalid
                    Feedback → Agents 6-8 (Regenerate) → Agent 9 → ...
                                    (Max 3 iterations)
```

## Agent 9: Code Validator

### Purpose
- Validates generated code against framework patterns
- Provides detailed feedback for corrections
- Creates feedback loop for code improvement

### What It Checks

#### Page Object Validation
1. ✅ **IMPORT_001**: Must have `from src.source.imports import *`
2. ✅ **CLASS_001**: Should NOT inherit from BasePage
3. ✅ **CLASS_002**: Must have `__init__(self, driver, wait)`
4. ✅ **CLASS_003**: Must have `common_function()` method
5. ✅ **CLASS_004**: Must have `logger = LogGen.loggen()`
6. ✅ **FUNC_001**: Functions must be inside class (not outside)
7. ⚠️  **FUNC_002**: Methods should start with `func_` prefix
8. ✅ **COMP_001**: Should use component methods (`btn.func_data_button_for()`)
9. ⚠️  **LOCATOR_001**: Should use XPath builders, not hardcoded locators
10. ⚠️ **GLOBAL_001**: `common_function` should declare global variables

#### Test File Validation
1. ✅ **TEST_001**: Must have `@pytest.mark.usefixtures("setup")`
2. ✅ **TEST_002**: Must import `LogGen` from `src.configfiles.customLogger`
3. ✅ **TEST_003**: Must have `logger = LogGen.loggen()`
4. ✅ **TEST_004**: Should NOT use `@pytest.fixture`
5. ⚠️  **TEST_005**: Should use `self.driver` and `self.wait`
6. ⚠️  **TEST_006**: Should use `global pageObj` pattern
7. ℹ️  **TEST_007**: Consider adding `logger.info` statements
8. ⚠️  **TEST_008**: Should have `@pytest.mark.dependency()`
9. ℹ️  **TEST_009**: Consider `@pytest.mark.high_priority`

Legend: ✅ = Error (blocks generation), ⚠️ = Warning, ℹ️ = Suggestion

### Validation Output Example

```python
{
    "is_valid": False,
    "page_object_validation": {
        "errors": [
            {
                "rule": "IMPORT_001",
                "message": "Missing required import: 'from src.source.imports import *'",
                "line": 1,
                "fix": "Add 'from src.source.imports import *' at the top of the file"
            },
            {
                "rule": "COMP_001",
                "message": "Using wrong methods. Should use component methods",
                "fix": "Replace self.click_element with btn.func_data_button_for()"
            }
        ],
        "warnings": [...],
        "score": 60
    },
    "test_file_validation": {...},
    "feedback": "Detailed feedback for regeneration..."
}
```

## Feedback Loop Process

### Iteration 1: Initial Generation
```
Agent 6 → Agent 7 → Agent 8 → Agent 9
                                  ↓
                              Validates
                                  ↓
                          Score: 60/100
                          6 errors found
                                  ↓
                        Generate feedback
```

### Iteration 2: First Correction
```
Feedback → Agent 6 (regenerate with feedback)
               ↓
           Agent 7 (optimize with feedback)
               ↓
           Agent 8 (test gen with feedback)
               ↓
           Agent 9 (validate again)
               ↓
          Score: 85/100
          2 warnings
               ↓
     Good enough or retry?
```

### Iteration 3: Final Polish
```
Feedback → Agent 6 → Agent 7 → Agent 8 → Agent 9
                                              ↓
                                        Score: 100/100
                                              ↓
                                            ✓ PASS
```

## Configuration

Add to `config.yaml`:

```yaml
# Feedback Loop Configuration
feedback_loop:
  enabled: true           # Enable validation feedback loop
  max_iterations: 3       # Maximum retry attempts
  min_score: 80          # Minimum acceptable score (0-100)
  fail_on_warnings: false # Whether warnings should fail validation
```

## Templates

### Login Template
Created `templates/login_template.py` with:
- Complete login function following framework patterns
- Component usage examples (button, input, dropdown, etc.)
- XPath builder examples
- Common function patterns

### Usage in Agents
Agents can reference templates when generating code:

```python
# Agent 6 can use
from templates.login_template import LOGIN_PAGE_TEMPLATE, COMPONENT_EXAMPLES

# Generate login using template
login_code = LOGIN_PAGE_TEMPLATE.format(...)
```

## Integration with Pipeline

### Updated Pipeline Flow

```python
def generate_tests_with_feedback(self, module, prompt):
    """Generate tests with validation feedback loop"""
    
    iteration = 0
    feedback = None
    
    while iteration < self.max_iterations:
        # Run agents 3-8
        result = self._run_generation_pipeline(module, prompt, feedback)
        
        if not self.enable_feedback_loop:
            return result  # Skip validation
        
        # Agent 9: Validate
        validation = self.agents['code_validator'].execute({
            'page_object_code': result['page_object_code'],
            'test_file_code': result['test_file_code'],
            'module': module
        })
        
        if validation['is_valid']:
            print(f"✓ Validation passed on iteration {iteration + 1}")
            return result
        
        # Generate feedback for next iteration
        feedback = validation['feedback']
        iteration += 1
        print(f"⟲ Retrying with feedback (iteration {iteration + 1}/{self.max_iterations})")
    
    # Max iterations reached
    print(f"⚠ Max iterations reached. Best score: {validation['score']}/100")
    return result
```

## Benefits

### 1. **Quality Assurance**
- Ensures generated code follows framework patterns
- Catches common mistakes automatically

### 2. **Self-Correcting**
- Agents learn from validation feedback
- Improves output quality over iterations

### 3. **Framework Compliance**
- Validates against actual automation framework
- No manual code review needed

### 4. **Detailed Feedback**
- Specific error messages with fixes
- Helps improve agent prompts over time

## Example Validation Report

```
================================================================================
Agent 9: Code Validation
================================================================================

Page Object Validation:
  ✗ IMPORT_001: Missing 'from src.source.imports import *'
  ✗ CLASS_001: Should not inherit from BasePage
  ✗ COMP_001: Using wrong methods (self.click_element)
  ⚠ FUNC_002: Methods should have 'func_' prefix
  
  Score: 60/100

Test File Validation:
  ✗ TEST_001: Missing @pytest.mark.usefixtures("setup")
  ⚠ TEST_006: Should use 'global pageObj' pattern
  
  Score: 75/100

Total Errors: 4
Total Warnings: 2
Needs Regeneration: YES

Feedback for Agents:
1. Add 'from src.source.imports import *' at line 1
2. Change class to not inherit: class ModulePage():
3. Replace self.click_element with btn.func_data_button_for()
4. Add @pytest.mark.usefixtures("setup") to test class

Regenerating... (Attempt 2/3)
================================================================================
```

## Files Created

1. **agents/agent9_code_validator.py** - Validation agent
2. **templates/login_template.py** - Login and component templates
3. **FRAMEWORK_INTEGRATION_GUIDE.md** - Framework patterns guide
4. **FEEDBACK_LOOP_ARCHITECTURE.md** - This file

## Next Steps

To enable the feedback loop:

1. Update `config.yaml`:
```yaml
feedback_loop:
  enabled: true
  max_iterations: 3
  min_score: 80
```

2. Run with feedback:
```bash
python3 main.py --module CreateBatchOrderDetail \
  --input "login create order verify" \
  --no-dry-run
```

The system will now:
- Generate code
- Validate against framework
- Provide feedback
- Regenerate if needed
- Repeat up to 3 times
- Output final validated code

## Expected Improvement

| Iteration | Page Object Score | Test File Score | Issues |
|-----------|-------------------|-----------------|---------|
| 1         | 60/100           | 75/100          | 6 errors, 3 warnings |
| 2         | 85/100           | 90/100          | 1 error, 2 warnings |
| 3         | 100/100          | 100/100         | 0 errors, 0 warnings |

The feedback loop ensures high-quality code that matches your automation framework!
