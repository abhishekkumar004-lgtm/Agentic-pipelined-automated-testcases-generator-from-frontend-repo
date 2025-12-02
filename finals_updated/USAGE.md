# Test Generation Pipeline - Usage Guide

## Quick Start

Generate accurate E2E tests with real selectors from your codebase:

```bash
python3 main.py --module PaymentLinks --summary "Login, create payment link, verify in table"
```

**By default**, this uses:
- ✅ **Hybrid Database** (Vector DB + Neo4j Graph)
- ✅ **Agent Pipeline** (6 specialized AI agents)
- ✅ **EnhancedContextBuilder** (queries actual components, modals, fields)
- ✅ **Real selectors** from 237,541 embeddings

## Output

```
Pipeline Mode: Agent + Hybrid DB (Default)
Fields Found: 138
Components: 10
JSX Elements: 30
Modals: 9
```

Generated test uses **REAL field names** from your codebase:
```typescript
const businessNumberField = page.locator('input[name="businessNumber"]');  // ← From vector DB
const productNameField = page.locator('input[name="productName"]');        // ← From vector DB
```

## Available Modules

From your vector database (237,541 embeddings):

- **PaymentLinks** (84 components)
- **MerchantSettings** (54 components)
- **Pulse** (125 fields)
- **Disputes** (19 components)
- **Payouts** (14 components)
- **Settlements** (13 components)
- **Orders** (11 components)
- **Invoices** (8 components)
- **Refunds** (4 components)

## Options

### Default Mode (Recommended)
```bash
python3 main.py \
  --module PaymentLinks \
  --summary "Login to merchant account, navigate to payment links, click create button, fill modal form, submit, verify in table"
```

### Simple Mode (Faster but Less Accurate)
Disable agents and use basic LLM generation (will hallucinate selectors):
```bash
python3 main.py \
  --module PaymentLinks \
  --summary "Create payment link" \
  --simple-mode
```

**Warning**: Simple mode:
- ❌ Doesn't query vector DB
- ❌ Uses generic/hallucinated selectors
- ❌ No actual component/field names

### Custom Vector DB Path
```bash
python3 main.py \
  --module PaymentLinks \
  --summary "..." \
  --vector-db-path /path/to/custom/vector_db
```

### Custom Output Directory
```bash
python3 main.py \
  --module PaymentLinks \
  --summary "..." \
  --output ./my_tests
```

### Adjust Confidence Threshold
```bash
python3 main.py \
  --module PaymentLinks \
  --summary "..." \
  --min-confidence 0.8
```

## Example: Complete Flow

```bash
python3 main.py \
  --module Pulse \
  --summary "Login to merchant account, navigate to Pulse module, click create new deal button, fill deal form with merchant details, pricing, and deal terms, submit the form, verify deal appears in deals table with correct information"
```

**Output:**
- `generated_tests/Pulse_test.spec.ts` - Playwright test with 125 real fields
- `generated_tests/Pulse_flow_analysis.json` - Flow breakdown
- `generated_tests/Pulse_fields.json` - All discovered fields with selectors

## What You Get

### With Agent Pipeline (Default)
✅ **Real selectors** from vector DB
✅ **Actual component names** (FQuickLinksModal, CreatePaymentLink, etc.)
✅ **Real field names** (businessNumber, productName, invoiceNumber, etc.)
✅ **Actual modal headings** from code
✅ **Real button text** from JSX elements
✅ **125-140 fields** per module

### With Simple Mode
❌ Generic selectors (`input[type="email"]`)
❌ Hallucinated field names
❌ 0 fields from vector DB
❌ Generic assumptions about UI structure

## Pipeline Architecture

```
PHASE 1: FLOW ANALYSIS
  ├── TestPlannerAgent: Breaks down user flow
  └── FlowGeneratorAgent: Generates detailed test steps

PHASE 2: HYBRID DATABASE QUERY
  ├── Vector Search: Semantic search across 237,541 embeddings
  └── Graph Traversal: Neo4j relationship discovery

PHASE 3: INTELLIGENCE ENHANCEMENT ⭐ (NEW)
  ├── EnhancedContextBuilder: Queries ALL collections
  │   ├── Components (18,218 items)
  │   ├── JSX Elements (161,405 items)
  │   ├── Fields (5,462 items)
  │   ├── Modals, Buttons, Forms
  │   └── Functions, Imports, Selectors
  ├── NavigationIntelligenceAgent: Analyzes navigation patterns
  ├── FailureIntelligenceAgent: Suggests failure scenarios
  └── SelectorGeneratorAgent: Enhances selectors

PHASE 4: TEST CODE GENERATION
  └── ScriptGeneratorAgent: Generates Playwright test with real context

PHASE 5: SAVE OUTPUTS
  └── Writes test files with metadata
```

## Troubleshooting

### "Fields Found: 0"
You ran in simple mode. Remove `--simple-mode` flag to use vector DB.

### "ChromaDB already exists error"
This is now fixed. EnhancedContextBuilder reuses the existing ChromaDB client.

### Generic selectors in test
Ensure you're NOT using `--simple-mode`. Default mode uses vector DB.

## Recent Fixes

✅ **Fixed ChromaDB conflict** - EnhancedContextBuilder now reuses existing client
✅ **Made agents default** - No need for `--use-agents` flag anymore
✅ **Enhanced context** - Now queries 10 components, 30 JSX elements, 9 modals per test
✅ **Real selectors** - Uses actual field names from 237,541 embeddings
