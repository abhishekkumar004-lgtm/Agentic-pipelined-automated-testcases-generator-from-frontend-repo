#!/usr/bin/env python3
"""
Quick test script to verify setup
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

print("="*80)
print("TESTING ENHANCED TEST GENERATION SYSTEM")
print("="*80)

# Test 1: Configuration
print("\n[Test 1] Loading configuration...")
try:
    from final.core.config import Config
    config = Config()
    print(f"✅ Configuration loaded successfully")
    print(f"   Frontend Repo: {config.FRONTEND_REPO_PATH}")
    print(f"   GCP Project: {config.GOOGLE_CLOUD_PROJECT}")
    print(f"   AI Model: {config.AI_MODEL}")
except Exception as e:
    print(f"❌ Configuration failed: {e}")
    sys.exit(1)

# Test 2: Config validation
print("\n[Test 2] Validating configuration...")
try:
    if config.validate():
        print("✅ Configuration is valid")
    else:
        print("❌ Configuration validation failed")
        sys.exit(1)
except Exception as e:
    print(f"❌ Validation error: {e}")
    sys.exit(1)

# Test 3: LLM Client
print("\n[Test 3] Initializing LLM client...")
try:
    from final.core.llm_client import LLMClient
    llm = LLMClient(config)
    print(f"✅ LLM client initialized")
    print(f"   Client info: {llm}")
except Exception as e:
    print(f"❌ LLM client initialization failed: {e}")
    sys.exit(1)

# Test 4: Simple LLM query
print("\n[Test 4] Testing LLM query...")
try:
    response = llm.query("Say 'Hello from Vertex AI!' in exactly 5 words.")
    print(f"✅ LLM query successful")
    print(f"   Response: {response[:100]}...")
except Exception as e:
    print(f"❌ LLM query failed: {e}")
    print(f"   This might be due to GCP authentication. Run: gcloud auth application-default login")
    sys.exit(1)

# Test 5: Initialize agents
print("\n[Test 5] Initializing agents...")
try:
    from final.agents import (
        PromptElaborator,
        TestcaseDivider,
        TestcaseEnhancer,
        RepoStructureAnalyzer
    )

    agent1 = PromptElaborator(config)
    agent2 = TestcaseDivider(config)
    agent3 = TestcaseEnhancer(config)
    analyzer = RepoStructureAnalyzer(config)

    print("✅ All agents initialized successfully")
    print(f"   - Agent 1: {agent1.name}")
    print(f"   - Agent 2: {agent2.name}")
    print(f"   - Agent 3: {agent3.name}")
    print(f"   - Analyzer: {analyzer.name}")
except Exception as e:
    print(f"❌ Agent initialization failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 6: Storage utility
print("\n[Test 6] Testing storage utility...")
try:
    from final.utils import TestcaseStorage
    storage = TestcaseStorage(config.OUTPUT_DIR)
    print(f"✅ Storage utility initialized")
    print(f"   Output dir: {storage.output_dir}")
    print(f"   Testcases dir: {storage.testcases_dir}")
except Exception as e:
    print(f"❌ Storage initialization failed: {e}")
    sys.exit(1)

print("\n" + "="*80)
print("✅ ALL TESTS PASSED!")
print("="*80)
print("\nYour system is ready to use. Try running:")
print('  python final/main.py --module TestModule --summary "login create verify"')
print("="*80)
