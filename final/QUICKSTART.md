# Quick Start Guide 🚀

Get started with the Enhanced Test Generation System in 5 minutes!

## Step 1: Install Dependencies (1 min)

```bash
cd final/
pip install -r requirements.txt
```

## Step 2: Configure Environment (2 min)

```bash
# Copy the example .env file
cp .env.example .env

# Edit .env file
nano .env  # or use your favorite editor
```

**Set these required values:**

```env
FRONTEND_REPO_PATH=/path/to/your/rescript-euler-dashboard
ANTHROPIC_API_KEY=sk-ant-xxxxx  # Your Claude API key
```

## Step 3: Run Your First Test Generation (2 min)

```bash
python main.py \
  --module UserManagement \
  --summary "login with credentials create user verify success"
```

## What Happens?

1. ✅ System analyzes your frontend repository structure
2. ✅ Agent 1 elaborates your summary into a detailed scenario
3. ✅ Agent 2 divides it into individual test cases
4. ✅ Agent 3 enhances test cases (runs 2 improvement iterations)
5. ✅ System saves enhanced testcases to JSON files

## Output Files

Check `final/output/testcases/` for:
- `usermanagement_testcases_TIMESTAMP.json` - Full testcase data
- `usermanagement_detailed_testcases.json` - Parsed testcase list

## Example Output Structure

```json
{
  "index": 1,
  "testcase_id": "TC001",
  "testcase_name": "User Login with Valid Credentials",
  "description": "Verify that user can successfully login...",
  "priority": "High",
  "test_flow": "1. Navigate to login page...",
  "enhanced": true,
  "repository_context": {
    "related_components": ["LoginForm.res"],
    "data_attributes": ["data-testid-username"],
    "file_paths": ["src/modules/auth/LoginForm.res"]
  }
}
```

## Common Commands

```bash
# Basic usage
python main.py --module Orders --summary "create order verify"

# Force repo rescan
python main.py --module Dashboard --summary "open verify" --force-scan

# Verbose mode for debugging
python main.py --module Users --summary "create edit" --verbose
```

## Troubleshooting

**Issue**: "Config validation failed"
- **Fix**: Make sure `.env` file exists and has required values

**Issue**: "Repository not found"
- **Fix**: Check that `FRONTEND_REPO_PATH` points to a valid directory

**Issue**: "API error"
- **Fix**: Verify your `ANTHROPIC_API_KEY` is valid

## Next Steps

1. Review generated testcases in `output/testcases/`
2. Check logs in `output/logs/` for details
3. Use the testcases for further processing (code generation, etc.)

## Need Help?

- Check [README.md](README.md) for full documentation
- Review logs in `final/output/logs/`
- Verify your `.env` configuration

---

**Ready to generate tests!** 🎉
