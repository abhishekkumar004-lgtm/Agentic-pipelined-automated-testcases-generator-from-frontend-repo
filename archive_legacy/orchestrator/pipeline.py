"""
Main Pipeline Orchestrator
Coordinates all 8 agents in sequence
"""

import logging
from typing import Dict, Any, Optional
from pathlib import Path

from agents import (
    FrontendScanner,
    AutomationCataloger,
    PromptElaborator,
    TestCaseDivider,
    StepGenerator,
    FunctionGenerator,
    CodeOptimizer,
    TestFileGenerator,
    CodeValidator
)
from storage import VectorStore, CacheManager


class Pipeline:
    """
    Main pipeline that orchestrates all agents
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize pipeline

        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.logger = logging.getLogger(__name__)

        # Initialize storage
        self.vector_store = VectorStore(config)
        self.cache = CacheManager(config)

        # Initialize agents
        self.agents = {
            'frontend_scanner': FrontendScanner(config),
            'automation_cataloger': AutomationCataloger(config),
            'prompt_elaborator': PromptElaborator(config),
            'testcase_divider': TestCaseDivider(config),
            'step_generator': StepGenerator(config),
            'function_generator': FunctionGenerator(config),
            'code_optimizer': CodeOptimizer(config),
            'test_generator': TestFileGenerator(config),
            'code_validator': CodeValidator(config)
        }

        # Feedback loop configuration
        self.max_iterations = config.get('feedback_loop', {}).get('max_iterations', 3)
        self.enable_feedback_loop = config.get('feedback_loop', {}).get('enabled', True)

        # Output configuration
        self.output_dir = Path(config.get('output', {}).get('directory', './output'))
        self.dry_run = config.get('output', {}).get('dry_run', True)
        self.auto_format = config.get('output', {}).get('auto_format', True)

        # Create output directories
        self.pages_dir = self.output_dir / 'pages'
        self.tests_dir = self.output_dir / 'tests'
        self.pages_dir.mkdir(parents=True, exist_ok=True)
        self.tests_dir.mkdir(parents=True, exist_ok=True)

    def initialize_catalogs(self, force_refresh: bool = False):
        """
        Initialize frontend and automation catalogs

        Args:
            force_refresh: Force refresh even if cached
        """
        print("=" * 80)
        print("STEP 1 & 2: Initializing Catalogs")
        print("=" * 80)

        # Check cache first
        if not force_refresh:
            frontend_catalog = self.vector_store.get_frontend_catalog()
            automation_catalog = self.vector_store.get_automation_catalog()

            if frontend_catalog and automation_catalog:
                print("✓ Loaded catalogs from cache")

                # Show catalog statistics
                print("\n📊 Catalog Statistics:")
                print(f"  Frontend Catalog:")
                print(f"    • Total modules: {len(frontend_catalog.get('modules', {}))}")
                print(f"    • Total data attributes: {sum(len(m.get('data_attributes', [])) for m in frontend_catalog.get('modules', {}).values())}")

                print(f"\n  Automation Catalog:")
                print(f"    • Total XPath builders: {len(automation_catalog.get('xpath_builders', {}))}")
                print(f"    • Total common functions: {len(automation_catalog.get('common_functions', {}))}")
                print(f"    • Component classes: {len(automation_catalog.get('component_classes', {}))}")

                return

        # Agent 1: Scan frontend
        print("\n→ Agent 1: Scanning frontend repository...")
        frontend_catalog = self.agents['frontend_scanner'].execute()

        if frontend_catalog:
            self.vector_store.store_frontend_catalog(frontend_catalog)
            print(f"✓ Frontend catalog created: {len(frontend_catalog.get('modules', {}))} modules")
        else:
            print("✗ Frontend catalog creation failed")

        # Agent 2: Catalog automation repo
        print("\n→ Agent 2: Cataloging automation repository...")
        # NEW: Pass frontend catalog to Agent 2 for XPath strategy building
        automation_catalog = self.agents['automation_cataloger'].execute({
            'frontend_scan_output': frontend_catalog
        })

        if automation_catalog:
            self.vector_store.store_automation_catalog(automation_catalog)
            xpath_count = len(automation_catalog.get('xpath_strategies', {}))
            print(f"✓ Automation catalog created: {len(automation_catalog.get('common_functions', {}))} functions, {xpath_count} xpath strategies")
        else:
            print("✗ Automation catalog creation failed")

    def generate_tests(self, module: str, prompt: str) -> Dict[str, Any]:
        """
        Generate tests from human prompt

        Args:
            module: Module name
            prompt: Human-readable test description

        Returns:
            Dict with generated files
        """
        print("\n" + "=" * 80)
        print(f"Generating Tests for Module: {module}")
        print("=" * 80)
        print(f"\n📝 Input Prompt: \"{prompt}\"")
        print(f"🎯 Target Module: {module}")
        print(f"⚙️  Mode: {'DRY RUN' if self.dry_run else 'WRITE FILES'}")

        # Load catalogs
        frontend_catalog = self.vector_store.get_frontend_catalog()
        automation_catalog = self.vector_store.get_automation_catalog()

        # Agent 3: Elaborate prompt (prints its own output in real-time)
        print("\n→ Agent 3: Elaborating test scenario...", flush=True)
        elaborated = self.agents['prompt_elaborator'].execute({
            'prompt': prompt,
            'module': module
        })

        if not elaborated:
            print("✗ Elaboration failed", flush=True)
            return {}

        # Agent 4: Divide into test cases (prints its own output in real-time)
        print("\n→ Agent 4: Dividing into test cases...", flush=True)
        divided = self.agents['testcase_divider'].execute(elaborated)

        if not divided:
            print("✗ Test case division failed", flush=True)
            return {}

        # Agent 5: Generate detailed steps (prints its own output in real-time)
        print("\n→ Agent 5: Generating detailed steps...", flush=True)
        detailed = self.agents['step_generator'].execute({
            'test_cases': divided.get('test_cases', []),
            'frontend_catalog': frontend_catalog,
            'module': module
        })

        if not detailed:
            print("✗ Step generation failed", flush=True)
            return {}

        # Agent 6: Generate Python functions (prints output in real-time)
        print("\n→ Agent 6: Generating Python functions...", flush=True)
        functions = self.agents['function_generator'].execute({
            'test_cases': detailed.get('test_cases', []),
            'module': module
        })

        if not functions:
            print("✗ Function generation failed", flush=True)
            return {}

        # Agent 7: Optimize code (prints its own output in real-time)
        print("\n→ Agent 7: Optimizing code...", flush=True)
        optimized = self.agents['code_optimizer'].execute({
            'functions': functions.get('functions', []),
            'automation_catalog': automation_catalog,
            'module': module
        })

        if not optimized:
            print("✗ Code optimization failed", flush=True)
            return {}

        # Agent 8: Generate test files (prints its own output in real-time)
        print("\n→ Agent 8: Generating test files...", flush=True)
        test_files = self.agents['test_generator'].execute({
            'module': module,
            'test_cases': detailed.get('test_cases', []),
            'page_object_code': optimized.get('page_object_code', '')
        })

        if not test_files:
            print("✗ Test file generation failed", flush=True)
            return {}

        # Feedback loop with Agent 9
        if self.enable_feedback_loop:
            test_files = self._feedback_loop(test_files, module, detailed, automation_catalog)

        # Write output files
        result = self._write_output_files(test_files)

        return result

    def _feedback_loop(self, test_files: Dict[str, Any], module: str,
                       detailed: Dict[str, Any], automation_catalog: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate and improve generated code through feedback loop

        Args:
            test_files: Generated test files
            module: Module name
            detailed: Detailed steps from Agent 5
            automation_catalog: Automation catalog

        Returns:
            Validated/improved test files
        """
        print("\n" + "=" * 80)
        print("FEEDBACK LOOP VALIDATION")
        print("=" * 80)

        iteration = 0
        while iteration < self.max_iterations:
            iteration += 1
            print(f"\n→ Validation Iteration {iteration}/{self.max_iterations}")

            # Agent 9: Validate code
            validation_result = self.agents['code_validator'].execute({
                'page_object_code': test_files.get('page_object_code', ''),
                'test_file_code': test_files.get('test_file_code', ''),
                'module': module
            })

            if not validation_result:
                print("✗ Validation failed to execute")
                break

            score = validation_result.get('overall_score', 0)
            is_valid = validation_result.get('is_valid', False)

            print(f"  Overall Score: {score}/100")
            print(f"  Page Object: {validation_result.get('page_object_score', 0)}/100")
            print(f"  Test File: {validation_result.get('test_file_score', 0)}/100")

            if is_valid:
                print(f"✓ Code validation passed on iteration {iteration}")
                break

            # Show issues found
            page_issues_list = validation_result.get('page_object_issues', [])
            test_issues_list = validation_result.get('test_file_issues', [])
            page_issues = len(page_issues_list)
            test_issues = len(test_issues_list)
            print(f"  Issues found: {page_issues} in page object, {test_issues} in test file")

            # Print detailed issues
            if page_issues_list:
                print("\n  ⚠️  Page Object Issues:")
                for issue in page_issues_list[:5]:
                    print(f"    - {issue.get('rule_id', 'N/A')}: {issue.get('message', 'N/A')}")
                if page_issues > 5:
                    print(f"    ... and {page_issues - 5} more issues")

            if test_issues_list:
                print("\n  ⚠️  Test File Issues:")
                for issue in test_issues_list[:5]:
                    print(f"    - {issue.get('rule_id', 'N/A')}: {issue.get('message', 'N/A')}")
                if test_issues > 5:
                    print(f"    ... and {test_issues - 5} more issues")

            if iteration >= self.max_iterations:
                print(f"⚠ Max iterations ({self.max_iterations}) reached")
                print("  Proceeding with current code - manual review recommended")
                break

            # Regenerate with feedback
            print(f"\n→ Regenerating code with feedback (iteration {iteration + 1})...")

            # Extract feedback messages
            feedback = {
                'page_object_feedback': validation_result.get('page_object_feedback', ''),
                'test_file_feedback': validation_result.get('test_file_feedback', ''),
                'page_object_issues': validation_result.get('page_object_issues', []),
                'test_file_issues': validation_result.get('test_file_issues', [])
            }

            # Regenerate functions with Agent 6
            functions = self.agents['function_generator'].execute({
                'test_cases': detailed.get('test_cases', []),
                'module': module,
                'feedback': feedback
            })

            if not functions:
                print("✗ Function regeneration failed")
                break

            # Re-optimize with Agent 7
            optimized = self.agents['code_optimizer'].execute({
                'functions': functions.get('functions', []),
                'automation_catalog': automation_catalog,
                'module': module,
                'feedback': feedback
            })

            if not optimized:
                print("✗ Code re-optimization failed")
                break

            # Regenerate test files with Agent 8
            test_files = self.agents['test_generator'].execute({
                'module': module,
                'test_cases': detailed.get('test_cases', []),
                'page_object_code': optimized.get('page_object_code', ''),
                'feedback': feedback
            })

            if not test_files:
                print("✗ Test file regeneration failed")
                break

            print(f"✓ Code regenerated with feedback")

        return test_files

    def _write_output_files(self, test_files: Dict[str, Any]) -> Dict[str, Any]:
        """
        Write generated files to disk

        Args:
            test_files: Generated test files data

        Returns:
            Result summary
        """
        print("\n" + "=" * 80)
        print("Writing Output Files")
        print("=" * 80)

        result = {
            'files_created': [],
            'dry_run': self.dry_run
        }

        # Page object file
        page_file = self.pages_dir / test_files.get('page_object_file_name', 'page.py')
        page_code = test_files.get('page_object_code', '')

        # Test file
        test_file = self.tests_dir / test_files.get('test_file_name', 'test.py')
        test_code = test_files.get('test_file_code', '')

        if self.dry_run:
            print("\n[DRY RUN MODE - Files not written to disk]\n")
            print(f"Would create: {page_file}")
            print(f"Would create: {test_file}")

            # Show complete generated code
            print("\n" + "=" * 80)
            print("📄 COMPLETE GENERATED PAGE OBJECT CODE")
            print("=" * 80)
            print(page_code)
            print("\n" + "=" * 80)
            print("🧪 COMPLETE GENERATED TEST FILE CODE")
            print("=" * 80)
            print(test_code)

            result['page_object_preview'] = page_code[:500] + "..." if len(page_code) > 500 else page_code
            result['test_file_preview'] = test_code[:500] + "..." if len(test_code) > 500 else test_code

        else:
            # Write page object
            with open(page_file, 'w') as f:
                f.write(page_code)
            print(f"✓ Created: {page_file}")
            result['files_created'].append(str(page_file))

            # Write test file
            with open(test_file, 'w') as f:
                f.write(test_code)
            print(f"✓ Created: {test_file}")
            result['files_created'].append(str(test_file))

            # Auto-format if enabled
            if self.auto_format:
                self._format_files([page_file, test_file])

        return result

    def _format_files(self, files: list):
        """
        Format Python files using black

        Args:
            files: List of file paths
        """
        try:
            import subprocess
            for file in files:
                subprocess.run(['black', str(file)], check=False, capture_output=True)
            print("✓ Files formatted with black")
        except Exception:
            # Black not installed or failed
            pass

    def run(self, module: str, prompt: str, force_refresh: bool = False) -> Dict[str, Any]:
        """
        Run complete pipeline

        Args:
            module: Module name
            prompt: Human-readable test description
            force_refresh: Force refresh catalogs

        Returns:
            Result summary
        """
        print("\n" + "=" * 80)
        print("MULTI-AGENT TEST GENERATION PIPELINE")
        print("=" * 80)

        # Initialize catalogs
        self.initialize_catalogs(force_refresh=force_refresh)

        # Generate tests
        result = self.generate_tests(module, prompt)

        print("\n" + "=" * 80)
        print("PIPELINE COMPLETE")
        print("=" * 80)

        # Show final statistics
        print("\n📊 Final Statistics:")
        print(f"  Module: {module}")
        print(f"  Input Prompt: \"{prompt}\"")

        if result.get('files_created'):
            print(f"\n✅ Files Created:")
            for file in result['files_created']:
                print(f"  - {file}")
        elif result.get('dry_run'):
            print(f"\n🔍 Mode: DRY RUN")
            print("  Review the generated code above")
            print("  Run with --no-dry-run to create files")

        print(f"\n⏱️  Execution completed successfully")

        return result
