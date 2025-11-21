# Quick Start Guide

## Installation (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements-agents.txt
```

### Step 2: Set up LLM API Key
```bash
# For OpenAI
export OPENAI_API_KEY="sk-..."

# OR for Anthropic
export ANTHROPIC_API_KEY="sk-ant-..."
```

### Step 3: Create Configuration
```bash
python main.py --create-config
```

This creates `config.yaml`. Edit it with your repository paths:
```yaml
repositories:
  frontend:
    path: /path/to/your/rescript/repo
  automation:
    path: /path/to/your/python/automation/repo
```

## First Run (10 minutes)

### Step 1: Initialize Catalogs
```bash
python main.py --init-catalogs
```

This scans both repositories once and creates searchable indexes.

### Step 2: Generate Your First Test (Dry Run)
```bash
python main.py \
  --module UserManagement \
  --input "login click create check created and filter"
```

You'll see:
```
============================================================
MULTI-AGENT TEST GENERATION PIPELINE
============================================================

→ Agent 1: Loading frontend catalog from cache...
✓ Loaded catalogs from cache

→ Agent 3: Elaborating test scenario...
✓ Elaborated scenario: 8 steps identified

→ Agent 4: Dividing into test cases...
✓ Created 5 test cases (3 reusable)

→ Agent 5: Generating detailed steps...
✓ Generated 15 detailed steps

→ Agent 6: Generating Python functions...
✓ Generated 5 Python functions

→ Agent 7: Optimizing code...
✓ Code optimized (reused 4 common functions)

→ Agent 8: Generating test files...
✓ Test files generated: 5 test methods

[DRY RUN MODE - Files not written to disk]
Would create: output/pages/user_management_page.py
Would create: output/tests/test_user_management.py
```

### Step 3: Review and Create Files
```bash
# Actually create the files
python main.py \
  --module UserManagement \
  --input "login click create check created and filter" \
  --no-dry-run
```

Files created:
- `output/pages/user_management_page.py` - Page object with methods
- `output/tests/test_user_management.py` - Test file with 5 test methods

## Common Commands

### Generate Tests (Dry Run - Default)
```bash
python main.py --module <MODULE> --input "<DESCRIPTION>"
```

### Generate Tests (Write Files)
```bash
python main.py --module <MODULE> --input "<DESCRIPTION>" --no-dry-run
```

### Force Refresh Catalogs
```bash
python main.py --module <MODULE> --input "<DESCRIPTION>" --force-refresh
```

### Verbose Mode
```bash
python main.py --module <MODULE> --input "<DESCRIPTION>" --verbose
```

## Example Inputs

### CRUD Operations
```bash
--input "login create user verify edit delete verify deleted"
```

### Simple Flow
```bash
--input "navigate to orders create order verify details"
```

### Complex Flow
```bash
--input "login click create check created and check the filter and edit check filter then delete, check refresh deleted"
```

## What Gets Generated?

### Page Object File (pages/module_page.py)
```python
class UserManagementPage(BasePage):
    # Locators
    CREATE_BUTTON = "//button[contains(text(), 'Create')]"
    USERNAME_INPUT = "//input[@name='username']"
    
    def create_user(self, username=None, email=None):
        timestamp = int(time.time())
        username = username or f'test_user_{timestamp}'
        
        click(self.driver, self.CREATE_BUTTON)
        input_text(self.driver, self.USERNAME_INPUT, username)
        # ... more steps
        
        return {"username": username, "email": email}
```

### Test File (tests/test_module.py)
```python
class TestUserManagement:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.page = UserManagementPage(driver)
    
    def test_user_login(self):
        """TC001: Verify User Can Login"""
        credentials = get_test_credentials()
        self.auth_page.login(credentials['username'], credentials['password'])
        self.auth_page.verify_login_successful()
    
    def test_create_user(self):
        """TC002: Verify User Can Be Created"""
        self.test_user_login()
        data = self.page.create_user()
        self.created_data = data
```

## Troubleshooting

### "Config file not found"
```bash
python main.py --create-config
```

### "Frontend path not found"
Edit `config.yaml` and update the repository paths.

### "OpenAI API Error"
```bash
echo $OPENAI_API_KEY  # Check if set
export OPENAI_API_KEY="your-key"
```

### "ChromaDB not installed"
```bash
pip install chromadb
```

## Next Steps

1. Review generated code in `output/` directory
2. Copy to your automation repository
3. Run the tests: `pytest output/tests/test_module.py`
4. Iterate: Generate more tests for other modules

For detailed documentation, see [SOLUTION.md](SOLUTION.md)
