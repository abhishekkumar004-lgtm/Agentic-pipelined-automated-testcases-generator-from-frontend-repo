# PR-Based Test Generation Guide

## Overview

This system generates comprehensive E2E test cases directly from BitBucket Pull Requests by:

1. **Fetching PR changes** using `rescript_ast_diff`
2. **Analyzing changes** against vector DB and code graph
3. **Mapping changes** to affected components and user flows
4. **Generating test cases** using LLM with full context

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      PR Test Generator                          │
│                    (pr_test_generator.py)                       │
└────────────┬────────────────────────────────────────────────────┘
             │
             ├─► 1. PR Ingestion (pr_ingestion.py)
             │   ├─ Fetch PR changes via BitBucket API
             │   ├─ Extract AST-level function changes
             │   └─ Enrich with git diff code blocks
             │
             ├─► 2. Change Analysis (pr_change_analyzer.py)
             │   ├─ Query vector DB for component context
             │   ├─ Query code graph for parent/child relationships
             │   └─ Map changes to affected flows
             │
             ├─► 3. Test Adaptation (pr_test_adapter.py)
             │   ├─ Convert analysis to test generation prompts
             │   ├─ Format parent/child component context
             │   └─ Generate test cases via LLM
             │
             └─► 4. Output Generation
                 ├─ PR analysis JSON
                 ├─ Test plan JSON
                 └─ Module test suites JSON
```

## Components

### 1. PR Ingestion Module (`integrations/pr_ingestion.py`)

**Purpose**: Fetch and parse PR changes from BitBucket

**Key Classes**:
- `PRIngestionModule`: Main client for BitBucket PR ingestion
- `ModuleChanges`: Pydantic model for module-level changes

**Features**:
- Fetches PR details and commits
- Extracts added/modified/deleted functions
- Enriches changes with git diff code blocks

**Usage**:
```python
from integrations.pr_ingestion import create_pr_ingestion_client

client = create_pr_ingestion_client(
    base_url="https://bitbucket.juspay.net/rest",
    project_key="JBIZ",
    repo_slug="rescript-euler-dashboard",
    username="user@example.com",
    token="YOUR_TOKEN"
)

# Fetch PR changes
module_changes = client.fetch_pr_changes(pr_id="23011")

# Get PR metadata
metadata = client.get_pr_metadata(pr_id="23011")

# Get changed code blocks
code_blocks = client.get_changed_code_blocks(pr_id="23011", module_changes)
```

### 2. PR Change Analyzer (`integrations/pr_change_analyzer.py`)

**Purpose**: Analyze PR changes against vector DB and code graph

**Key Classes**:
- `PRChangeAnalyzer`: Analyzes changes and queries context databases

**Features**:
- Queries vector DB for component/JSX/field context
- Queries code graph for parent/child component relationships
- Maps changes to affected components and flows

**Usage**:
```python
from integrations.pr_change_analyzer import PRChangeAnalyzer
from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem

vector_system = ComprehensiveVectorGraphSystem(vector_db_path="./comprehensive_vector_db")

analyzer = PRChangeAnalyzer(
    vector_system=vector_system,
    graph_path="./graph/repo_function_calls.gpickle"
)

# Analyze a single module
module_analysis = analyzer.analyze_module_changes(module_changes[0])

# Analyze all modules
pr_analysis = analyzer.analyze_all_modules(module_changes)
```

### 3. PR Test Adapter (`integrations/pr_test_adapter.py`)

**Purpose**: Adapt PR analysis to test generation prompts

**Key Classes**:
- `PRTestAdapter`: Converts analysis to LLM-compatible test inputs

**Features**:
- Formats function analysis into structured prompts
- Includes parent/child component context
- Generates test cases via LLM
- Falls back to stub generation if LLM unavailable

**Usage**:
```python
from integrations.pr_test_adapter import PRTestAdapter
from core.llm_client import LLMClient
from core.config import Config

config = Config()
llm_client = LLMClient(config)

adapter = PRTestAdapter(llm_client=llm_client)

# Adapt function analysis to test input
test_input = adapter.adapt_function_analysis_to_test_input(function_analysis)

# Generate test cases
test_cases = adapter.generate_test_cases_for_function(test_input, use_llm=True)

# Adapt entire module to test suite
test_suite = adapter.adapt_module_analysis_to_test_suite(module_analysis, use_llm=True)

# Adapt PR to complete test plan
test_plan = adapter.adapt_pr_analysis_to_test_plan(pr_analysis, use_llm=True)
```

### 4. PR Test Generator (`pr_test_generator.py`)

**Purpose**: Orchestrate the entire PR test generation pipeline

**Key Classes**:
- `PRTestGenerator`: Main orchestrator

**Features**:
- End-to-end pipeline orchestration
- Automatic output file generation
- Summary reporting

**Usage**:
```python
from pr_test_generator import PRTestGenerator

bitbucket_config = {
    "base_url": "https://bitbucket.juspay.net/rest",
    "project_key": "JBIZ",
    "repo_slug": "rescript-euler-dashboard",
    "username": "user@example.com",
    "token": "YOUR_TOKEN"
}

generator = PRTestGenerator(
    bitbucket_config=bitbucket_config,
    vector_db_path="./comprehensive_vector_db",
    graph_path="./graph/repo_function_calls.gpickle"
)

summary = generator.generate_tests_for_pr(
    pr_id="23011",
    output_dir="./generated_tests",
    use_llm=True,
    include_graph_context=True
)
```

## Command Line Usage

### Basic Usage

```bash
python finals_updated/pr_test_generator.py \
  --pr-id 23011 \
  --username your.username@juspay.in \
  --token YOUR_BITBUCKET_TOKEN \
  --vector-db-path ./comprehensive_vector_db \
  --graph-path ./graph/repo_function_calls.gpickle \
  --output ./generated_tests
```

### Without Code Graph

```bash
python finals_updated/pr_test_generator.py \
  --pr-id 23011 \
  --username your.username@juspay.in \
  --token YOUR_BITBUCKET_TOKEN \
  --vector-db-path ./comprehensive_vector_db \
  --no-graph \
  --output ./generated_tests
```

### Without LLM (Stub Generation)

```bash
python finals_updated/pr_test_generator.py \
  --pr-id 23011 \
  --username your.username@juspay.in \
  --token YOUR_BITBUCKET_TOKEN \
  --vector-db-path ./comprehensive_vector_db \
  --no-llm \
  --output ./generated_tests
```

### Custom BitBucket Configuration

```bash
python finals_updated/pr_test_generator.py \
  --pr-id 23011 \
  --base-url https://your-bitbucket.com/rest \
  --project-key YOUR_PROJECT \
  --repo-slug your-repo \
  --username your.username@example.com \
  --token YOUR_BITBUCKET_TOKEN \
  --output ./generated_tests
```

## Output Files

After running the PR test generator, you'll get:

### 1. PR Analysis (`PR_{pr_id}_analysis.json`)

Contains complete analysis of PR changes:
```json
{
  "total_modules": 5,
  "module_analyses": [
    {
      "module_name": "PaymentLinks",
      "function_analyses": [
        {
          "function_name": "handleSubmit",
          "change_type": "MODIFIED",
          "vector_context": { ... },
          "graph_context": { ... },
          "related_components": [ ... ],
          "related_flows": [ ... ]
        }
      ],
      "affected_components": [ ... ],
      "affected_flows": [ ... ]
    }
  ],
  "summary": {
    "total_functions_changed": 15,
    "total_components_affected": [ ... ],
    "total_flows_affected": [ ... ]
  }
}
```

### 2. Test Plan (`PR_{pr_id}_test_plan.json`)

Contains complete test plan:
```json
{
  "total_modules": 5,
  "total_test_cases": 42,
  "summary": { ... },
  "module_test_suites": [
    {
      "module_name": "PaymentLinks",
      "test_cases": [ ... ],
      "metadata": { ... }
    }
  ]
}
```

### 3. Module Test Suites (`PR_{pr_id}_{module_name}_tests.json`)

Individual test suites per module:
```json
{
  "module_name": "PaymentLinks",
  "file_path": "src/PaymentLinks.res",
  "test_cases": [
    {
      "testCaseId": "TC001",
      "description": "Verify payment link creation with valid data",
      "stepsToReproduce": [
        "Navigate to Payment Links page",
        "Click 'Create New Link' button",
        "Fill in all required fields",
        "Click Submit"
      ],
      "expectedResult": "Payment link is created successfully",
      "function_name": "handleSubmit",
      "change_type": "MODIFIED"
    }
  ],
  "metadata": {
    "total_functions": 3,
    "affected_components": [ ... ],
    "affected_flows": [ ... ]
  }
}
```

### 4. Summary (`PR_{pr_id}_summary.json`)

High-level summary with metadata:
```json
{
  "pr_id": "23011",
  "pr_metadata": {
    "title": "Add payment link expiration feature",
    "source_branch": "feature/payment-expiry",
    "target_branch": "main",
    "author": "developer.name"
  },
  "total_modules_changed": 5,
  "total_functions_changed": 15,
  "total_components_affected": [ ... ],
  "total_flows_affected": [ ... ],
  "total_test_cases_generated": 42,
  "output_files": { ... }
}
```

## Integration with Existing Pipeline

The PR test generator integrates seamlessly with the existing test generation pipeline:

### Using Existing LLM Client

```python
from core.config import Config
from core.llm_client import LLMClient
from pr_test_generator import PRTestGenerator

config = Config()
llm_client = LLMClient(config)

generator = PRTestGenerator(
    bitbucket_config=bitbucket_config,
    llm_client=llm_client  # Use existing LLM client
)
```

### Using Existing Vector DB

```python
from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem

# The PR generator automatically uses the existing vector DB
generator = PRTestGenerator(
    bitbucket_config=bitbucket_config,
    vector_db_path="./comprehensive_vector_db"  # Same DB used by main.py
)
```

### Using Existing Agents (Future Enhancement)

The current implementation generates test cases directly via LLM. Future versions can integrate with existing agents:

```python
# Future enhancement: Use existing test generation agents
from agents.test_generation.test_planner import TestPlannerAgent
from agents.test_generation.flow_generator import FlowGeneratorAgent

# Pass agents to generator
generator = PRTestGenerator(
    bitbucket_config=bitbucket_config,
    test_planner_agent=test_planner,
    flow_generator_agent=flow_generator
)
```

## Environment Variables

Create a `.env` file with your BitBucket credentials:

```bash
# BitBucket Configuration
BITBUCKET_BASE_URL=https://bitbucket.juspay.net/rest
BITBUCKET_PROJECT_KEY=JBIZ
BITBUCKET_REPO_SLUG=rescript-euler-dashboard
BITBUCKET_USERNAME=your.username@juspay.in
BITBUCKET_TOKEN=YOUR_TOKEN

# LLM Configuration (reuses existing config)
ANTHROPIC_API_KEY=your_api_key
ANTHROPIC_MODEL=claude-sonnet-4-20250514

# Database Paths
VECTOR_DB_PATH=./comprehensive_vector_db
GRAPH_PATH=./graph/repo_function_calls.gpickle
```

Then load in your script:

```python
from dotenv import load_dotenv
import os

load_dotenv()

bitbucket_config = {
    "base_url": os.getenv("BITBUCKET_BASE_URL"),
    "project_key": os.getenv("BITBUCKET_PROJECT_KEY"),
    "repo_slug": os.getenv("BITBUCKET_REPO_SLUG"),
    "username": os.getenv("BITBUCKET_USERNAME"),
    "token": os.getenv("BITBUCKET_TOKEN")
}
```

## Dependencies

Add to `requirements.txt`:

```
rescript-ast-diff
pydantic>=2.0.0
```

Install dependencies:

```bash
pip install -r finals_updated/requirements.txt
```

## Examples

See `finals_updated/examples/pr_test_generation_example.py` for detailed examples.

## Troubleshooting

### Issue: `rescript_ast_diff` not found

**Solution**: Install the package:
```bash
pip install rescript-ast-diff
```

### Issue: Vector DB not found

**Solution**: Ensure vector DB is ingested first:
```bash
python finals_updated/run_comprehensive_ingestion.py --repository-path /path/to/repo
```

### Issue: Code graph not found

**Solution**: Generate code graph using `codetraverse` or run without graph:
```bash
python finals_updated/pr_test_generator.py --pr-id 23011 --no-graph
```

### Issue: LLM quota exceeded

**Solution**: Use stub generation mode:
```bash
python finals_updated/pr_test_generator.py --pr-id 23011 --no-llm
```

## Best Practices

1. **Ingest repository first**: Run vector DB ingestion before PR test generation
2. **Use code graph when available**: Provides richer parent/child context
3. **Enable LLM for quality**: LLM-generated tests are more comprehensive than stubs
4. **Review generated tests**: Always review and refine generated test cases
5. **Iterate on prompts**: Customize prompts in `pr_test_adapter.py` for your needs

## Future Enhancements

1. **Direct Playwright script generation**: Generate `.spec.ts` files directly
2. **Agent integration**: Use existing test generation agents for richer context
3. **Hybrid DB query**: Leverage Neo4j graph DB for relationship traversal
4. **Selector generation**: Auto-generate selectors using existing selector agent
5. **Test execution**: Auto-run generated tests and report results
