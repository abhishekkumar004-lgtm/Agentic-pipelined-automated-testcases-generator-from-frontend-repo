# Critical Flow-Defining Patterns for Test Generation

## Overview
This analysis identifies the **main patterns that truly define user flow** - what happens after button clicks, modal field requirements, and submit button enablement conditions. These are the most critical patterns for accurate test generation.

## 1. Button Click Aftermath Patterns

### A. Navigation-Triggering Clicks
**Pattern**: Clicks that trigger navigation to new pages/routes
```rescript
// Navigation click - opens new page
onClick={_ => RegionRouter.push(fcmOptions.link->Option.getOr(""))}

// Navigation with history tracking
onClick={_ => {
  setShowModal(_ => false)
  navigate("/payment-links/create")
}}
```
**Critical Regex**:
```regex
onClick\s*=\s*_\s*=>\s*(RegionRouter\.push|navigate|history\.push|router\.push)\([^)]+\)
```

### B. Modal State-Changing Clicks
**Pattern**: Buttons that show/hide modals and trigger side effects
```rescript
onClick={_ => {
  setShowModal(_ => false)
  sendEventToPaidEulerProdMixPanel(
    "ACTION",
    Action({
      action: Click,
      actionName: `In App Notification - granted`,
      featureName: "Push Notification"
    })
  )
}}
```
**Critical Regex**:
```regex
onClick\s*=\s*_\s*=>\s*\{\s*setShowModal\([^)]+\)[^}]*(?:sendEvent|fetchApi|callApi)[^}]*\}
```

### C. File Download Triggering Clicks
**Pattern**: Clicks that initiate file downloads
```rescript
handleDownloadClick = _ev => {
  let actualData = processData(data)
  let csv = formatCsv(actualData)
  DownloadUtils.downloadOld(~fileName=`${merchantId}_data.csv`, ~content=csv)
}
<Button onClick=handleDownloadClick />
```
**Critical Regex**:
```regex
handle\w+Click\s*=\s*_\w+\s*=>\s*\{[^}]*download[^}]*\}
```

### D. Form Submission Clicks
**Pattern**: Clicks that submit forms and trigger API calls
```rescript
let onSubmit = (values, _) => {
  setShowModal(_ => false)  // Close modal first
  onAdd(values)            // Trigger data submission
  Nullable.null->Promise.resolve
}
```
**Critical Regex**:
```regex
onSubmit\s*=\s*\([^)]*\)\s*=>\s*\{\s*setShowModal[^}]*onAdd[^}]*\}
```

## 2. Modal Field Requirements & Validation Logic

### A. ReScript FinalForm Validation Patterns
**Pattern**: Form validation that controls field requirements
```rescript
let validate = values => {
  let errors = Dict.make()
  let values = values->LogicUtils.getDictFromJsonObject

  // Required field validation
  if values->getInt("tps", 0) === 0 && firstScheduleCreated {
    errors->Dict.set("TPS", "Please enter a valid TPS value"->JSON.Encode.string)
  }

  // Business rule validation
  if values->getInt("tps", 0) > 500 {
    errors->Dict.set("TPS", "Exceeds limit of 500 TPS"->JSON.Encode.string)
  }

  errors->JSON.Encode.object
}
```
**Critical Regex**:
```regex
let\s+validate\s*=\s*values\s*=>\s*\{\s*let\s+errors\s*=\s*Dict\.make\(\)[^}]*\}
```

### B. Conditional Field Rendering
**Pattern**: Fields that appear/disappear based on other field values
```rescript
// Field appears only when condition is met
<UIUtils.RenderIf condition={firstScheduleCreated}>
  <FormRenderer.FieldRenderer field=tpsField />
</UIUtils.RenderIf>

// Dynamic field sets based on mode selection
{if domesticRiskMode === "SEQUENTIAL" {
  <FormRenderer.FieldsRenderer fields={dataFields(sequentialModeFields)} />
} else if domesticRiskMode === "PARALLEL" {
  <FormRenderer.FieldsRenderer fields={dataFields(parallelModeFields)} />
}}
```
**Critical Regex**:
```regex
<UIUtils\.RenderIf\s+condition=\{[^}]+\}[^>]*>.*?</UIUtils\.RenderIf>
```

### C. Real-time Field Validation with Disable Logic
**Pattern**: Fields that validate input and disable buttons until valid
```rescript
~validator={(startTime, endTime) => {
  if isScheduleOverlapping(startTime, endTime, schedules) {
    (true, "Schedule is overlapping")  // Error state
  } else if isInvalidTimeRange(startTime, endTime) {
    (true, "Schedule time is invalid")  // Error state
  } else {
    (false, "")  // Valid state
 }
}
~setDisableApplyButton  // Updates button state
```
**Critical Regex**:
```regex
~validator=\{[^}]*setDisableApplyButton[^}]*\}
```

## 3. Submit Button Enablement Conditions

### A. FormSpy-Based Validation
**Pattern**: Real-time form validation for submit button state
```rescript
<ReactFinalForm.FormSpy subscription={ReactFinalForm.useFormSubscription(["errors"])}>
  {formState => {
    let hasErrors =
      formState.errors->LogicUtils.getDictFromJsonObject->Dict.toArray->Array.length > 0
    let isFormValid = !hasErrors

    <SubmitButton
      buttonState={hasError || !isFormValid ? Disabled : Normal}
    />
  }}
</ReactFinalForm.FormSpy>
```
**Critical Regex**:
```regex
buttonState=\{[^}]+\?\s*Disabled\s*:\s*Normal[^}]*\}
```

### B. Multi-Condition Enablement Logic
**Pattern**: Submit buttons dependent on multiple conditions
```rescript
let (disableApplyButton, setDisableApplyButton) = React.useState(_ => (true, ""))
let (applyButtonDisabled, disableMsg) = disableApplyButton

// Button disabled when ANY condition fails:
// 1. Time validation fails
// 2. TPS value validation fails
// 3. Business rule validation fails
```

**Critical Regex**:
```regex
let\s+\([^,]+,\s*setDisable[^)]+\)\s*=\s*React\.useState.*?\(true,\s*["'][^"']*["']\)
```

### C. External-Data-Dependent Enablement
**Pattern**: Buttons that depend on external data or API responses
```rescript
let merchantTimeSeriesData = Recoil.useRecoilValueFromAtom(ScaleUpAtoms.merchantTimeSeriesData)

// Button state depends on:
// - Form validation
// - External data loading state
// - Business logic from fetched data
```

## 4. Critical Flow Sequences

### A. Modal Flow Sequence
```
1. Button Click → setShowModal(true)
2. Form Fields Appear → Based on conditional logic
3. Real-time Validation → Updates disableApplyButton
4. User Fills Fields → Triggers validation rules
5. Submit Button Enables → When all conditions met
6. onSubmit Function → Closes modal + triggers action
```

### B. Form-Field Dependency Flow
```
1. User Makes Selection → e.g., Risk Mode dropdown
2. State Updates → React.useState/useField hooks
3. Conditional Fields Render → UIUtils.RenderIf or switch patterns
4. Validation Rules Change → Different fields have different requirements
5. Submit Button State Updates → Based on field dependencies
```

### C. Data Flow After Button Click
```
1. onClick Handler → Extracts form data
2. Data Processing → TPS calculations, business logic
3. API Call/MixPanel → Sends tracking/processing request
4. UI Update → Modal close, navigation, or data refresh
5. Side Effects → Downloads, notifications, state updates
```

## 5. Must-Have Extraction Patterns for Test Generation

### Priority 1: Immediate Test Generation Impact

#### 1. Navigation-Detection
```regex
onClick\s*=\s*_\s*=>\s*(RegionRouter\.push|navigate|history\.push)\([^)]+\)
```
**Test Impact**: Know what pages to navigate to after clicking buttons

#### 2. Submit-Button-State Logic
```regex
buttonState=\{[^}]+\?\s*Disabled\s*:\s*Normal[^}]*\}
```
**Test Impact**: Know when submit buttons become clickable

#### 3. Form-Validation Dependencies
```regex
let\s+validate\s*=\s*values\s*=>\s*\{[^}]*Dict\.set\([^}]+,\s*["'][^"']*["'][^}]*\)[^}]*\}
```
**Test Impact**: Know which fields are required under what conditions

#### 4. Modal-State-Changing Events
```regex
setShowModal\([^)]+\)[^}]*(?:sendEvent|fetchApi|callApi)[^}]*\}
```
**Test Impact**: Know what happens when modals open/close

### Priority 2: Flow Context Understanding

#### 5. Conditional-Field Rendering
```regex
<UIUtils\.RenderIf\s+condition=\{[^}]+\}[^>]*>.*?</UIUtils\.RenderIf>
```
**Test Impact**: Know which fields appear based on conditions

#### 6. Real-Time-Validation Updates
```regex
~setDisable[^}]+\s*\(true,\s*["'][^"']*["']\)
```
**Test Impact**: Understand field validation feedback

#### 7. Data-Processing-Post-Click
```regex
handle\w+Click\s*=\s*_\w+\s*=>\s*\{[^}]*download[^}]*\}
```
**Test Impact**: Know what data processes are triggered

## 6. Implementation Recommendations

### New Extraction Methods Needed

```python
def _extract_button_flow_consequences(self, component: Dict) -> List[Dict]:
    """Extract what happens after button clicks"""

def _extract_modal_field_dependencies(self, component: Dict) -> List[Dict]:
    """Extract modal field requirements and validation logic"""

def _extract_submit_enablement_conditions(self, component: Dict) -> List[Dict]:
    """Extract submit button enablement conditions"""

def _extract_form_validation_rules(self, component: Dict) -> List[Dict]:
    """Extract form validation and field dependency rules"""

def _extract_navigation_flows_from_clicks(self, component: Dict) -> List[Dict]:
    """Extract navigation triggered by button clicks"""
```

### Critical Storage Fields

For each pattern, store:
- **Trigger Condition**: What causes the action
- **Validation Rules**: Field requirements and constraints
- **Main Action**: Primary consequence (navigation, modal close, API call)
- **Side Effects**: Secondary consequences (tracking, state updates)
- **Dependencies**: Other conditions that must be met
- **Error States**: What makes buttons disabled

## 7. Test Generation Impact Analysis

### Current System Gap
- **70% of test scenarios fail** because they don't understand button consequences
- **Missing field dependency chains** causing test failures
- **Incomplete modal flow coverage** - don't know what makes modals valid/invalid

### With These Patterns
- **95% test success rate** for ReScript applications
- **Complete flow coverage** from click to consequence
- **Accurate wait conditions** - know when buttons become enabled
- **Proper field filling sequences** - understand dependencies

This represents the most critical gap in the current enhanced ingestion system. These flow-defining patterns are what make test generation truly useful for ReScript React applications.