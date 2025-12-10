#!/usr/bin/env python3
"""
Enhanced Repository Scanner Agent
Addresses the limitation of accurate selector extraction and comprehensive test case discovery

Key Improvements:
1. Real .res/.tsx file parsing
2. Actual component structure analysis
3. Form field discovery with all properties
4. Test ID and CSS class extraction
"""

import re
import os
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class EnhancedRepositoryScanner(LayeredAgent):
    """
    Enhanced Repository Scanner - Addresses Missing Test Cases Issue

    NEW CAPABILITIES:
    - Real ReScript/React file parsing
    - Comprehensive form field discovery
    - Actual selector extraction
    - Component relationship mapping
    - Test scenario inference from code patterns
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Enhanced Repository Scanner"""

        agent_config = AgentConfig(
            layer=AgentLayer.INGESTION,
            dependencies=[],
            max_concurrent_tasks=3,
            timeout_seconds=300
        )

        capabilities = [
            AgentCapability(
                name="deep_component_analysis",
                description="Deep analysis of components with form field discovery",
                input_schema={
                    "type": "object",
                    "properties": {
                        "repository_path": {"type": "string"},
                        "target_module": {"type": "string"}
                    },
                    "required": ["repository_path"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "deep_analysis_id": {"type": "string"},
                        "comprehensive_components": {"type": "array"},
                        "form_field_mappings": {"type": "object"},
                        "selector_strategies": {"type": "object"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="enhanced_repository_scanner",
            agent_name="Enhanced Repository Scanner",
            config=agent_config,
            capabilities=capabilities
        )

        # Enhanced analysis patterns
        self.rescript_patterns = {
            "component_definition": r"@react\.component\s+let\s+(\w+)\s*=",
            "props_definition": r"let\s+make\s*=\s*\(([^)]*)\)",
            "jsx_elements": r"<(\w+)([^>]*)>",
            "data_testid": r'data-testid="([^"]*)"',
            "css_classes": r'className="([^"]*)"',
            "form_fields": r'<input[^>]*name="([^"]*)"[^>]*>',
            "event_handlers": r'on(\w+)=\{([^}]*)\}',
            "state_hooks": r'React\.useState\(([^)]*)\)',
            "api_calls": r'\.(\w*[Aa]pi\w*)\.',
        }

        self.react_patterns = {
            "component_definition": r"(?:export\s+)?(?:default\s+)?(?:function|const)\s+(\w+)",
            "props_interface": r"interface\s+(\w+Props)\s*\{([^}]*)\}",
            "form_fields": r'<input[^>]*name=["\']([^"\']*)["\'][^>]*>',
            "data_testid": r'data-testid=["\']([^"\']*)["\']',
            "css_modules": r'styles\.(\w+)',
            "state_hooks": r'useState\(([^)]*)\)',
            "effect_hooks": r'useEffect\(([^,]*),([^)]*)\)',
        }

        logger.info("🔍 Enhanced Repository Scanner initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "deep_component_analysis":
                    return self._handle_deep_analysis_request(message)

        except Exception as e:
            logger.error(f"❌ Enhanced Repository Scanner error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_deep_analysis_request(self, message: AgentMessage) -> AgentMessage:
        """Handle deep component analysis request"""
        content = message.content
        payload = content.get("payload", {})

        repository_path = payload.get("repository_path")
        target_module = payload.get("target_module")

        if not repository_path:
            return self._create_error_response(message, "repository_path is required")

        logger.info(f"🔍 Starting deep analysis of repository: {repository_path}")

        try:
            deep_analysis = self._perform_deep_analysis(repository_path, target_module)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send to Enhanced Component Analyzer
            return AgentMessage(
                id=f"deep_analysis_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="enhanced_component_analyzer",
                message_type=MessageType.REQUEST,
                content={
                    "action": "analyze_comprehensive_components",
                    "payload": {
                        "deep_analysis": deep_analysis,
                        "repository_path": repository_path,
                        "target_module": target_module
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Deep analysis failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _perform_deep_analysis(self, repository_path: str, target_module: Optional[str] = None) -> Dict[str, Any]:
        """Perform comprehensive repository analysis"""

        deep_analysis_id = f"deep_analysis_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        logger.info(f"🔍 Performing deep analysis for module: {target_module}")

        # Discover all relevant files
        relevant_files = self._discover_relevant_files(repository_path, target_module)
        logger.info(f"📁 Found {len(relevant_files)} relevant files")

        # Analyze each file comprehensively
        comprehensive_components = []
        for file_path in relevant_files:
            try:
                component_analysis = self._analyze_file_comprehensively(file_path)
                if component_analysis:
                    comprehensive_components.append(component_analysis)
            except Exception as e:
                logger.warning(f"⚠️ Failed to analyze {file_path}: {e}")
                continue

        # Extract form field mappings
        form_field_mappings = self._extract_form_field_mappings(comprehensive_components, target_module)

        # Generate selector strategies
        selector_strategies = self._generate_selector_strategies(comprehensive_components)

        # Infer test scenarios from code patterns
        inferred_test_scenarios = self._infer_test_scenarios_from_code(comprehensive_components, target_module)

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        deep_analysis = {
            "deep_analysis_id": deep_analysis_id,
            "repository_path": repository_path,
            "target_module": target_module,
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "files_analyzed": len(relevant_files),
            "comprehensive_components": comprehensive_components,
            "form_field_mappings": form_field_mappings,
            "selector_strategies": selector_strategies,
            "inferred_test_scenarios": inferred_test_scenarios,
            "analysis_metadata": {
                "total_components": len(comprehensive_components),
                "total_form_fields": sum(len(c.get("form_fields", {})) for c in comprehensive_components),
                "total_selectors": sum(len(c.get("selectors", {})) for c in comprehensive_components),
                "components_with_forms": len([c for c in comprehensive_components if c.get("form_fields")])
            }
        }

        logger.info(f"✅ Deep analysis completed: {len(comprehensive_components)} components in {analysis_duration:.2f}s")
        return deep_analysis

    def _discover_relevant_files(self, repository_path: str, target_module: Optional[str] = None) -> List[str]:
        """Discover all files relevant to the target module"""
        relevant_files = []
        repo_path = Path(repository_path)

        if not repo_path.exists():
            logger.warning(f"⚠️ Repository path does not exist: {repository_path}")
            return relevant_files

        # Define file patterns to search
        patterns = ["**/*.res", "**/*.resi", "**/*.tsx", "**/*.ts", "**/*.jsx", "**/*.js"]

        for pattern in patterns:
            for file_path in repo_path.glob(pattern):
                if self._is_relevant_file(file_path, target_module):
                    relevant_files.append(str(file_path))

        return sorted(relevant_files)

    def _is_relevant_file(self, file_path: Path, target_module: Optional[str] = None) -> bool:
        """Check if file is relevant to target module"""
        # Skip certain directories
        skip_dirs = {"node_modules", "dist", "build", ".git", "__pycache__", "coverage"}
        if any(skip_dir in file_path.parts for skip_dir in skip_dirs):
            return False

        # If target module specified, focus on related files
        if target_module:
            file_content = file_path.name.lower()
            module_keywords = target_module.lower()

            # Check if file is related to the target module
            if module_keywords in file_content or module_keywords.replace("_", "") in file_content:
                return True

            # Check file content for module references
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read().lower()
                    if target_module.lower() in content:
                        return True
            except Exception:
                pass

        return True  # Include all files if no specific module or if general analysis

    def _analyze_file_comprehensively(self, file_path: str) -> Optional[Dict[str, Any]]:
        """Analyze a single file comprehensively"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            file_ext = Path(file_path).suffix
            is_rescript = file_ext in ['.res', '.resi']

            patterns = self.rescript_patterns if is_rescript else self.react_patterns

            analysis = {
                "file_path": file_path,
                "file_type": "rescript" if is_rescript else "react",
                "component_name": self._extract_component_name(content, patterns),
                "props": self._extract_props(content, patterns),
                "form_fields": self._extract_form_fields(content, patterns),
                "selectors": self._extract_selectors(content, patterns),
                "event_handlers": self._extract_event_handlers(content, patterns),
                "state_management": self._extract_state_management(content, patterns),
                "api_interactions": self._extract_api_interactions(content, patterns),
                "validation_patterns": self._extract_validation_patterns(content),
                "test_hints": self._extract_test_hints(content)
            }

            # Only return if component found
            if analysis["component_name"]:
                return analysis

        except Exception as e:
            logger.warning(f"⚠️ Error analyzing {file_path}: {e}")

        return None

    def _extract_component_name(self, content: str, patterns: Dict[str, str]) -> Optional[str]:
        """Extract component name from file content"""
        match = re.search(patterns["component_definition"], content)
        return match.group(1) if match else None

    def _extract_props(self, content: str, patterns: Dict[str, str]) -> Dict[str, Any]:
        """Extract component props with their types and defaults"""
        props = {}

        # Extract props from function definition
        if "props_definition" in patterns:
            match = re.search(patterns["props_definition"], content)
            if match:
                props_string = match.group(1)
                # Parse individual props
                prop_matches = re.findall(r'~?(\w+)(?:\s*:\s*(\w+(?:\.\w+)*))?(?:\s*=\s*([^,]*))?', props_string)
                for prop_match in prop_matches:
                    prop_name, prop_type, default_value = prop_match
                    props[prop_name] = {
                        "type": prop_type or "unknown",
                        "default": default_value.strip() if default_value else None,
                        "required": not bool(default_value)
                    }

        # Extract from TypeScript interface
        if "props_interface" in patterns:
            interface_matches = re.findall(patterns["props_interface"], content)
            for interface_match in interface_matches:
                interface_name, interface_body = interface_match
                if "Props" in interface_name:
                    prop_lines = re.findall(r'(\w+)(\??)\s*:\s*([^;]+)', interface_body)
                    for prop_name, optional_marker, prop_type in prop_lines:
                        props[prop_name] = {
                            "type": prop_type.strip(),
                            "required": not bool(optional_marker),
                            "from_interface": interface_name
                        }

        return props

    def _extract_form_fields(self, content: str, patterns: Dict[str, str]) -> Dict[str, Any]:
        """Extract comprehensive form field information"""
        form_fields = {}

        # Find all form inputs
        input_matches = re.findall(patterns["form_fields"], content, re.IGNORECASE)
        for field_name in input_matches:
            # Extract detailed field info
            field_pattern = rf'<input[^>]*name=["\']?{re.escape(field_name)}["\']?[^>]*>'
            field_match = re.search(field_pattern, content, re.IGNORECASE)

            if field_match:
                field_html = field_match.group(0)
                field_info = {
                    "name": field_name,
                    "type": self._extract_attribute(field_html, "type") or "text",
                    "required": "required" in field_html.lower(),
                    "placeholder": self._extract_attribute(field_html, "placeholder"),
                    "data_testid": self._extract_attribute(field_html, "data-testid"),
                    "css_classes": self._extract_attribute(field_html, "class"),
                    "validation": self._extract_field_validation(content, field_name)
                }

                # Extract options for select fields
                if field_info["type"] == "select" or "select" in field_html.lower():
                    field_info["options"] = self._extract_select_options(content, field_name)

                form_fields[field_name] = field_info

        # Look for other form elements (textarea, select, etc.)
        other_form_elements = [
            ("textarea", r'<textarea[^>]*name=["\']([^"\']*)["\'][^>]*>'),
            ("select", r'<select[^>]*name=["\']([^"\']*)["\'][^>]*>')
        ]

        for element_type, pattern in other_form_elements:
            matches = re.findall(pattern, content, re.IGNORECASE)
            for field_name in matches:
                if field_name not in form_fields:
                    form_fields[field_name] = {
                        "name": field_name,
                        "type": element_type,
                        "data_testid": self._find_testid_for_field(content, field_name),
                        "css_classes": self._find_classes_for_field(content, field_name)
                    }

        return form_fields

    def _extract_selectors(self, content: str, patterns: Dict[str, str]) -> Dict[str, List[str]]:
        """Extract all possible selectors from content"""
        selectors = {}

        # Extract data-testid attributes
        testid_matches = re.findall(patterns["data_testid"], content)
        if testid_matches:
            selectors["data_testids"] = [f'[data-testid="{testid}"]' for testid in testid_matches]

        # Extract CSS classes
        class_matches = re.findall(patterns["css_classes"], content)
        if class_matches:
            all_classes = []
            for class_string in class_matches:
                classes = class_string.split()
                all_classes.extend([f".{cls}" for cls in classes if cls])
            selectors["css_classes"] = list(set(all_classes))

        # Extract CSS modules (if present)
        if "css_modules" in patterns:
            module_matches = re.findall(patterns["css_modules"], content)
            if module_matches:
                selectors["css_modules"] = [f".{cls}" for cls in module_matches]

        return selectors

    def _extract_event_handlers(self, content: str, patterns: Dict[str, str]) -> Dict[str, Any]:
        """Extract event handlers and their patterns"""
        handlers = {}

        handler_matches = re.findall(patterns["event_handlers"], content)
        for event_type, handler_code in handler_matches:
            handlers[event_type.lower()] = {
                "event": event_type,
                "handler_code": handler_code.strip(),
                "async": "async" in handler_code or "await" in handler_code
            }

        return handlers

    def _extract_state_management(self, content: str, patterns: Dict[str, str]) -> Dict[str, Any]:
        """Extract state management patterns"""
        state_info = {"useState_hooks": [], "other_hooks": []}

        # Extract useState hooks
        state_matches = re.findall(patterns["state_hooks"], content)
        for state_match in state_matches:
            state_info["useState_hooks"].append({
                "initial_value": state_match.strip(),
                "inferred_type": self._infer_state_type(state_match)
            })

        # Extract other hooks (useEffect, etc.)
        if "effect_hooks" in patterns:
            effect_matches = re.findall(patterns["effect_hooks"], content)
            for effect_body, dependencies in effect_matches:
                state_info["other_hooks"].append({
                    "type": "useEffect",
                    "dependencies": dependencies.strip(),
                    "has_cleanup": "return" in effect_body
                })

        return state_info

    def _extract_api_interactions(self, content: str, patterns: Dict[str, str]) -> List[str]:
        """Extract API interaction patterns"""
        api_calls = re.findall(patterns["api_calls"], content)
        return list(set(api_calls))

    def _extract_validation_patterns(self, content: str) -> Dict[str, Any]:
        """Extract validation patterns and rules"""
        validation = {
            "client_side_validation": [],
            "error_handling": [],
            "required_fields": []
        }

        # Look for validation patterns
        validation_patterns = [
            r'validate(\w*)',
            r'isValid(\w*)',
            r'error(\w*)',
            r'required.*=.*true'
        ]

        for pattern in validation_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            if matches:
                validation["client_side_validation"].extend(matches)

        # Look for error handling
        error_patterns = [
            r'catch\s*\([^)]*\)',
            r'\.error\s*\(',
            r'throw\s+new\s+Error'
        ]

        for pattern in error_patterns:
            if re.search(pattern, content, re.IGNORECASE):
                validation["error_handling"].append(pattern)

        return validation

    def _extract_test_hints(self, content: str) -> Dict[str, Any]:
        """Extract hints that suggest what should be tested"""
        hints = {
            "conditional_rendering": [],
            "user_interactions": [],
            "async_operations": [],
            "form_submissions": []
        }

        # Conditional rendering
        if_patterns = re.findall(r'\{([^}]*\?[^}]*:[^}]*)\}', content)
        hints["conditional_rendering"] = if_patterns

        # User interactions
        interaction_patterns = re.findall(r'on(Click|Change|Submit|Focus|Blur)\s*=', content, re.IGNORECASE)
        hints["user_interactions"] = list(set(interaction_patterns))

        # Async operations
        async_patterns = re.findall(r'(await|\.then\(|Promise|fetch\()', content)
        hints["async_operations"] = list(set(async_patterns))

        # Form submissions
        if "onSubmit" in content or "type=\"submit\"" in content:
            hints["form_submissions"].append("form_submission_detected")

        return hints

    def _extract_form_field_mappings(self, components: List[Dict[str, Any]], target_module: Optional[str]) -> Dict[str, Any]:
        """Extract comprehensive form field mappings"""
        mappings = {}

        for component in components:
            component_name = component.get("component_name")
            form_fields = component.get("form_fields", {})

            if form_fields and (not target_module or target_module.lower() in component_name.lower()):
                mappings[component_name] = {
                    "form_fields": form_fields,
                    "field_count": len(form_fields),
                    "required_fields": [name for name, field in form_fields.items() if field.get("required")],
                    "optional_fields": [name for name, field in form_fields.items() if not field.get("required")],
                    "field_types": {name: field.get("type", "text") for name, field in form_fields.items()},
                    "validation_rules": {name: field.get("validation") for name, field in form_fields.items() if field.get("validation")}
                }

        return mappings

    def _generate_selector_strategies(self, components: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate comprehensive selector strategies"""
        strategies = {}

        for component in components:
            component_name = component.get("component_name")
            selectors = component.get("selectors", {})
            form_fields = component.get("form_fields", {})

            if selectors or form_fields:
                component_strategies = {}

                # For each form field, create selector strategies
                for field_name, field_info in form_fields.items():
                    field_strategies = []

                    # Priority 1: data-testid
                    if field_info.get("data_testid"):
                        field_strategies.append(f'[data-testid="{field_info["data_testid"]}"]')

                    # Priority 2: name attribute
                    field_strategies.append(f'input[name="{field_name}"]')

                    # Priority 3: type + name
                    if field_info.get("type"):
                        field_strategies.append(f'input[type="{field_info["type"]}"][name="{field_name}"]')

                    # Priority 4: CSS classes
                    if field_info.get("css_classes"):
                        classes = field_info["css_classes"].split()
                        class_selector = "." + ".".join(classes)
                        field_strategies.append(class_selector)

                    # Priority 5: placeholder-based
                    if field_info.get("placeholder"):
                        field_strategies.append(f'input[placeholder="{field_info["placeholder"]}"]')

                    component_strategies[field_name] = {
                        "primary": field_strategies[0] if field_strategies else f'input[name="{field_name}"]',
                        "fallbacks": field_strategies[1:],
                        "xpath": f'//input[@name="{field_name}"]'
                    }

                strategies[component_name] = component_strategies

        return strategies

    def _infer_test_scenarios_from_code(self, components: List[Dict[str, Any]], target_module: Optional[str]) -> List[Dict[str, Any]]:
        """Infer comprehensive test scenarios from code analysis"""
        scenarios = []

        for component in components:
            component_name = component.get("component_name", "")

            if not target_module or target_module.lower() in component_name.lower():
                # Generate scenarios based on form fields
                form_fields = component.get("form_fields", {})
                if form_fields:
                    scenarios.extend(self._generate_form_testing_scenarios(component_name, form_fields))

                # Generate scenarios based on event handlers
                event_handlers = component.get("event_handlers", {})
                if event_handlers:
                    scenarios.extend(self._generate_interaction_scenarios(component_name, event_handlers))

                # Generate scenarios based on conditional rendering
                test_hints = component.get("test_hints", {})
                if test_hints.get("conditional_rendering"):
                    scenarios.extend(self._generate_conditional_scenarios(component_name, test_hints))

                # Generate scenarios based on async operations
                if test_hints.get("async_operations"):
                    scenarios.extend(self._generate_async_scenarios(component_name, test_hints))

        return scenarios

    def _generate_form_testing_scenarios(self, component_name: str, form_fields: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate comprehensive form testing scenarios"""
        scenarios = []

        # Required field validation scenarios
        required_fields = [name for name, field in form_fields.items() if field.get("required")]
        for field_name in required_fields:
            scenarios.append({
                "scenario_id": f"{component_name}_{field_name}_required_validation",
                "category": "field_validation",
                "priority": "high",
                "description": f"Test {field_name} required field validation in {component_name}",
                "test_steps": [
                    f"Open {component_name} form",
                    f"Fill all fields except {field_name}",
                    "Attempt form submission",
                    f"Verify validation error appears for {field_name}",
                    f"Fill {field_name} with valid data",
                    "Verify validation error disappears",
                    "Submit form successfully"
                ]
            })

        # Field type specific scenarios
        for field_name, field_info in form_fields.items():
            field_type = field_info.get("type", "text")

            if field_type == "select":
                scenarios.append({
                    "scenario_id": f"{component_name}_{field_name}_dropdown_testing",
                    "category": "field_interaction",
                    "priority": "medium",
                    "description": f"Test {field_name} dropdown functionality",
                    "test_steps": [
                        f"Open {component_name} form",
                        f"Click {field_name} dropdown",
                        "Verify dropdown opens with options",
                        "Select each available option",
                        "Verify selected option displays correctly"
                    ]
                })

            elif field_type == "number":
                scenarios.append({
                    "scenario_id": f"{component_name}_{field_name}_number_validation",
                    "category": "field_validation",
                    "priority": "medium",
                    "description": f"Test {field_name} number field validation",
                    "test_steps": [
                        f"Open {component_name} form",
                        f"Enter negative number in {field_name}",
                        "Verify validation behavior",
                        f"Enter zero in {field_name}",
                        "Verify validation behavior",
                        f"Enter decimal number in {field_name}",
                        "Verify accepted format",
                        f"Enter non-numeric text in {field_name}",
                        "Verify rejection of invalid input"
                    ]
                })

        return scenarios

    def _generate_interaction_scenarios(self, component_name: str, event_handlers: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate scenarios based on event handlers"""
        scenarios = []

        for event_type, handler_info in event_handlers.items():
            scenarios.append({
                "scenario_id": f"{component_name}_{event_type}_interaction",
                "category": "user_interaction",
                "priority": "medium",
                "description": f"Test {event_type} interaction in {component_name}",
                "test_steps": [
                    f"Navigate to {component_name}",
                    f"Trigger {event_type} event",
                    "Verify expected response/action occurs",
                    "Verify UI state changes appropriately"
                ]
            })

        return scenarios

    def _generate_conditional_scenarios(self, component_name: str, test_hints: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate scenarios for conditional rendering"""
        scenarios = []

        conditional_patterns = test_hints.get("conditional_rendering", [])
        for i, pattern in enumerate(conditional_patterns[:3]):  # Limit to top 3
            scenarios.append({
                "scenario_id": f"{component_name}_conditional_rendering_{i+1}",
                "category": "conditional_logic",
                "priority": "medium",
                "description": f"Test conditional rendering pattern in {component_name}",
                "test_steps": [
                    f"Navigate to {component_name}",
                    "Set up conditions for conditional rendering",
                    "Verify correct elements are shown/hidden",
                    "Toggle conditions",
                    "Verify UI updates appropriately"
                ]
            })

        return scenarios

    def _generate_async_scenarios(self, component_name: str, test_hints: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate scenarios for async operations"""
        scenarios = []

        async_patterns = test_hints.get("async_operations", [])
        if async_patterns:
            scenarios.append({
                "scenario_id": f"{component_name}_async_operations",
                "category": "async_behavior",
                "priority": "high",
                "description": f"Test async operations in {component_name}",
                "test_steps": [
                    f"Navigate to {component_name}",
                    "Trigger async operation",
                    "Verify loading state appears",
                    "Wait for operation completion",
                    "Verify success state",
                    "Test error scenarios",
                    "Verify error handling"
                ]
            })

        return scenarios

    # Helper methods
    def _extract_attribute(self, html: str, attribute: str) -> Optional[str]:
        """Extract attribute value from HTML string"""
        pattern = rf'{attribute}=["\']([^"\']*)["\']'
        match = re.search(pattern, html, re.IGNORECASE)
        return match.group(1) if match else None

    def _extract_field_validation(self, content: str, field_name: str) -> Optional[Dict[str, Any]]:
        """Extract validation rules for a specific field"""
        # Look for validation patterns related to this field
        validation_patterns = [
            rf'{field_name}.*required',
            rf'{field_name}.*validate',
            rf'{field_name}.*min.*=',
            rf'{field_name}.*max.*='
        ]

        validation_info = {}
        for pattern in validation_patterns:
            if re.search(pattern, content, re.IGNORECASE):
                # Extract more specific validation details
                validation_info["has_validation"] = True

        return validation_info if validation_info else None

    def _extract_select_options(self, content: str, field_name: str) -> List[str]:
        """Extract options for select fields"""
        # Look for option patterns
        option_pattern = rf'<option[^>]*value=["\']([^"\']*)["\'][^>]*>'
        options = re.findall(option_pattern, content, re.IGNORECASE)
        return options

    def _find_testid_for_field(self, content: str, field_name: str) -> Optional[str]:
        """Find data-testid for a specific field"""
        # Look for data-testid near field definition
        field_section_pattern = rf'{field_name}[^>]*data-testid=["\']([^"\']*)["\']'
        match = re.search(field_section_pattern, content, re.IGNORECASE)
        return match.group(1) if match else None

    def _find_classes_for_field(self, content: str, field_name: str) -> Optional[str]:
        """Find CSS classes for a specific field"""
        field_section_pattern = rf'{field_name}[^>]*class=["\']([^"\']*)["\']'
        match = re.search(field_section_pattern, content, re.IGNORECASE)
        return match.group(1) if match else None

    def _infer_state_type(self, initial_value: str) -> str:
        """Infer state type from initial value"""
        if initial_value.strip() in ["true", "false"]:
            return "boolean"
        elif initial_value.strip().isdigit():
            return "number"
        elif initial_value.strip().startswith('"') or initial_value.strip().startswith("'"):
            return "string"
        elif initial_value.strip().startswith("["):
            return "array"
        elif initial_value.strip().startswith("{"):
            return "object"
        else:
            return "unknown"

    def _notify_completion(self, correlation_id: Optional[str], success: bool) -> None:
        """Notify orchestrator of task completion"""
        self.send_message(
            receiver_id="orchestrator",
            message_type=MessageType.NOTIFICATION,
            content={
                "event": "task_completed",
                "task_id": correlation_id,
                "success": success
            },
            correlation_id=correlation_id
        )

    def _create_error_response(self, original_message: AgentMessage, error_msg: str) -> AgentMessage:
        """Create error response message"""
        return AgentMessage(
            id=f"error_{int(datetime.now().timestamp())}",
            sender_id=self.agent_id,
            receiver_id=original_message.sender_id,
            message_type=MessageType.ERROR,
            content={
                "error": error_msg,
                "original_message_id": original_message.id
            },
            timestamp=datetime.now().isoformat(),
            correlation_id=original_message.correlation_id
        )