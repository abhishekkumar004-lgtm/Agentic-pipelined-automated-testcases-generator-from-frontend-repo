# Test Generation Improvements Needed

## Current State ✅
- **Flow extraction**: Working - extracts 13 steps from user description
- **Field discovery**: Working - finds 138 fields from vector DB
- **Selector generation**: Partially working - has basic selectors
- **Test code generation**: Working but inaccurate

## Problems 🔴

### 1. Wrong Checkbox Selectors
**Issue**: Generated `checkbox[name="payLaterCheckBox"]`
**Should be**: `input[type="checkbox"][name="payLaterCheckBox"]`
**Root cause**: Selector generator in comprehensive vector ingestion creates wrong selector for checkboxes

### 2. No Understanding of Actual UI Structure
**Issue**: LLM assumes:
- Modal uses `[role="dialog"]`
- Form has specific structure
- Buttons have generic text like "Create"
- Generic page navigation

**Problem**: These are assumptions, not based on actual ReScript/React code

### 3. Missing Component Context
**Issue**: Fields have component info (`PaymentLinkFields`, `CreatePayoutOrder`) but this isn't used
**Data available but unused**:
```json
{
  "name": "paymentMethodType",
  "component": "PaymentLinkFields",
  "file": "PaymentLinkFields.res"
}
```

### 4. No JSX/Component Structure in Vector DB
**Issue**: Vector DB has fields but not:
- Button labels/text
- Modal structure
- Form layout
- Navigation elements
- Table structure

## Solutions Needed 🔧

### Immediate Fixes (Easy):

1. **Fix checkbox selector pattern** in comprehensive vector ingestion
   - File: `run_comprehensive_ingestion.py`
   - Change: `checkbox[name=...` → `input[type="checkbox"][name=...`

2. **Enhance script generator prompt** to use component metadata
   - File: `agents/test_generation/script_generator.py`
   - Add: Component name, file location in prompt
   - Help LLM understand field grouping by component

### Medium-term Improvements:

3. **Add JSX/Component Collection** to vector DB
   - Store: Button components, Modal components, Form structures
   - Extract: Button labels, modal IDs/classes, form actions
   - Query: When generating tests, get actual UI element info

4. **Create UI Element Analyzer**
   - Scan ReScript files for:
     - `<button>` with text content
     - `<Modal>` with props
     - Form submit handlers
     - Navigation links
   - Store in new collection: `ui_elements`

5. **Enhance Agent Pipeline**
   - **NavigationAgent**: Query actual navigation components
   - **SelectorGenerator**: Use actual JSX attributes (data-testid, aria-labels)
   - **ScriptGenerator**: Reference actual button text, modal structure

### Long-term Enhancements:

6. **Live DOM Extraction** (already exists!)
   - File: `improvements/live_dom_extractor.py`
   - Activate: Run actual app, extract live DOM
   - Store: Real selectors from rendered HTML

7. **Code-to-Test Mapping**
   - Parse ReScript → understand render logic
   - Map: Component props → test data
   - Generate: Tests that match actual code behavior

8. **Test Validation Loop**
   - Run generated tests against actual app
   - Collect failures
   - Re-generate with failure feedback
   - Store successful patterns

## Recommended Approach 🎯

### Phase 1: Quick Wins (Today)
1. Fix checkbox selector pattern
2. Add component metadata to LLM prompts
3. Re-run test generation with improved prompts

### Phase 2: Better Context (This Week)
1. Create JSX element collection in vector DB
2. Extract button/modal/form structures
3. Enhance agents to query UI elements
4. Add actual code snippets to test generation

### Phase 3: Full Integration (Next Sprint)
1. Integrate live DOM extractor
2. Add test validation feedback loop
3. Create learning system from successful tests
4. Build test pattern library

## What You Should Tell the User 💬

"The current test generation is working but has limitations:

**Working**:
- ✅ Extracts 13 steps from your flow description
- ✅ Finds 138 fields from ReScript codebase
- ✅ Generates executable Playwright tests
- ✅ Uses real field names from code

**Limitations**:
- ❌ Makes assumptions about UI structure (modals, buttons)
- ❌ Wrong checkbox selectors (`checkbox[...]` instead of `input[type="checkbox"][...]`)
- ❌ Doesn't use actual button labels/modal IDs from code
- ❌ Generic navigation patterns

**To improve**:
1. Need to ingest JSX/component structure into vector DB
2. Need to extract actual UI elements (buttons, modals, forms)
3. Need to run tests and collect feedback for refinement

**Quick fix**: I can manually correct the generated test to use:
- Proper checkbox selectors
- Actual component structure from your codebase
- Real button/modal patterns

Would you like me to:
A) Fix the current generated test manually
B) Enhance the vector DB ingestion to capture UI structure
C) Both"

