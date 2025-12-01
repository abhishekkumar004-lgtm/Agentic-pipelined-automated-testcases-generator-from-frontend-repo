#!/usr/bin/env python3
"""
Main entry point for comprehensive test generation
Accepts module and detailed user flow description
"""

import argparse
import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from core.config import Config
from core.llm_client import LLMClient
from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem
from improvements.hybrid_vector_graph_query import HybridVectorGraphQuery
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(name)s:%(message)s')
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description='Generate comprehensive E2E tests from user flow description')
    parser.add_argument('--module', required=True, help='Module name (e.g., PaymentLinks)')
    parser.add_argument('--summary', required=True, help='Detailed user flow description')
    parser.add_argument('--vector-db-path', default='./comprehensive_vector_db', help='Path to vector DB')
    parser.add_argument('--output', default='./generated_tests', help='Output directory')
    parser.add_argument('--min-confidence', type=float, default=0.7, help='Minimum selector confidence')

    args = parser.parse_args()

    print("="*80)
    print("🚀 COMPREHENSIVE TEST GENERATION FROM USER FLOW")
    print("="*80)
    print(f"Module: {args.module}")
    print(f"Vector DB: {args.vector_db_path}")
    print(f"Output: {args.output}")
    print(f"Min Confidence: {args.min_confidence}")
    print("="*80)
    print()
    print("📝 User Flow:")
    print(args.summary)
    print()
    print("="*80)

    # Initialize hybrid system (Vector DB + Neo4j Graph DB)
    logger.info("Initializing hybrid vector+graph system...")
    try:
        hybrid_system = HybridVectorGraphQuery(
            vector_db_path=args.vector_db_path,
            neo4j_uri="bolt://localhost:7687",
            neo4j_user="neo4j",
            neo4j_password="password"
        )
        use_graph = True
        logger.info("✅ Using Hybrid Vector + Neo4j Graph DB")
    except Exception as e:
        logger.warning(f"Neo4j not available, using vector-only: {e}")
        vector_system = ComprehensiveVectorGraphSystem(vector_db_path=args.vector_db_path)
        use_graph = False

    # Initialize LLM
    logger.info("Initializing LLM client...")
    config = Config()
    llm = LLMClient(config)

    # Step 1: Parse user flow into steps
    logger.info("🔍 Analyzing user flow with LLM...")

    flow_analysis_prompt = f"""
Analyze this user flow for the {args.module} module and break it down into clear, sequential test steps.

User Flow:
{args.summary}

Extract:
1. Navigation steps
2. Actions to perform
3. Form fields to fill
4. Validations to perform
5. Expected outcomes

Return a JSON object with:
{{
    "flow_name": "descriptive flow name",
    "steps": [
        {{
            "step_number": 1,
            "action": "navigate|click|fill|verify|wait",
            "description": "detailed description",
            "target": "element/page to interact with",
            "data": "data to use (if applicable)",
            "validation": "what to verify (if applicable)"
        }}
    ],
    "fields_to_extract": ["list of field names mentioned in the flow"],
    "validations": ["list of all validations to perform"]
}}

Be specific and comprehensive. Extract ALL mentioned fields and actions.
"""

    print("🤖 Analyzing flow with Claude...")
    flow_analysis = llm.query(flow_analysis_prompt, system="You are an expert test engineer. Analyze user flows and extract precise test steps.")

    # Parse LLM response
    try:
        # Extract JSON from response
        import re
        json_match = re.search(r'\{.*\}', flow_analysis, re.DOTALL)
        if json_match:
            flow_data = json.loads(json_match.group())
        else:
            raise ValueError("No JSON found in response")
    except Exception as e:
        logger.error(f"Failed to parse flow analysis: {e}")
        logger.info("LLM Response:")
        print(flow_analysis)
        sys.exit(1)

    print()
    print("✅ Flow analyzed successfully!")
    print(f"   Steps identified: {len(flow_data.get('steps', []))}")
    print(f"   Fields to extract: {len(flow_data.get('fields_to_extract', []))}")
    print()

    # Step 2: Query with graph relationships (if available)
    if use_graph:
        logger.info(f"🔍 Hybrid query (Vector + Graph) for {args.module} fields...")
        module_fields = hybrid_system.query_fields_with_relationships(
            module_name=args.module,
            min_confidence=args.min_confidence
        )
        logger.info(f"📋 Found {len(module_fields)} fields with graph expansion")
    else:
        logger.info(f"🔍 Querying vector DB for {args.module} fields...")
        module_fields = vector_system.query_fields_for_module(
            module_name=args.module,
            min_confidence=args.min_confidence
        )
        logger.info(f"📋 Found {len(module_fields)} fields")

    all_fields = module_fields

    # Deduplicate fields by field name (fields may not have field_id)
    unique_fields = {f.get('field_name', f.get('field_id', str(i))): f for i, f in enumerate(all_fields)}.values()

    print(f"📊 Total unique fields found: {len(unique_fields)}")
    print()

    # Step 3: Generate comprehensive test scenarios
    logger.info("🎯 Generating test scenarios...")

    test_gen_prompt = f"""
Generate comprehensive Playwright test code for this flow:

Module: {args.module}
Flow: {flow_data.get('flow_name')}

User Flow Steps:
{json.dumps(flow_data.get('steps', []), indent=2)}

Available Fields (with selectors):
{json.dumps([{
    'name': f.get('field_name'),
    'type': f.get('field_type'),
    'selector': f.get('primary_selector', {}).get('selector'),
    'confidence': f.get('primary_selector', {}).get('confidence')
} for f in list(unique_fields)[:50]], indent=2)}

Generate complete Playwright test code that:
1. Follows each step in order
2. Uses the provided selectors
3. Includes all validations
4. Has proper waits and assertions
5. Handles all edge cases

Return ONLY the TypeScript test code, ready to run.
"""

    print("🤖 Generating test code with Claude...")
    test_code = llm.query(test_gen_prompt, system="You are an expert Playwright test engineer. Generate production-ready, comprehensive E2E tests.")

    # Step 4: Save outputs
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save flow analysis
    flow_file = output_dir / f"{args.module}_flow_analysis.json"
    with open(flow_file, 'w') as f:
        json.dump({
            'module': args.module,
            'user_flow': args.summary,
            'analysis': flow_data,
            'fields_found': len(unique_fields),
            'min_confidence': args.min_confidence
        }, f, indent=2)

    logger.info(f"💾 Flow analysis saved: {flow_file}")

    # Save test code
    test_file = output_dir / f"{args.module}_comprehensive.spec.ts"
    with open(test_file, 'w') as f:
        # Add header
        f.write(f"""/**
 * {args.module} - Comprehensive E2E Tests
 * Generated from detailed user flow
 *
 * User Flow:
 * {args.summary}
 *
 * Steps: {len(flow_data.get('steps', []))}
 * Fields: {len(unique_fields)}
 * Min Confidence: {args.min_confidence}
 */

""")
        f.write(test_code)

    logger.info(f"💾 Test code saved: {test_file}")

    # Save field details
    fields_file = output_dir / f"{args.module}_fields_detailed.json"
    with open(fields_file, 'w') as f:
        json.dump({
            'module': args.module,
            'total_fields': len(unique_fields),
            'fields': [
                {
                    'name': f.get('field_name'),
                    'type': f.get('field_type'),
                    'primary_selector': f.get('primary_selector'),
                    'fallback_selectors': f.get('fallback_selectors', []),
                    'component': f.get('component_name'),
                    'file': f.get('file_path', '').split('/')[-1] if f.get('file_path') else 'N/A'
                }
                for f in unique_fields
            ]
        }, f, indent=2)

    logger.info(f"💾 Field details saved: {fields_file}")

    print()
    print("="*80)
    print("✅ TEST GENERATION COMPLETE")
    print("="*80)
    print(f"Flow steps analyzed: {len(flow_data.get('steps', []))}")
    print(f"Fields found: {len(unique_fields)}")
    print(f"Validations: {len(flow_data.get('validations', []))}")
    print()
    print("Generated files:")
    print(f"  📄 {flow_file}")
    print(f"  📄 {test_file}")
    print(f"  📄 {fields_file}")
    print("="*80)
    print()
    print("🎯 Next steps:")
    print(f"  1. Review: {test_file}")
    print(f"  2. Run: npx playwright test {test_file}")
    print("="*80)


if __name__ == '__main__':
    main()
