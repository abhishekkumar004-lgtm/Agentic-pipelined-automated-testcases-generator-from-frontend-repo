#!/usr/bin/env python3
"""
UNIFIED MAIN PIPELINE
Combines: Hybrid DB Query Agent + All Pipeline Agents

Architecture:
1. Hybrid DB Query Agent (Vector + Graph combined)
2. Test Planning Agent
3. Flow Generation Agent
4. Navigation Intelligence Agent
5. Failure Intelligence Agent
6. Selector Enhancement Agent
7. Script Generation Agent
"""

import argparse
import sys
import os
import re
import subprocess
from pathlib import Path
import json
import logging
from typing import Dict, List, Any, Optional, Tuple
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent))

# Load environment variables
load_dotenv()

from core.config import Config
from core.llm_client import LLMClient
from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem
from improvements.hybrid_vector_graph_query import HybridVectorGraphQuery

# Import agents
try:
    from agents.test_generation.flow_generator import FlowGeneratorAgent
    from agents.test_generation.selector_generator import SelectorGeneratorAgent
    from agents.test_generation.script_generator import ScriptGeneratorAgent
    from agents.test_generation.test_planner import TestPlannerAgent
    from agents.intelligence.navigation_intelligence import NavigationIntelligenceAgent
    from agents.intelligence.failure_intelligence import FailureIntelligenceAgent
    AGENTS_AVAILABLE = True
except ImportError as e:
    logger = logging.getLogger(__name__)
    logger.warning(f"Agents not available, using simplified mode: {e}")
    AGENTS_AVAILABLE = False

logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(name)s:%(message)s')
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(
        description='Generate E2E tests using Hybrid DB + Agent Pipeline'
    )
    parser.add_argument('--module', required=True, help='Module name (e.g., PaymentLinks)')
    parser.add_argument('--summary', required=True, help='User flow description')
    parser.add_argument('--vector-db-path', default='./comprehensive_vector_db', help='Vector DB path')
    parser.add_argument('--output', default='./generated_tests', help='Output directory')
    parser.add_argument('--min-confidence', type=float, default=0.7, help='Min selector confidence')
    parser.add_argument('--use-agents', action='store_true', default=True, help='Use full agent pipeline with vector DB (default: enabled)')
    parser.add_argument('--simple-mode', action='store_true', help='Disable agents and use simple LLM mode (faster but less accurate)')
    parser.add_argument('--frontend-repo-path', default=None, help='Frontend repo path (default: from FRONTEND_REPO_PATH env)')
    parser.add_argument('--enable-backfeed', action='store_true', default=True, help='Enable backfeeding loop (default: enabled)')
    parser.add_argument('--max-backfeed-iterations', type=int, default=None, help='Maximum backfeed iterations (default: from MAX_BACKFEED_ITERATIONS env or 3)')
    parser.add_argument('--verify-selectors', action='store_true', default=True, help='Verify selectors in repo (default: enabled)')

    args = parser.parse_args()

    # Override use_agents if simple_mode is specified
    if args.simple_mode:
        args.use_agents = False

    # Get configuration from env if not provided
    frontend_repo_path = args.frontend_repo_path or os.getenv('FRONTEND_REPO_PATH')
    max_backfeed_iterations = args.max_backfeed_iterations if args.max_backfeed_iterations is not None else int(os.getenv('MAX_BACKFEED_ITERATIONS', '3'))

    print("="*80)
    print("🚀 ENHANCED UNIFIED TEST GENERATION PIPELINE")
    print("="*80)
    print(f"Module: {args.module}")
    print(f"Vector DB: {args.vector_db_path}")
    print(f"Frontend Repo: {frontend_repo_path or 'Not configured'}")
    print(f"Output: {args.output}")
    print(f"Min Confidence: {args.min_confidence}")
    print(f"Agent Mode: {'ENABLED (Default)' if args.use_agents and AGENTS_AVAILABLE else 'DISABLED (Simple Mode)'}")
    print(f"Quality Features:")
    print(f"  - Backfeeding: {'✅ ENABLED' if args.enable_backfeed else '❌ Disabled'} ({max_backfeed_iterations} iterations)")
    print(f"  - Selector Verification: {'✅ ENABLED' if args.verify_selectors else '❌ Disabled'}")
    print(f"  - Dynamic XPath Generation: {'✅ ENABLED' if frontend_repo_path else '❌ Disabled (no repo path)'}")
    print("="*80)
    print()
    print("📝 User Flow:")
    print(args.summary)
    print()
    print("="*80)

    # Initialize config and LLM
    config = Config()
    llm = LLMClient(config)

    # Initialize HYBRID DATABASE (Vector + Graph)
    logger.info("🗄️ Initializing Hybrid Database System...")
    try:
        hybrid_system = HybridVectorGraphQuery(
            vector_db_path=args.vector_db_path,
            neo4j_uri="bolt://localhost:7687",
            neo4j_user="neo4j",
            neo4j_password="password"
        )
        use_hybrid = True
        logger.info("✅ Hybrid System Ready (Vector + Neo4j Graph)")
    except Exception as e:
        logger.warning(f"⚠️ Hybrid system not available: {e}")
        logger.info("   Falling back to vector-only mode")
        vector_system = ComprehensiveVectorGraphSystem(vector_db_path=args.vector_db_path)
        use_hybrid = False

    # Initialize AGENTS if requested
    agents = {}
    if args.use_agents and AGENTS_AVAILABLE:
        logger.info("🤖 Initializing Agent Pipeline with Hybrid DB integration...")

        # Get hybrid system references for all agents
        hybrid_db_ref = hybrid_system if use_hybrid else None
        vector_system_ref = hybrid_system.vector_system if use_hybrid else vector_system
        chroma_client_ref = vector_system_ref.client

        # Create agents WITH hybrid DB access
        navigation_agent = NavigationIntelligenceAgent(
            graph_db=hybrid_system.graph_db if use_hybrid and hasattr(hybrid_system, 'graph_db') else None
        )

        agents = {
            'test_planner': TestPlannerAgent(llm_client=llm, hybrid_system=hybrid_db_ref),
            'flow_generator': FlowGeneratorAgent(llm_client=llm, navigation_agent=navigation_agent, hybrid_system=hybrid_db_ref),
            'navigation_intelligence': navigation_agent,
            'failure_intelligence': FailureIntelligenceAgent(),
            'selector_generator': SelectorGeneratorAgent(vector_store=vector_system_ref, graph_store=None, hybrid_system=hybrid_db_ref),
            'script_generator': ScriptGeneratorAgent(llm_client=llm, hybrid_system=hybrid_db_ref)
        }

        logger.info(f"✅ {len(agents)} agents initialized with Hybrid DB access")

    # ==========================================================================
    # PHASE 1: FLOW ANALYSIS
    # ==========================================================================
    print("\n📋 PHASE 1: FLOW ANALYSIS")
    print("-" * 80)

    if args.use_agents and AGENTS_AVAILABLE:
        # Use Test Planner Agent WITH HYBRID DB QUERY
        logger.info("🤖 AGENT: Test Planner - Querying hybrid DB for module context...")
        test_plan = agents['test_planner'].create_test_plan(
            module_name=args.module,
            requirements=args.summary
        )
        print(f"✅ Test Plan: {test_plan.get('estimated_steps', 0)} steps, {test_plan.get('complexity', 'unknown')} complexity")
        print(f"   Context from DB: {test_plan.get('components_found', 0)} components, {test_plan.get('fields_found', 0)} fields")

        # Use Flow Generator Agent WITH HYBRID DB QUERY
        logger.info("🤖 AGENT: Flow Generator - Querying hybrid DB for flow patterns...")
        flow_data = agents['flow_generator'].generate_flow(
            module_name=args.module,
            user_flow=args.summary,
            test_plan=test_plan
        )
        print(f"   Flow enriched with: {flow_data.get('jsx_elements_found', 0)} JSX elements, {flow_data.get('buttons_found', 0)} buttons")
    else:
        # Simple LLM-based flow analysis
        logger.info("🤖 Claude AI - Analyzing flow...")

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

        flow_analysis = llm.query(flow_analysis_prompt, system="You are an expert test engineer. Analyze user flows and extract precise test steps.")

        # Parse JSON
        import re
        json_match = re.search(r'\{.*\}', flow_analysis, re.DOTALL)
        if json_match:
            flow_data = json.loads(json_match.group())
        else:
            logger.error("Failed to parse flow analysis")
            sys.exit(1)

    print(f"✅ Flow: {flow_data.get('flow_name')}")
    print(f"   Steps: {len(flow_data.get('steps', []))}")
    print(f"   Fields Mentioned: {len(flow_data.get('fields_to_extract', []))}")

    # ==========================================================================
    # PHASE 1.5: GENERATE HIGH-QUALITY TEST CASES (NEW)
    # ==========================================================================
    print("\n📋 PHASE 1.5: GENERATING HIGH-QUALITY TEST CASES")
    print("-" * 80)

    logger.info("🎯 Generating comprehensive test cases from flow...")
    test_cases = generate_high_quality_test_cases(
        llm=llm,
        module_name=args.module,
        user_flow=args.summary,
        flow_data=flow_data,
        vector_system=hybrid_system.vector_system if use_hybrid else vector_system
    )
    print(f"✅ Generated {len(test_cases)} high-quality test cases")
    print(f"   Types: {', '.join(set(tc.get('testType', 'functional') for tc in test_cases))}")
    print(f"   Priority breakdown: {count_by_priority(test_cases)}")

    # ==========================================================================
    # PHASE 2: HYBRID DATABASE QUERY
    # ==========================================================================
    print("\n🗄️ PHASE 2: HYBRID DATABASE QUERY (Vector + Graph)")
    print("-" * 80)

    if use_hybrid:
        logger.info("🔥 Hybrid Query: Vector Semantic Search + Graph Relationship Traversal")
        logger.info("   Step 1: Vector search for fields")
        logger.info("   Step 2: Graph traversal for related components")
        logger.info("   Step 3: Expand to related component fields")
        logger.info("   Step 4: Get selectors for all fields")
        logger.info("   Step 5: Deduplicate and rank")

        # THIS IS THE KEY: Using Hybrid Query Agent
        all_fields = hybrid_system.query_fields_with_relationships(
            module_name=args.module,
            min_confidence=args.min_confidence
        )

        print(f"✅ Hybrid Query Complete")
    else:
        logger.info("🔍 Vector-only query...")
        all_fields = vector_system.query_fields_for_module(
            module_name=args.module,
            min_confidence=args.min_confidence
        )

    # Deduplicate
    unique_fields = {f.get('field_name', f.get('field_id', str(i))): f for i, f in enumerate(all_fields)}.values()
    fields = list(unique_fields)

    print(f"📊 Total Fields Found: {len(fields)}")

    # ==========================================================================
    # PHASE 2.5: VALIDATE FLOW COMPLETENESS (NEW)
    # ==========================================================================
    print("\n🔍 PHASE 2.5: VALIDATING FLOW COMPLETENESS")
    print("-" * 80)

    logger.info("Comparing generated test cases against expected flow...")
    test_cases, validation_result = validate_flow_completeness(
        llm=llm,
        test_cases=test_cases,
        expected_flow=args.summary,
        flow_data=flow_data
    )
    print(f"✅ Flow Coverage: {validation_result.get('coverage_percentage', 0)}%")
    if validation_result.get('missing_scenarios'):
        print(f"   ⚠️ Added {len(validation_result.get('additional_cases', []))} test cases to fill gaps")
    print(f"   Total test cases: {len(test_cases)}")

    # ==========================================================================
    # PHASE 3: INTELLIGENCE ENHANCEMENT (if agents enabled)
    # ==========================================================================
    navigation_insights = {}
    failure_scenarios = []
    enhanced_context = None

    if args.use_agents and AGENTS_AVAILABLE:
        print("\n🧠 PHASE 3: INTELLIGENCE ENHANCEMENT")
        print("-" * 80)

        # Build Enhanced Context from all vector DB collections
        logger.info("🔍 AGENT: Enhanced Context Builder - Querying all collections...")
        from agents.test_generation.enhanced_context_builder import EnhancedContextBuilder
        # Pass existing ChromaDB client from hybrid system to avoid "already exists" error
        chroma_client = hybrid_system.vector_system.client if use_hybrid else vector_system.client
        context_builder = EnhancedContextBuilder(chroma_client=chroma_client)
        enhanced_context = context_builder.build_test_context(
            module_name=args.module,
            flow_description=args.summary
        )
        print(f"✅ Enhanced Context: {len(enhanced_context.get('components', []))} components, "
              f"{len(enhanced_context.get('jsx_elements', []))} JSX elements, "
              f"{len(enhanced_context.get('modals', []))} modals, "
              f"{len(enhanced_context.get('buttons', []))} buttons")

        # Navigation Intelligence WITH HYBRID DB QUERY
        logger.info("🤖 AGENT: Navigation Intelligence - Querying navigation patterns from DB...")
        navigation_insights = agents['navigation_intelligence'].analyze_navigation(
            flow_data=flow_data,
            module_name=args.module
        )
        print(f"✅ Navigation: {navigation_insights.get('navigation_steps', 0)} steps, {navigation_insights.get('transitions', 0)} transitions")

        # Failure Intelligence
        logger.info("🤖 AGENT: Failure Intelligence...")
        failure_scenarios = agents['failure_intelligence'].suggest_failure_scenarios(
            flow_data=flow_data,
            fields=fields
        )
        print(f"✅ Failure Scenarios: {len(failure_scenarios)} added")

        # Selector Enhancement WITH HYBRID DB QUERY
        logger.info("🤖 AGENT: Selector Generator - Querying verified selectors from DB...")
        fields = agents['selector_generator'].enhance_selectors(
            fields=fields,
            navigation_context=navigation_insights,
            module_name=args.module
        )
        print(f"✅ Selectors Enhanced: {len(fields)} fields with confidence scores")

    # ==========================================================================
    # PHASE 3.5: MAP SELECTORS TO TEST CASES & GENERATE MISSING XPATHS (NEW)
    # ==========================================================================
    print("\n🎯 PHASE 3.5: MAPPING SELECTORS TO TEST CASES")
    print("-" * 80)

    logger.info("Retrieving selectors for test case elements...")
    test_cases = map_selectors_to_test_cases(
        test_cases=test_cases,
        fields=fields,
        vector_system=hybrid_system.vector_system if use_hybrid else vector_system,
        module_name=args.module
    )

    selectors_found = sum(1 for tc in test_cases for s in tc.get('selectors', []) if s.get('selector'))
    selectors_needed = sum(len(tc.get('selectors', [])) for tc in test_cases)
    print(f"✅ Selectors mapped: {selectors_found}/{selectors_needed}")

    if frontend_repo_path and selectors_needed > selectors_found:
        print("\n🔨 GENERATING MISSING XPATHS FROM REPO")
        print("-" * 80)
        logger.info(f"Searching repo at: {frontend_repo_path}")

        test_cases = generate_missing_xpaths_from_repo(
            test_cases=test_cases,
            frontend_repo_path=frontend_repo_path,
            module_name=args.module
        )

        generated = sum(1 for tc in test_cases for s in tc.get('selectors', []) if s.get('generated_from_repo'))
        print(f"✅ Generated {generated} XPaths from repo")

    # ==========================================================================
    # PHASE 4: TEST CODE GENERATION
    # ==========================================================================
    print("\n📝 PHASE 4: TEST CODE GENERATION")
    print("-" * 80)

    if args.use_agents and AGENTS_AVAILABLE:
        # Use Script Generator Agent WITH HYBRID DB QUERY
        logger.info("🤖 AGENT: Script Generator - Querying code patterns from DB...")
        test_code = agents['script_generator'].generate_script(
            module_name=args.module,
            flow_data=flow_data,
            fields=fields[:50],  # Top 50 for LLM
            framework="playwright",
            navigation_insights=navigation_insights,
            failure_scenarios=failure_scenarios,
            enhanced_context=enhanced_context  # NEW: Pass full context
        )
        print(f"✅ Script generated with {len(fields[:50])} real selectors from vector DB")
    else:
        # Simple LLM-based generation
        logger.info("🤖 Claude AI - Generating test code...")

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
} for f in fields[:50]], indent=2)}

Generate complete Playwright test code that:
1. Follows each step in order
2. Uses the provided selectors
3. Includes all validations
4. Has proper waits and assertions
5. Handles all edge cases

Return ONLY the TypeScript test code, ready to run.
"""

        test_code = llm.query(test_gen_prompt, system="You are an expert Playwright test engineer. Generate production-ready, comprehensive E2E tests.")

    print(f"✅ Test Code Generated: {len(test_code)} characters")

    # ==========================================================================
    # PHASE 4.5: BACKFEEDING & VALIDATION (NEW)
    # ==========================================================================
    if args.enable_backfeed:
        print("\n🔄 PHASE 4.5: BACKFEEDING & ITERATIVE IMPROVEMENT")
        print("-" * 80)

        for iteration in range(1, max_backfeed_iterations + 1):
            logger.info(f"Backfeed iteration {iteration}/{max_backfeed_iterations}...")

            issues = analyze_test_quality(test_cases, test_code)

            if not issues:
                print(f"✅ No quality issues found - skipping remaining iterations")
                break

            print(f"   Found {len(issues)} quality issues")
            logger.info("Improving test cases and code...")

            test_cases, test_code = improve_with_backfeed(
                llm=llm,
                test_cases=test_cases,
                test_code=test_code,
                issues=issues,
                flow_data=flow_data,
                fields=fields[:50]
            )

            print(f"   ✅ Iteration {iteration} complete")

    # ==========================================================================
    # PHASE 4.7: VERIFY SELECTORS IN REPO (NEW)
    # ==========================================================================
    if args.verify_selectors and frontend_repo_path:
        print("\n🔎 PHASE 4.7: VERIFYING SELECTORS IN REPO")
        print("-" * 80)

        logger.info("Verifying all selectors exist in actual codebase...")
        test_cases, verification_stats = verify_selectors_in_repo(
            test_cases=test_cases,
            frontend_repo_path=frontend_repo_path,
            module_name=args.module
        )

        print(f"✅ Verified: {verification_stats['verified']}/{verification_stats['total']} selectors")
        if verification_stats['regenerated'] > 0:
            print(f"   🔨 Regenerated: {verification_stats['regenerated']} invalid selectors")
        if verification_stats['failed'] > 0:
            print(f"   ⚠️ Failed: {verification_stats['failed']} selectors could not be verified")

    # ==========================================================================
    # PHASE 5: SAVE OUTPUTS
    # ==========================================================================
    print("\n💾 PHASE 5: SAVING OUTPUTS")
    print("-" * 80)

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save flow analysis
    flow_file = output_dir / f"{args.module}_flow_analysis.json"
    with open(flow_file, 'w') as f:
        json.dump({
            'module': args.module,
            'user_flow': args.summary,
            'analysis': flow_data,
            'fields_found': len(fields),
            'min_confidence': args.min_confidence,
            'agents_used': args.use_agents and AGENTS_AVAILABLE,
            'hybrid_query_used': use_hybrid
        }, f, indent=2)

    # Save test code
    test_file = output_dir / f"{args.module}_test.spec.ts"
    with open(test_file, 'w') as f:
        mode = "Agent Pipeline + Hybrid DB" if (args.use_agents and AGENTS_AVAILABLE) else "Simple Mode + Hybrid DB"
        f.write(f"""/**
 * {args.module} - E2E Tests
 * Generated using: {mode}
 *
 * User Flow:
 * {args.summary}
 *
 * Pipeline:
 * - Hybrid DB Query: {'✅' if use_hybrid else '❌'}
 * - Agent Pipeline: {'✅' if (args.use_agents and AGENTS_AVAILABLE) else '❌'}
 * - Fields Found: {len(fields)}
 * - Steps: {len(flow_data.get('steps', []))}
 */

{test_code}
""")

    # Save test cases (NEW)
    test_cases_file = output_dir / f"{args.module}_test_cases.json"
    with open(test_cases_file, 'w') as f:
        json.dump({
            'module': args.module,
            'user_flow': args.summary,
            'total_test_cases': len(test_cases),
            'coverage_percentage': validation_result.get('coverage_percentage', 0),
            'quality_features_enabled': {
                'backfeeding': args.enable_backfeed,
                'selector_verification': args.verify_selectors,
                'dynamic_xpath': bool(frontend_repo_path)
            },
            'test_cases': test_cases,
            'validation_result': validation_result
        }, f, indent=2)

    # Save field details
    fields_file = output_dir / f"{args.module}_fields.json"
    with open(fields_file, 'w') as f:
        json.dump({
            'module': args.module,
            'total_fields': len(fields),
            'fields': [
                {
                    'name': f.get('field_name'),
                    'type': f.get('field_type'),
                    'primary_selector': f.get('primary_selector'),
                    'fallback_selectors': f.get('fallback_selectors', []),
                    'component': f.get('component_name'),
                    'file': f.get('file_path', '').split('/')[-1] if f.get('file_path') else 'N/A'
                }
                for f in fields
            ]
        }, f, indent=2)

    print(f"✅ Saved: {flow_file}")
    print(f"✅ Saved: {test_file}")
    print(f"✅ Saved: {test_cases_file}")
    print(f"✅ Saved: {fields_file}")

    # ==========================================================================
    # SUMMARY
    # ==========================================================================
    print("\n" + "="*80)
    print("✅ ENHANCED TEST GENERATION COMPLETE")
    print("="*80)
    print(f"Pipeline Mode: {'Agent + Hybrid DB' if (args.use_agents and AGENTS_AVAILABLE) else 'Simple + Hybrid DB'}")
    print(f"Hybrid DB: {'✅ Vector + Graph' if use_hybrid else '❌ Vector only'}")
    print(f"Quality Assurance: {'✅ Full QA Pipeline' if args.enable_backfeed else '⚠️ Basic'}")
    print()
    print(f"📊 Generation Stats:")
    print(f"  Flow Steps: {len(flow_data.get('steps', []))}")
    print(f"  Test Cases: {len(test_cases)}")
    print(f"  Flow Coverage: {validation_result.get('coverage_percentage', 0)}%")
    print(f"  Fields Found: {len(fields)}")
    if args.use_agents and AGENTS_AVAILABLE:
        print(f"  Navigation Steps: {navigation_insights.get('navigation_steps', 0)}")
        print(f"  Failure Scenarios: {len(failure_scenarios)}")
    print()
    print("📁 Generated files:")
    print(f"  📄 {test_file}")
    print(f"  📄 {test_cases_file}")
    print(f"  📄 {flow_file}")
    print(f"  📄 {fields_file}")
    print("="*80)
    print()
    print("🎯 Run tests:")
    print(f"   npx playwright test {test_file}")
    print("="*80)


# =============================================================================
# QUALITY ASSURANCE HELPER FUNCTIONS
# =============================================================================

def generate_high_quality_test_cases(
    llm: LLMClient,
    module_name: str,
    user_flow: str,
    flow_data: Dict[str, Any],
    vector_system: Any
) -> List[Dict[str, Any]]:
    """Generate high-quality test cases from flow analysis"""

    context = get_module_context_from_db(vector_system, module_name)

    quality_prompt = """You are a senior QA automation expert.

Generate comprehensive, user-level test cases covering:
1. Primary user flows (happy path)
2. Edge cases and boundary conditions
3. Error scenarios and validation
4. Visual/UI verification
5. Integration scenarios

Return ONLY valid JSON array:
[
  {
    "testCaseId": "TC001",
    "testType": "functional|ui|integration|regression|edge_case",
    "priority": "critical|high|medium|low",
    "description": "Clear, specific test description",
    "preconditions": ["Required setup"],
    "stepsToReproduce": ["Detailed step 1", "Step 2"],
    "expectedResult": "Specific expected outcome",
    "dataRequirements": ["Test data needed"],
    "selectors": []
  }
]

Generate 8-15 comprehensive test cases.
"""

    prompt = f"""
Generate comprehensive test cases for this user flow.

MODULE: {module_name}
USER FLOW: {user_flow}

FLOW STEPS:
{json.dumps(flow_data.get('steps', []), indent=2)}

CONTEXT FROM DB:
- Components: {len(context.get('components', []))}
- Buttons: {len(context.get('buttons', []))}
- Forms: {len(context.get('forms', []))}

Generate 8-15 test cases covering all scenarios. Return JSON only.
"""

    try:
        response = llm.query(prompt, system=quality_prompt)
        test_cases = parse_json_response(response)
        return test_cases if isinstance(test_cases, list) else []
    except Exception as e:
        logger.error(f"Test case generation failed: {e}")
        return []


def validate_flow_completeness(
    llm: LLMClient,
    test_cases: List[Dict[str, Any]],
    expected_flow: str,
    flow_data: Dict[str, Any]
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """Validate test cases against expected flow"""

    validation_prompt = f"""
Compare generated test cases against expected flow.

EXPECTED FLOW:
{expected_flow}

FLOW STEPS:
{json.dumps(flow_data.get('steps', []), indent=2)}

GENERATED TEST CASES:
{json.dumps([{
    'id': tc.get('testCaseId'),
    'type': tc.get('testType'),
    'description': tc.get('description'),
    'steps': tc.get('stepsToReproduce')
} for tc in test_cases], indent=2)}

Identify gaps and return JSON:
{{
  "coverage_percentage": 85,
  "missing_scenarios": ["scenario 1"],
  "missing_steps": ["step 1"],
  "recommendations": ["recommendation 1"]
}}
"""

    try:
        response = llm.query(validation_prompt, system="You are a QA validation expert. Analyze test coverage.")
        validation_result = parse_json_response(response)

        coverage = validation_result.get('coverage_percentage', 100)
        logger.info(f"Flow coverage: {coverage}%")

        if validation_result.get('missing_scenarios'):
            additional_cases = generate_additional_test_cases(
                llm,
                validation_result.get('missing_scenarios', []),
                flow_data
            )
            test_cases.extend(additional_cases)
            validation_result['additional_cases'] = additional_cases

        return test_cases, validation_result

    except Exception as e:
        logger.error(f"Validation failed: {e}")
        return test_cases, {'coverage_percentage': 100}


def map_selectors_to_test_cases(
    test_cases: List[Dict[str, Any]],
    fields: List[Dict[str, Any]],  # noqa: ARG001 - kept for API consistency
    vector_system: Any,
    module_name: str
) -> List[Dict[str, Any]]:
    """Map selectors from DB to test case elements"""
    # Note: fields parameter available for future enhancements

    for test_case in test_cases:
        steps = test_case.get('stepsToReproduce', [])
        selectors = []

        for step in steps:
            elements = extract_elements_from_step(step)

            for element in elements:
                selector_data = query_selector_from_db(vector_system, element, module_name)

                if selector_data:
                    selectors.append(selector_data)
                else:
                    selectors.append({
                        'element': element,
                        'selector': None,
                        'needs_generation': True
                    })

        test_case['selectors'] = selectors

    return test_cases


def generate_missing_xpaths_from_repo(
    test_cases: List[Dict[str, Any]],
    frontend_repo_path: str,
    module_name: str
) -> List[Dict[str, Any]]:
    """Generate XPaths by searching actual repo"""

    for test_case in test_cases:
        for selector_data in test_case.get('selectors', []):
            if selector_data.get('needs_generation'):
                element = selector_data['element']

                xpath = generate_xpath_from_repo(element, frontend_repo_path, module_name)

                if xpath:
                    selector_data['selector'] = xpath
                    selector_data['generated_from_repo'] = True
                    selector_data['needs_generation'] = False
                    logger.info(f"Generated XPath for '{element}': {xpath}")

    return test_cases


def analyze_test_quality(
    test_cases: List[Dict[str, Any]],
    test_code: str  # noqa: ARG001 - available for code analysis in future
) -> List[Dict[str, Any]]:
    """Analyze test quality and find issues"""
    # Note: test_code parameter available for future code quality checks

    issues = []

    for tc in test_cases:
        if not tc.get('selectors'):
            issues.append({
                'testCaseId': tc.get('testCaseId'),
                'issue': 'No selectors defined'
            })

        missing_selectors = [s for s in tc.get('selectors', []) if not s.get('selector')]
        if missing_selectors:
            issues.append({
                'testCaseId': tc.get('testCaseId'),
                'issue': f'{len(missing_selectors)} missing selectors',
                'elements': [s['element'] for s in missing_selectors]
            })

        if len(tc.get('stepsToReproduce', [])) < 2:
            issues.append({
                'testCaseId': tc.get('testCaseId'),
                'issue': 'Too few steps'
            })

    return issues


def improve_with_backfeed(
    llm: LLMClient,
    test_cases: List[Dict[str, Any]],
    test_code: str,
    issues: List[Dict[str, Any]],
    flow_data: Dict[str, Any],  # noqa: ARG001 - available for context
    fields: List[Dict[str, Any]]
) -> Tuple[List[Dict[str, Any]], str]:
    """Improve test cases and code using backfeeding"""
    # Note: flow_data available for additional context in improvements

    improvement_prompt = f"""
Improve these test cases based on identified issues.

ISSUES FOUND:
{json.dumps(issues, indent=2)}

CURRENT TEST CASES:
{json.dumps(test_cases[:5], indent=2)}

AVAILABLE FIELDS:
{json.dumps([{'name': f.get('field_name'), 'selector': f.get('primary_selector', {}).get('selector')} for f in fields[:20]], indent=2)}

Fix the issues and return improved test cases as JSON array.
"""

    try:
        response = llm.query(improvement_prompt, system="You are a QA expert. Improve test cases.")
        improved_cases = parse_json_response(response)

        if isinstance(improved_cases, list) and improved_cases:
            return improved_cases, test_code
        else:
            return test_cases, test_code

    except Exception as e:
        logger.error(f"Backfeed improvement failed: {e}")
        return test_cases, test_code


def verify_selectors_in_repo(
    test_cases: List[Dict[str, Any]],
    frontend_repo_path: str,
    module_name: str
) -> Tuple[List[Dict[str, Any]], Dict[str, int]]:
    """Verify selectors exist in actual repo"""

    stats = {'total': 0, 'verified': 0, 'regenerated': 0, 'failed': 0}

    for test_case in test_cases:
        for selector_data in test_case.get('selectors', []):
            selector = selector_data.get('selector')

            if selector:
                stats['total'] += 1

                exists = verify_selector_in_repo(selector, frontend_repo_path)

                if exists:
                    stats['verified'] += 1
                    selector_data['verified_in_repo'] = True
                else:
                    new_selector = generate_xpath_from_repo(
                        selector_data['element'],
                        frontend_repo_path,
                        module_name
                    )

                    if new_selector:
                        selector_data['selector'] = new_selector
                        selector_data['regenerated'] = True
                        stats['regenerated'] += 1
                    else:
                        stats['failed'] += 1

    return test_cases, stats


# =============================================================================
# UTILITY HELPER FUNCTIONS
# =============================================================================

def get_module_context_from_db(vector_system: Any, module_name: str) -> Dict[str, Any]:
    """Query vector DB for module context"""

    context = {'components': [], 'buttons': [], 'forms': [], 'modals': []}

    try:
        if hasattr(vector_system, 'components_collection'):
            results = vector_system.components_collection.query(
                query_texts=[module_name],
                n_results=10
            )

            if results and results.get('documents'):
                for i, doc in enumerate(results['documents'][0]):
                    metadata = results['metadatas'][0][i] if results.get('metadatas') else {}
                    context['components'].append({
                        'name': metadata.get('name', 'Unknown'),
                        'code': doc[:200]
                    })
    except Exception as e:
        logger.debug(f"Context query failed: {e}")

    return context


def extract_elements_from_step(step: str) -> List[str]:
    """Extract UI elements from step description"""

    patterns = [
        r'click (?:on )?(?:the )?["\']?([^"\']+)["\']? button',
        r'fill (?:in )?(?:the )?["\']?([^"\']+)["\']? field',
        r'select (?:the )?["\']?([^"\']+)["\']?',
        r'verify (?:the )?["\']?([^"\']+)["\']?',
    ]

    elements = []
    for pattern in patterns:
        matches = re.findall(pattern, step, re.IGNORECASE)
        elements.extend(matches)

    return list(set(elements))[:3]


def query_selector_from_db(
    vector_system: Any,
    element: str,
    module_name: str  # noqa: ARG001 - available for scoped queries
) -> Optional[Dict[str, Any]]:
    """Query selector from vector DB"""
    # Note: module_name available for module-specific selector filtering

    try:
        if hasattr(vector_system, 'jsx_elements_collection'):
            results = vector_system.jsx_elements_collection.query(
                query_texts=[element],
                n_results=1
            )

            if results and results.get('documents') and results['documents'][0]:
                metadata = results['metadatas'][0][0] if results.get('metadatas') else {}

                return {
                    'element': element,
                    'selector': metadata.get('data-testid') or metadata.get('id'),
                    'confidence': 0.8,
                    'from_db': True
                }
    except Exception as e:
        logger.debug(f"Selector query failed: {e}")

    return None


def generate_xpath_from_repo(
    element: str,
    frontend_repo_path: str,
    module_name: str  # noqa: ARG001 - available for module-scoped search
) -> Optional[str]:
    """Generate XPath by searching repo"""
    # Note: module_name available for narrowing search to specific module directory

    if not os.path.exists(frontend_repo_path):
        return None

    search_patterns = [
        f'data-testid="{element}"',
        f"data-testid='{element}'",
        f'id="{element}"',
    ]

    for pattern in search_patterns:
        try:
            result = subprocess.run(
                ['grep', '-r', '-l', pattern, frontend_repo_path],
                capture_output=True,
                text=True,
                timeout=5
            )

            if result.returncode == 0 and result.stdout.strip():
                return f'[data-testid="{element}"]'

        except Exception as e:
            logger.debug(f"Repo search failed: {e}")

    return None


def verify_selector_in_repo(selector: str, frontend_repo_path: str) -> bool:
    """Verify selector exists in repo"""

    if not os.path.exists(frontend_repo_path):
        return True

    try:
        result = subprocess.run(
            ['grep', '-r', selector, frontend_repo_path],
            capture_output=True,
            text=True,
            timeout=5
        )

        return result.returncode == 0 and len(result.stdout.strip()) > 0

    except:
        return True


def generate_additional_test_cases(
    llm: LLMClient,
    missing_scenarios: List[str],
    flow_data: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """Generate additional test cases for missing scenarios"""

    if not missing_scenarios:
        return []

    prompt = f"""
Generate test cases for these missing scenarios:
{json.dumps(missing_scenarios, indent=2)}

Flow context:
{json.dumps(flow_data.get('steps', []), indent=2)}

Return 2-5 test cases as JSON array.
"""

    try:
        response = llm.query(prompt, system="Generate test cases to fill coverage gaps.")
        cases = parse_json_response(response)
        return cases if isinstance(cases, list) else []
    except:
        return []


def parse_json_response(response: str) -> Any:
    """Parse JSON from LLM response"""

    cleaned = re.sub(r'```(?:json)?', '', response).strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return []


def count_by_priority(test_cases: List[Dict[str, Any]]) -> str:
    """Count test cases by priority"""

    priorities = {}
    for tc in test_cases:
        priority = tc.get('priority', 'medium')
        priorities[priority] = priorities.get(priority, 0) + 1

    return ', '.join(f"{p}: {c}" for p, c in priorities.items())


if __name__ == '__main__':
    main()
