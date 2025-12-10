#!/usr/bin/env python3
"""
ReScript Code Analyzer Agent
Analyzes actual ReScript/React components from repository and vector DB
to extract precise selectors and comprehensive test scenarios

Key Advantages over Live DOM Extractor:
1. Faster - No browser automation needed
2. More accurate - Analyzes actual source code
3. Complete coverage - All components and scenarios
4. Vector DB integration - Leverages existing component storage
"""

import re
import ast
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Set, Tuple
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class ReScriptCodeAnalyzer(LayeredAgent):
    """
    ReScript Code Analyzer - Fast and Accurate Component Analysis

    CAPABILITIES:
    - Parse actual ReScript/React component files
    - Extract precise JSX structure and selectors
    - Discover all form fields with their properties
    - Generate comprehensive test scenarios from code patterns
    - Integrate with Vector DB for component relationships
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize ReScript Code Analyzer"""

        agent_config = AgentConfig(
            layer=AgentLayer.INGESTION,
            dependencies=["vector_store_manager"],
            max_concurrent_tasks=4,
            timeout_seconds=300
        )

        capabilities = [
            AgentCapability(
                name="analyze_rescript_components",
                description="Analyze ReScript components from vector DB and repository",
                input_schema={
                    "type": "object",
                    "properties": {
                        "vector_db_result": {"type": "object"},
                        "graph_db_result": {"type": "object"},
                        "target_module": {"type": "string"},
                        "repository_path": {"type": "string"}
                    },
                    "required": ["vector_db_result", "target_module"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "code_analysis_id": {"type": "string"},
                        "precise_selectors": {"type": "object"},
                        "comprehensive_form_fields": {"type": "object"},
                        "test_scenarios": {"type": "array"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="rescript_code_analyzer",
            agent_name="ReScript Code Analyzer",
            config=agent_config,
            capabilities=capabilities
        )

        # Enhanced ReScript parsing patterns
        self.rescript_patterns = {
            "component_definition": r"@react\.component\s+let\s+(\w+)\s*=",
            "props_definition": r"let\s+make\s*=\s*\(([^)]*)\)",
            "jsx_element": r"<(\w+)([^>]*?)(?:/>|>.*?</\1>)",
            "jsx_self_closing": r"<(\w+)([^>]*?)/?>",
            "attribute_pattern": r'(\w+)=\{?([^}\s>]+)\}?',
            "string_attribute": r'(\w+)="([^"]*)"',
            "data_testid": r'data-testid="([^"]*)"',
            "css_class": r'className=(?:\{[^}]*\}|"([^"]*)")',
            "css_modules": r'(\w+)\.(\w+)',
            "form_input": r'<input[^>]*?(?:name="([^"]*)"[^>]*?|[^>]*?)type="([^"]*)"[^>]*?>',
            "form_select": r'<select[^>]*?name="([^"]*)"[^>]*?>',
            "form_textarea": r'<textarea[^>]*?name="([^"]*)"[^>]*?>',
            "button_element": r'<button[^>]*?>(.*?)</button>',
            "onclick_handler": r'onClick=\{([^}]*)\}',
            "state_hook": r'React\.useState\(([^)]*)\)',
            "effect_hook": r'React\.useEffect\([^,]*,\s*\[[^\]]*\]\)',
            "conditional_render": r'\{([^}]*\?[^}]*:[^}]*)\}',
            "map_render": r'(\w+)\.map\(([^)]*)\)'
        }

        # ReScript-specific form field patterns
        self.form_field_patterns = {
            "input_with_props": r'<input[^>]*?value=\{([^}]*)\}[^>]*?onChange=\{([^}]*)\}[^>]*?>',
            "controlled_input": r'<input[^>]*?value=\{([^}]*)\}[^>]*?>',
            "form_validation": r'(?:validate|isValid|error)\w*',
            "required_field": r'required=\{?true\}?',
            "placeholder_text": r'placeholder="([^"]*)"',
            "input_type": r'type="([^"]*)"',
            "form_submission": r'onSubmit=\{([^}]*)\}',
            "form_reset": r'onReset=\{([^}]*)\}'
        }

        logger.info("📋 ReScript Code Analyzer initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "analyze_rescript_components":
                    return self._handle_rescript_analysis_request(message)

        except Exception as e:
            logger.error(f"❌ ReScript Code Analyzer error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_rescript_analysis_request(self, message: AgentMessage) -> AgentMessage:
        """Handle ReScript component analysis request"""
        content = message.content
        payload = content.get("payload", {})

        vector_db_result = payload.get("vector_db_result")
        graph_db_result = payload.get("graph_db_result")
        target_module = payload.get("target_module")
        repository_path = payload.get("repository_path")

        if not vector_db_result or not target_module:
            return self._create_error_response(message, "vector_db_result and target_module are required")

        logger.info(f"📋 Analyzing ReScript components for module: {target_module}")

        try:
            code_analysis = self._analyze_rescript_components(
                vector_db_result, graph_db_result, target_module, repository_path
            )

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send to Enhanced Test Planner
            return AgentMessage(
                id=f"code_analysis_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="enhanced_test_planner",
                message_type=MessageType.REQUEST,
                content={
                    "action": "generate_comprehensive_test_plan",
                    "payload": {
                        "code_analysis": code_analysis,
                        "target_module": target_module,
                        "vector_db_result": vector_db_result,
                        "graph_db_result": graph_db_result
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ ReScript analysis failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _analyze_rescript_components(self, vector_db_result: Dict[str, Any],
                                   graph_db_result: Optional[Dict[str, Any]],
                                   target_module: str,
                                   repository_path: Optional[str]) -> Dict[str, Any]:
        """Analyze ReScript components from vector DB and repository"""

        code_analysis_id = f"code_analysis_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        logger.info(f"📋 Starting ReScript code analysis for {target_module}")

        # Extract component data from vector DB
        component_data = self._extract_component_data_from_vector_db(vector_db_result, target_module)
        logger.info(f"🗃️ Extracted {len(component_data)} components from vector DB")

        # Analyze each component's source code
        analyzed_components = []
        for component in component_data:
            try:
                component_analysis = self._analyze_single_component(component, repository_path)
                if component_analysis:
                    analyzed_components.append(component_analysis)
            except Exception as e:
                logger.warning(f"⚠️ Failed to analyze component {component.get('name', 'unknown')}: {e}")
                continue

        # Generate precise selectors from analyzed components
        precise_selectors = self._generate_precise_selectors(analyzed_components, target_module)

        # Extract comprehensive form field mappings
        comprehensive_form_fields = self._extract_comprehensive_form_fields(analyzed_components, target_module)

        # Generate comprehensive test scenarios
        test_scenarios = self._generate_comprehensive_test_scenarios(analyzed_components, target_module)

        # Analyze component relationships from graph DB
        component_relationships = self._analyze_component_relationships(graph_db_result, analyzed_components)

        # Generate integration test scenarios
        integration_scenarios = self._generate_integration_scenarios(component_relationships, target_module)

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        code_analysis = {
            "code_analysis_id": code_analysis_id,
            "target_module": target_module,
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "components_analyzed": len(analyzed_components),
            "analyzed_components": analyzed_components,
            "precise_selectors": precise_selectors,
            "comprehensive_form_fields": comprehensive_form_fields,
            "test_scenarios": test_scenarios,
            "integration_scenarios": integration_scenarios,
            "component_relationships": component_relationships,
            "analysis_metadata": {
                "total_jsx_elements": sum(len(c.get("jsx_elements", [])) for c in analyzed_components),
                "total_form_fields": sum(len(c.get("form_fields", {})) for c in analyzed_components),
                "total_event_handlers": sum(len(c.get("event_handlers", {})) for c in analyzed_components),
                "total_state_hooks": sum(len(c.get("state_hooks", [])) for c in analyzed_components),
                "components_with_forms": len([c for c in analyzed_components if c.get("form_fields")]),
                "total_test_scenarios": len(test_scenarios) + len(integration_scenarios)
            }
        }

        logger.info(f"✅ ReScript analysis completed: {len(analyzed_components)} components, {len(test_scenarios)} scenarios in {analysis_duration:.2f}s")
        return code_analysis

    def _extract_component_data_from_vector_db(self, vector_db_result: Dict[str, Any], target_module: str) -> List[Dict[str, Any]]:
        """Extract relevant component data from vector DB result"""
        components = []

        # Extract from vector DB structure
        if "components" in vector_db_result:
            for component in vector_db_result["components"]:
                # Filter by target module
                if target_module.lower() in component.get("name", "").lower():
                    components.append({
                        "id": component.get("id"),
                        "name": component.get("name"),
                        "file_path": component.get("file_path"),
                        "source_code": component.get("source_code", ""),
                        "metadata": component.get("metadata", {}),
                        "props": component.get("props", []),
                        "jsx_content": component.get("jsx_content", "")
                    })

        # If no direct matches, look for related components
        if not components and "components" in vector_db_result:
            for component in vector_db_result["components"]:
                source_code = component.get("source_code", "").lower()
                if target_module.lower() in source_code:
                    components.append({
                        "id": component.get("id"),
                        "name": component.get("name"),
                        "file_path": component.get("file_path"),
                        "source_code": component.get("source_code", ""),
                        "metadata": component.get("metadata", {}),
                        "props": component.get("props", []),
                        "jsx_content": component.get("jsx_content", "")
                    })

        logger.info(f"📋 Found {len(components)} relevant components for {target_module}")
        return components

    def _analyze_single_component(self, component_data: Dict[str, Any], repository_path: Optional[str]) -> Optional[Dict[str, Any]]:
        """Analyze a single ReScript component in detail"""

        component_name = component_data.get("name", "Unknown")
        source_code = component_data.get("source_code", "")
        file_path = component_data.get("file_path", "")

        # If no source code in vector DB, try to read from file
        if not source_code and file_path and repository_path:
            try:
                full_file_path = Path(repository_path) / file_path
                if full_file_path.exists():
                    with open(full_file_path, 'r', encoding='utf-8') as f:
                        source_code = f.read()
            except Exception as e:
                logger.warning(f"⚠️ Could not read file {file_path}: {e}")

        if not source_code:
            logger.warning(f"⚠️ No source code available for component {component_name}")
            return None

        logger.info(f"📋 Analyzing component: {component_name}")

        analysis = {
            "component_name": component_name,
            "file_path": file_path,
            "source_code_length": len(source_code),
            "component_props": self._extract_component_props(source_code),
            "jsx_elements": self._extract_jsx_elements(source_code),
            "form_fields": self._extract_form_fields_from_code(source_code),
            "event_handlers": self._extract_event_handlers(source_code),
            "state_hooks": self._extract_state_hooks(source_code),
            "conditional_rendering": self._extract_conditional_rendering(source_code),
            "data_attributes": self._extract_data_attributes(source_code),
            "css_classes": self._extract_css_classes(source_code),
            "validation_patterns": self._extract_validation_patterns(source_code),
            "api_interactions": self._extract_api_interactions(source_code),
            "component_dependencies": self._extract_component_dependencies(source_code),
            "test_hints": self._extract_test_hints_from_code(source_code)
        }

        return analysis

    def _extract_component_props(self, source_code: str) -> Dict[str, Any]:
        """Extract component props with types and defaults"""
        props = {}

        # Extract from make function
        props_match = re.search(self.rescript_patterns["props_definition"], source_code)
        if props_match:
            props_string = props_match.group(1)

            # Parse individual props
            # Pattern: ~propName: type = defaultValue, ~propName2: type, etc.
            prop_pattern = r'~(\w+)(?:\s*:\s*([^=,)]+))?(?:\s*=\s*([^,)]+))?'
            prop_matches = re.findall(prop_pattern, props_string)

            for prop_name, prop_type, default_value in prop_matches:
                props[prop_name] = {
                    "name": prop_name,
                    "type": prop_type.strip() if prop_type else "unknown",
                    "default_value": default_value.strip() if default_value else None,
                    "required": not bool(default_value),
                    "inferred_usage": self._infer_prop_usage(source_code, prop_name)
                }

        return props

    def _extract_jsx_elements(self, source_code: str) -> List[Dict[str, Any]]:
        """Extract all JSX elements with their attributes"""
        jsx_elements = []

        # Find all JSX elements
        jsx_matches = re.findall(self.rescript_patterns["jsx_element"], source_code, re.DOTALL)
        self_closing_matches = re.findall(self.rescript_patterns["jsx_self_closing"], source_code)

        all_matches = jsx_matches + [(tag, attrs) for tag, attrs in self_closing_matches]

        for tag_name, attributes_string in all_matches:
            element = {
                "tag": tag_name,
                "attributes": self._parse_jsx_attributes(attributes_string),
                "is_form_element": tag_name.lower() in ["input", "select", "textarea", "button", "form"],
                "is_interactive": tag_name.lower() in ["button", "a", "input", "select", "textarea"],
                "selectors": self._generate_selectors_for_element(tag_name, attributes_string)
            }

            jsx_elements.append(element)

        return jsx_elements

    def _parse_jsx_attributes(self, attributes_string: str) -> Dict[str, str]:
        """Parse JSX attributes from attribute string"""
        attributes = {}

        # String attributes: name="value"
        string_matches = re.findall(self.rescript_patterns["string_attribute"], attributes_string)
        for attr_name, attr_value in string_matches:
            attributes[attr_name] = attr_value

        # Expression attributes: name={value}
        expr_matches = re.findall(r'(\w+)=\{([^}]*)\}', attributes_string)
        for attr_name, attr_value in expr_matches:
            attributes[attr_name] = f"{{{attr_value}}}"  # Keep expression format

        # Boolean attributes
        bool_matches = re.findall(r'\b(\w+)(?=\s|>|$)', attributes_string)
        for attr_name in bool_matches:
            if attr_name not in attributes and attr_name not in ["className", "onClick", "onChange"]:
                attributes[attr_name] = "true"

        return attributes

    def _extract_form_fields_from_code(self, source_code: str) -> Dict[str, Dict[str, Any]]:
        """Extract comprehensive form field information from ReScript code"""
        form_fields = {}

        # Find all input elements
        input_matches = re.findall(r'<input[^>]*?name="([^"]*)"[^>]*?>', source_code, re.IGNORECASE)

        for field_name in input_matches:
            field_info = self._analyze_form_field_in_code(source_code, field_name, "input")
            if field_info:
                form_fields[field_name] = field_info

        # Find select elements
        select_matches = re.findall(self.rescript_patterns["form_select"], source_code)
        for field_name in select_matches:
            field_info = self._analyze_form_field_in_code(source_code, field_name, "select")
            if field_info:
                form_fields[field_name] = field_info

        # Find textarea elements
        textarea_matches = re.findall(self.rescript_patterns["form_textarea"], source_code)
        for field_name in textarea_matches:
            field_info = self._analyze_form_field_in_code(source_code, field_name, "textarea")
            if field_info:
                form_fields[field_name] = field_info

        return form_fields

    def _analyze_form_field_in_code(self, source_code: str, field_name: str, field_type: str) -> Optional[Dict[str, Any]]:
        """Analyze a specific form field in the source code"""

        # Find the complete field definition
        field_pattern = rf'<{field_type}[^>]*?name="{re.escape(field_name)}"[^>]*?>'
        field_match = re.search(field_pattern, source_code, re.IGNORECASE | re.DOTALL)

        if not field_match:
            return None

        field_html = field_match.group(0)

        field_info = {
            "name": field_name,
            "type": field_type,
            "html_definition": field_html,
            "attributes": self._parse_jsx_attributes(field_html),
            "validation": self._extract_field_validation_from_code(source_code, field_name),
            "state_binding": self._find_state_binding_for_field(source_code, field_name),
            "event_handlers": self._find_event_handlers_for_field(source_code, field_name),
            "selectors": self._generate_field_selectors_from_code(field_html, field_name),
            "test_scenarios": self._generate_field_test_scenarios(field_name, field_type, field_html)
        }

        # Extract specific field properties
        attributes = field_info["attributes"]

        field_info.update({
            "required": "required" in attributes or self._is_field_required_in_code(source_code, field_name),
            "placeholder": attributes.get("placeholder"),
            "default_value": attributes.get("value") or attributes.get("defaultValue"),
            "min_length": attributes.get("minLength"),
            "max_length": attributes.get("maxLength"),
            "pattern": attributes.get("pattern"),
            "data_testid": attributes.get("data-testid"),
            "css_classes": attributes.get("className"),
            "aria_label": attributes.get("aria-label")
        })

        # For select fields, extract options
        if field_type == "select":
            field_info["options"] = self._extract_select_options_from_code(source_code, field_name)

        return field_info

    def _extract_event_handlers(self, source_code: str) -> Dict[str, Any]:
        """Extract event handlers from ReScript code"""
        handlers = {}

        # Common event handlers
        event_patterns = {
            "onClick": r'onClick=\{([^}]*)\}',
            "onChange": r'onChange=\{([^}]*)\}',
            "onSubmit": r'onSubmit=\{([^}]*)\}',
            "onFocus": r'onFocus=\{([^}]*)\}',
            "onBlur": r'onBlur=\{([^}]*)\}',
            "onKeyPress": r'onKeyPress=\{([^}]*)\}',
            "onKeyDown": r'onKeyDown=\{([^}]*)\}'
        }

        for event_name, pattern in event_patterns.items():
            matches = re.findall(pattern, source_code)
            if matches:
                handlers[event_name] = {
                    "count": len(matches),
                    "handlers": matches,
                    "async_operations": any("async" in match or "await" in match for match in matches)
                }

        return handlers

    def _extract_state_hooks(self, source_code: str) -> List[Dict[str, Any]]:
        """Extract React.useState hooks"""
        state_hooks = []

        state_matches = re.findall(self.rescript_patterns["state_hook"], source_code)
        for i, initial_value in enumerate(state_matches):
            state_hook = {
                "index": i,
                "initial_value": initial_value.strip(),
                "inferred_type": self._infer_state_type(initial_value),
                "usage_pattern": self._analyze_state_usage(source_code, i)
            }
            state_hooks.append(state_hook)

        return state_hooks

    def _extract_conditional_rendering(self, source_code: str) -> List[Dict[str, Any]]:
        """Extract conditional rendering patterns"""
        conditional_patterns = []

        # Ternary operators in JSX
        ternary_matches = re.findall(self.rescript_patterns["conditional_render"], source_code)
        for condition in ternary_matches:
            conditional_patterns.append({
                "type": "ternary",
                "condition": condition,
                "test_implication": "Should test both true and false conditions"
            })

        # Map operations (for list rendering)
        map_matches = re.findall(self.rescript_patterns["map_render"], source_code)
        for array_name, map_function in map_matches:
            conditional_patterns.append({
                "type": "list_render",
                "array": array_name,
                "map_function": map_function,
                "test_implication": "Should test with empty array, single item, and multiple items"
            })

        return conditional_patterns

    def _extract_data_attributes(self, source_code: str) -> Dict[str, List[str]]:
        """Extract data attributes for testing"""
        data_attributes = {
            "data_testid": [],
            "data_cy": [],
            "data_automation": [],
            "other_data": []
        }

        # Extract data-testid
        testid_matches = re.findall(r'data-testid="([^"]*)"', source_code)
        data_attributes["data_testid"] = list(set(testid_matches))

        # Extract data-cy (Cypress)
        cy_matches = re.findall(r'data-cy="([^"]*)"', source_code)
        data_attributes["data_cy"] = list(set(cy_matches))

        # Extract other data attributes
        data_matches = re.findall(r'data-(\w+)="([^"]*)"', source_code)
        for attr_name, attr_value in data_matches:
            if attr_name not in ["testid", "cy"]:
                data_attributes["other_data"].append(f"data-{attr_name}='{attr_value}'")

        return data_attributes

    def _extract_css_classes(self, source_code: str) -> Dict[str, Any]:
        """Extract CSS classes and styling patterns"""
        css_info = {
            "static_classes": [],
            "dynamic_classes": [],
            "css_modules": [],
            "conditional_classes": []
        }

        # Static className attributes
        static_matches = re.findall(r'className="([^"]*)"', source_code)
        for class_string in static_matches:
            css_info["static_classes"].extend(class_string.split())

        # Dynamic className with expressions
        dynamic_matches = re.findall(r'className=\{([^}]*)\}', source_code)
        css_info["dynamic_classes"] = dynamic_matches

        # CSS modules usage
        module_matches = re.findall(self.rescript_patterns["css_modules"], source_code)
        css_info["css_modules"] = [f"{module}.{class_name}" for module, class_name in module_matches]

        # Remove duplicates
        css_info["static_classes"] = list(set(css_info["static_classes"]))

        return css_info

    def _extract_validation_patterns(self, source_code: str) -> Dict[str, Any]:
        """Extract validation patterns from ReScript code"""
        validation = {
            "validation_functions": [],
            "error_handling": [],
            "form_validation": [],
            "field_validation": {}
        }

        # Find validation function calls
        validation_matches = re.findall(r'(validate\w*|isValid\w*|check\w*)\s*\(', source_code, re.IGNORECASE)
        validation["validation_functions"] = list(set(validation_matches))

        # Find error handling patterns
        error_patterns = [
            r'catch\s*\(',
            r'error\s*=>',
            r'Error\s*\(',
            r'\.error\s*\('
        ]

        for pattern in error_patterns:
            if re.search(pattern, source_code, re.IGNORECASE):
                validation["error_handling"].append(pattern)

        # Find form-specific validation
        form_validation_patterns = [
            r'required=\{?true\}?',
            r'min=\{?([^}]*)\}?',
            r'max=\{?([^}]*)\}?',
            r'pattern="([^"]*)"'
        ]

        for pattern in form_validation_patterns:
            matches = re.findall(pattern, source_code)
            if matches:
                validation["form_validation"].append({
                    "pattern": pattern,
                    "matches": matches
                })

        return validation

    def _extract_api_interactions(self, source_code: str) -> List[Dict[str, Any]]:
        """Extract API call patterns"""
        api_interactions = []

        # API call patterns
        api_patterns = [
            (r'fetch\s*\(\s*["\']([^"\']*)["\']', "fetch"),
            (r'axios\.\w+\s*\(\s*["\']([^"\']*)["\']', "axios"),
            (r'\.get\s*\(\s*["\']([^"\']*)["\']', "http_get"),
            (r'\.post\s*\(\s*["\']([^"\']*)["\']', "http_post"),
            (r'api\.\w+\s*\(\s*["\']([^"\']*)["\']', "api_call")
        ]

        for pattern, call_type in api_patterns:
            matches = re.findall(pattern, source_code, re.IGNORECASE)
            for url in matches:
                api_interactions.append({
                    "type": call_type,
                    "url": url,
                    "test_implication": "Should test success and error scenarios"
                })

        return api_interactions

    def _extract_component_dependencies(self, source_code: str) -> List[str]:
        """Extract imported components and dependencies"""
        dependencies = []

        # Import statements
        import_patterns = [
            r'from\s+["\']([^"\']*)["\']',
            r'import\s+[^"\']*from\s+["\']([^"\']*)["\']',
            r'require\s*\(\s*["\']([^"\']*)["\']'
        ]

        for pattern in import_patterns:
            matches = re.findall(pattern, source_code)
            dependencies.extend(matches)

        # Remove duplicates and system imports
        dependencies = list(set([dep for dep in dependencies if not dep.startswith('.')]))

        return dependencies

    def _extract_test_hints_from_code(self, source_code: str) -> Dict[str, Any]:
        """Extract hints for test generation from code patterns"""
        test_hints = {
            "user_interactions": [],
            "form_submissions": False,
            "async_operations": False,
            "conditional_logic": False,
            "list_rendering": False,
            "error_scenarios": [],
            "state_changes": False,
            "navigation": False
        }

        # User interactions
        if re.search(r'onClick=', source_code):
            test_hints["user_interactions"].append("click_events")
        if re.search(r'onChange=', source_code):
            test_hints["user_interactions"].append("input_changes")
        if re.search(r'onSubmit=', source_code):
            test_hints["form_submissions"] = True

        # Async operations
        if re.search(r'async|await|Promise|\.then\(', source_code):
            test_hints["async_operations"] = True

        # Conditional logic
        if re.search(r'\?[^}]*:', source_code):
            test_hints["conditional_logic"] = True

        # List rendering
        if re.search(r'\.map\(', source_code):
            test_hints["list_rendering"] = True

        # State changes
        if re.search(self.rescript_patterns["state_hook"], source_code):
            test_hints["state_changes"] = True

        # Navigation
        if re.search(r'href=|navigate|router', source_code, re.IGNORECASE):
            test_hints["navigation"] = True

        return test_hints

    def _generate_precise_selectors(self, analyzed_components: List[Dict[str, Any]], target_module: str) -> Dict[str, Any]:
        """Generate precise selectors based on actual component analysis"""
        selectors = {}

        for component in analyzed_components:
            component_name = component.get("component_name", "")

            if target_module.lower() in component_name.lower():
                component_selectors = {}

                # Generate selectors for form fields
                form_fields = component.get("form_fields", {})
                for field_name, field_info in form_fields.items():
                    field_selectors = field_info.get("selectors", {})
                    if field_selectors:
                        component_selectors[field_name] = field_selectors

                # Generate selectors from JSX elements
                jsx_elements = component.get("jsx_elements", [])
                for element in jsx_elements:
                    if element.get("is_interactive"):
                        element_selectors = element.get("selectors", {})
                        if element_selectors:
                            element_key = f"{element['tag']}_{len(component_selectors)}"
                            component_selectors[element_key] = element_selectors

                if component_selectors:
                    selectors[component_name] = component_selectors

        return selectors

    def _extract_comprehensive_form_fields(self, analyzed_components: List[Dict[str, Any]], target_module: str) -> Dict[str, Any]:
        """Extract comprehensive form field mappings"""
        form_fields_mapping = {}

        for component in analyzed_components:
            component_name = component.get("component_name", "")

            if target_module.lower() in component_name.lower():
                form_fields = component.get("form_fields", {})

                if form_fields:
                    form_fields_mapping[component_name] = {
                        "total_fields": len(form_fields),
                        "required_fields": [name for name, field in form_fields.items() if field.get("required")],
                        "optional_fields": [name for name, field in form_fields.items() if not field.get("required")],
                        "field_types": {name: field.get("type", "text") for name, field in form_fields.items()},
                        "validation_rules": {
                            name: field.get("validation", {})
                            for name, field in form_fields.items()
                            if field.get("validation")
                        },
                        "selectors": {
                            name: field.get("selectors", {})
                            for name, field in form_fields.items()
                        },
                        "detailed_fields": form_fields
                    }

        return form_fields_mapping

    def _generate_comprehensive_test_scenarios(self, analyzed_components: List[Dict[str, Any]], target_module: str) -> List[Dict[str, Any]]:
        """Generate comprehensive test scenarios from component analysis"""
        test_scenarios = []

        for component in analyzed_components:
            component_name = component.get("component_name", "")

            if target_module.lower() in component_name.lower():
                # Form testing scenarios
                form_fields = component.get("form_fields", {})
                if form_fields:
                    test_scenarios.extend(self._generate_form_testing_scenarios(component_name, form_fields))

                # Event handler scenarios
                event_handlers = component.get("event_handlers", {})
                if event_handlers:
                    test_scenarios.extend(self._generate_event_testing_scenarios(component_name, event_handlers))

                # State management scenarios
                state_hooks = component.get("state_hooks", [])
                if state_hooks:
                    test_scenarios.extend(self._generate_state_testing_scenarios(component_name, state_hooks))

                # Conditional rendering scenarios
                conditional_rendering = component.get("conditional_rendering", [])
                if conditional_rendering:
                    test_scenarios.extend(self._generate_conditional_testing_scenarios(component_name, conditional_rendering))

                # API interaction scenarios
                api_interactions = component.get("api_interactions", [])
                if api_interactions:
                    test_scenarios.extend(self._generate_api_testing_scenarios(component_name, api_interactions))

        return test_scenarios

    def _generate_form_testing_scenarios(self, component_name: str, form_fields: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate comprehensive form testing scenarios"""
        scenarios = []

        # Required field validation scenarios
        required_fields = [name for name, field in form_fields.items() if field.get("required")]
        for field_name in required_fields:
            scenarios.append({
                "scenario_id": f"{component_name}_{field_name}_required_validation",
                "category": "form_validation",
                "priority": "high",
                "component": component_name,
                "description": f"Test required validation for {field_name} field",
                "test_steps": [
                    f"Open {component_name}",
                    f"Leave {field_name} field empty",
                    "Fill other required fields",
                    "Attempt form submission",
                    f"Verify validation error appears for {field_name}",
                    f"Fill {field_name} with valid data",
                    "Verify validation error disappears",
                    "Submit form successfully"
                ],
                "selectors_needed": form_fields[field_name].get("selectors", {}),
                "test_data": {
                    "field_name": field_name,
                    "field_type": form_fields[field_name].get("type"),
                    "validation_rules": form_fields[field_name].get("validation", {})
                }
            })

        # Field type specific scenarios
        for field_name, field_info in form_fields.items():
            field_type = field_info.get("type", "text")

            if field_type == "select":
                scenarios.append({
                    "scenario_id": f"{component_name}_{field_name}_dropdown_functionality",
                    "category": "field_interaction",
                    "priority": "medium",
                    "component": component_name,
                    "description": f"Test {field_name} dropdown functionality",
                    "test_steps": [
                        f"Open {component_name}",
                        f"Click {field_name} dropdown",
                        "Verify dropdown opens",
                        "Verify all expected options are present",
                        "Select each option and verify selection",
                        "Verify form accepts selected values"
                    ],
                    "selectors_needed": field_info.get("selectors", {}),
                    "test_data": {
                        "field_name": field_name,
                        "field_type": field_type,
                        "options": field_info.get("options", [])
                    }
                })

            elif field_type in ["number", "email", "tel"]:
                scenarios.append({
                    "scenario_id": f"{component_name}_{field_name}_input_validation",
                    "category": "field_validation",
                    "priority": "medium",
                    "component": component_name,
                    "description": f"Test {field_name} {field_type} input validation",
                    "test_steps": [
                        f"Open {component_name}",
                        f"Enter invalid {field_type} in {field_name}",
                        "Verify validation feedback",
                        f"Enter valid {field_type} in {field_name}",
                        "Verify input is accepted",
                        "Submit form and verify success"
                    ],
                    "selectors_needed": field_info.get("selectors", {}),
                    "test_data": {
                        "field_name": field_name,
                        "field_type": field_type,
                        "validation_rules": field_info.get("validation", {})
                    }
                })

        # Form submission scenarios
        scenarios.append({
            "scenario_id": f"{component_name}_form_submission_success",
            "category": "form_submission",
            "priority": "high",
            "component": component_name,
            "description": f"Test successful form submission for {component_name}",
            "test_steps": [
                f"Open {component_name}",
                "Fill all required fields with valid data",
                "Fill optional fields as applicable",
                "Submit form",
                "Verify success feedback",
                "Verify form action completed successfully"
            ],
            "selectors_needed": {name: field.get("selectors", {}) for name, field in form_fields.items()},
            "test_data": {
                "all_fields": form_fields,
                "required_fields": [name for name, field in form_fields.items() if field.get("required")]
            }
        })

        return scenarios

    def _generate_event_testing_scenarios(self, component_name: str, event_handlers: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate event handler testing scenarios"""
        scenarios = []

        for event_type, handler_info in event_handlers.items():
            scenarios.append({
                "scenario_id": f"{component_name}_{event_type}_interaction",
                "category": "user_interaction",
                "priority": "medium",
                "component": component_name,
                "description": f"Test {event_type} interaction in {component_name}",
                "test_steps": [
                    f"Open {component_name}",
                    f"Trigger {event_type} event",
                    "Verify expected response occurs",
                    "Verify UI state updates correctly"
                ],
                "test_data": {
                    "event_type": event_type,
                    "handler_count": handler_info.get("count", 1),
                    "has_async": handler_info.get("async_operations", False)
                }
            })

        return scenarios

    def _generate_state_testing_scenarios(self, component_name: str, state_hooks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate state management testing scenarios"""
        scenarios = []

        if state_hooks:
            scenarios.append({
                "scenario_id": f"{component_name}_state_management",
                "category": "state_changes",
                "priority": "medium",
                "component": component_name,
                "description": f"Test state management in {component_name}",
                "test_steps": [
                    f"Open {component_name}",
                    "Verify initial state is correct",
                    "Trigger state changes through user interactions",
                    "Verify state updates are reflected in UI",
                    "Test state persistence if applicable"
                ],
                "test_data": {
                    "state_hooks_count": len(state_hooks),
                    "initial_values": [hook.get("initial_value") for hook in state_hooks]
                }
            })

        return scenarios

    def _generate_conditional_testing_scenarios(self, component_name: str, conditional_rendering: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate conditional rendering testing scenarios"""
        scenarios = []

        for i, condition in enumerate(conditional_rendering):
            scenarios.append({
                "scenario_id": f"{component_name}_conditional_rendering_{i+1}",
                "category": "conditional_logic",
                "priority": "medium",
                "component": component_name,
                "description": f"Test conditional rendering in {component_name}",
                "test_steps": [
                    f"Open {component_name}",
                    "Set up condition for true state",
                    "Verify elements are shown/hidden correctly",
                    "Set up condition for false state",
                    "Verify elements are shown/hidden correctly"
                ],
                "test_data": {
                    "condition_type": condition.get("type"),
                    "condition": condition.get("condition"),
                    "test_implication": condition.get("test_implication")
                }
            })

        return scenarios

    def _generate_api_testing_scenarios(self, component_name: str, api_interactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate API interaction testing scenarios"""
        scenarios = []

        if api_interactions:
            scenarios.append({
                "scenario_id": f"{component_name}_api_success_scenario",
                "category": "api_integration",
                "priority": "high",
                "component": component_name,
                "description": f"Test successful API interactions in {component_name}",
                "test_steps": [
                    f"Open {component_name}",
                    "Trigger API call through user action",
                    "Verify loading state appears",
                    "Verify successful response handling",
                    "Verify UI updates with response data"
                ],
                "test_data": {
                    "api_calls": api_interactions
                }
            })

            scenarios.append({
                "scenario_id": f"{component_name}_api_error_scenario",
                "category": "api_integration",
                "priority": "high",
                "component": component_name,
                "description": f"Test API error handling in {component_name}",
                "test_steps": [
                    f"Open {component_name}",
                    "Mock API to return error response",
                    "Trigger API call through user action",
                    "Verify error handling occurs",
                    "Verify appropriate error message shown"
                ],
                "test_data": {
                    "api_calls": api_interactions,
                    "error_scenarios": True
                }
            })

        return scenarios

    # Helper methods for detailed analysis

    def _infer_prop_usage(self, source_code: str, prop_name: str) -> str:
        """Infer how a prop is used in the component"""
        if re.search(rf'{prop_name}\s*=>\s*<', source_code):
            return "render_function"
        elif re.search(rf'onClick=\{{[^}}]*{prop_name}', source_code):
            return "event_handler"
        elif re.search(rf'value=\{{[^}}]*{prop_name}', source_code):
            return "form_value"
        elif re.search(rf'\{{{prop_name}\}}', source_code):
            return "display_value"
        else:
            return "unknown"

    def _generate_selectors_for_element(self, tag_name: str, attributes_string: str) -> Dict[str, str]:
        """Generate selector strategies for a JSX element"""
        selectors = {}
        attributes = self._parse_jsx_attributes(attributes_string)

        # Priority 1: data-testid
        if "data-testid" in attributes:
            selectors["primary"] = f'[data-testid="{attributes["data-testid"]}"]'

        # Priority 2: ID
        elif "id" in attributes:
            selectors["primary"] = f'#{attributes["id"]}'

        # Priority 3: name (for form elements)
        elif "name" in attributes and tag_name in ["input", "select", "textarea"]:
            selectors["primary"] = f'{tag_name}[name="{attributes["name"]}"]'

        # Priority 4: className
        elif "className" in attributes:
            class_names = attributes["className"].replace("{", "").replace("}", "").split()
            if class_names:
                selectors["primary"] = f'{tag_name}.{".".join(class_names)}'

        # Fallback: tag name
        else:
            selectors["primary"] = tag_name

        # Always provide fallback strategies
        fallbacks = []
        if "name" in attributes:
            fallbacks.append(f'{tag_name}[name="{attributes["name"]}"]')
        if "type" in attributes:
            fallbacks.append(f'{tag_name}[type="{attributes["type"]}"]')
        if "className" in attributes:
            fallbacks.append(f'{tag_name}[class*="{attributes["className"][:20]}"]')

        selectors["fallbacks"] = fallbacks

        return selectors

    def _generate_field_selectors_from_code(self, field_html: str, field_name: str) -> Dict[str, str]:
        """Generate selectors for form fields from their HTML definition"""
        selectors = {}
        attributes = self._parse_jsx_attributes(field_html)

        # Build selector priority
        if "data-testid" in attributes:
            selectors["primary"] = f'[data-testid="{attributes["data-testid"]}"]'
        elif "id" in attributes:
            selectors["primary"] = f'#{attributes["id"]}'
        elif "name" in attributes:
            selectors["primary"] = f'input[name="{attributes["name"]}"]'
        else:
            selectors["primary"] = f'input[placeholder="{attributes.get("placeholder", "")}"]'

        # Fallback selectors
        fallbacks = []
        if "name" in attributes:
            fallbacks.append(f'input[name="{attributes["name"]}"]')
        if "type" in attributes and "name" in attributes:
            fallbacks.append(f'input[type="{attributes["type"]}"][name="{attributes["name"]}"]')
        if "placeholder" in attributes:
            fallbacks.append(f'input[placeholder="{attributes["placeholder"]}"]')

        selectors["fallbacks"] = fallbacks
        selectors["xpath"] = f'//input[@name="{field_name}"]'

        return selectors

    def _extract_field_validation_from_code(self, source_code: str, field_name: str) -> Dict[str, Any]:
        """Extract validation rules for a specific field from source code"""
        validation = {}

        # Look for validation patterns related to this field
        field_patterns = [
            (rf'{field_name}.*required', "required"),
            (rf'{field_name}.*min.*=.*(\d+)', "min_value"),
            (rf'{field_name}.*max.*=.*(\d+)', "max_value"),
            (rf'{field_name}.*pattern="([^"]*)"', "pattern"),
        ]

        for pattern, validation_type in field_patterns:
            match = re.search(pattern, source_code, re.IGNORECASE)
            if match:
                validation[validation_type] = match.group(1) if match.groups() else True

        return validation

    def _find_state_binding_for_field(self, source_code: str, field_name: str) -> Optional[str]:
        """Find state binding for a form field"""
        # Look for value={someState} pattern near the field
        pattern = rf'name="{field_name}"[^>]*value=\{{([^}}]*)\}}'
        match = re.search(pattern, source_code)
        return match.group(1) if match else None

    def _find_event_handlers_for_field(self, source_code: str, field_name: str) -> List[str]:
        """Find event handlers associated with a form field"""
        handlers = []

        # Look for event handlers near the field definition
        field_section_pattern = rf'name="{field_name}"[^>]*'
        field_match = re.search(field_section_pattern, source_code)

        if field_match:
            # Extract the full input element
            start = field_match.start()
            # Find the end of the input element
            end = source_code.find('>', start) + 1
            field_html = source_code[start:end]

            # Extract event handlers from this field
            event_patterns = ["onChange", "onFocus", "onBlur", "onKeyPress"]
            for event in event_patterns:
                if event in field_html:
                    handlers.append(event)

        return handlers

    def _generate_field_test_scenarios(self, field_name: str, field_type: str, field_html: str) -> List[str]:
        """Generate specific test scenarios for a form field"""
        scenarios = []

        # Basic field interaction
        scenarios.append(f"Test {field_name} field interaction")

        # Type-specific scenarios
        if field_type == "email":
            scenarios.extend([
                f"Test {field_name} with invalid email format",
                f"Test {field_name} with valid email format"
            ])
        elif field_type == "number":
            scenarios.extend([
                f"Test {field_name} with non-numeric input",
                f"Test {field_name} with negative numbers",
                f"Test {field_name} with decimal numbers"
            ])

        # Required field scenarios
        if "required" in field_html:
            scenarios.append(f"Test {field_name} required validation")

        return scenarios

    def _is_field_required_in_code(self, source_code: str, field_name: str) -> bool:
        """Check if field is marked as required in source code"""
        patterns = [
            rf'name="{field_name}"[^>]*required',
            rf'required[^>]*name="{field_name}"'
        ]

        for pattern in patterns:
            if re.search(pattern, source_code, re.IGNORECASE):
                return True

        return False

    def _extract_select_options_from_code(self, source_code: str, field_name: str) -> List[Dict[str, str]]:
        """Extract options for select fields from source code"""
        options = []

        # Find the select element
        select_pattern = rf'<select[^>]*name="{field_name}"[^>]*>(.*?)</select>'
        select_match = re.search(select_pattern, source_code, re.DOTALL | re.IGNORECASE)

        if select_match:
            select_content = select_match.group(1)

            # Extract option elements
            option_pattern = r'<option[^>]*value="([^"]*)"[^>]*>(.*?)</option>'
            option_matches = re.findall(option_pattern, select_content, re.IGNORECASE)

            for value, text in option_matches:
                options.append({
                    "value": value,
                    "text": text.strip()
                })

        return options

    def _infer_state_type(self, initial_value: str) -> str:
        """Infer the type of state from its initial value"""
        initial_value = initial_value.strip()

        if initial_value in ["true", "false"]:
            return "boolean"
        elif initial_value.isdigit() or (initial_value.startswith('-') and initial_value[1:].isdigit()):
            return "number"
        elif initial_value.startswith('"') and initial_value.endswith('"'):
            return "string"
        elif initial_value.startswith('['):
            return "array"
        elif initial_value.startswith('{'):
            return "object"
        elif initial_value == "null":
            return "null"
        else:
            return "unknown"

    def _analyze_state_usage(self, source_code: str, state_index: int) -> str:
        """Analyze how state is used in the component"""
        # This is a simplified analysis - in a real implementation,
        # you'd want more sophisticated AST parsing
        if f"setState{state_index}" in source_code:
            return "explicit_setter"
        elif "onClick" in source_code:
            return "event_driven"
        elif "useEffect" in source_code:
            return "effect_driven"
        else:
            return "unknown"

    def _analyze_component_relationships(self, graph_db_result: Optional[Dict[str, Any]],
                                      analyzed_components: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze component relationships from graph database"""
        relationships = {
            "parent_child": [],
            "dependencies": [],
            "data_flow": []
        }

        if not graph_db_result:
            return relationships

        # Extract relationship data from graph DB
        graph_relationships = graph_db_result.get("relationships", [])

        for relationship in graph_relationships:
            rel_type = relationship.get("type", "")
            source = relationship.get("source", "")
            target = relationship.get("target", "")

            if rel_type == "imports":
                relationships["dependencies"].append({
                    "source": source,
                    "target": target,
                    "type": "import"
                })
            elif rel_type == "renders":
                relationships["parent_child"].append({
                    "parent": source,
                    "child": target,
                    "type": "component_usage"
                })

        return relationships

    def _generate_integration_scenarios(self, component_relationships: Dict[str, Any], target_module: str) -> List[Dict[str, Any]]:
        """Generate integration test scenarios based on component relationships"""
        integration_scenarios = []

        parent_child_relationships = component_relationships.get("parent_child", [])

        for relationship in parent_child_relationships:
            if target_module.lower() in relationship.get("parent", "").lower():
                integration_scenarios.append({
                    "scenario_id": f"integration_{relationship['parent']}_{relationship['child']}",
                    "category": "integration",
                    "priority": "medium",
                    "description": f"Test integration between {relationship['parent']} and {relationship['child']}",
                    "test_steps": [
                        f"Open {relationship['parent']}",
                        f"Verify {relationship['child']} renders correctly",
                        f"Test data flow from {relationship['parent']} to {relationship['child']}",
                        "Verify component interactions work correctly"
                    ],
                    "components_involved": [relationship['parent'], relationship['child']]
                })

        return integration_scenarios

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