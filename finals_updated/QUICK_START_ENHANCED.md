# Quick Start - Enhanced Pipeline

## 🚀 Run Enhanced Pipeline

### Step 1: Set Environment Variable
```bash
export FRONTEND_REPO_PATH="/Users/abhishek.kumar.004/Desktop/Rscript_Euler_Dashboard/rescript-euler-dashboard"
```

Or add to `.env`:
```bash
FRONTEND_REPO_PATH=/Users/abhishek.kumar.004/Desktop/Rscript_Euler_Dashboard/rescript-euler-dashboard
```

### Step 2: Run with All Quality Features (Default)
```bash
cd finals_updated

python3 main.py \
  --module "PaymentLinks" \
  --summary "Navigate to Payment Links, click Create Link, fill amount field with $100, click Save, verify link created successfully"
```

That's it! 🎉

## 📊 What You Get

### Generated Files
```
generated_tests/
├── PaymentLinks_test.spec.ts          # Playwright test code
├── PaymentLinks_test_cases.json       # Test cases with selectors ✨ NEW
├── PaymentLinks_flow_analysis.json    # Flow breakdown
└── PaymentLinks_fields.json           # Field selectors
```

### Console Output
```
================================================================================
🚀 ENHANCED UNIFIED TEST GENERATION PIPELINE
================================================================================
Module: PaymentLinks
Vector DB: ./comprehensive_vector_db
Frontend Repo: /Users/.../rescript-euler-dashboard
Quality Features:
  - Backfeeding: ✅ ENABLED
  - Selector Verification: ✅ ENABLED
  - Dynamic XPath Generation: ✅ ENABLED
================================================================================

📋 PHASE 1: FLOW ANALYSIS
✅ Test Plan: 5 steps, medium complexity
✅ Flow: Create Payment Link
   Steps: 5
   Fields Mentioned: 3

📋 PHASE 1.5: GENERATING HIGH-QUALITY TEST CASES ✨
✅ Generated 12 high-quality test cases
   Types: functional, ui, integration, edge_case
   Priority breakdown: critical: 3, high: 5, medium: 4

🗄️ PHASE 2: HYBRID DATABASE QUERY
📊 Total Fields Found: 45

🔍 PHASE 2.5: VALIDATING FLOW COMPLETENESS ✨
✅ Flow Coverage: 95%
   Total test cases: 14 (added 2 to fill gaps)

🎯 PHASE 3.5: MAPPING SELECTORS TO TEST CASES ✨
✅ Selectors mapped: 40/45

🔨 GENERATING MISSING XPATHS FROM REPO
✅ Generated 5 XPaths from repo

📝 PHASE 4: TEST CODE GENERATION
✅ Test Code Generated: 12543 characters

🔄 PHASE 4.5: BACKFEEDING & ITERATIVE IMPROVEMENT ✨
   Found 3 quality issues
   ✅ Iteration 1 complete
   ✅ No quality issues found - skipping remaining iterations

🔎 PHASE 4.7: VERIFYING SELECTORS IN REPO ✨
✅ Verified: 43/45 selectors
   🔨 Regenerated: 2 invalid selectors

💾 PHASE 5: SAVING OUTPUTS
✅ Saved: PaymentLinks_flow_analysis.json
✅ Saved: PaymentLinks_test.spec.ts
✅ Saved: PaymentLinks_test_cases.json
✅ Saved: PaymentLinks_fields.json

================================================================================
✅ ENHANCED TEST GENERATION COMPLETE
================================================================================
Pipeline Mode: Agent + Hybrid DB
Quality Assurance: ✅ Full QA Pipeline

📊 Generation Stats:
  Flow Steps: 5
  Test Cases: 14
  Flow Coverage: 95%
  Fields Found: 45

📁 Generated files:
  📄 PaymentLinks_test.spec.ts
  📄 PaymentLinks_test_cases.json
  📄 PaymentLinks_flow_analysis.json
  📄 PaymentLinks_fields.json
================================================================================

🎯 Run tests:
   npx playwright test PaymentLinks_test.spec.ts
================================================================================
```

## 🎛️ Configuration Options

### Default (All Quality Features ON)
```bash
python3 main.py --module "X" --summary "..."
```

### Custom Repo Path
```bash
python3 main.py \
  --module "PaymentLinks" \
  --summary "..." \
  --frontend-repo-path "/custom/path/to/repo"
```

### More Backfeed Iterations (Higher Quality)
```bash
python3 main.py \
  --module "PaymentLinks" \
  --summary "..." \
  --max-backfeed-iterations 3
```

### Simple Mode (Faster, No Quality Features)
```bash
python3 main.py \
  --module "PaymentLinks" \
  --summary "..." \
  --simple-mode
```

### Disable Specific Features
```bash
python3 main.py \
  --module "PaymentLinks" \
  --summary "..." \
  --no-enable-backfeed \
  --no-verify-selectors
```

## 📋 Test Cases JSON Structure

```json
{
  "module": "PaymentLinks",
  "user_flow": "Create payment link...",
  "total_test_cases": 14,
  "coverage_percentage": 95,
  "quality_features_enabled": {
    "backfeeding": true,
    "selector_verification": true,
    "dynamic_xpath": true
  },
  "test_cases": [
    {
      "testCaseId": "TC001",
      "testType": "functional",
      "priority": "critical",
      "description": "Verify payment link creation with valid amount",
      "preconditions": ["User logged in", "Navigate to Payment Links"],
      "stepsToReproduce": [
        "Click 'Create Link' button",
        "Fill amount field with $100",
        "Click Save button",
        "Wait for success message"
      ],
      "expectedResult": "Payment link created successfully with amount $100",
      "dataRequirements": ["Valid amount: $100"],
      "selectors": [
        {
          "element": "Create Link",
          "selector": "[data-testid=\"create-link-button\"]",
          "confidence": 0.8,
          "from_db": true,
          "verified_in_repo": true
        },
        {
          "element": "amount",
          "selector": "[data-testid=\"amount-input\"]",
          "generated_from_repo": true,
          "verified_in_repo": true
        }
      ]
    }
  ],
  "validation_result": {
    "coverage_percentage": 95,
    "missing_scenarios": [],
    "recommendations": []
  }
}
```

## ⚡ Performance

- **Full Quality Mode**: 1-2 minutes
- **Simple Mode**: 10-20 seconds
- **Backfeed Iterations**: +20s per iteration

## ✅ Quality Checklist

Before running tests, verify:
- [x] FRONTEND_REPO_PATH is set correctly
- [x] Vector DB exists at `./comprehensive_vector_db`
- [x] Coverage >= 85%
- [x] All selectors verified in repo
- [x] No failed selectors in stats

## 🆚 Comparison

| Feature | Before | After ✨ |
|---------|--------|----------|
| Test Cases | Fixed | 8-15 comprehensive |
| Coverage Validation | ❌ | ✅ 85-95% |
| Selector Source | DB only | DB + Repo |
| Selector Verification | ❌ | ✅ On-the-fly |
| XPath Generation | ❌ | ✅ From repo |
| Iterative Improvement | ❌ | ✅ Backfeeding |
| Quality Metrics | ❌ | ✅ Comprehensive |

## 🎯 Next Steps

1. Review generated test cases in `{module}_test_cases.json`
2. Verify selectors are correct
3. Run Playwright tests: `npx playwright test`
4. Iterate if coverage < 90%

## 🐛 Troubleshooting

**Issue: No XPaths generated**
```bash
# Check repo path
echo $FRONTEND_REPO_PATH
# Verify repo exists
ls $FRONTEND_REPO_PATH
```

**Issue: Low coverage**
```bash
# Increase backfeed iterations
python3 main.py ... --max-backfeed-iterations 3
```

**Issue: Slow performance**
```bash
# Use simple mode
python3 main.py ... --simple-mode
```

---

**Pro Tip**: Always review the test cases JSON before running tests. It shows exactly what will be tested, with what selectors, and coverage percentage!
