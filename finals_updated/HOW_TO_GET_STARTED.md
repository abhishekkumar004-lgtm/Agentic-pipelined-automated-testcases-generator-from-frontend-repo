# 🚀 How to Get Started - Test Generation Pipeline

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+ (for Playwright tests)
- Git

## 🔧 Step 1: Installation

### 1.1 Clone the Repository

```bash
git clone <your-repo-url>
cd finals_updated
```

### 1.2 Install Python Dependencies

```bash
pip3 install anthropic chromadb neo4j psycopg2-binary python-dotenv requests
```

### 1.3 Install Playwright (Optional - for running generated tests)

```bash
npm install -D @playwright/test
npx playwright install
```

---

## ⚙️ Step 2: Environment Configuration

### 2.1 Create `.env` File

Create a `.env` file in the `finals_updated/` directory:

```bash
cp .env.example .env
```

Or create manually:

```bash
touch .env
```

### 2.2 Configure Environment Variables

Edit `.env` with your configuration:

```env
# ============================================================
# REQUIRED: LLM Configuration (Claude AI)
# ============================================================
# Anthropic API Key for Claude
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Optional: Custom endpoint (if using Juspay Grid or similar)
ANTHROPIC_BASE_URL=https://grid.ai.juspay.net

# ============================================================
# REQUIRED: Frontend Repository Path
# ============================================================
# Path to your frontend repository (for selector verification and XPath generation)
FRONTEND_REPO_PATH=/path/to/your/frontend/repository

# Example:
# FRONTEND_REPO_PATH=/Users/username/projects/rescript-euler-dashboard

# ============================================================
# OPTIONAL: Pipeline Configuration
# ============================================================
# Maximum backfeeding iterations for test quality improvement (default: 3)
MAX_BACKFEED_ITERATIONS=3

# Minimum confidence score for selectors (default: 0.7)
MIN_SELECTOR_CONFIDENCE=0.7

# ============================================================
# OPTIONAL: BitBucket Integration (for PR-based test generation)
# ============================================================
# BitBucket username
BITBUCKET_USERNAME=your_bitbucket_username

# BitBucket app password or token
BITBUCKET_TOKEN=your_bitbucket_app_password

# BitBucket workspace slug
BITBUCKET_WORKSPACE=your_workspace_slug

# BitBucket repository slug
BITBUCKET_REPO_SLUG=your_repo_slug

# ============================================================
# OPTIONAL: Database Configuration
# ============================================================
# Vector DB path (default: ./comprehensive_vector_db)
VECTOR_DB_PATH=./comprehensive_vector_db

# Neo4j Configuration (if using external Neo4j)
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_neo4j_password

# PostgreSQL Configuration (if using external PostgreSQL)
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=test_store
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_postgres_password
```

### 2.3 Environment Variables Explained

| Variable | Required | Description | Example |
|----------|----------|-------------|---------|
| `ANTHROPIC_API_KEY` | ✅ Yes | Your Anthropic API key for Claude AI | `sk-ant-api03-...` |
| `ANTHROPIC_BASE_URL` | ❌ No | Custom API endpoint (optional) | `https://grid.ai.juspay.net` |
| `FRONTEND_REPO_PATH` | ✅ Yes | Path to your frontend repository | `/Users/you/projects/frontend` |
| `MAX_BACKFEED_ITERATIONS` | ❌ No | Number of quality improvement iterations | `3` |
| `MIN_SELECTOR_CONFIDENCE` | ❌ No | Minimum confidence for selectors | `0.7` |
| `BITBUCKET_USERNAME` | ❌ No | BitBucket username (for PR-based) | `your_username` |
| `BITBUCKET_TOKEN` | ❌ No | BitBucket app password | `your_token` |
| `BITBUCKET_WORKSPACE` | ❌ No | BitBucket workspace slug | `your_workspace` |
| `BITBUCKET_REPO_SLUG` | ❌ No | BitBucket repo slug | `your_repo` |

---

## 🗄️ Step 3: Database Setup (One-Time)

### 3.1 Setup Database Structure

```bash
python3 setup_comprehensive_database.py
```

This creates:
- 18 ChromaDB collections (Vector DB)
- Neo4j Graph DB schema
- PostgreSQL TestStore

**Expected output:**
```
✅ Created 18 ChromaDB collections
✅ Neo4j schema initialized
✅ PostgreSQL TestStore ready
```

### 3.2 Ingest Frontend Repository

**Full repository ingestion:**

```bash
python3 run_comprehensive_ingestion.py \
  --repo /path/to/your/frontend/repository
```

**Module-specific ingestion:**

```bash
python3 run_comprehensive_ingestion.py \
  --repo /path/to/your/frontend/repository \
  --module PaymentLinks
```

**Expected output:**
```
✅ Files processed: 250
✅ Components extracted: 450
✅ Functions extracted: 1,200
✅ Fields extracted: 800
✅ Selectors generated: 8,000
✅ Storage size: 2.5 GB
✅ Duration: 180 seconds
```

**⚠️ Note:** Full ingestion can take 1-3 hours for large repositories.

---

## 🎯 Step 4: Generate Your First Test

### Method 1: User Flow Based (Recommended for Manual Testing)

```bash
python3 main.py \
  --module "PaymentLinks" \
  --summary "Click Create Link button and fill amount with 100"
```

**With custom options:**

```bash
python3 main.py \
  --module "PaymentLinks" \
  --summary "Create payment link with amount 100 and verify" \
  --output ./my_tests \
  --min-confidence 0.8 \
  --use-agents
```

### Method 2: PR-Based (Automated from Pull Requests)

```bash
python3 pr_test_generator_simple.py \
  --pr-number 1234
```

**Expected output:**
```
✅ Test cases generated: 20
✅ Coverage: 85%
✅ Selectors verified: 45/45
✅ Files saved to: ./generated_tests/
```

---

## 📂 Step 5: Review Generated Files

Navigate to the output directory:

```bash
cd generated_tests/  # or ./my_tests/ if you used --output
```

**You'll find 4 files:**

1. **`PaymentLinks_test.spec.ts`** - Playwright test code
2. **`PaymentLinks_test_cases.json`** - Test cases with selectors
3. **`PaymentLinks_flow_analysis.json`** - Flow breakdown
4. **`PaymentLinks_fields.json`** - Field catalog

---

## ✅ Step 6: Verify Selectors (Optional)

Verify that generated selectors exist in your actual code:

```bash
python3 verify_tests.py \
  --test-cases ./generated_tests/PaymentLinks_test_cases.json \
  --repo /path/to/frontend/repo
```

**Output:**
```
✅ Verified: 43/45 selectors found
⚠️  Missing: 2 selectors
📋 Suggestions provided for missing selectors
```

---

## 🧪 Step 7: Run Generated Tests

```bash
# Run all tests
npx playwright test generated_tests/PaymentLinks_test.spec.ts

# Run with UI mode
npx playwright test generated_tests/PaymentLinks_test.spec.ts --ui

# Run in headed mode (see browser)
npx playwright test generated_tests/PaymentLinks_test.spec.ts --headed

# Generate HTML report
npx playwright test generated_tests/PaymentLinks_test.spec.ts --reporter=html
```

---

## 🎛️ Advanced Usage

### Using Agent Mode (Maximum Quality)

```bash
python3 main.py \
  --module "PaymentLinks" \
  --summary "Complex multi-step workflow" \
  --use-agents
```

**Agent mode provides:**
- 6 specialized agents
- Better flow analysis
- Navigation intelligence
- Failure scenario detection
- Higher selector confidence (98%+)

### Custom Configuration

```bash
python3 main.py \
  --module "Orders" \
  --summary "Create order and verify status" \
  --vector-db-path ./my_custom_db \
  --output ./order_tests \
  --min-confidence 0.9 \
  --use-agents
```

---

## 📊 Command Reference

### Setup Commands

```bash
# One-time setup
python3 setup_comprehensive_database.py

# Ingest repository
python3 run_comprehensive_ingestion.py --repo /path/to/repo

# Ingest specific module
python3 run_comprehensive_ingestion.py --repo /path/to/repo --module ModuleName
```

### Test Generation Commands

```bash
# Simple mode (fast)
python3 main.py --module MODULE --summary "FLOW"

# Agent mode (smart)
python3 main.py --module MODULE --summary "FLOW" --use-agents

# PR-based
python3 pr_test_generator_simple.py --pr-number 1234

# Verify selectors
python3 verify_tests.py --test-cases ./tests.json --repo /path
```

### Playwright Commands

```bash
# Run tests
npx playwright test path/to/test.spec.ts

# Debug tests
npx playwright test --debug

# Generate report
npx playwright show-report
```

---

## 🐛 Troubleshooting

### Issue: "ANTHROPIC_API_KEY not found"

**Solution:** Make sure `.env` file exists and contains `ANTHROPIC_API_KEY=your_key`

```bash
# Check if .env exists
ls -la .env

# Verify API key is set
grep ANTHROPIC_API_KEY .env
```

### Issue: "Frontend repository not found"

**Solution:** Update `FRONTEND_REPO_PATH` in `.env` with correct path

```bash
# Verify path exists
ls -la /path/to/your/frontend/repository
```

### Issue: "ChromaDB not found" or "No collections"

**Solution:** Run database setup first

```bash
python3 setup_comprehensive_database.py
python3 run_comprehensive_ingestion.py --repo /path/to/repo
```

### Issue: "Empty test cases generated"

**Possible causes:**
1. Database not ingested yet → Run ingestion
2. Module name mismatch → Check exact module name in your repo
3. Vector DB path wrong → Verify `VECTOR_DB_PATH` in `.env`

**Solution:**

```bash
# Re-run ingestion for specific module
python3 run_comprehensive_ingestion.py --repo /path/to/repo --module YourModuleName

# Try with exact module name
python3 main.py --module "ExactModuleName" --summary "flow"
```

### Issue: "Neo4j connection error"

**Solution:** Neo4j is optional. If not using external Neo4j, ignore the warning.

---

## 📚 Next Steps

1. ✅ **Read Documentation:**
   - [PIPELINE_FLOW_EXPLANATION.md](./PIPELINE_FLOW_EXPLANATION.md) - How agents work
   - [DATABASE_STORAGE_AND_RETRIEVAL.md](./DATABASE_STORAGE_AND_RETRIEVAL.md) - DB architecture
   - [MAIN_FILES_REFERENCE.md](./MAIN_FILES_REFERENCE.md) - File reference

2. ✅ **Generate Tests:**
   - Start with simple flows
   - Use `--use-agents` for complex scenarios
   - Try PR-based generation for CI/CD

3. ✅ **Integrate into CI/CD:**
   - Add to GitHub Actions
   - Automate PR-based test generation
   - Run Playwright tests in pipeline

---

## 💡 Tips

- **Start Simple:** Begin with basic flows before complex ones
- **Use Agent Mode:** For production-quality tests, always use `--use-agents`
- **Verify Selectors:** Always run `verify_tests.py` before running Playwright tests
- **Re-ingest on Changes:** When frontend code changes significantly, re-run ingestion
- **Check Logs:** If issues occur, check logs in `./test_run.log`

---

## 🎯 Quick Start Summary

```bash
# 1. Setup (one-time)
pip3 install anthropic chromadb neo4j psycopg2-binary python-dotenv requests
cp .env.example .env  # Edit with your values
python3 setup_comprehensive_database.py
python3 run_comprehensive_ingestion.py --repo /path/to/repo

# 2. Generate test
python3 main.py --module "PaymentLinks" --summary "Click Create Link and fill amount 100"

# 3. Run test
npx playwright test generated_tests/PaymentLinks_test.spec.ts
```

**That's it! You're ready to generate high-quality E2E tests! 🚀**
