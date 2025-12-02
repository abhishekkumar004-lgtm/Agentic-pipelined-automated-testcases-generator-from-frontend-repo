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
from pathlib import Path
import json
import logging
from typing import Dict, List, Any

sys.path.insert(0, str(Path(__file__).parent))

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

    args = parser.parse_args()

    # Override use_agents if simple_mode is specified
    if args.simple_mode:
        args.use_agents = False

    print("="*80)
    print("🚀 UNIFIED TEST GENERATION PIPELINE")
    print("="*80)
    print(f"Module: {args.module}")
    print(f"Vector DB: {args.vector_db_path}")
    print(f"Output: {args.output}")
    print(f"Min Confidence: {args.min_confidence}")
    print(f"Agent Mode: {'ENABLED (Default)' if args.use_agents and AGENTS_AVAILABLE else 'DISABLED (Simple Mode)'}")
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
    print(f"✅ Saved: {fields_file}")

    # ==========================================================================
    # SUMMARY
    # ==========================================================================
    print("\n" + "="*80)
    print("✅ TEST GENERATION COMPLETE")
    print("="*80)
    print(f"Pipeline Mode: {'Agent + Hybrid DB' if (args.use_agents and AGENTS_AVAILABLE) else 'Simple + Hybrid DB'}")
    print(f"Hybrid DB: {'✅ Vector + Graph' if use_hybrid else '❌ Vector only'}")
    print(f"Flow Steps: {len(flow_data.get('steps', []))}")
    print(f"Fields Found: {len(fields)}")
    if args.use_agents and AGENTS_AVAILABLE:
        print(f"Navigation Steps: {navigation_insights.get('navigation_steps', 0)}")
        print(f"Failure Scenarios: {len(failure_scenarios)}")
    print()
    print("Generated files:")
    print(f"  📄 {test_file}")
    print(f"  📄 {flow_file}")
    print(f"  📄 {fields_file}")
    print("="*80)
    print()
    print("🎯 Run tests:")
    print(f"   npx playwright test {test_file}")
    print("="*80)


if __name__ == '__main__':
    main()
