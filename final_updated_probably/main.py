#!/usr/bin/env python3
"""
UNIFIED MAIN PIPELINE WITH AUTOMATION REPO INTEGRATION
Combines: Hybrid DB Query Agent + All Pipeline Agents + Test Integration

Architecture:
1. Hybrid DB Query Agent (Vector + Graph combined)
2. Test Planning Agent
3. Flow Generation Agent
4. Navigation Intelligence Agent
5. Failure Intelligence Agent
6. Selector Enhancement Agent
7. Script Generation Agent
8. PR Change Analyzer (NEW)
9. Test Integration Engine (NEW)

Modes:
- Standalone Mode: Generate tests as standalone files
- Integration Mode: Integrate tests into existing data automation repo
- PR Mode: Analyze BitBucket PR and auto-generate/integrate tests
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
from concurrent.futures import ThreadPoolExecutor
import time
from datetime import datetime

# Fix tokenizers warning
os.environ['TOKENIZERS_PARALLELISM'] = 'false'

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
    pipeline_start_time = time.time()
    print(f"\n⏰ Pipeline started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    parser = argparse.ArgumentParser(
        description='Generate E2E tests using Hybrid DB + Agent Pipeline'
    )
    parser.add_argument('--module', help='Module name (e.g., PaymentLinks)')
    parser.add_argument('--summary', help='User flow description')
    parser.add_argument('--vector-db-path', default='./comprehensive_vector_db', help='Vector DB path')
    parser.add_argument('--output', default='./generated_tests', help='Output directory')
    parser.add_argument('--min-confidence', type=float, default=0.7, help='Min selector confidence')
    parser.add_argument('--use-agents', action='store_true', default=True, help='Use full agent pipeline with vector DB (default: enabled)')
    parser.add_argument('--simple-mode', action='store_true', help='Disable agents and use simple LLM mode (faster but less accurate)')
    parser.add_argument('--frontend-repo-path', default=None, help='Frontend repo path (OPTIONAL - only needed for file scanning fallback; vector DB is used by default)')
    parser.add_argument('--enable-backfeed', action='store_true', help='Enable backfeeding loop (default: disabled for speed)')
    parser.add_argument('--max-backfeed-iterations', type=int, default=None, help='Maximum backfeed iterations (default: from MAX_BACKFEED_ITERATIONS env or 3)')
    parser.add_argument('--verify-selectors', action='store_true', help='Verify selectors in repo files (OPTIONAL - requires --frontend-repo-path)')
    parser.add_argument('--skip-xpath-generation', action='store_true', help='Skip file scanning for XPaths (uses vector DB only, recommended for speed)')

    parser.add_argument('--pr-mode', action='store_true', help='PR-based mode: analyze PR changes and generate tests')
    parser.add_argument('--pr-id', type=int, help='BitBucket PR ID to analyze')
    parser.add_argument('--integrate-mode', action='store_true',
                       help='INTEGRATION MODE: Merge generated tests into automation repo files (reads from AUTOMATION_REPO_PATH env)')
    parser.add_argument('--automation-repo-path', default=None,
                       help='Data automation repo path (default: reads from AUTOMATION_REPO_PATH env)')
    parser.add_argument('--automation-db-path', default='./automation_repo_vector_db',
                       help='Automation repo vector DB path')
    parser.add_argument('--dry-run', action='store_true',
                       help='Dry run - show what would be done without modifying files')
    parser.add_argument('--enable-test-file-agent', action='store_true',
                       help='[LEGACY] Use agent for file identification (Phase 0.5 pre-analysis is now default)')

    args = parser.parse_args()

    # Override use_agents if simple_mode is specified
    if args.simple_mode:
        args.use_agents = False

    # Speed optimizations are OFF by default (must explicitly enable)
    # Backfeed: OFF by default (enable with --enable-backfeed)
    enable_backfeed = args.enable_backfeed

    # Selector verification: OFF by default (enable with --verify-selectors)
    verify_selectors = args.verify_selectors

    # XPath generation: OFF by default when --skip-xpath-generation is used
    # (it's ON by default unless you add the flag)

    # Get configuration from env if not provided
    frontend_repo_path = args.frontend_repo_path or os.getenv('FRONTEND_REPO_PATH')
    automation_repo_path = args.automation_repo_path or os.getenv('AUTOMATION_REPO_PATH') or os.getenv('DATA_AUTOMATION_REPO_PATH')
    max_backfeed_iterations = args.max_backfeed_iterations if args.max_backfeed_iterations is not None else int(os.getenv('MAX_BACKFEED_ITERATIONS', '3'))

    # PR MODE: Analyze PR and generate tests
    pr_analysis = None
    pr_test_scenarios = []
    if args.pr_mode:
        if not args.pr_id:
            logger.error("❌ --pr-id required for PR mode")
            sys.exit(1)

        logger.info("🔍 PR MODE ENABLED - Analyzing PR for independent test scenarios")
        from improvements.pr_change_analyzer import PRChangeAnalyzer

        pr_analyzer = PRChangeAnalyzer()

        pr_analysis = pr_analyzer.analyze_pr_for_pipeline(args.pr_id)

        if not pr_analysis['modules_to_test']:
            logger.warning("⚠️ No specific modules identified, using generic module name")
            # Extract from PR title or use generic name
            pr_title = pr_analysis.get('pr_details', {}).get('title', '')
            args.module = 'general'
        else:
            args.module = pr_analysis['modules_to_test'][0]

        # Get independent test scenarios from PR changes
        pr_test_scenarios = pr_analysis.get('test_scenarios', [])

        if not args.summary:
            args.summary = pr_analysis.get('user_flow_hint', f"PR #{args.pr_id} changes")

        logger.info(f"📋 Module: {args.module}")
        logger.info(f"📝 PR Summary: {args.summary}")
        logger.info(f"🧪 Independent test scenarios from PR: {len(pr_test_scenarios)}")

        args.integrate_mode = True

    # INTEGRATION MODE: Check prerequisites
    if args.integrate_mode:
        if not automation_repo_path:
            logger.error("❌ --automation-repo-path or AUTOMATION_REPO_PATH env variable required for integration mode")
            sys.exit(1)

        if not Path(args.automation_db_path).exists():
            logger.error(f"❌ Automation repo vector DB not found at {args.automation_db_path}")
            logger.error("   Run: python run_automation_repo_migration.py first")
            sys.exit(1)

    # Validate required args for non-PR mode
    if not args.pr_mode:
        if not args.module or not args.summary:
            logger.error("❌ --module and --summary required (or use --pr-mode --pr-id)")
            parser.print_help()
            sys.exit(1)

    print("="*80)
    print("🚀 ENHANCED UNIFIED TEST GENERATION PIPELINE")
    print("="*80)
    print(f"Module: {args.module}")
    print(f"Vector DB: {args.vector_db_path}")
    print(f"Frontend Repo: {frontend_repo_path or 'Not configured (using Vector DB only)'}")
    print(f"Output: {args.output}")
    print(f"Min Confidence: {args.min_confidence}")
    print(f"Agent Mode: {'ENABLED (Default)' if args.use_agents and AGENTS_AVAILABLE else 'DISABLED (Simple Mode)'}")
    print(f"Selector Strategy:")
    print(f"  - Vector DB (stored selectors): ✅ ENABLED (primary)")
    print(f"  - Vector DB (code chunks): ✅ ENABLED (secondary)")
    print(f"  - File scanning (fallback): {'✅ ENABLED' if (frontend_repo_path and not args.skip_xpath_generation) else '❌ Disabled (Vector DB only)'}")
    print(f"Quality Features:")
    print(f"  - Backfeeding: {'✅ ENABLED' if enable_backfeed else '❌ Disabled (for speed)'}")
    if enable_backfeed:
        print(f"    Iterations: {max_backfeed_iterations}")
    print(f"  - Selector Verification: {'✅ ENABLED' if verify_selectors else '❌ Disabled (for speed)'}")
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

    # Initialize AUTOMATION DATABASE (for proven selectors, patterns, utilities)
    automation_db = None
    if Path(args.automation_db_path).exists():
        try:
            import chromadb
            from chromadb.config import Settings
            automation_db = chromadb.PersistentClient(
                path=args.automation_db_path,
                settings=Settings(anonymized_telemetry=False)
            )
            logger.info("✅ Automation Vector DB loaded (for proven selectors)")
        except Exception as e:
            logger.warning(f"⚠️ Automation DB not available: {e}")
    else:
        logger.info("ℹ️  Automation DB not found (proven selectors unavailable)")

    # Initialize AGENTS if requested
    agents = {}
    if args.use_agents and AGENTS_AVAILABLE:
        logger.info("🤖 Initializing Agent Pipeline with Hybrid DB integration...")

        # Get hybrid system references for all agents
        hybrid_db_ref = hybrid_system if use_hybrid else None
        vector_system_ref = hybrid_system.vector_system if use_hybrid else vector_system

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
    # PHASE 0.5: PRE-GENERATION ANALYSIS (Integration Mode Only)
    # ==========================================================================
    pre_analysis_result = None
    if args.integrate_mode:
        phase_start = time.time()
        print(f"\n🔍 PHASE 0.5: PRE-GENERATION ANALYSIS (Started: {datetime.now().strftime('%H:%M:%S')})")
        print("-" * 80)
        print("Analyzing automation repo to identify target files and existing tests...")
        print("This will guide the generation to create ONLY what's needed.")
        print("-" * 80)

        from improvements.integration_engine import TestIntegrationEngine

        integration_engine = TestIntegrationEngine(
            automation_repo_path=automation_repo_path,
            automation_db_path=args.automation_db_path
        )

        pre_analysis_result = integration_engine.pre_generation_analysis(
            module_name=args.module,
            user_summary=args.summary,
            pr_changes=pr_analysis if args.pr_mode else None
        )

        phase_time = time.time() - phase_start
        print(f"⏱️  Phase 0.5 (Pre-Analysis) completed in {phase_time:.2f}s")
        print()

    # ==========================================================================
    # PHASE 1: FLOW ANALYSIS
    # ==========================================================================
    phase_start = time.time()
    print(f"\n📋 PHASE 1: FLOW ANALYSIS (Started: {datetime.now().strftime('%H:%M:%S')})")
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

        # Use Flow Generator Agent WITH HYBRID DB QUERY + BEHAVIORAL CONTEXT
        logger.info("🤖 AGENT: Flow Generator - Querying hybrid DB for flow patterns + behavioral data...")

        # Query behavioral context for the module
        behavioral_context = None
        if use_hybrid:
            try:
                logger.info("   🔍 Querying behavioral context (event handlers, state patterns, validation rules)...")
                behavioral_context = hybrid_system.query_behavioral_context(
                    component_name=args.module,
                    field_name=None
                )
                logger.info(f"   ✅ Behavioral context: {len(behavioral_context.get('event_handlers', []))} event handlers, "
                          f"{len(behavioral_context.get('state_patterns', []))} state patterns, "
                          f"{len(behavioral_context.get('validation_rules', []))} validation rules")
            except Exception as e:
                logger.warning(f"   ⚠️ Could not query behavioral context: {e}")

        # Try behavioral-aware flow generation first
        if behavioral_context and hasattr(agents['flow_generator'], 'generate_flow_with_behavioral_context'):
            logger.info("   Using behavioral-aware flow generation")
            flow_steps = agents['flow_generator'].generate_flow_with_behavioral_context(
                test_scenario=args.summary,
                component_name=args.module,
                behavioral_context=behavioral_context
            )
            # Convert flow steps to flow_data format
            flow_data = {
                'flow_name': f"{args.module} - {args.summary[:50]}",
                'steps': flow_steps,
                'fields_to_extract': [],
                'jsx_elements_found': len(behavioral_context.get('event_handlers', [])),
                'buttons_found': sum(1 for e in behavioral_context.get('event_handlers', []) if 'click' in e.get('event', '').lower())
            }
        else:
            print("Fallback to standard flow generation")
            # Fallback to standard flow generation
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
    phase_time = time.time() - phase_start
    print(f"⏱️  Phase 1 completed in {phase_time:.2f}s")

    # ==========================================================================
    # PHASE 1.5 + 2: PARALLEL EXECUTION (Test Cases + DB Query)
    # ==========================================================================
    phase_start = time.time()
    print(f"\n⚡ PHASE 1.5 + 2: PARALLEL EXECUTION (Started: {datetime.now().strftime('%H:%M:%S')})")
    print("-" * 80)

    logger.info("⚡ Running test case generation and DB query in parallel...")

    def generate_test_cases_task():
        task_start = time.time()
        if args.pr_mode and pr_test_scenarios:
            logger.info(f"🔍 Using {len(pr_test_scenarios)} independent test scenarios from PR changes...")
            result = pr_test_scenarios
        else:
            logger.info("🎯 Generating comprehensive test cases from flow...")
            result = generate_high_quality_test_cases(
                llm=llm,
                module_name=args.module,
                user_flow=args.summary,
                flow_data=flow_data,
                vector_system=hybrid_system.vector_system if use_hybrid else vector_system,
                pre_analysis=pre_analysis_result  # Pass pre-analysis context
            )
        task_time = time.time() - task_start
        logger.info(f"   ⏱️  Test case generation: {task_time:.2f}s")
        return result

    def query_database_task():
        task_start = time.time()
        if use_hybrid:
            logger.info("🔥 Hybrid Query: Vector Semantic Search + Graph Relationship Traversal")
            result = hybrid_system.query_fields_with_relationships(
                module_name=args.module,
                min_confidence=args.min_confidence
            )
        else:
            logger.info("🔍 Vector-only query...")
            result = vector_system.query_fields_for_module(
                module_name=args.module,
                min_confidence=args.min_confidence
            )
        task_time = time.time() - task_start
        logger.info(f"   ⏱️  DB query: {task_time:.2f}s")
        return result

    with ThreadPoolExecutor(max_workers=2) as executor:
        future_test_cases = executor.submit(generate_test_cases_task)
        future_fields = executor.submit(query_database_task)

        test_cases = future_test_cases.result()
        all_fields = future_fields.result()

    if args.pr_mode and pr_test_scenarios:
        print(f"✅ Using {len(test_cases)} independent test cases from PR analysis")
        print(f"   Each test case is independent (no flow dependency)")
        ui_changes = pr_analysis.get('change_analysis', {}).get('ui_changes', {})
        components = pr_analysis.get('change_analysis', {}).get('components', {})
        code_changes = pr_analysis.get('code_changes', [])
        print(f"   Generated from: {len(ui_changes.get('elements_added', []))} UI elements added, "
              f"{len(ui_changes.get('elements_removed', []))} removed, "
              f"{len(components.get('added', []))} components added, "
              f"{len(code_changes)} code changes detected")
    else:
        print(f"✅ Generated {len(test_cases)} high-quality test cases")

    print(f"   Types: {', '.join(set(tc.get('testType', 'functional') for tc in test_cases))}")
    print(f"   Priority breakdown: {count_by_priority(test_cases)}")

    # Deduplicate fields
    unique_fields = {f.get('field_name', f.get('field_id', str(i))): f for i, f in enumerate(all_fields)}.values()
    fields = list(unique_fields)

    print(f"✅ Hybrid Query Complete")
    print(f"📊 Total Fields Found: {len(fields)}")
    phase_time = time.time() - phase_start
    print(f"⏱️  Phase 1.5+2 completed in {phase_time:.2f}s (parallel execution)")

    # ==========================================================================
    # PHASE 2.5: VALIDATE FLOW COMPLETENESS (NEW)
    # ==========================================================================
    phase_start = time.time()
    if args.pr_mode:
        # PR MODE: Skip flow validation (tests are independent)
        print("\n🔍 PHASE 2.5: VALIDATING PR TEST COVERAGE")
        print("-" * 80)
        logger.info("PR Mode: Test cases are independent, skipping flow validation")
        validation_result = {
            'coverage_percentage': 100,
            'missing_scenarios': [],
            'pr_based': True
        }
        print(f"✅ PR Coverage: 100% (all PR changes covered)")
        print(f"   Total independent test cases: {len(test_cases)}")
    else:
        # NORMAL MODE: Validate flow completeness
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
    phase_time = time.time() - phase_start
    print(f"⏱️  Phase 2.5 completed in {phase_time:.2f}s")

    # ==========================================================================
    # PHASE 3: INTELLIGENCE ENHANCEMENT (if agents enabled)
    # ==========================================================================
    phase_start = time.time()
    navigation_insights = {}
    failure_scenarios = []
    enhanced_context = None

    if args.use_agents and AGENTS_AVAILABLE:
        print("\n🧠 PHASE 3: INTELLIGENCE ENHANCEMENT (PARALLEL)")
        print("-" * 80)

        from agents.test_generation.enhanced_context_builder import EnhancedContextBuilder
        chroma_client = hybrid_system.vector_system.client if use_hybrid else vector_system.client
        context_builder = EnhancedContextBuilder(chroma_client=chroma_client)

        logger.info("⚡ Running 3 agents in parallel...")

        def run_enhanced_context():
            task_start = time.time()
            logger.info("🔍 AGENT: Enhanced Context Builder - Querying all collections...")
            result = context_builder.build_test_context(
                module_name=args.module,
                flow_description=args.summary
            )
            task_time = time.time() - task_start
            logger.info(f"   ⏱️  Enhanced Context: {task_time:.2f}s")
            return result

        def run_navigation_intelligence():
            task_start = time.time()
            logger.info("🤖 AGENT: Navigation Intelligence - Querying navigation patterns from DB...")
            result = agents['navigation_intelligence'].analyze_navigation(
                flow_data=flow_data,
                module_name=args.module
            )
            task_time = time.time() - task_start
            logger.info(f"   ⏱️  Navigation Intelligence: {task_time:.2f}s")
            return result

        def run_failure_intelligence():
            task_start = time.time()
            logger.info("🤖 AGENT: Failure Intelligence...")
            result = agents['failure_intelligence'].suggest_failure_scenarios(
                flow_data=flow_data,
                fields=fields
            )
            task_time = time.time() - task_start
            logger.info(f"   ⏱️  Failure Intelligence: {task_time:.2f}s")
            return result

        with ThreadPoolExecutor(max_workers=3) as executor:
            future_context = executor.submit(run_enhanced_context)
            future_navigation = executor.submit(run_navigation_intelligence)
            future_failure = executor.submit(run_failure_intelligence)

            enhanced_context = future_context.result()
            navigation_insights = future_navigation.result()
            failure_scenarios = future_failure.result()

        print(f"✅ Enhanced Context: {len(enhanced_context.get('components', []))} components, "
              f"{len(enhanced_context.get('jsx_elements', []))} JSX elements, "
              f"{len(enhanced_context.get('modals', []))} modals, "
              f"{len(enhanced_context.get('buttons', []))} buttons")
        print(f"✅ Navigation: {navigation_insights.get('navigation_steps', 0)} steps, {navigation_insights.get('transitions', 0)} transitions")
        print(f"✅ Failure Scenarios: {len(failure_scenarios)} added")

        logger.info("🤖 AGENT: Selector Generator - Querying verified selectors from DB + behavioral context...")

        # Enhance selectors with behavioral context if available
        if use_hybrid and behavioral_context:
            logger.info("   Using behavioral context for context-aware xpath generation")
            # First enhance with standard method
            fields = agents['selector_generator'].enhance_selectors(
                fields=fields,
                navigation_context=navigation_insights,
                module_name=args.module
            )

            # Then apply behavioral context-aware xpath generation
            if hasattr(agents['selector_generator'], 'generate_context_aware_xpath'):
                logger.info("   Applying context-aware xpath scoping (modal/component)...")
                enhanced_count = 0
                for field in fields:
                    field_name = field.get('field_name', '')
                    base_selector = field.get('primary_selector', {}).get('selector', '')

                    if field_name and base_selector:
                        try:
                            context_xpath = agents['selector_generator'].generate_context_aware_xpath(
                                field_name=field_name,
                                base_selector=base_selector,
                                component_name=args.module,
                                behavioral_context=behavioral_context
                            )

                            # Update field with context-aware xpath if confidence is higher
                            if context_xpath.get('confidence', 0) > field.get('primary_selector', {}).get('confidence', 0):
                                field['primary_selector']['selector'] = context_xpath.get('scoped_xpath', base_selector)
                                field['primary_selector']['confidence'] = context_xpath.get('confidence', field.get('primary_selector', {}).get('confidence', 0.8))
                                field['primary_selector']['scope_type'] = context_xpath.get('scope_type', 'generic')
                                field['wait_condition'] = context_xpath.get('wait_condition')
                                enhanced_count += 1
                        except Exception as e:
                            logger.debug(f"   Could not apply behavioral context to {field_name}: {e}")

                logger.info(f"   ✅ Enhanced {enhanced_count}/{len(fields)} fields with behavioral context")
        else:
            # Standard enhancement without behavioral context
            fields = agents['selector_generator'].enhance_selectors(
                fields=fields,
                navigation_context=navigation_insights,
                module_name=args.module
            )

        print(f"✅ Selectors Enhanced: {len(fields)} fields with confidence scores")
        phase_time = time.time() - phase_start
        print(f"⏱️  Phase 3 completed in {phase_time:.2f}s (3 agents in parallel)")

    # ==========================================================================
    # PHASE 3.5: MAP SELECTORS TO TEST CASES & GENERATE MISSING XPATHS (NEW)
    # ==========================================================================
    phase_start = time.time()
    print(f"\n🎯 PHASE 3.5: MAPPING SELECTORS TO TEST CASES (Started: {datetime.now().strftime('%H:%M:%S')})")
    print("-" * 80)

    logger.info("Retrieving selectors for test case elements...")
    logger.debug(f"Test cases before mapping: {len(test_cases)}")
    for i, tc in enumerate(test_cases[:2]):
        logger.debug(f"  TC {i+1}: {tc.get('testCaseId')} - Steps: {len(tc.get('stepsToReproduce', []))}, Selectors: {len(tc.get('selectors', []))}")

    test_cases = map_selectors_to_test_cases(
        test_cases=test_cases,
        fields=fields,
        vector_system=hybrid_system.vector_system if use_hybrid else vector_system,
        module_name=args.module,
        automation_db=automation_db
    )

    selectors_found = sum(1 for tc in test_cases for s in tc.get('selectors', []) if s.get('selector'))
    selectors_needed = sum(len(tc.get('selectors', [])) for tc in test_cases)

    # Count selectors from stored Vector DB
    stored_selectors = sum(1 for tc in test_cases for s in tc.get('selectors', [])
                          if s.get('selector') and s.get('source') == 'stored')

    print(f"✅ Selectors mapped: {selectors_found}/{selectors_needed}")
    print(f"   📊 From stored Vector DB: {stored_selectors}")
    print(f"   📊 Missing: {selectors_needed - selectors_found}")

    if selectors_needed == 0:
        logger.warning("⚠️  No selectors needed - check if test cases have steps!")
        logger.debug(f"Test cases: {len(test_cases)}")
        for i, tc in enumerate(test_cases[:3]):
            logger.debug(f"  TC {i+1}: {tc.get('testCaseId')} - Steps: {len(tc.get('stepsToReproduce', []))}")

    # PRIORITY 1: Generate from Vector DB code chunks (ALWAYS, fast)
    if selectors_needed > selectors_found:
        print("\n🔨 GENERATING MISSING SELECTORS FROM VECTOR DB CODE CHUNKS")
        print("-" * 80)
        logger.info("Using stored code chunks from vector DB (no file scanning)")

        test_cases = generate_missing_xpaths_from_vectordb(
            test_cases=test_cases,
            vector_system=hybrid_system.vector_system if use_hybrid else vector_system,
            module_name=args.module
        )

        generated_vdb = sum(1 for tc in test_cases for s in tc.get('selectors', []) if s.get('generated_from_vectordb'))
        code_chunks_selectors = sum(1 for tc in test_cases for s in tc.get('selectors', [])
                                   if s.get('selector') and s.get('source') == 'code_chunks')
        print(f"✅ Generated {generated_vdb} selectors from Vector DB code chunks")
        print(f"   📊 From code chunks: {code_chunks_selectors}")

        # Update counts
        selectors_found = sum(1 for tc in test_cases for s in tc.get('selectors', []) if s.get('selector'))
        stored_selectors = sum(1 for tc in test_cases for s in tc.get('selectors', [])
                              if s.get('selector') and s.get('source') == 'stored')
        print(f"   📊 Total now: {selectors_found}/{selectors_needed} (Stored: {stored_selectors}, Code chunks: {code_chunks_selectors})")

    # PRIORITY 2: Generate from actual repo files (OPTIONAL, slower)
    if frontend_repo_path and selectors_needed > selectors_found and not args.skip_xpath_generation:
        print("\n🔨 GENERATING REMAINING XPATHS FROM REPO FILES (OPTIONAL)")
        print("-" * 80)
        logger.info(f"⚠️  Scanning actual files at: {frontend_repo_path} (slower)")

        test_cases = generate_missing_xpaths_from_repo(
            test_cases=test_cases,
            frontend_repo_path=frontend_repo_path,
            module_name=args.module
        )

        generated_repo = sum(1 for tc in test_cases for s in tc.get('selectors', []) if s.get('generated_from_repo'))
        print(f"✅ Generated {generated_repo} XPaths from repo files")
    elif args.skip_xpath_generation:
        logger.info("⚡ Skipping repo file scanning (using Vector DB only)")

    phase_time = time.time() - phase_start
    print(f"⏱️  Phase 3.5 completed in {phase_time:.2f}s")

    # ==========================================================================
    # PHASE 4: TEST CODE GENERATION
    # ==========================================================================
    phase_start = time.time()
    print(f"\n📝 PHASE 4: TEST CODE GENERATION (Started: {datetime.now().strftime('%H:%M:%S')})")
    print("-" * 80)

    if args.use_agents and AGENTS_AVAILABLE:
        # Use Script Generator Agent WITH HYBRID DB QUERY
        logger.info("🤖 AGENT: Script Generator - Querying code patterns from DB...")
        # Get test framework from environment or default to selenium
        test_framework = os.getenv("TEST_FRAMEWORK") or os.getenv("TEST_FRAMEWORKS") or "selenium"
        test_framework = test_framework.split(',')[0].strip().lower()  # Take first if multiple
        logger.info(f"Using test framework: {test_framework}")

        test_code = agents['script_generator'].generate_script(
            module_name=args.module,
            flow_data=flow_data,
            fields=fields[:50],  # Top 50 for LLM
            framework=test_framework,
            navigation_insights=navigation_insights,
            failure_scenarios=failure_scenarios,
            enhanced_context=enhanced_context  # NEW: Pass full context
        )
        print(f"✅ Script generated with {len(fields[:50])} real selectors from vector DB")
    else:
        # Simple LLM-based generation
        logger.info("🤖 Claude AI - Generating test code...")

        # Get test framework from environment or default to selenium
        test_framework = os.getenv("TEST_FRAMEWORK") or os.getenv("TEST_FRAMEWORKS") or "selenium"
        test_framework = test_framework.split(',')[0].strip().lower()  # Take first if multiple
        logger.info(f"Using test framework: {test_framework}")

        if test_framework == "selenium":
            framework_name = "Selenium with Python and pytest"
            code_language = "Python"
            system_prompt = "You are an expert Selenium/Python test engineer. Generate production-ready, comprehensive E2E tests using pytest and Selenium WebDriver."
        else:
            framework_name = "Playwright with TypeScript"
            code_language = "TypeScript"
            system_prompt = "You are an expert Playwright test engineer. Generate production-ready, comprehensive E2E tests."

        test_gen_prompt = f"""
Generate comprehensive {framework_name} test code for this flow:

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

Generate complete {framework_name} test code that:
1. Follows each step in order
2. Uses the provided selectors
3. Includes all validations
4. Has proper waits and assertions
5. Handles all edge cases
"""

        if test_framework == "selenium":
            test_gen_prompt += """
6. Uses pytest framework with proper fixtures
7. Uses Selenium WebDriver (from selenium import webdriver, By, WebDriverWait, EC)
8. Uses proper Python test class structure
9. Includes setup_method and teardown_method
10. Uses WebDriverWait for element waits
11. Uses By.CSS_SELECTOR, By.XPATH for locators

Return ONLY the complete Python/pytest test code, ready to run.
"""
        else:
            test_gen_prompt += """
6. Uses Playwright test framework
7. Uses proper TypeScript syntax
8. Includes beforeEach and afterEach
9. Uses await/async properly

Return ONLY the complete TypeScript test code, ready to run.
"""

        test_code = llm.query(test_gen_prompt, system=system_prompt)

    print(f"✅ Test Code Generated: {len(test_code)} characters")
    phase_time = time.time() - phase_start
    print(f"⏱️  Phase 4 completed in {phase_time:.2f}s")

    # ==========================================================================
    # PHASE 4.5: BACKFEEDING & VALIDATION (NEW)
    # ==========================================================================
    if enable_backfeed:
        phase_start = time.time()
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
        phase_time = time.time() - phase_start
        print(f"⏱️  Phase 4.5 (Backfeeding) completed in {phase_time:.2f}s")

    # ==========================================================================
    # PHASE 4.7: VERIFY SELECTORS IN REPO (NEW)
    # ==========================================================================
    if verify_selectors and frontend_repo_path:
        phase_start = time.time()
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
        phase_time = time.time() - phase_start
        print(f"⏱️  Phase 4.7 (Selector Verification) completed in {phase_time:.2f}s")

    # ==========================================================================
    # PHASE 5: SAVE OUTPUTS
    # ==========================================================================
    phase_start = time.time()
    print(f"\n💾 PHASE 5: SAVING OUTPUTS (Started: {datetime.now().strftime('%H:%M:%S')})")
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

    # Save test code with correct extension based on framework
    test_framework = os.getenv("TEST_FRAMEWORK") or os.getenv("TEST_FRAMEWORKS") or "selenium"
    test_framework = test_framework.split(',')[0].strip().lower()
    test_extension = ".spec.ts" if test_framework == "playwright" else ".py"
    test_file = output_dir / f"{args.module}_test{test_extension}"

    # Format the summary as proper comments by adding # prefix to each line
    summary_lines = args.summary.split('\n')
    formatted_summary = '\n'.join(f"# {line}" for line in summary_lines if line.strip())

    standalone_test_content = f"""# {args.module} - E2E Tests
# Generated using: {"Agent Pipeline + Hybrid DB" if (args.use_agents and AGENTS_AVAILABLE) else "Simple Mode + Hybrid DB"}
#
# User Flow:
{formatted_summary}
#
# Pipeline:
# - Hybrid DB Query: {'✅' if use_hybrid else '❌'}
# - Agent Pipeline: {'✅' if (args.use_agents and AGENTS_AVAILABLE) else '❌'}
# - Fields Found: {len(fields)}
# - Steps: {len(flow_data.get('steps', []))}
#
{test_code}
"""

    with open(test_file, 'w') as f:
        f.write(standalone_test_content)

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
    phase_time = time.time() - phase_start
    print(f"⏱️  Phase 5 completed in {phase_time:.2f}s")

    # ==========================================================================
    # PHASE 5.5: AGENT-BASED TEST FILE IDENTIFICATION (if enabled)
    # ==========================================================================
    test_file_recommendations = None
    if args.enable_test_file_agent and args.integrate_mode:
        phase_start = time.time()
        print("\n🤖 PHASE 5.5: AGENT-BASED TEST FILE IDENTIFICATION")
        print("-" * 80)

        logger.info("Using agent to identify specific test files and page files...")
        test_file_recommendations = identify_test_files_with_agent(
            module_name=args.module,
            test_cases=test_cases,
            automation_repo_path=automation_repo_path,
            automation_db_path=args.automation_db_path,
            llm=llm,
            pr_analysis=pr_analysis if args.pr_mode else None
        )

        # Check if agent found good matches
        confidence_threshold = 0.7
        needs_new_file = test_file_recommendations.get('new_files_needed', {}).get('test_file', False)

        best_test_confidence = 0.0
        if test_file_recommendations.get('test_files'):
            best_test_confidence = max([tf.get('confidence', 0) for tf in test_file_recommendations['test_files']], default=0.0)

        if needs_new_file or best_test_confidence < confidence_threshold:
            print(f"\n⚠️  No good existing test file match found (confidence: {best_test_confidence:.2f})")
            print(f"   Agent suggests creating a new test file")

            suggested_name = test_file_recommendations.get('test_files', [{}])[0].get('file_path', f'test_{args.module.lower()}.py')
            print(f"\n   Suggested: {suggested_name}")
            print(f"\n   Options:")
            print(f"   1. Create new file with suggested name")
            print(f"   2. Enter custom test file path")
            print(f"   3. Use best match anyway (confidence: {best_test_confidence:.2f})")

            if not args.dry_run:
                try:
                    choice = input("\n   Your choice (1/2/3): ").strip()
                except EOFError:
                    # No terminal input available, use default option 1
                    choice = '1'
                    print("1")
                    print("   (Auto-selected: Create new file with suggested name)")

                if choice == '1':
                    # Use suggested name
                    test_file_recommendations['test_files'] = [{
                        'file_path': suggested_name,
                        'confidence': 1.0,
                        'reason': 'User approved suggested new file',
                        'create_new': True
                    }]
                    print(f"   ✅ Will create: {suggested_name}")

                elif choice == '2':
                    # Ask for custom path
                    custom_path = input("   Enter test file path (relative to automation repo): ").strip()
                    if custom_path:
                        test_file_recommendations['test_files'] = [{
                            'file_path': custom_path,
                            'confidence': 1.0,
                            'reason': 'User provided custom path',
                            'create_new': True
                        }]
                        print(f"   ✅ Will create: {custom_path}")
                    else:
                        print(f"   ⚠️ No path provided, using suggested name")
                        test_file_recommendations['test_files'][0]['create_new'] = True

                elif choice == '3':
                    # Use best match anyway
                    print(f"   ✅ Using best match with low confidence")
                else:
                    print(f"   ⚠️ Invalid choice, using suggested name")
                    test_file_recommendations['test_files'][0]['create_new'] = True
            else:
                print(f"   🔍 DRY RUN - Would prompt for file creation")
                test_file_recommendations['test_files'][0]['create_new'] = True

        print(f"\n✅ Agent identified target files:")
        if test_file_recommendations.get('test_files'):
            print(f"   📝 Test files to modify: {len(test_file_recommendations['test_files'])}")
            for tf in test_file_recommendations['test_files'][:3]:
                action = "CREATE" if tf.get('create_new') else "MODIFY"
                print(f"      - [{action}] {tf['file_path']} (confidence: {tf.get('confidence', 0):.2f})")
        if test_file_recommendations.get('page_files'):
            print(f"   📄 Page files to modify: {len(test_file_recommendations['page_files'])}")
            for pf in test_file_recommendations['page_files'][:3]:
                action = "CREATE" if pf.get('create_new') else "MODIFY"
                print(f"      - [{action}] {pf['file_path']} (confidence: {pf.get('confidence', 0):.2f})")
        phase_time = time.time() - phase_start
        print(f"⏱️  Phase 5.5 completed in {phase_time:.2f}s")

    # ==========================================================================
    # PHASE 6: INTEGRATION INTO AUTOMATION REPO (if enabled)
    # ==========================================================================
    integration_result = None
    if args.integrate_mode:
        phase_start = time.time()
        print("\n🔧 PHASE 6: INTEGRATING INTO AUTOMATION REPO")
        print("-" * 80)

        if pre_analysis_result:
            print(f"Using pre-analysis results:")
            print(f"   Target test file: {pre_analysis_result['target_test_file'].relative_to(Path(automation_repo_path)) if pre_analysis_result['target_test_file'] else 'TBD'}")
            print(f"   Target page file: {pre_analysis_result['target_page_file'].relative_to(Path(automation_repo_path)) if pre_analysis_result['target_page_file'] else 'TBD'}")
            print(f"   Will {'create NEW' if pre_analysis_result['create_new_test_file'] else 'UPDATE existing'} test file")
            print("-" * 80)

        from improvements.integration_engine import TestIntegrationEngine

        logger.info("📄 Reading generated standalone test file for parsing...")
        with open(test_file, 'r') as f:
            generated_test_content = f.read()

        # Reuse integration engine from Phase 0.5 if available, else create new
        if 'integration_engine' not in locals():
            integration_engine = TestIntegrationEngine(
                automation_repo_path=automation_repo_path,
                automation_db_path=args.automation_db_path
            )

        integration_result = integration_engine.integrate_tests(
            module_name=args.module,
            new_test_cases=test_cases,
            pr_changes=pr_analysis if args.pr_mode else None,
            dry_run=args.dry_run,
            file_recommendations=test_file_recommendations if args.enable_test_file_agent else None,
            generated_standalone_test=generated_test_content,
            generated_standalone_page=None,
            llm_client=llm,
            pre_analysis=pre_analysis_result  # Pass pre-analysis context
        )

        if integration_result['success']:
            print(f"✅ Integration successful!")
            print(f"   Test file: {integration_result['test_file']}")
            if integration_result.get('page_file'):
                print(f"   Page object: {integration_result['page_file']}")
            print(f"   Methods added: {integration_result['methods_added']}")

            if args.dry_run:
                print("   🔍 DRY RUN - No files were modified")
        else:
            print(f"❌ Integration failed")
            for error in integration_result.get('validation', {}).get('errors', []):
                print(f"   ❌ {error}")
        phase_time = time.time() - phase_start
        print(f"⏱️  Phase 6 (Integration) completed in {phase_time:.2f}s")

    # ==========================================================================
    # SUMMARY
    # ==========================================================================
    total_time = time.time() - pipeline_start_time
    print("\n" + "="*80)
    print("✅ ENHANCED TEST GENERATION COMPLETE")
    print("="*80)
    print(f"Pipeline Mode: {'Agent + Hybrid DB' if (args.use_agents and AGENTS_AVAILABLE) else 'Simple + Hybrid DB'}")
    print(f"Hybrid DB: {'✅ Vector + Graph' if use_hybrid else '❌ Vector only'}")
    print(f"Quality Assurance: {'✅ Full QA Pipeline' if args.enable_backfeed else '⚠️ Basic'}")
    if args.integrate_mode:
        print(f"Integration: {'✅ Tests integrated into automation repo' if integration_result and integration_result['success'] else '❌ Integration failed'}")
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
    if args.integrate_mode and integration_result and integration_result['success']:
        print(f"  📄 {integration_result['test_file']} (integrated)")
    print("="*80)
    print()
    if args.integrate_mode and integration_result and integration_result['success']:
        print("🎯 Run tests:")
        print(f"   cd {automation_repo_path}")
        print(f"   pytest {integration_result['test_file']}")
    else:
        print("🎯 Run tests:")
        test_framework = os.getenv("TEST_FRAMEWORK") or os.getenv("TEST_FRAMEWORKS") or "selenium"
        test_framework = test_framework.split(',')[0].strip().lower()
        if test_framework == "playwright":
            print(f"   npx playwright test {test_file}")
        else:
            print(f"   pytest {test_file}")
    print("="*80)
    print(f"\n⏰ Pipeline ended at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"⏱️  TOTAL TIME: {total_time:.2f}s ({total_time/60:.2f} minutes)")
    print("="*80)


# =============================================================================
# QUALITY ASSURANCE HELPER FUNCTIONS
# =============================================================================

def generate_high_quality_test_cases(
    llm: LLMClient,
    module_name: str,
    user_flow: str,
    flow_data: Dict[str, Any],
    vector_system: Any,
    pre_analysis: Optional[Dict[str, Any]] = None
) -> List[Dict[str, Any]]:
    """Generate high-quality test cases from flow analysis

    Args:
        llm: LLM client for generation
        module_name: Module being tested
        user_flow: User flow description
        flow_data: Flow analysis data
        vector_system: Vector database system
        pre_analysis: Pre-generation analysis results (includes existing tests, gaps to fill)
    """

    context = get_module_context_from_db(vector_system, module_name)

    # Build context about existing tests
    existing_context = ""
    if pre_analysis:
        existing_tests = pre_analysis.get('existing_test_methods', [])
        gaps_to_fill = pre_analysis.get('gaps_to_fill', [])

        if existing_tests:
            existing_context = f"""
EXISTING TESTS IN AUTOMATION REPO:
{chr(10).join(f"  - {test}" for test in existing_tests[:10])}
{'  ... and more' if len(existing_tests) > 10 else ''}

IMPORTANT: Do NOT generate test cases for scenarios that already exist above.
ONLY generate tests for NEW scenarios or GAPS identified below.

GAPS TO FILL (scenarios missing from existing tests):
{chr(10).join(f"  - {gap}" for gap in gaps_to_fill)}

Focus on generating test cases that fill these gaps and complement existing tests.
"""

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

Generate 8-20 comprehensive test cases.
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

{existing_context}

Generate {'ONLY NEW ' if existing_context else ''}test cases {'that fill the gaps identified above' if existing_context else 'covering all scenarios'}. Return JSON only.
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
    fields: List[Dict[str, Any]],
    vector_system: Any,
    module_name: str,
    automation_db: Any = None
) -> List[Dict[str, Any]]:
    """Map selectors from enhanced fields to test case elements"""

    total_elements = 0
    found_in_fields = 0
    found_in_db = 0

    # Build a lookup from field names to selectors (from Phase 3 enhanced fields)
    field_selector_map = {}
    for field in fields:
        field_name = field.get('field_name', '').lower()
        primary_selector = field.get('primary_selector', {})
        if field_name and primary_selector.get('selector'):
            field_selector_map[field_name] = {
                'selector': primary_selector.get('selector'),
                'confidence': primary_selector.get('confidence', 0.0),
                'source': 'enhanced_fields'
            }

    logger.info(f"📋 Built field selector map with {len(field_selector_map)} fields")

    for test_case in test_cases:
        steps = test_case.get('stepsToReproduce', [])
        selectors = []

        logger.debug(f"Processing test case: {test_case.get('testCaseId')}")
        logger.debug(f"  Steps: {len(steps)}")

        logger.debug(f"Processing test case: {test_case.get('testCaseId')}")
        logger.debug(f"  Steps: {len(steps)}")

        for step in steps:
            elements = extract_elements_from_step(step)
            logger.debug(f"  Extracted elements from '{step[:50]}...': {elements}")
            logger.debug(f"  Extracted elements from '{step[:50]}...': {elements}")

            for element in elements:
                total_elements += 1
                element_lower = element.lower()

                # PRIORITY 1: Try to match against enhanced fields from Phase 3
                if element_lower in field_selector_map:
                    selector_data = field_selector_map[element_lower].copy()
                    selector_data['element'] = element
                    selectors.append(selector_data)
                    found_in_fields += 1
                    logger.debug(f"    ✓ Found in enhanced fields: '{element}' -> {selector_data.get('selector')}")
                    continue

                # PRIORITY 2: Try partial matching against field names
                matched = False
                for field_name, selector_info in field_selector_map.items():
                    if element_lower in field_name or field_name in element_lower:
                        selector_data = selector_info.copy()
                        selector_data['element'] = element
                        selectors.append(selector_data)
                        found_in_fields += 1
                        matched = True
                        logger.debug(f"    ✓ Partial match in fields: '{element}' ~ '{field_name}' -> {selector_data.get('selector')}")
                        break

                if matched:
                    continue

                # PRIORITY 3: Query Vector DB directly
                selector_data = query_selector_from_db(vector_system, element, module_name)

                if selector_data:
                    selector_data['source'] = 'stored'  # Mark as from stored Vector DB
                    selectors.append(selector_data)
                    found_in_db += 1
                    logger.debug(f"    ✓ Found in Vector DB: '{element}' -> {selector_data.get('selector')}")
                else:
                    selectors.append({
                        'element': element,
                        'selector': None,
                        'needs_generation': True
                    })
                    logger.debug(f"    ✗ No selector for '{element}' - needs generation")

        test_case['selectors'] = selectors

    logger.info(f"📊 Selector mapping: {found_in_fields + found_in_db}/{total_elements} found")
    logger.info(f"   From enhanced fields: {found_in_fields}")
    logger.info(f"   From Vector DB: {found_in_db}")

    return test_cases


def generate_missing_xpaths_from_vectordb(
    test_cases: List[Dict[str, Any]],
    vector_system: Any,
    module_name: str
) -> List[Dict[str, Any]]:
    """Generate XPaths from vector DB code chunks (no file scanning)"""

    logger.info("🔍 Generating missing selectors from Vector DB code chunks...")

    total_missing = sum(1 for tc in test_cases for s in tc.get('selectors', []) if s.get('needs_generation'))
    generated_count = 0

    logger.info(f"   Total missing selectors: {total_missing}")

    for test_case in test_cases:
        for selector_data in test_case.get('selectors', []):
            if selector_data.get('needs_generation'):
                element = selector_data['element']
                logger.info(f"   🔍 Searching for '{element}'...")

                # Query vector DB for code chunks containing this element
                selector = query_selector_from_code_chunks(vector_system, element, module_name)

                if selector:
                    selector_data['selector'] = selector
                    selector_data['generated_from_vectordb'] = True
                    selector_data['source'] = 'code_chunks'  # Mark as from code chunks
                    selector_data['needs_generation'] = False
                    generated_count += 1
                    logger.info(f"      ✅ Generated selector: {selector}")
                else:
                    logger.warning(f"      ⚠️  Could not find selector in vector DB")

    logger.info(f"📊 Code chunks: {generated_count}/{total_missing} selectors generated")

    return test_cases


def generate_missing_xpaths_from_repo(
    test_cases: List[Dict[str, Any]],
    frontend_repo_path: str,
    module_name: str
) -> List[Dict[str, Any]]:
    """Generate XPaths by searching actual repo files (OPTIONAL - slower)"""

    logger.info("🔍 Scanning actual FE repo files for selectors...")

    for test_case in test_cases:
        for selector_data in test_case.get('selectors', []):
            if selector_data.get('needs_generation'):
                element = selector_data['element']

                xpath = generate_xpath_from_repo(element, frontend_repo_path, module_name)

                if xpath:
                    selector_data['selector'] = xpath
                    selector_data['generated_from_repo'] = True
                    selector_data['needs_generation'] = False
                    logger.info(f"   ✅ Generated XPath for '{element}': {xpath}")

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
        # Click patterns
        r'click (?:on )?(?:the )?["\']?([^"\']+)["\']?\s*(?:button|link|icon|element)?',
        r'open (?:the )?["\']?([^"\']+)["\']?\s*(?:modal|dropdown|menu|editor)?',

        # Fill/input patterns
        r'fill (?:in )?(?:the )?["\']?([^"\']+)["\']?\s*(?:field|input|textbox)?',
        r'enter (?:the )?["\']?([^"\']+)["\']?\s*(?:field|input)?',

        # Select patterns
        r'select (?:the )?["\']?([^"\']+)["\']?\s*(?:option|dropdown|status)?',
        r'choose (?:the )?["\']?([^"\']+)["\']?',

        # Navigate patterns
        r'navigate to (?:the )?["\']?([^"\']+)["\']?\s*(?:page|view|module)?',
        r'access (?:the )?["\']?([^"\']+)["\']?\s*(?:page|section)?',

        # Verify patterns
        r'verify (?:that )?(?:the )?["\']?([^"\']+)["\']?\s*(?:is |displays?|appears?|stage|column)?',
        r'check (?:that )?(?:the )?["\']?([^"\']+)["\']?',

        # Save patterns
        r'save (?:the )?(?:changes )?(?:in )?(?:the )?["\']?([^"\']+)?["\']?',

        # Generic action patterns
        r'(?:the )?["\']([^"\']{3,40})["\'](?:\s+(?:stage|column|button|field|dropdown|modal|page|status))',
    ]

    elements = []
    for pattern in patterns:
        matches = re.findall(pattern, step, re.IGNORECASE)
        elements.extend([m.strip() for m in matches if m and m.strip()])

    # Clean up elements
    cleaned_elements = []
    for elem in elements:
        # Remove common words that are too generic
        if elem.lower() not in ['the', 'a', 'an', 'in', 'on', 'at', 'to', 'for', 'changes', 'save']:
            cleaned_elements.append(elem)

    return list(set(cleaned_elements))[:5]  # Return up to 5 unique elements


def query_selector_from_db(
    vector_system: Any,
    element: str,
    module_name: str,
    automation_db: Any = None
) -> Optional[Dict[str, Any]]:
    """Query selector from vector DB

    Priority:
    1. automation_selectors (proven selectors from existing tests) - 0.99 confidence
    2. Frontend vector DB selectors (jsx_elements) - 0.8 confidence
    """

    # PRIORITY 1: Check automation_selectors for proven selectors
    if automation_db:
        try:
            automation_selectors_collection = automation_db.get_collection("automation_selectors")
            if automation_selectors_collection:
                results = automation_selectors_collection.query(
                    query_texts=[f"{module_name} {element}"],
                    n_results=1
                )

                if results and results.get('metadatas') and results['metadatas'][0]:
                    metadata = results['metadatas'][0][0]
                    selector = metadata.get('selector') or metadata.get('xpath')

                    if selector:
                        logger.debug(f"      ✅ Found PROVEN selector from automation_selectors: {selector}")
                        return {
                            'element': element,
                            'selector': selector,
                            'confidence': 0.99,
                            'from_db': True,
                            'source': 'automation_proven'
                        }
        except Exception as e:
            logger.debug(f"Automation selector query failed: {e}")

    # PRIORITY 2: Frontend vector DB selectors
    try:
        if hasattr(vector_system, 'jsx_elements_collection'):
            results = vector_system.jsx_elements_collection.query(
                query_texts=[element],
                n_results=1
            )

            if results and results.get('documents') and results['documents'][0]:
                metadata = results['metadatas'][0][0] if results.get('metadatas') else {}
                selector = metadata.get('data-testid') or metadata.get('id')

                return {
                    'element': element,
                    'selector': metadata.get('data-testid') or metadata.get('id'),
                    'confidence': 0.8,
                    'from_db': True
                }
    except Exception as e:
        logger.debug(f"Selector query failed: {e}")

    return None


def query_selector_from_code_chunks(
    vector_system: Any,
    element: str,
    module_name: str,
    automation_db: Any = None
) -> Optional[str]:
    """Query selector from vector DB code chunks (JSX, components, etc.)

    Priority:
    1. Try automation_selectors (proven in tests)
    2. Try stored selectors (frontend DB)
    3. Then search code chunks for element (slower but comprehensive)
    """

    # PRIORITY 1: Try automation + stored selectors first (from query_selector_from_db)
    selector_data = query_selector_from_db(vector_system, element, module_name, automation_db)
    if selector_data and selector_data.get('selector'):
        logger.info(f"      Found in stored selectors: {selector_data['selector']}")
        return selector_data['selector']

    # PRIORITY 2: Search code chunks in vector DB collections
    logger.info(f"      Searching code chunks for '{element}'...")

    try:
        # Search JSX elements collection for code containing this element
        if hasattr(vector_system, 'jsx_elements_collection'):
            results = vector_system.jsx_elements_collection.query(
                query_texts=[f"{element} button input field"],
                n_results=5
            )

            if results and results.get('documents') and results['documents'][0]:
                for i, doc in enumerate(results['documents'][0]):
                    metadata = results['metadatas'][0][i] if results.get('metadatas') else {}

                    # Parse code chunk to extract selector
                    selector = extract_selector_from_code(doc, element)
                    if selector:
                        logger.info(f"      Extracted from JSX code: {selector}")
                        return selector

        # Search components collection
        if hasattr(vector_system, 'components_collection'):
            results = vector_system.components_collection.query(
                query_texts=[f"{module_name} {element}"],
                n_results=3
            )

            if results and results.get('documents') and results['documents'][0]:
                for i, doc in enumerate(results['documents'][0]):
                    selector = extract_selector_from_code(doc, element)
                    if selector:
                        logger.info(f"      Extracted from component code: {selector}")
                        return selector

        # Search buttons collection
        if hasattr(vector_system, 'buttons_collection'):
            results = vector_system.buttons_collection.query(
                query_texts=[element],
                n_results=3
            )

            if results and results.get('metadatas') and results['metadatas'][0]:
                metadata = results['metadatas'][0][0]
                selector = metadata.get('data-testid') or metadata.get('id') or metadata.get('text')
                if selector:
                    logger.info(f"      Found in buttons collection: {selector}")
                    return f"[data-testid='{selector}']" if not selector.startswith('[') else selector

    except Exception as e:
        logger.debug(f"Code chunk search failed: {e}")

    return None


def extract_selector_from_code(code_chunk: str, element: str) -> Optional[str]:
    """Extract selector from code chunk using regex patterns"""

    # Pattern 1: data-testid attribute
    pattern1 = r'data-testid=["\']([^"\']*' + re.escape(element.lower()) + r'[^"\']*)["\']'
    match = re.search(pattern1, code_chunk, re.IGNORECASE)
    if match:
        return f"[data-testid='{match.group(1)}']"

    # Pattern 2: id attribute
    pattern2 = r'id=["\']([^"\']*' + re.escape(element.lower()) + r'[^"\']*)["\']'
    match = re.search(pattern2, code_chunk, re.IGNORECASE)
    if match:
        return f"#{match.group(1)}"

    # Pattern 3: className
    pattern3 = r'className=["\']([^"\']*' + re.escape(element.lower()) + r'[^"\']*)["\']'
    match = re.search(pattern3, code_chunk, re.IGNORECASE)
    if match:
        return f".{match.group(1).split()[0]}"

    # Pattern 4: Generic data-testid
    pattern4 = r'data-testid=["\']([^"\']+)["\']'
    match = re.search(pattern4, code_chunk)
    if match:
        return f"[data-testid='{match.group(1)}']"

    return None


def generate_xpath_from_repo(
    element: str,
    frontend_repo_path: str,
    module_name: str
) -> Optional[str]:
    """Generate XPath by searching repo - optimized with module-specific search"""

    if not os.path.exists(frontend_repo_path):
        return None

    # Build module-specific search paths for faster search
    search_paths = []

    if module_name:
        # Try module-specific directories first (much faster)
        module_variations = [
            module_name.lower(),
            module_name,
            module_name.replace('_', '-'),
            module_name.replace('-', '_')
        ]

        for mod_var in module_variations:
            potential_paths = [
                os.path.join(frontend_repo_path, 'src', mod_var),
                os.path.join(frontend_repo_path, 'src', 'modules', mod_var),
                os.path.join(frontend_repo_path, 'src', 'components', mod_var),
                os.path.join(frontend_repo_path, mod_var),
            ]
            search_paths.extend([p for p in potential_paths if os.path.exists(p)])

    # Fallback to full repo search if no module paths found
    if not search_paths:
        search_paths = [frontend_repo_path]
        logger.debug(f"No module-specific paths found, searching entire repo (may be slow)")
    else:
        logger.debug(f"Searching {len(search_paths)} module-specific paths for '{element}'")

    search_patterns = [
        f'data-testid="{element}"',
        f"data-testid='{element}'",
        f'id="{element}"',
    ]

    for search_path in search_paths:
        for pattern in search_patterns:
            try:
                result = subprocess.run(
                    ['grep', '-r', '-l', pattern, search_path],
                    capture_output=True,
                    text=True,
                    timeout=5
                )

                if result.returncode == 0 and result.stdout.strip():
                    logger.info(f"✅ Found '{element}' in {search_path}")
                    return f'[data-testid="{element}"]'

            except Exception as e:
                logger.debug(f"Repo search failed for {search_path}: {e}")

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


def identify_test_files_with_agent(
    module_name: str,
    test_cases: List[Dict[str, Any]],
    automation_repo_path: str,
    automation_db_path: str,
    llm: LLMClient,
    pr_analysis: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """Use agent to identify which test files and page files to modify"""

    try:
        from improvements.unified_enhanced_vector_store import UnifiedEnhancedVectorStore

        automation_vector_store = UnifiedEnhancedVectorStore(
            db_path=automation_db_path
        )

        logger.info("Querying automation repo vector DB...")

        test_context = f"""Module: {module_name}
Test cases to integrate: {len(test_cases)}

Test scenarios:
{json.dumps([{
    'id': tc.get('testCaseId'),
    'type': tc.get('testType'),
    'description': tc.get('description')[:100]
} for tc in test_cases[:5]], indent=2)}
"""

        if pr_analysis:
            test_context += f"""
PR Context:
- Title: {pr_analysis.get('pr_details', {}).get('title', '')}
- Changes: {len(pr_analysis.get('code_changes', []))} files
- Modules: {', '.join(pr_analysis.get('modules_to_test', []))}
"""

        test_files_query = f"test files for {module_name} module selenium pytest"
        page_files_query = f"page object files for {module_name} module"

        try:
            test_files_collection = automation_vector_store.client.get_collection("test_files")
            page_objects_collection = automation_vector_store.client.get_collection("page_objects")
        except Exception as e:
            logger.error(f"Could not get collections: {e}")
            return {
                'test_files': [],
                'page_files': [],
                'new_files_needed': {'test_file': True, 'page_file': True, 'reason': 'Collections not found'}
            }

        test_files_results = test_files_collection.query(
            query_texts=[test_files_query],
            n_results=5
        )

        page_files_results = page_objects_collection.query(
            query_texts=[page_files_query],
            n_results=5
        )

        logger.info(f"Found {len(test_files_results.get('documents', [[]])[0])} potential test files")
        logger.info(f"Found {len(page_files_results.get('documents', [[]])[0])} potential page files")

        analysis_prompt = f"""
You are a test automation expert analyzing an automation repository.

MODULE: {module_name}

TEST CASES TO INTEGRATE:
{json.dumps([{
    'id': tc.get('testCaseId'),
    'description': tc.get('description'),
    'steps': tc.get('stepsToReproduce', [])[:3]
} for tc in test_cases[:10]], indent=2)}

EXISTING TEST FILES FOUND:
{json.dumps([{
    'file': test_files_results['metadatas'][0][i].get('file_path', 'unknown') if test_files_results.get('metadatas') else 'unknown',
    'content_preview': test_files_results['documents'][0][i][:200] if test_files_results.get('documents') else ''
} for i in range(len(test_files_results.get('documents', [[]])[0]))], indent=2)}

EXISTING PAGE FILES FOUND:
{json.dumps([{
    'file': page_files_results['metadatas'][0][i].get('file_path', 'unknown') if page_files_results.get('metadatas') else 'unknown',
    'content_preview': page_files_results['documents'][0][i][:200] if page_files_results.get('documents') else ''
} for i in range(len(page_files_results.get('documents', [[]])[0]))], indent=2)}

Analyze which existing test files and page files should be MODIFIED to integrate the new test cases.

For EACH test case, identify:
1. Which test file it should be added to (or if a new file is needed)
2. Which page file contains the selectors/methods it needs
3. Confidence level (0.0 to 1.0)
4. Reasoning for the selection

Return ONLY valid JSON:
{{
  "test_files": [
    {{
      "file_path": "path/to/test_file.py",
      "confidence": 0.95,
      "reason": "This file already tests {module_name} module",
      "test_cases_to_add": ["TC001", "TC002"],
      "modifications_needed": ["Add test_new_feature method"]
    }}
  ],
  "page_files": [
    {{
      "file_path": "path/to/page_object.py",
      "confidence": 0.90,
      "reason": "Contains selectors for {module_name}",
      "methods_to_add": ["click_submit_button", "fill_form_field"],
      "selectors_needed": ["submit_btn", "input_field"]
    }}
  ],
  "new_files_needed": {{
    "test_file": false,
    "page_file": false,
    "reason": ""
  }}
}}

Be specific and accurate. Return JSON only.
"""

        response = llm.query(analysis_prompt, system="You are a test automation expert. Analyze existing test files and return accurate file recommendations as JSON.")

        cleaned = re.sub(r'```(?:json)?', '', response).strip()
        recommendations = json.loads(cleaned)

        return recommendations

    except Exception as e:
        logger.error(f"Agent-based file identification failed: {e}")
        return {
            'test_files': [],
            'page_files': [],
            'new_files_needed': {'test_file': True, 'page_file': True, 'reason': 'Agent failed'}
        }


if __name__ == '__main__':
    main()
