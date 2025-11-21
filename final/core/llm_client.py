"""
LLM Client Abstraction
Supports both Anthropic API and Anthropic on Vertex AI
With streaming support for better performance and larger token limits
"""

import os
import sys
from typing import List, Dict, Any, Optional, Iterator
from anthropic import Anthropic, AnthropicVertex


class LLMClient:
    """
    Unified LLM client that supports:
    - Anthropic API (with ANTHROPIC_API_KEY)
    - Anthropic on Vertex AI (with GOOGLE_CLOUD_PROJECT)
    """

    def __init__(self, config):
        """
        Initialize LLM client based on available credentials

        Args:
            config: Configuration object
        """
        self.config = config
        self.model = config.AI_MODEL
        self.temperature = config.AI_TEMPERATURE
        self.max_tokens = config.AI_MAX_TOKENS

        # Determine which client to use
        self.client_type = None
        self.client = None

        # Priority 1: Try Vertex AI
        if os.getenv('GOOGLE_CLOUD_PROJECT'):
            try:
                self.client = AnthropicVertex(
                    project_id=os.getenv('GOOGLE_CLOUD_PROJECT'),
                    region=os.getenv('GOOGLE_CLOUD_REGION', 'us-east5')
                )
                self.client_type = 'vertex'
                # Map model name for Vertex AI
                if 'sonnet' in self.model.lower() and '@' not in self.model:
                    self.model = 'claude-sonnet-4@20250514'
                print(f"✅ Using Anthropic on Vertex AI (Project: {os.getenv('GOOGLE_CLOUD_PROJECT')})")
            except Exception as e:
                print(f"⚠️  Vertex AI initialization failed: {e}")

        # Priority 2: Fall back to direct Anthropic API
        if not self.client and config.ANTHROPIC_API_KEY:
            try:
                self.client = Anthropic(api_key=config.ANTHROPIC_API_KEY)
                self.client_type = 'anthropic'
                # Use standard model name for direct API
                if '@' in self.model:
                    self.model = 'claude-sonnet-4.5'
                print(f"✅ Using Anthropic API")
            except Exception as e:
                print(f"⚠️  Anthropic API initialization failed: {e}")

        if not self.client:
            raise ValueError(
                "No valid LLM client configured. Please set either:\n"
                "  - GOOGLE_CLOUD_PROJECT for Vertex AI, or\n"
                "  - ANTHROPIC_API_KEY for direct Anthropic API"
            )

    def create_message(
        self,
        messages: List[Dict[str, str]],
        system: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        stream: bool = True
    ) -> str:
        """
        Create a message and return the response text (with streaming by default)

        Args:
            messages: List of message dicts with 'role' and 'content'
            system: Optional system prompt
            temperature: Override default temperature
            max_tokens: Override default max tokens
            stream: Whether to use streaming (default: True for better performance)

        Returns:
            Response text from the model
        """
        params = {
            'model': self.model,
            'max_tokens': max_tokens or self.max_tokens,
            'temperature': temperature if temperature is not None else self.temperature,
            'messages': messages
        }

        # Add system prompt if provided
        if system:
            params['system'] = system

        # Use streaming for better performance and larger outputs
        if stream:
            full_response = ""
            with self.client.messages.stream(**params) as stream_response:
                for text in stream_response.text_stream:
                    full_response += text
                    # Print streaming text in real-time
                    print(text, end='', flush=True)
            print()  # New line after streaming completes
            return full_response
        else:
            # Non-streaming fallback
            response = self.client.messages.create(**params)
            return response.content[0].text

    def query(self, prompt: str, system: Optional[str] = None) -> str:
        """
        Simple query interface (compatible with original SimpleLLMQuery)

        Args:
            prompt: User prompt
            system: Optional system prompt

        Returns:
            Response text
        """
        return self.create_message(
            messages=[{"role": "user", "content": prompt}],
            system=system
        )

    def get_client_info(self) -> Dict[str, str]:
        """Get information about the active client"""
        return {
            'type': self.client_type,
            'model': self.model,
            'temperature': str(self.temperature),
            'max_tokens': str(self.max_tokens),
            'project': os.getenv('GOOGLE_CLOUD_PROJECT', 'N/A') if self.client_type == 'vertex' else 'N/A'
        }

    def __repr__(self):
        info = self.get_client_info()
        return f"LLMClient(type={info['type']}, model={info['model']})"
