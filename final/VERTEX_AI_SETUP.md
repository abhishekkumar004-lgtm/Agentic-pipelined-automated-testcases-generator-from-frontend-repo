# Vertex AI Setup Guide 🔧

This system supports **Anthropic on Vertex AI** for accessing Claude models through Google Cloud.

## Prerequisites

1. Google Cloud Project with Vertex AI API enabled
2. Appropriate IAM permissions
3. Application Default Credentials configured

## Setup Steps

### 1. Enable Vertex AI API

```bash
# Set your project
gcloud config set project YOUR_PROJECT_ID

# Enable Vertex AI API
gcloud services enable aiplatform.googleapis.com
```

### 2. Set Up Authentication

```bash
# Login to Google Cloud
gcloud auth login

# Set application default credentials
gcloud auth application-default login
```

### 3. Configure Environment

Edit your `.env` file:

```env
# Vertex AI Configuration
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_REGION=us-east5

# Model Configuration
AI_MODEL=claude-sonnet-4@20250514
AI_TEMPERATURE=0.7
AI_MAX_TOKENS=4000

# Repository Path
FRONTEND_REPO_PATH=/path/to/your/rescript-euler-dashboard
```

### 4. Install Dependencies

```bash
cd final/
pip install -r requirements.txt
```

## Testing the Setup

```bash
# Quick test
python -c "
from core.config import Config
from core.llm_client import LLMClient

config = Config()
llm = LLMClient(config)
print(llm.query('Say hello!'))
"
```

Expected output:
```
✅ Using Anthropic on Vertex AI (Project: your-project-id)
Hello! How can I help you today?
```

## Available Models

| Model Name | Version | Description |
|------------|---------|-------------|
| `claude-sonnet-4@20250514` | Latest | Most capable (recommended) |
| `claude-sonnet-3-5@20241022` | Stable | Previous version |

## Regions

Supported regions for Anthropic on Vertex AI:
- `us-east5` (Default, recommended)
- `us-central1`
- `europe-west1`

## IAM Permissions Required

Your service account or user needs:
- `aiplatform.endpoints.predict`
- `aiplatform.endpoints.get`

## Cost Estimation

Claude Sonnet 4 pricing (approximate):
- Input: ~$3 per million tokens
- Output: ~$15 per million tokens

Typical test generation run:
- Input: ~5,000 tokens
- Output: ~3,000 tokens
- **Cost per run**: ~$0.06

## Troubleshooting

### Error: "Permission denied"

```bash
# Check your current auth
gcloud auth list

# Re-authenticate
gcloud auth application-default login
```

### Error: "API not enabled"

```bash
# Enable the API
gcloud services enable aiplatform.googleapis.com

# Verify
gcloud services list --enabled | grep aiplatform
```

### Error: "Model not found"

Make sure you're using the correct model name for Vertex AI:
- ✅ `claude-sonnet-4@20250514`
- ❌ `claude-sonnet-4.5`

The `@` version format is required for Vertex AI.

### Error: "Region not supported"

Change region in `.env`:
```env
GOOGLE_CLOUD_REGION=us-central1
```

## Fallback to Direct Anthropic API

If you prefer to use the direct Anthropic API instead:

```env
# Comment out Vertex AI config
# GOOGLE_CLOUD_PROJECT=your-project-id

# Use Anthropic API key
ANTHROPIC_API_KEY=sk-ant-xxxxx

# Use direct API model name
AI_MODEL=claude-sonnet-4.5
```

The system will automatically detect and use the direct API.

## Verification Checklist

Before running the main pipeline:

- [ ] Google Cloud Project created
- [ ] Vertex AI API enabled
- [ ] Application default credentials configured
- [ ] `.env` file configured with `GOOGLE_CLOUD_PROJECT`
- [ ] Dependencies installed
- [ ] Test query successful

## Running the Pipeline

Once setup is complete:

```bash
python main.py \
  --module UserManagement \
  --summary "login create verify"
```

You should see:
```
✅ Using Anthropic on Vertex AI (Project: your-project-id)
✅ Configuration loaded successfully
...
```

## Advanced Configuration

### Custom Temperature

For more deterministic outputs:
```env
AI_TEMPERATURE=0.0
```

For more creative outputs:
```env
AI_TEMPERATURE=1.0
```

### Increased Token Limit

For longer test cases:
```env
AI_MAX_TOKENS=8000
```

### More Enhancement Iterations

For better quality:
```env
AGENT3_SELF_LOOP_ITERATIONS=3
```

## Support

If you encounter issues:

1. Check [Vertex AI documentation](https://cloud.google.com/vertex-ai/docs/generative-ai/model-reference/claude)
2. Verify IAM permissions
3. Check API quotas
4. Review logs in `final/output/logs/`

---

**Ready to use Anthropic on Vertex AI!** 🎉
