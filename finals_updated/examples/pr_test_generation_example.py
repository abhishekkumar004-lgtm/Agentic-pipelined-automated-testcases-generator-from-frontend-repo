#!/usr/bin/env python3
"""
PR-Based Test Generation Example
Demonstrates how to generate test cases from a BitBucket PR
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from pr_test_generator import PRTestGenerator


def example_pr_test_generation():
    """
    Example: Generate tests from a BitBucket PR
    """

    bitbucket_config = {
        "base_url": "https://bitbucket.juspay.net/rest",
        "project_key": "JBIZ",
        "repo_slug": "rescript-euler-dashboard",
        "username": "your.username@juspay.in",
        "token": "YOUR_BITBUCKET_TOKEN"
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

    print("\n✅ Test generation complete!")
    print(f"Generated {summary['total_test_cases_generated']} test cases")
    print(f"Output files:")
    for file_path in summary['output_files']['test_suites']:
        print(f"  - {file_path}")


def example_programmatic_usage():
    """
    Example: Programmatic usage with custom LLM client
    """
    from core.config import Config
    from core.llm_client import LLMClient

    config = Config()
    llm_client = LLMClient(config)

    bitbucket_config = {
        "base_url": "https://bitbucket.juspay.net/rest",
        "project_key": "JBIZ",
        "repo_slug": "rescript-euler-dashboard",
        "username": "your.username@juspay.in",
        "token": "YOUR_BITBUCKET_TOKEN"
    }

    generator = PRTestGenerator(
        bitbucket_config=bitbucket_config,
        vector_db_path="./comprehensive_vector_db",
        graph_path="./graph/repo_function_calls.gpickle",
        llm_client=llm_client
    )

    summary = generator.generate_tests_for_pr(
        pr_id="23011",
        output_dir="./generated_tests"
    )

    print(f"\n✅ Generated {summary['total_test_cases_generated']} test cases")


def example_without_graph():
    """
    Example: Generate tests without code graph (vector DB only)
    """

    bitbucket_config = {
        "base_url": "https://bitbucket.juspay.net/rest",
        "project_key": "JBIZ",
        "repo_slug": "rescript-euler-dashboard",
        "username": "your.username@juspay.in",
        "token": "YOUR_BITBUCKET_TOKEN"
    }

    generator = PRTestGenerator(
        bitbucket_config=bitbucket_config,
        vector_db_path="./comprehensive_vector_db",
        graph_path=None
    )

    summary = generator.generate_tests_for_pr(
        pr_id="23011",
        output_dir="./generated_tests",
        use_llm=True,
        include_graph_context=False
    )

    print(f"\n✅ Generated {summary['total_test_cases_generated']} test cases (vector DB only)")


if __name__ == '__main__':
    print("="*80)
    print("PR-Based Test Generation Examples")
    print("="*80)
    print()
    print("Choose an example:")
    print("1. Basic PR test generation")
    print("2. Programmatic usage with custom LLM")
    print("3. Without code graph (vector DB only)")
    print()

    choice = input("Enter choice (1-3): ").strip()

    if choice == "1":
        example_pr_test_generation()
    elif choice == "2":
        example_programmatic_usage()
    elif choice == "3":
        example_without_graph()
    else:
        print("Invalid choice")
