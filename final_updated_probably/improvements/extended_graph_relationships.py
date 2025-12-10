#!/usr/bin/env python3
"""
Extended Graph Relationship Builders
Adds 16 additional relationship types to the base 7, for a total of 23+ relationships
"""

import re
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)


class ExtendedGraphRelationships:
    """Mixin class to add 16 additional relationship building methods"""

    def _build_export_relationships(self, counts: Dict):
        """Build EXPORTS relationships - module exports symbol"""
        try:
            components_collection = self.client.get_collection("components_detailed")
            all_components = components_collection.get()

            if all_components and all_components.get('metadatas'):
                for i, metadata in enumerate(all_components['metadatas']):
                    component_name = metadata.get('component_name', '')
                    file_path = metadata.get('file_path', '')

                    if component_name and file_path:
                        file_id = f"file:{file_path}"
                        export_id = f"export:{component_name}"

                        if file_id not in self.graph["nodes"]:
                            self._add_graph_node(file_id, "File", {"path": file_path})
                        if export_id not in self.graph["nodes"]:
                            self._add_graph_node(export_id, "Export", {"name": component_name})

                        self._add_relationship(file_id, "EXPORTS", export_id, {})
                        counts['EXPORTS'] += 1

        except Exception as e:
            logger.debug(f"EXPORTS relationship building failed: {e}")

    def _build_event_handler_relationships(self, counts: Dict):
        """Build LISTENS_TO, HANDLES, EMITS relationships from event handlers"""
        try:
            handlers_collection = self.client.get_collection("event_handlers_complete")
            all_handlers = handlers_collection.get()

            if all_handlers and all_handlers.get('metadatas'):
                for metadata in all_handlers['metadatas']:
                    component = metadata.get('component', '')
                    event_type = metadata.get('event', '')
                    handler_name = metadata.get('handler', '')

                    if component and event_type:
                        component_id = f"component:{component}"
                        event_id = f"event:{event_type}"

                        if component_id not in self.graph["nodes"]:
                            self._add_graph_node(component_id, "Component", {"name": component})
                        if event_id not in self.graph["nodes"]:
                            self._add_graph_node(event_id, "Event", {"type": event_type})

                        # LISTENS_TO: Component listens to event
                        self._add_relationship(component_id, "LISTENS_TO", event_id, {
                            "handler": handler_name
                        })
                        counts['LISTENS_TO'] += 1

                        # HANDLES: Component handles event with specific handler
                        if handler_name:
                            handler_id = f"handler:{component}:{handler_name}"
                            if handler_id not in self.graph["nodes"]:
                                self._add_graph_node(handler_id, "Handler", {"name": handler_name})

                            self._add_relationship(component_id, "HANDLES", handler_id, {
                                "event": event_type
                            })
                            counts['HANDLES'] += 1

                        # EMITS: Handler emits events (for state setters)
                        if 'set' in handler_name.lower():
                            emit_id = f"emit:{component}:{handler_name}"
                            if emit_id not in self.graph["nodes"]:
                                self._add_graph_node(emit_id, "StateChange", {"handler": handler_name})

                            self._add_relationship(handler_id if handler_name else component_id,
                                                  "EMITS", emit_id, {})
                            counts['EMITS'] += 1

        except Exception as e:
            logger.debug(f"Event handler relationships building failed: {e}")

    def _build_state_dependency_relationships(self, counts: Dict):
        """Build DEPENDS_ON, UPDATES, READS, WRITES relationships from state patterns"""
        try:
            state_collection = self.client.get_collection("state_patterns_complete")
            all_states = state_collection.get()

            if all_states and all_states.get('metadatas'):
                for metadata in all_states['metadatas']:
                    component = metadata.get('component', '')
                    state_name = metadata.get('state', '')
                    state_type = metadata.get('type', '')

                    if component and state_name:
                        component_id = f"component:{component}"
                        state_id = f"state:{component}:{state_name}"

                        if component_id not in self.graph["nodes"]:
                            self._add_graph_node(component_id, "Component", {"name": component})
                        if state_id not in self.graph["nodes"]:
                            self._add_graph_node(state_id, "State", {
                                "name": state_name,
                                "type": state_type
                            })

                        # DEPENDS_ON: Component depends on state
                        self._add_relationship(component_id, "DEPENDS_ON", state_id, {
                            "type": state_type
                        })
                        counts['DEPENDS_ON'] += 1

                        # READS: Component reads state value
                        self._add_relationship(component_id, "READS", state_id, {})
                        counts['READS'] += 1

                        # WRITES/UPDATES: Setter writes/updates state
                        setter_pattern = f"set{state_name}" if state_name[0].isupper() else f"set_{state_name}"
                        setter_id = f"handler:{component}:{setter_pattern}"
                        if setter_id not in self.graph["nodes"]:
                            self._add_graph_node(setter_id, "Setter", {"state": state_name})

                        self._add_relationship(setter_id, "WRITES", state_id, {})
                        self._add_relationship(setter_id, "UPDATES", state_id, {})
                        counts['WRITES'] += 1
                        counts['UPDATES'] += 1

        except Exception as e:
            logger.debug(f"State dependency relationships building failed: {e}")

    def _build_conditional_render_relationships(self, counts: Dict):
        """Build CONDITIONALLY_RENDERS and LOOPS_OVER relationships"""
        try:
            state_collection = self.client.get_collection("state_patterns_complete")
            all_states = state_collection.get()

            if all_states and all_states.get('metadatas'):
                for metadata in all_states['metadatas']:
                    component = metadata.get('component', '')
                    state_name = metadata.get('state', '')
                    state_type = metadata.get('type', '')

                    if component and state_name:
                        component_id = f"component:{component}"

                        # CONDITIONALLY_RENDERS: For conditional/modal states
                        if state_type in ['conditional', 'modal']:
                            rendered_id = f"conditional:{component}:{state_name}"
                            if rendered_id not in self.graph["nodes"]:
                                self._add_graph_node(rendered_id, "ConditionalUI", {
                                    "condition": state_name,
                                    "type": state_type
                                })

                            self._add_relationship(component_id, "CONDITIONALLY_RENDERS", rendered_id, {
                                "when": state_name,
                                "type": state_type
                            })
                            counts['CONDITIONALLY_RENDERS'] += 1

                        # LOOPS_OVER: For array states
                        if 'list' in state_name.lower() or 'array' in state_name.lower() or 'items' in state_name.lower():
                            list_id = f"list:{component}:{state_name}"
                            if list_id not in self.graph["nodes"]:
                                self._add_graph_node(list_id, "List", {"name": state_name})

                            self._add_relationship(component_id, "LOOPS_OVER", list_id, {})
                            counts['LOOPS_OVER'] += 1

        except Exception as e:
            logger.debug(f"Conditional render relationships building failed: {e}")

    def _build_api_post_relationships(self, counts: Dict):
        """Build POSTS_TO and SUBSCRIBES_TO relationships from API interactions"""
        try:
            api_collection = self.client.get_collection("api_interactions_complete")
            all_apis = api_collection.get()

            if all_apis and all_apis.get('metadatas'):
                for metadata in all_apis['metadatas']:
                    component = metadata.get('component', '')
                    endpoint = metadata.get('endpoint', '')
                    method = metadata.get('method', 'GET')

                    if component and endpoint:
                        component_id = f"component:{component}"
                        api_id = f"api:{endpoint}"

                        if component_id not in self.graph["nodes"]:
                            self._add_graph_node(component_id, "Component", {"name": component})
                        if api_id not in self.graph["nodes"]:
                            self._add_graph_node(api_id, "API", {"endpoint": endpoint})

                        # POSTS_TO: For POST/PUT/PATCH/DELETE
                        if method in ['POST', 'PUT', 'PATCH', 'DELETE']:
                            self._add_relationship(component_id, "POSTS_TO", api_id, {
                                "method": method
                            })
                            counts['POSTS_TO'] += 1

                        # SUBSCRIBES_TO: For WebSocket/SSE endpoints
                        if 'ws://' in endpoint or 'wss://' in endpoint or 'subscribe' in endpoint.lower():
                            self._add_relationship(component_id, "SUBSCRIBES_TO", api_id, {
                                "protocol": "websocket" if 'ws' in endpoint else "sse"
                            })
                            counts['SUBSCRIBES_TO'] += 1

        except Exception as e:
            logger.debug(f"API POST relationships building failed: {e}")

    def _build_selector_relationships(self, counts: Dict):
        """Build TARGETS and HAS_SELECTOR relationships from selectors collection"""
        try:
            selectors_collection = self.client.get_collection("selectors_verified_scored")
            all_selectors = selectors_collection.get()

            if all_selectors and all_selectors.get('metadatas'):
                for metadata in all_selectors['metadatas']:
                    field_name = metadata.get('field_name', '')
                    selector = metadata.get('selector', '')
                    component = metadata.get('component_name', '')
                    confidence = metadata.get('confidence', 0.7)

                    if field_name and selector and component:
                        field_id = f"field:{component}:{field_name}"
                        selector_id = f"selector:{selector}"

                        if field_id not in self.graph["nodes"]:
                            self._add_graph_node(field_id, "Field", {
                                "name": field_name,
                                "component": component
                            })
                        if selector_id not in self.graph["nodes"]:
                            self._add_graph_node(selector_id, "Selector", {"xpath": selector})

                        # HAS_SELECTOR: Field has selector
                        self._add_relationship(field_id, "HAS_SELECTOR", selector_id, {
                            "confidence": confidence
                        })
                        counts['HAS_SELECTOR'] += 1

                        # TARGETS: Selector targets element
                        element_id = f"element:{component}:{field_name}"
                        if element_id not in self.graph["nodes"]:
                            self._add_graph_node(element_id, "Element", {
                                "name": field_name,
                                "component": component
                            })

                        self._add_relationship(selector_id, "TARGETS", element_id, {
                            "confidence": confidence
                        })
                        counts['TARGETS'] += 1

        except Exception as e:
            logger.debug(f"Selector relationships building failed: {e}")

    def _build_function_call_relationships(self, counts: Dict):
        """Build CALLS and INVOKES relationships from function analysis"""
        try:
            functions_collection = self.client.get_collection("functions_granular")
            all_functions = functions_collection.get()

            if all_functions and all_functions.get('metadatas'):
                for i, metadata in enumerate(all_functions['metadatas']):
                    function_name = metadata.get('function_name', '')
                    component = metadata.get('component_name', '')

                    if i < len(all_functions.get('documents', [])) and function_name:
                        content = all_functions['documents'][i]
                        function_id = f"function:{component}:{function_name}"

                        if function_id not in self.graph["nodes"]:
                            self._add_graph_node(function_id, "Function", {
                                "name": function_name,
                                "component": component
                            })

                        # Extract function calls from content
                        # Pattern: functionName(...) or obj.method(...)
                        call_pattern = r'([a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)?)\s*\('
                        matches = re.findall(call_pattern, content)

                        for called_func in set(matches):
                            if called_func != function_name and not called_func.startswith('if') and not called_func.startswith('for'):
                                called_id = f"function:{component}:{called_func}"
                                if called_id not in self.graph["nodes"]:
                                    self._add_graph_node(called_id, "Function", {
                                        "name": called_func,
                                        "component": component
                                    })

                                # CALLS: Function calls another function
                                self._add_relationship(function_id, "CALLS", called_id, {})
                                counts['CALLS'] += 1

                                # INVOKES: Direct invocation
                                self._add_relationship(function_id, "INVOKES", called_id, {})
                                counts['INVOKES'] += 1

        except Exception as e:
            logger.debug(f"Function call relationships building failed: {e}")
