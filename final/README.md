# Enhanced Test Generation System 🚀

A streamlined, AI-powered test case generation system with repository-aware enhancement and iterative refinement.

## 🎯 Overview

This system generates enhanced, repository-aware test cases from simple natural language descriptions through a 3-agent pipeline:

1. **Agent 1 (Prompt Elaborator)**: Expands brief summaries into detailed test scenarios
2. **Agent 2 (Testcase Divider)**: Divides scenarios into individual test cases
3. **Agent 3 (Testcase Enhancer)**: Validates and enhances test cases with repository context using a **self-loop** (2 iterations)

## ✨ Key Features

- 🔄 **Self-Loop Enhancement**: Agent 3 iteratively improves testcases (2 iterations by default)
- 🗂️ **Repository-Aware**: Analyzes frontend repository structure for context-aware enhancement
- 💾 **Smart Caching**: Caches repository structure analysis for faster subsequent runs
- 📊 **Detailed Output**: Generates comprehensive JSON output with all testcase details
- 🎨 **Clean Architecture**: Modular design with clear separation of concerns

## 🏗️ Architecture

```
Input (Module + Summary)
         ↓
    Agent 1: Elaborate
         ↓
    Agent 2: Divide
         ↓
    Agent 3: Enhance (Self-Loop: 2 iterations)
         ↓
    Storage: Save & Parse
         ↓
Output (Enhanced Testcases JSON)
```

## 📁 Project Structure

```
final/
├── main.py                      # Main entry point
├── .env.example                 # Configuration template
├── requirements.txt             # Dependencies
├── core/
│   ├── __init__.py
│   ├── config.py               # Configuration management
│   └── base_agent.py           # Base agent class
├── agents/
│   ├── __init__.py
│   ├── agent1_prompt_elaborator.py
│   ├── agent2_testcase_divider.py
│   ├── agent3_testcase_enhancer.py    # With self-loop
│   └── repo_structure_analyzer.py
├── utils/
│   ├── __init__.py
│   └── testcase_storage.py    # Storage & parsing utilities
└── output/
    ├── testcases/              # Generated testcases
    ├── cache/                  # Cached data
    └── logs/                   # Agent logs
```

## 🚀 Quick Start

### 1. Installation

```bash
# Navigate to final directory
cd final/

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

```bash
# Copy example env file
cp .env.example .env

# Edit .env and set:
# - FRONTEND_REPO_PATH: Path to your ReScript Euler Dashboard repo
# - ANTHROPIC_API_KEY: Your Claude API key
```

**Required Configuration:**
```env
FRONTEND_REPO_PATH=/path/to/rescript-euler-dashboard
ANTHROPIC_API_KEY=your-api-key-here
```

### 3. Run

```bash
# Basic usage
python main.py --module UserManagement --summary "login click create check created"

# Force repository rescan
python main.py --module Orders --summary "create order verify" --force-scan

# Verbose mode
python main.py --module Dashboard --summary "open verify widgets" --verbose
```

## 📊 Output

The system generates:

1. **Timestamped Testcase File**: `{module}_testcases_{timestamp}.json`
   - Contains enhanced testcases with iteration history
   - Includes metadata and repository context

2. **Detailed Testcase List**: `{module}_detailed_testcases.json`
   - Parsed list of testcase objects
   - Ready for further processing

### Output Format

```json
[
  {
    "index": 1,
    "module": "UserManagement",
    "testcase_id": "TC001",
    "testcase_name": "User Login with Valid Credentials",
    "description": "Verify that user can login successfully...",
    "priority": "High",
    "test_flow": "Detailed step-by-step flow...",
    "enhanced": true,
    "repository_context": {
      "related_components": ["LoginForm.res", "Auth.res"],
      "data_attributes": ["data-testid-username", "data-testid-password"],
      "file_paths": ["src/modules/auth/LoginForm.res"]
    },
    "status": "pending",
    "automation_ready": true
  }
]
```

## 🔧 Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FRONTEND_REPO_PATH` | Path to frontend repository | Required |
| `ANTHROPIC_API_KEY` | Claude API key | Required |
| `AI_MODEL` | AI model to use | `claude-sonnet-4.5` |
| `AI_TEMPERATURE` | Temperature for AI responses | `0.7` |
| `AGENT3_SELF_LOOP_ITERATIONS` | Number of enhancement iterations | `2` |
| `ENABLE_CACHING` | Enable result caching | `true` |
| `SAVE_INTERMEDIATE_RESULTS` | Save intermediate outputs | `true` |

### Command Line Arguments

```bash
--module MODULE        Module name (required)
--summary SUMMARY      Test summary (required)
--force-scan          Force repository structure rescan
--verbose, -v         Enable verbose logging
```

## 🔄 Self-Loop Enhancement

Agent 3 implements a self-loop mechanism that:

1. **Iteration 1**: Initial enhancement with repository context
2. **Iteration 2**: Refinement based on previous feedback

Each iteration:
- Validates test cases against repository structure
- Adds specific technical details (paths, selectors, attributes)
- Refines test flows for clarity
- Ensures consistency with actual codebase

## 📈 Usage Examples

### Example 1: User Management Tests

```bash
python main.py \
  --module UserManagement \
  --summary "login with valid credentials create new user edit user details delete user"
```

**Output**: 4-5 enhanced test cases covering login, create, edit, delete flows

### Example 2: Dashboard Tests

```bash
python main.py \
  --module Dashboard \
  --summary "open dashboard verify widgets check filters apply date range"
```

**Output**: 3-4 test cases for dashboard functionality

### Example 3: Order Management

```bash
python main.py \
  --module Orders \
  --summary "create order add items checkout verify confirmation"
```

**Output**: Test cases covering complete order flow

## 🧪 Working with Generated Testcases

### Load and Use Testcases

```python
from final.utils import TestcaseStorage
from pathlib import Path

# Initialize storage
storage = TestcaseStorage(Path('./final/output'))

# Get latest testcases for a module
testcases_data = storage.get_latest_testcases('UserManagement')

# Parse to list
testcases_list = storage.parse_testcases_to_list(testcases_data)

# Filter by priority
high_priority = storage.filter_by_priority(testcases_list, 'High')

# Get specific testcase
tc = storage.get_testcase_by_id(testcases_list, 'TC001')
```

## 📝 Logging

Logs are saved to `final/output/logs/`:
- `Agent1_PromptElaborator.log`
- `Agent2_TestcaseDivider.log`
- `Agent3_TestcaseEnhancer.log`
- `RepoStructureAnalyzer.log`

## 🎯 Workflow

```
1. User provides module name and summary
   ↓
2. System analyzes repository structure (cached)
   ↓
3. Agent 1 elaborates the summary
   ↓
4. Agent 2 divides into individual test cases
   ↓
5. Agent 3 enhances with repository context
   - Iteration 1: Initial enhancement
   - Iteration 2: Refinement
   ↓
6. System saves enhanced testcases
   ↓
7. System parses into detailed JSON list
   ↓
8. Ready for next processing stage
```

## 🔮 Next Steps

The generated testcases are now ready for:
- Step generation (detailed test steps)
- Code generation (page objects & test files)
- Validation and execution
- CI/CD integration

## 🐛 Troubleshooting

### Issue: "FRONTEND_REPO_PATH not set"
**Solution**: Create `.env` file from `.env.example` and set the path

### Issue: "API key not found"
**Solution**: Set `ANTHROPIC_API_KEY` in `.env` file

### Issue: "Repository structure not found"
**Solution**: Verify `FRONTEND_REPO_PATH` points to a valid directory with `src/` folder

### Issue: "Cache issues"
**Solution**: Delete `final/output/cache/` folder and rerun with `--force-scan`

## 📄 License

This is an internal tool for test automation generation.

## 🤝 Contributing

This is the first phase of the complete test generation pipeline. Future enhancements will add additional agents for complete code generation.

---

**Version**: 1.0.0
**Status**: ✅ Production Ready (Phase 1)
**Last Updated**: November 2025
