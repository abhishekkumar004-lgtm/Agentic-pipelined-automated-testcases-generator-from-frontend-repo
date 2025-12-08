# 🚀 Interactive Pipeline Script Guide

## Overview

The `run_pipeline.sh` script provides an **easy, interactive way** to run the test generation pipeline without remembering complex CLI arguments.

Instead of typing:
```bash
python main.py --pr-mode --pr-id 28106 --integrate-mode --enable-backfeed --max-backfeed-iterations 3 --skip-xpath-generation
```

You just run:
```bash
./run_pipeline.sh
```

And answer a few simple questions!

---

## Quick Start

### 1. Make it Executable (First Time Only)

```bash
chmod +x run_pipeline.sh
```

### 2. Run the Script

```bash
./run_pipeline.sh
```

---

## How It Works

The script guides you through **6 interactive steps**:

### **STEP 1: Choose Generation Mode**

```
STEP 1: Choose Generation Mode

1. PR Mode (analyze BitBucket PR)
2. Summary Mode (provide module + description)

Choose mode (1/2): _
```

**Option 1: PR Mode**
- Analyzes a BitBucket Pull Request
- Extracts changes, modules, test scenarios
- Asks for PR ID

**Option 2: Summary Mode**
- You provide module name and description
- Manual flow definition

---

### **STEP 2: Integration Mode**

```
STEP 2: Integration Mode

Integration mode merges generated tests into existing automation repo.
Without it, tests are saved as standalone files in ./generated_tests/

Enable integration mode? (y/N): _
```

**If you answer `y` (Yes):**
- Asks if you want dry run (preview without changes)
- Asks for automation repo path (optional, uses env if blank)
- Asks for automation DB path (optional, uses default if blank)

**If you answer `n` or press Enter (No):**
- Tests will be saved as standalone files in `./generated_tests/`

---

### **STEP 3: Agent & Quality Settings**

```
STEP 3: Agent & Quality Settings

Use simple mode (faster, less accurate, no agents)? (y/N): _
```

**Simple Mode:**
- `y`: Disables AI agents, faster but less accurate
- `n` or Enter: Uses full agent pipeline (recommended)

**Then asks about Backfeeding:**
```
Enable backfeeding (iterative improvement, slower but higher quality)? (y/N): _
```

- `y`: Enables iterative improvement (slower, higher quality)
  - Also asks for max iterations (default: 3)
- `n` or Enter: Single-pass generation (faster)

---

### **STEP 4: Selector Retrieval Strategy**

```
STEP 4: Selector Retrieval Strategy

The pipeline uses a 3-tier selector strategy:
  1. Vector DB stored selectors (fast)
  2. Vector DB code chunks (medium)
  3. File scanning (slow, optional)

Frontend repo path (optional, only for file scanning fallback):
(Press Enter to use env variable FRONTEND_REPO_PATH or skip file scanning)
→ Path: _
```

**If you provide a path:**
- Asks if you want to skip file scanning (recommended: yes)
- If file scanning enabled, asks about selector verification

**If you press Enter (blank):**
- Uses Vector DB only (fastest, recommended)

---

### **STEP 5: Advanced Options**

```
STEP 5: Advanced Options (Optional)

Vector DB path (press Enter for default: ./comprehensive_vector_db): _
```

Optional settings (press Enter to use defaults):
- Vector DB path
- Output directory
- Minimum selector confidence

---

### **STEP 6: Review & Execute**

```
════════════════════════════════════════════════════════════════
STEP 6: Review & Execute
════════════════════════════════════════════════════════════════

Command that will be executed:

python main.py --pr-mode --pr-id 28106 --integrate-mode

════════════════════════════════════════════════════════════════

Proceed with execution? (Y/n): _
```

**Shows you the complete command** that will be executed.

- `y` or Enter: Runs the pipeline
- `n`: Cancels execution

---

## Example Usage Scenarios

### **Scenario 1: Simple PR-Based Standalone Generation**

```
./run_pipeline.sh

Choose mode (1/2): 1
Enter PR ID: 28106

Enable integration mode? (y/N): [press Enter]

Use simple mode? (y/N): [press Enter]

Enable backfeeding? (y/N): [press Enter]

Frontend repo path: [press Enter]

[Press Enter through remaining options]

Proceed? (Y/n): y
```

**Result:** Generates standalone tests for PR #28106 in `./generated_tests/`

---

### **Scenario 2: PR-Based with Integration (Most Common)**

```
./run_pipeline.sh

Choose mode (1/2): 1
Enter PR ID: 28106

Enable integration mode? (y/N): y
  Dry run? (y/N): n
  Automation repo path: [press Enter to use env]

Use simple mode? (y/N): n

Enable backfeeding? (y/N): n

Frontend repo path: [press Enter]

[Press Enter through remaining options]

Proceed? (Y/n): y
```

**Result:**
- Analyzes PR #28106
- Merges tests into automation repo
- Uses existing login/navigation patterns
- Creates backups

---

### **Scenario 3: Preview Integration (Dry Run)**

```
./run_pipeline.sh

Choose mode (1/2): 1
Enter PR ID: 28106

Enable integration mode? (y/N): y
  Dry run? (y/N): y    ← Important!
  Automation repo path: [press Enter]

[Answer remaining questions]

Proceed? (Y/n): y
```

**Result:** Shows what would be done **without modifying any files**

---

### **Scenario 4: Summary-Based Generation**

```
./run_pipeline.sh

Choose mode (1/2): 2
Enter Module Name: PaymentLinks
Enter Flow Summary: Create payment link with custom amount and verify it appears in list

Enable integration mode? (y/N): y

[Answer remaining questions]

Proceed? (Y/n): y
```

**Result:** Generates tests based on your description, integrates into automation repo

---

### **Scenario 5: High Quality (All Features)**

```
./run_pipeline.sh

Choose mode (1/2): 1
Enter PR ID: 28106

Enable integration mode? (y/N): y
  Dry run? (y/N): n

Use simple mode? (y/N): n    ← Use agents

Enable backfeeding? (y/N): y  ← Enable quality improvement
  Max iterations: 3

Frontend repo path: /path/to/frontend-repo
Skip file scanning? (Y/n): n  ← Enable file scanning
  Verify selectors? (y/N): y  ← Enable verification

Proceed? (Y/n): y
```

**Result:** Highest quality tests (slower, ~3-5 minutes)

---

### **Scenario 6: Fastest Mode**

```
./run_pipeline.sh

Choose mode (1/2): 1
Enter PR ID: 28106

Enable integration mode? (y/N): y

Use simple mode? (y/N): n

Enable backfeeding? (y/N): n

Frontend repo path: [press Enter]  ← Skip file scanning

[Press Enter for defaults]

Proceed? (Y/n): y
```

**Result:** Fast generation (~70-90 seconds)

---

## Features

### ✅ **Interactive & User-Friendly**
- No need to remember CLI arguments
- Clear explanations for each option
- Defaults for quick execution (just press Enter)

### ✅ **Preview Before Execution**
- Shows the complete command before running
- Allows cancellation at the last step

### ✅ **Smart Defaults**
- Pressing Enter uses sensible defaults
- Reads from environment variables
- Recommends fast options

### ✅ **Colored Output**
- Green for success/enabled
- Blue for info/disabled
- Yellow for prompts/warnings
- Red for errors
- Cyan for headers

### ✅ **Error Handling**
- Validates required inputs
- Checks Python installation
- Shows exit codes and error messages

### ✅ **Next Steps Guidance**
- After completion, shows what to do next
- Different instructions for standalone vs integration
- Provides exact commands to run tests

---

## Understanding the Prompts

### **Yes/No Questions**

| Prompt Format | Meaning |
|--------------|---------|
| `(y/N)` | Default is **No** - press Enter for No, type `y` for Yes |
| `(Y/n)` | Default is **Yes** - press Enter for Yes, type `n` for No |

**Examples:**
```bash
Enable backfeeding? (y/N):        # Default: No (press Enter = No)
Proceed with execution? (Y/n):    # Default: Yes (press Enter = Yes)
```

### **Text Input**

```bash
Enter PR ID: _                    # Required, must provide value
Frontend repo path: _             # Optional, press Enter to skip
```

### **Blank = Use Default or Skip**

Whenever you see:
```
(press Enter for default: ...)
```

You can just press Enter to use the default value or skip that option.

---

## Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Success ✅ |
| `1` | Error (missing input, Python not found, etc.) ❌ |
| Other | Pipeline error (check logs) ⚠️ |

---

## Tips & Best Practices

### 🚀 **For Speed:**
1. Skip integration mode (standalone files)
2. Don't enable backfeeding
3. Don't provide frontend repo path
4. Press Enter for all defaults

**Fastest command flow:**
```
Mode: 1 (PR)
PR ID: 28106
Integration: [Enter] (no)
[Press Enter for everything else]
```

---

### 🎯 **For Quality:**
1. Enable integration mode
2. Enable backfeeding
3. Provide frontend repo path
4. Enable selector verification

**Highest quality command flow:**
```
Mode: 1 (PR)
PR ID: 28106
Integration: y
Backfeeding: y
Frontend repo: /path/to/repo
Skip file scanning: n
Verify selectors: y
```

---

### 🔍 **For Preview (Safe):**
1. Enable integration mode
2. Enable dry run
3. Press Enter for other options

**Preview command flow:**
```
Mode: 1 (PR)
PR ID: 28106
Integration: y
Dry run: y
[Press Enter for everything else]
```

---

## Comparison with Direct CLI

### **Using Script:**
```bash
./run_pipeline.sh
# Answer 6 questions
# Clear explanations
# Preview command
# Confirm execution
```

**Time:** ~30-60 seconds to answer prompts

**Pros:**
- ✅ Easy to use
- ✅ No need to remember arguments
- ✅ Clear explanations
- ✅ Preview before execution
- ✅ Error validation

**Cons:**
- ❌ Takes longer to start
- ❌ Not suitable for automation

---

### **Direct CLI:**
```bash
python main.py --pr-mode --pr-id 28106 --integrate-mode --enable-backfeed --skip-xpath-generation
```

**Time:** Instant

**Pros:**
- ✅ Instant execution
- ✅ Suitable for scripts/automation
- ✅ Can save as alias

**Cons:**
- ❌ Need to remember arguments
- ❌ Easy to make mistakes
- ❌ No explanations

---

## When to Use Which

| Use Case | Recommendation |
|----------|----------------|
| **First time user** | ✅ Use script |
| **Learning the tool** | ✅ Use script |
| **Trying new options** | ✅ Use script |
| **One-off test generation** | ✅ Use script |
| **Want to preview changes** | ✅ Use script |
| **Automation/CI/CD** | ❌ Use direct CLI |
| **Daily repeated task** | ❌ Use direct CLI or alias |
| **Know exact arguments needed** | ❌ Use direct CLI |

---

## Creating Aliases for Common Tasks

If you find yourself doing the same thing repeatedly, create aliases:

### **Add to ~/.bashrc or ~/.zshrc:**

```bash
# Quick PR integration
alias gen-pr='python ~/Desktop/text-to-sql-powerhouse/finals_updated/main.py --pr-mode --pr-id'

# Usage: gen-pr 28106
```

```bash
# PR with integration
alias gen-pr-int='python ~/Desktop/text-to-sql-powerhouse/finals_updated/main.py --pr-mode --integrate-mode --pr-id'

# Usage: gen-pr-int 28106
```

```bash
# PR dry run
alias gen-pr-dry='python ~/Desktop/text-to-sql-powerhouse/finals_updated/main.py --pr-mode --integrate-mode --dry-run --pr-id'

# Usage: gen-pr-dry 28106
```

---

## Troubleshooting

### **Issue: "Permission denied"**

```bash
chmod +x run_pipeline.sh
```

### **Issue: Script shows `^M` characters**

The file has Windows line endings. Convert to Unix:
```bash
dos2unix run_pipeline.sh
# or
sed -i 's/\r$//' run_pipeline.sh
```

### **Issue: "Python not found"**

Install Python 3:
```bash
# macOS
brew install python3

# Ubuntu/Debian
sudo apt-get install python3

# Check installation
python3 --version
```

### **Issue: Script exits immediately**

Check for syntax errors:
```bash
bash -n run_pipeline.sh
```

---

## Advanced: Running in Non-Interactive Mode

The script can also be used in non-interactive mode by providing inputs via pipe:

```bash
# Example: PR mode, integration, dry run
echo -e "1\n28106\ny\ny\n\nn\nn\n\n\n\ny" | ./run_pipeline.sh
```

**Input sequence:**
1. Mode: `1` (PR)
2. PR ID: `28106`
3. Integration: `y`
4. Dry run: `y`
5. Automation repo path: blank
6. Simple mode: `n`
7. Backfeeding: `n`
8. Frontend repo: blank
9. Vector DB: blank
10. Output dir: blank
11. Proceed: `y`

---

## Summary

The `run_pipeline.sh` script makes the test generation pipeline **easy and accessible** for everyone:

- 🎯 **Beginners**: Clear prompts, explanations, defaults
- 🔧 **Advanced Users**: Quick answers, all options available
- 🔍 **Preview**: See command before execution
- ✅ **Safe**: Validates inputs, shows errors clearly

**Just run it and answer the questions - no CLI expertise needed!** 🚀

---

## Quick Reference

```bash
# Run the interactive script
./run_pipeline.sh

# Make it executable (first time)
chmod +x run_pipeline.sh

# Non-interactive (example)
echo -e "1\n28106\ny\nn\n\nn\nn\n\n\n\ny" | ./run_pipeline.sh
```

---

**For detailed pipeline documentation, see:** [COMPLETE_PIPELINE_GUIDE.md](./COMPLETE_PIPELINE_GUIDE.md)
