#!/usr/bin/env python3
"""
Basic test script for LLM client with streaming
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from core.config import Config
from core.llm_client import LLMClient


def test_llm_streaming():
    """Test LLM client with streaming"""
    print("🔧 Testing LLM Client with Streaming...")

    # Load configuration
    config = Config()

    # Validate configuration
    if not config.validate():
        print("❌ Configuration validation failed")
        return False

    print(f"✅ Configuration loaded: {config.AI_MODEL}")

    try:
        # Initialize LLM client
        llm = LLMClient(config)
        print(f"✅ LLM Client initialized: {llm}")

        # Test streaming query
        print("\n📡 Testing streaming query...")
        print("="*50)

        response = llm.query(
            "Explain what Claude streaming is in 2-3 sentences.",
            system="You are a helpful AI assistant."
        )

        print("="*50)
        print(f"\n✅ Response received (length: {len(response)} chars)")

        # Test non-streaming query
        print("\n📡 Testing non-streaming query...")
        print("="*50)

        response_no_stream = llm.create_message(
            messages=[{"role": "user", "content": "Say 'Hello from Claude!' in exactly those words."}],
            system="You are a helpful AI assistant.",
            stream=False
        )

        print("="*50)
        print(f"\n✅ Non-streaming response: {response_no_stream}")

        return True

    except Exception as e:
        print(f"❌ Error testing LLM client: {e}")
        return False


if __name__ == "__main__":
    success = test_llm_streaming()
    if success:
        print("\n🎉 All tests passed!")
        sys.exit(0)
    else:
        print("\n💥 Tests failed!")
        sys.exit(1)