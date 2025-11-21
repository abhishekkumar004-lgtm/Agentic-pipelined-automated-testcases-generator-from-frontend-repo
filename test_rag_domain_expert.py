#!/usr/bin/env python3
"""
Test script for RAG-enhanced Domain Expert Agent
"""

import sys
from pathlib import Path

# Add final directory to path
sys.path.insert(0, str(Path(__file__).parent / 'final'))

from core.config import Config
from agents.domain_expert_agent import DomainExpertAgent

def test_rag_domain_expert():
    """Test the RAG-enhanced Domain Expert"""

    print("\n" + "="*80)
    print("TESTING RAG-ENHANCED DOMAIN EXPERT AGENT")
    print("="*80 + "\n")

    # Load config
    print("Loading configuration...")
    config = Config()

    # Initialize Domain Expert with RAG
    print("\nInitializing Domain Expert with RAG...\n")
    expert = DomainExpertAgent(config)

    # Test 1: Selector Recommendation with RAG
    print("\n" + "="*80)
    print("TEST 1: Selector Recommendation with RAG")
    print("="*80 + "\n")

    result1 = expert.recommend_selector({
        'query_type': 'recommend_selector',
        'module': 'UserLogin',
        'element_description': 'login button',
        'available_xpaths': [
            {'xpath': '//button[@data-button-for="login"]', 'confidence': 'high'},
            {'xpath': '//button[contains(text(), "Login")]', 'confidence': 'medium'}
        ]
    })

    print("\n📝 Recommendation Result:")
    if 'primary_selector' in result1:
        print(f"  Primary Selector Type: {result1['primary_selector'].get('type', 'N/A')}")
        print(f"  Primary Selector Value: {result1['primary_selector'].get('value', 'N/A')[:100]}")
        print(f"  Confidence: {result1['primary_selector'].get('confidence', 'N/A')}")
        print(f"  Reasoning: {result1['primary_selector'].get('reasoning', 'N/A')[:150]}...")

    print(f"\n  Alternatives: {len(result1.get('alternatives', []))} found")
    print(f"  Fallback: {result1.get('fallback_strategy', 'N/A')[:100]}...")

    # Test 2: Flow Validation with RAG
    print("\n\n" + "="*80)
    print("TEST 2: Flow Validation with RAG")
    print("="*80 + "\n")

    test_steps = [
        {'id': 'step_001', 'description': 'Navigate to login page'},
        {'id': 'step_002', 'description': 'Enter username'},
        {'id': 'step_003', 'description': 'Enter password'},
        {'id': 'step_004', 'description': 'Click login button'},
        {'id': 'step_005', 'description': 'Verify dashboard loaded'}
    ]

    result2 = expert.validate_test_flow({
        'query_type': 'validate_flow',
        'module': 'UserLogin',
        'test_steps': test_steps
    })

    print("\n📝 Validation Result:")
    print(f"  Is Valid: {result2.get('is_valid', 'N/A')}")
    print(f"  Confidence: {result2.get('confidence', 'N/A')}")
    print(f"  Issues Found: {len(result2.get('issues', []))}")
    print(f"  Missing Steps: {len(result2.get('missing_steps', []))}")
    print(f"  Recommendations: {len(result2.get('recommendations', []))}")

    if result2.get('overall_assessment'):
        print(f"\n  Assessment: {result2['overall_assessment'][:200]}...")

    print("\n\n" + "="*80)
    print("✅ RAG-ENHANCED DOMAIN EXPERT TEST COMPLETE")
    print("="*80 + "\n")

if __name__ == '__main__':
    test_rag_domain_expert()
