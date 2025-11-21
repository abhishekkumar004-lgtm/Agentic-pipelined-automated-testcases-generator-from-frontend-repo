# Domain Expert Agent - Quick Start Guide

## 🚀 What is the Domain Expert Agent?

A specialized AI agent that knows everything about the **ReScript Euler Dashboard** and helps other agents make better decisions by providing expert guidance.

---

## ⚡ Quick Test (1 minute)

```bash
# Test the Domain Expert Agent
python3 test_domain_expert.py
```

**Expected Output:**
```
✅ TEST 1: FLOW VALIDATION - PASSED
✅ TEST 2: SELECTOR RECOMMENDATION - PASSED
✅ TEST 3: COMPLETENESS CHECK - PASSED
✅ TEST 4: IMPLEMENTATION IMPROVEMENT - PASSED
```

---

## 💻 Basic Usage

### 1. Import and Initialize

```python
from final.core.config import Config
from final.agents import DomainExpertAgent

# Initialize
config = Config()
expert = DomainExpertAgent(config)
```

### 2. Validate a Test Flow

```python
result = expert.execute({
    'query_type': 'validate_flow',
    'module': 'PaymentLinks',
    'test_steps': [
        {"step": 1, "action": "Login to merchant dashboard"},
        {"step": 2, "action": "Navigate to Payment Links"},
        {"step": 3, "action": "Click Create Payment Link button"},
        {"step": 4, "action": "Fill payment link form"},
        {"step": 5, "action": "Click Submit"},
        {"step": 6, "action": "Verify link created"}
    ]
})

# Check results
print(f"Valid: {result['is_valid']}")
print(f"Confidence: {result['confidence']}")
print(f"Issues: {result['issues']}")
print(f"Recommendations: {result['recommendations']}")
```

### 3. Get Selector Recommendation

```python
result = expert.execute({
    'query_type': 'recommend_selector',
    'module': 'PaymentLinks',
    'element_description': 'Create Payment Link button in the header',
    'available_xpaths': [
        {'xpath': '//button[@id="create-btn"]', 'confidence': 'high'},
        {'xpath': '//div[3]/button[1]', 'confidence': 'low'}
    ]
})

# Use the recommendation
primary = result['primary_selector']
print(f"Use: {primary['value']} (confidence: {primary['confidence']})")
print(f"Reasoning: {primary['reasoning']}")
```

### 4. Check Test Completeness

```python
result = expert.execute({
    'query_type': 'check_completeness',
    'module': 'PaymentLinks',
    'test_scenario': 'Payment Links Module Testing',
    'test_cases': [
        {
            "testcase_id": "TC001",
            "testcase_name": "Create Payment Link - Happy Path",
            "description": "Verify user can create a payment link successfully"
        },
        {
            "testcase_id": "TC002",
            "testcase_name": "View Payment Link",
            "description": "Verify user can view created payment link"
        }
    ]
})

# Check coverage
print(f"Completeness Score: {result['completeness_score']}/100")
print(f"Missing Scenarios: {result['missing_scenarios']}")
print(f"Recommended Additions: {result['recommended_additions']}")
```

### 5. Get Implementation Improvements

```python
test_code = """
def test_create_payment_link(self):
    time.sleep(2)
    element = self.driver.find_element(By.XPATH, "//div[3]/button")
    element.click()
    time.sleep(2)
    input_field = self.driver.find_element(By.XPATH, "//input")
    input_field.send_keys("100")
"""

result = expert.execute({
    'query_type': 'suggest_improvement',
    'module': 'PaymentLinks',
    'test_code': test_code
})

# Review improvements
print(f"Overall Quality: {result['overall_quality']}")
print(f"Risk Assessment: {result['risk_assessment']}")
for improvement in result['improvements']:
    print(f"\n{improvement['type'].upper()}:")
    print(f"  Current: {improvement['current']}")
    print(f"  Suggested: {improvement['suggested']}")
    print(f"  Why: {improvement['reasoning']}")
```

---

## 🎯 The 4 Consultation Types

| Type | Use When | Returns |
|------|----------|---------|
| **validate_flow** | You have test steps and want to verify they match actual UI | is_valid, issues, missing_steps, recommendations |
| **recommend_selector** | You need to choose the best selector for an element | primary_selector, alternatives, fallback_strategy |
| **check_completeness** | You want to verify test coverage is complete | completeness_score, coverage_analysis, missing_scenarios |
| **suggest_improvement** | You want to review and improve test code | improvements, overall_quality, risk_assessment |

---

## 🔧 Configuration

### Default Settings (No changes needed)

```bash
# Already configured in final/core/config.py
ENABLE_DOMAIN_EXPERT=true                    # Domain Expert is enabled
DOMAIN_EXPERT_CONSULTATION_LEVEL=medium      # Consultation level
```

### Change Settings (Optional)

```bash
# In .env file or environment
export ENABLE_DOMAIN_EXPERT=false            # Disable Domain Expert
export DOMAIN_EXPERT_CONSULTATION_LEVEL=high # More detailed consultations
```

---

## 📊 Example Results

### Example 1: Flow Validation

**Input:** 6-step payment link creation flow

**Output:**
```json
{
    "is_valid": true,
    "confidence": "high",
    "issues": [
        {
            "step_number": 4,
            "issue": "Step is too vague - needs specific fields like amount, description",
            "severity": "warning"
        }
    ],
    "missing_steps": [
        "Validate form fields before submission",
        "Handle loading state during form submission",
        "Verify toast notification appears after successful creation"
    ],
    "recommendations": [
        "Break down step 4 into specific field inputs",
        "Add explicit validation steps for form error handling",
        "Include verification of UI feedback elements like success toast",
        "Add step to verify the payment link URL is properly generated"
    ],
    "overall_assessment": "Flow is fundamentally correct but needs more granular detail"
}
```

### Example 2: Selector Recommendation

**Input:** "Create Payment Link button in the header"

**Output:**
```json
{
    "primary_selector": {
        "type": "id",
        "value": "#create-btn",
        "confidence": "high",
        "reasoning": "ID selectors are most stable and reliable for this type of button"
    },
    "alternatives": [
        {
            "type": "xpath",
            "value": "//button[contains(text(), 'Create Payment Link')]",
            "confidence": "medium"
        },
        {
            "type": "css",
            "value": "button.create-btn.primary",
            "confidence": "medium"
        }
    ],
    "fallback_strategy": "If ID selector fails, use text-based XPath search as fallback"
}
```

### Example 3: Completeness Check

**Input:** 2 basic test cases

**Output:**
```json
{
    "completeness_score": 80,
    "coverage_analysis": {
        "happy_path": true,
        "error_cases": false,
        "edge_cases": false,
        "validation": true
    },
    "missing_scenarios": [
        "Test creating payment link with invalid amount",
        "Test link expiration handling",
        "Test link with already used reference ID",
        "Test CRUD operations (edit, delete, update)",
        "Test payment status tracking",
        "Test analytics and reports"
    ],
    "recommended_additions": [
        {
            "test_case": "TC013_InvalidAmountValidation",
            "description": "Verify validation error when amount is negative or zero",
            "priority": "high"
        },
        {
            "test_case": "TC014_LinkExpiration",
            "description": "Create link with expiration and verify it becomes invalid",
            "priority": "medium"
        }
    ],
    "overall_assessment": "Good happy path coverage but missing critical error scenarios"
}
```

### Example 4: Implementation Review

**Input:** Test code with brittle selectors

**Output:**
```json
{
    "improvements": [
        {
            "type": "selector",
            "current": "//div[3]/button",
            "suggested": "//button[contains(text(), 'Create Payment Link')]",
            "reasoning": "Positional selectors (div[3]) are extremely fragile and break easily"
        },
        {
            "type": "wait",
            "current": "time.sleep(2)",
            "suggested": "WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(...))",
            "reasoning": "Fixed sleeps are unreliable. Use explicit waits instead"
        },
        {
            "type": "assertion",
            "current": "No assertions present",
            "suggested": "assert 'Payment Link Created' in self.driver.page_source",
            "reasoning": "Test doesn't verify if payment link creation was successful"
        }
    ],
    "overall_quality": "needs_work",
    "risk_assessment": "Very high risk of test brittleness due to positional selectors"
}
```

---

## 🏗️ Integration with Agents (Future)

The Domain Expert can be integrated into other agents:

### Agent 1: Prompt Elaborator

```python
# After elaboration, validate the flow
validation = self.domain_expert.execute({
    'query_type': 'validate_flow',
    'module': module_name,
    'test_steps': elaborated_steps
})

if not validation['is_valid']:
    # Apply corrections based on expert feedback
    elaborated_steps = self._apply_corrections(elaborated_steps, validation)
```

### Agent 3: Testcase Enhancer

```python
# After enhancement, check completeness
completeness = self.domain_expert.execute({
    'query_type': 'check_completeness',
    'module': module_name,
    'test_cases': enhanced_testcases
})

if completeness['completeness_score'] < 90:
    # Add missing test cases
    for addition in completeness['recommended_additions']:
        if addition['priority'] == 'high':
            enhanced_testcases.append(create_test_case(addition))
```

### Agent 4: TODO Filler

```python
# Before generating code, get selector recommendation
selector_rec = self.domain_expert.execute({
    'query_type': 'recommend_selector',
    'module': module_name,
    'element_description': todo['step_description'],
    'available_xpaths': xpaths
})

# Use recommended selector
implementation = generate_with_selector(selector_rec['primary_selector'])

# After generation, get improvement suggestions
improvement = self.domain_expert.execute({
    'query_type': 'suggest_improvement',
    'module': module_name,
    'test_code': implementation
})

# Apply improvements if quality is low
if improvement['overall_quality'] in ['needs_work', 'fair']:
    implementation = apply_improvements(implementation, improvement)
```

---

## 📁 Files

| File | Purpose |
|------|---------|
| `final/agents/domain_expert_agent.py` | Domain Expert implementation |
| `test_domain_expert.py` | Test suite (4 tests) |
| `DOMAIN_EXPERT_ARCHITECTURE.md` | Complete architecture guide |
| `DOMAIN_EXPERT_TRAINING_GUIDE.md` | Training approaches (in-context, RAG, fine-tuning) |
| `DOMAIN_EXPERT_INTEGRATION_STATUS.md` | Current status and detailed test results |
| `DOMAIN_EXPERT_QUICK_START.md` | This file |

---

## 🔍 How the Expert "Knows" the Codebase

### Current Method: In-Context Learning

The Domain Expert uses **prompt engineering** to gain knowledge:

1. **System Prompt**: Expert persona with deep knowledge claim
2. **Knowledge Base**: Structured data about frontend
   - App name, description, tech stack
   - Common UI patterns
   - Known modules
   - Repository structure (from cache)
3. **Dynamic Context**: Module-specific context per query

### Future Enhancement: RAG (Recommended)

Add vector database to retrieve actual code:

```python
# Index codebase
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

vectorstore = Chroma.from_documents(
    documents=code_files,
    embedding=HuggingFaceEmbeddings()
)

# Retrieve relevant code during consultation
relevant_code = vectorstore.similarity_search(
    f"{module} {query}",
    k=10
)

# Include actual code in expert prompt
prompt = f"""
Based on this ACTUAL code from {module}:
{relevant_code}

Question: {query}
"""
```

**Impact**: +20-30% accuracy by grounding in actual code

---

## 💡 Tips

1. **Be Specific**: More detailed input → better recommendations
2. **Use All 4 Types**: Each consultation type serves a different purpose
3. **Iterate**: Use recommendations to improve, then consult again
4. **Trust the Expert**: High confidence recommendations are usually correct
5. **Fallback Strategies**: Always have alternatives for selectors

---

## ✅ Verification

Test that everything works:

```bash
# 1. Run the test suite
python3 test_domain_expert.py

# 2. Check configuration
grep "ENABLE_DOMAIN_EXPERT\|DOMAIN_EXPERT_CONSULTATION_LEVEL" final/core/config.py

# 3. Verify agent is registered
grep "DomainExpertAgent" final/agents/__init__.py

# 4. Check the expert file exists
ls -lh final/agents/domain_expert_agent.py
```

All checks should pass ✅

---

## 🆘 Troubleshooting

### Issue: "Module 'DomainExpertAgent' not found"

**Solution:**
```bash
# Verify import in __init__.py
grep "DomainExpertAgent" final/agents/__init__.py

# If missing, add it:
# from .domain_expert_agent import DomainExpertAgent
```

### Issue: "No knowledge base found"

**Solution:**
```bash
# Check if repo structure cache exists
ls -lh final/cache/repo_structure_cache.json

# If missing, run repo analyzer first
python3 final/main.py --module PaymentLinks --summary "test"
```

### Issue: JSON parsing errors

**Solution:** The expert has fallback handling. If JSON parsing fails, it returns structured default responses. Check logs for LLM response issues.

---

## 📚 Learn More

- **Architecture**: See `DOMAIN_EXPERT_ARCHITECTURE.md`
- **Training**: See `DOMAIN_EXPERT_TRAINING_GUIDE.md`
- **Status**: See `DOMAIN_EXPERT_INTEGRATION_STATUS.md`
- **All Improvements**: See `RECENT_IMPROVEMENTS_SUMMARY.md`

---

**Status**: ✅ Fully Operational
**Version**: 1.0
**Last Updated**: 2025-11-21
