#!/usr/bin/env python3
"""
ENHANCED COMPREHENSIVE VECTOR + GRAPH DB SYSTEM
Extends ComprehensiveVectorGraphSystem with 16 additional frontend scenario extractions

New Extraction Features:
1. Event handlers (onClick, onChange, onSubmit)
2. API interactions (fetch, axios)
3. Modal lifecycle patterns
4. Navigation flows
5. Conditional rendering
6. Dropdown options
7. Notification/toast mappings
8. Loading states
9. State dependencies
10. Validation rules
11. Search/filter configs
12. Pagination configs
13. Tabs/wizards
14. Keyboard shortcuts
15. Permission-based UI
16. Realtime/WebSocket events
"""

import re
import json
import hashlib
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime

from improvements.comprehensive_vector_graph_system import ComprehensiveVectorGraphSystem

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EnhancedComprehensiveSystem(ComprehensiveVectorGraphSystem):
    """
    Enhanced system with 16 additional frontend scenario extractions
    Keeps all working ReScript parsing from base class
    """

    def __init__(self, vector_db_path: str = "./comprehensive_vector_db",
                 graph_db_config: Optional[Dict] = None):
        """Initialize enhanced system"""
        super().__init__(vector_db_path, graph_db_config)

        logger.info("🚀 Enhanced Comprehensive System initialized")
        logger.info("   Base collections: 18 (from ComprehensiveVectorGraphSystem)")
        logger.info("   Enhancement: 16 additional extraction methods")

    def _ingest_file_comprehensive(self, file_path: str) -> Dict[str, Any]:
        """
        Enhanced file ingestion with 16 additional extractions
        Calls parent method first, then adds enhancements
        """
        stats = super()._ingest_file_comprehensive(file_path)

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        file_hash = hashlib.md5(content.encode()).hexdigest()
        file_id = f"file_{file_hash[:12]}"

        components = self._extract_components_comprehensive(content, file_path, file_id)

        for component in components:
            comp_id = self._get_component_id(component)

            event_handlers = self._extract_event_handlers(component)
            stats["event_handlers"] = stats.get("event_handlers", 0) + len(event_handlers)
            for handler in event_handlers:
                handler_id = self._store_event_handler(handler, comp_id)
                self._add_relationship(comp_id, "has_event_handler", handler_id)

            api_calls = self._extract_api_interactions(component)
            stats["api_calls"] = stats.get("api_calls", 0) + len(api_calls)
            for api in api_calls:
                api_id = self._store_api_interaction(api, comp_id)
                self._add_relationship(comp_id, "calls_api", api_id)

            modals = self._extract_modal_lifecycle(component)
            stats["modals"] = stats.get("modals", 0) + len(modals)
            for modal in modals:
                modal_id = self._store_modal_lifecycle(modal, comp_id)
                self._add_relationship(comp_id, "manages_modal", modal_id)

            nav_flows = self._extract_navigation_flows(component)
            stats["navigation"] = stats.get("navigation", 0) + len(nav_flows)
            for nav in nav_flows:
                nav_id = self._store_navigation_flow(nav, comp_id)
                self._add_relationship(comp_id, "navigates_to", nav_id)

            conditionals = self._extract_conditional_rendering(component)
            stats["conditionals"] = stats.get("conditionals", 0) + len(conditionals)
            for cond in conditionals:
                cond_id = self._store_conditional_rendering(cond, comp_id)
                self._add_relationship(comp_id, "has_conditional", cond_id)

            dropdowns = self._extract_dropdown_options(component)
            stats["dropdowns"] = stats.get("dropdowns", 0) + len(dropdowns)
            for dropdown in dropdowns:
                dd_id = self._store_dropdown_options(dropdown, comp_id)
                self._add_relationship(comp_id, "has_dropdown", dd_id)

            notifications = self._extract_notification_mappings(component)
            stats["notifications"] = stats.get("notifications", 0) + len(notifications)
            for notif in notifications:
                notif_id = self._store_notification_mapping(notif, comp_id)
                self._add_relationship(comp_id, "shows_notification", notif_id)

            loading_states = self._extract_loading_states(component)
            stats["loading_states"] = stats.get("loading_states", 0) + len(loading_states)
            for loading in loading_states:
                loading_id = self._store_loading_state(loading, comp_id)
                self._add_relationship(comp_id, "has_loading_state", loading_id)

            state_deps = self._extract_state_dependencies(component)
            stats["state_dependencies"] = stats.get("state_dependencies", 0) + len(state_deps)
            for dep in state_deps:
                dep_id = self._store_state_dependency(dep, comp_id)
                self._add_relationship(comp_id, "has_state_dependency", dep_id)

            validations = self._extract_validation_rules(component)
            stats["validation_rules"] = stats.get("validation_rules", 0) + len(validations)
            for val in validations:
                val_id = self._store_validation_rule(val, comp_id)
                self._add_relationship(comp_id, "has_validation", val_id)

            search_filters = self._extract_search_filter_configs(component)
            stats["search_filters"] = stats.get("search_filters", 0) + len(search_filters)
            for sf in search_filters:
                sf_id = self._store_search_filter_config(sf, comp_id)
                self._add_relationship(comp_id, "has_search_filter", sf_id)

            pagination = self._extract_pagination_configs(component)
            stats["pagination"] = stats.get("pagination", 0) + len(pagination)
            for page in pagination:
                page_id = self._store_pagination_config(page, comp_id)
                self._add_relationship(comp_id, "has_pagination", page_id)

            tabs_wizards = self._extract_tabs_and_wizards(component)
            stats["tabs_wizards"] = stats.get("tabs_wizards", 0) + len(tabs_wizards)
            for tw in tabs_wizards:
                tw_id = self._store_tabs_wizard(tw, comp_id)
                self._add_relationship(comp_id, "has_tabs_wizard", tw_id)

            shortcuts = self._extract_keyboard_shortcuts(component)
            stats["keyboard_shortcuts"] = stats.get("keyboard_shortcuts", 0) + len(shortcuts)
            for shortcut in shortcuts:
                sc_id = self._store_keyboard_shortcut(shortcut, comp_id)
                self._add_relationship(comp_id, "has_keyboard_shortcut", sc_id)

            permissions = self._extract_permission_based_ui(component)
            stats["permission_ui"] = stats.get("permission_ui", 0) + len(permissions)
            for perm in permissions:
                perm_id = self._store_permission_ui(perm, comp_id)
                self._add_relationship(comp_id, "has_permission_check", perm_id)

            websockets = self._extract_realtime_websocket_events(component)
            stats["websocket_events"] = stats.get("websocket_events", 0) + len(websockets)
            for ws in websockets:
                ws_id = self._store_websocket_event(ws, comp_id)
                self._add_relationship(comp_id, "has_websocket", ws_id)

        return stats

    def _get_component_id(self, component: Dict) -> str:
        """Get component ID from component dict"""
        comp_hash = hashlib.md5(component["content"].encode()).hexdigest()
        return f"comp_{component['name']}_{comp_hash[:12]}"

    def _extract_event_handlers(self, component: Dict) -> List[Dict]:
        """Extract event handlers: onClick, onChange, onSubmit, etc."""
        handlers = []
        content = component["content"]

        event_patterns = {
            "onClick": r'onClick\s*=\s*\{([^}]+)\}',
            "onChange": r'onChange\s*=\s*\{([^}]+)\}',
            "onSubmit": r'onSubmit\s*=\s*\{([^}]+)\}',
            "onInput": r'onInput\s*=\s*\{([^}]+)\}',
            "onFocus": r'onFocus\s*=\s*\{([^}]+)\}',
            "onBlur": r'onBlur\s*=\s*\{([^}]+)\}',
            "onKeyDown": r'onKeyDown\s*=\s*\{([^}]+)\}',
            "onKeyUp": r'onKeyUp\s*=\s*\{([^}]+)\}',
        }

        for event_type, pattern in event_patterns.items():
            for match in re.finditer(pattern, content):
                handler_fn = match.group(1).strip()
                line_num = content[:match.start()].count('\n') + component["start_line"]

                context_start = max(0, match.start() - 150)
                context_end = min(len(content), match.end() + 150)
                context = content[context_start:context_end]

                handlers.append({
                    "event_type": event_type,
                    "handler_function": handler_fn,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "context": context
                })

        return handlers

    def _extract_api_interactions(self, component: Dict) -> List[Dict]:
        """Extract API calls: fetch(), axios(), etc."""
        api_calls = []
        content = component["content"]

        patterns = [
            (r'fetch\s*\(\s*[`"\']([^`"\']+)[`"\']', "fetch"),
            (r'axios\.get\s*\(\s*[`"\']([^`"\']+)[`"\']', "axios.get"),
            (r'axios\.post\s*\(\s*[`"\']([^`"\']+)[`"\']', "axios.post"),
            (r'axios\.put\s*\(\s*[`"\']([^`"\']+)[`"\']', "axios.put"),
            (r'axios\.delete\s*\(\s*[`"\']([^`"\']+)[`"\']', "axios.delete"),
        ]

        for pattern, method in patterns:
            for match in re.finditer(pattern, content):
                endpoint = match.group(1)
                line_num = content[:match.start()].count('\n') + component["start_line"]

                context_start = max(0, match.start() - 200)
                context_end = min(len(content), match.end() + 200)
                context = content[context_start:context_end]

                api_calls.append({
                    "method": method,
                    "endpoint": endpoint,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "context": context
                })

        return api_calls

    def _extract_modal_lifecycle(self, component: Dict) -> List[Dict]:
        """Extract modal/drawer lifecycle: useState patterns for modals"""
        modals = []
        content = component["content"]

        patterns = [
            r'let\s+\((\w*[Mm]odal\w*)\s*,\s*set\w+\)\s*=\s*React\.useState',
            r'let\s+\((\w*[Dd]rawer\w*)\s*,\s*set\w+\)\s*=\s*React\.useState',
            r'let\s+\((\w*[Dd]ialog\w*)\s*,\s*set\w+\)\s*=\s*React\.useState',
            r'const\s+\[(\w*[Mm]odal\w*)\s*,\s*set\w+\]\s*=\s*useState',
        ]

        for pattern in patterns:
            for match in re.finditer(pattern, content):
                modal_name = match.group(1)
                line_num = content[:match.start()].count('\n') + component["start_line"]

                context_start = max(0, match.start() - 200)
                context_end = min(len(content), match.end() + 300)
                context = content[context_start:context_end]

                modals.append({
                    "modal_name": modal_name,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "context": context
                })

        return modals

    def _extract_navigation_flows(self, component: Dict) -> List[Dict]:
        """Extract navigation: <Link to=""> and navigate() calls"""
        nav_flows = []
        content = component["content"]

        patterns = [
            (r'<Link\s+to\s*=\s*[`"\']([^`"\']+)[`"\']', "Link"),
            (r'navigate\s*\(\s*[`"\']([^`"\']+)[`"\']', "navigate"),
            (r'history\.push\s*\(\s*[`"\']([^`"\']+)[`"\']', "history.push"),
            (r'router\.push\s*\(\s*[`"\']([^`"\']+)[`"\']', "router.push"),
        ]

        for pattern, nav_type in patterns:
            for match in re.finditer(pattern, content):
                target_route = match.group(1)
                line_num = content[:match.start()].count('\n') + component["start_line"]

                nav_flows.append({
                    "navigation_type": nav_type,
                    "target_route": target_route,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"]
                })

        return nav_flows

    def _extract_conditional_rendering(self, component: Dict) -> List[Dict]:
        """Extract conditional rendering: {condition && <Component>}"""
        conditionals = []
        content = component["content"]

        patterns = [
            r'\{([^}]+)&&\s*<(\w+)',
            r'\{([^}]+)\?\s*<(\w+)',
            r'if\s*\(([^)]+)\)\s*\{[^}]*<(\w+)',
        ]

        for pattern in patterns:
            for match in re.finditer(pattern, content):
                condition = match.group(1).strip()
                component_name = match.group(2) if len(match.groups()) > 1 else "Unknown"
                line_num = content[:match.start()].count('\n') + component["start_line"]

                context_start = max(0, match.start() - 100)
                context_end = min(len(content), match.end() + 100)
                context = content[context_start:context_end]

                conditionals.append({
                    "condition": condition,
                    "rendered_component": component_name,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "context": context
                })

        return conditionals

    def _extract_dropdown_options(self, component: Dict) -> List[Dict]:
        """Extract dropdown options: const xOptions = [{value, label}]"""
        dropdowns = []
        content = component["content"]

        patterns = [
            r'let\s+(\w+Options)\s*=\s*\[(.*?)\]',
            r'const\s+(\w+Options)\s*=\s*\[(.*?)\]',
        ]

        for pattern in patterns:
            for match in re.finditer(pattern, content, re.DOTALL):
                dropdown_name = match.group(1)
                options_str = match.group(2)
                line_num = content[:match.start()].count('\n') + component["start_line"]

                options = []
                option_matches = re.finditer(r'(?:value|label)\s*:\s*[`"\']([^`"\']+)[`"\']', options_str)
                for opt_match in option_matches:
                    options.append(opt_match.group(1))

                if options:
                    dropdowns.append({
                        "dropdown_name": dropdown_name,
                        "options": options,
                        "line_number": line_num,
                        "component_name": component["name"],
                        "file_path": component["file_path"]
                    })

        return dropdowns

    def _extract_notification_mappings(self, component: Dict) -> List[Dict]:
        """Extract notifications/toasts: showToast, showNotification, etc."""
        notifications = []
        content = component["content"]

        patterns = [
            (r'showToast\s*\(\s*[`"\']([^`"\']+)[`"\']', "showToast"),
            (r'showNotification\s*\(\s*[`"\']([^`"\']+)[`"\']', "showNotification"),
            (r'toast\.success\s*\(\s*[`"\']([^`"\']+)[`"\']', "toast.success"),
            (r'toast\.error\s*\(\s*[`"\']([^`"\']+)[`"\']', "toast.error"),
            (r'toast\.info\s*\(\s*[`"\']([^`"\']+)[`"\']', "toast.info"),
        ]

        for pattern, notif_type in patterns:
            for match in re.finditer(pattern, content):
                message = match.group(1)
                line_num = content[:match.start()].count('\n') + component["start_line"]

                notifications.append({
                    "notification_type": notif_type,
                    "message": message,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"]
                })

        return notifications

    def _extract_loading_states(self, component: Dict) -> List[Dict]:
        """Extract loading states: isLoading, loading, etc."""
        loading_states = []
        content = component["content"]

        patterns = [
            r'let\s+\((\w*[Ll]oading\w*)\s*,\s*set\w+\)\s*=\s*React\.useState',
            r'const\s+\[(\w*[Ll]oading\w*)\s*,\s*set\w+\]\s*=\s*useState',
        ]

        for pattern in patterns:
            for match in re.finditer(pattern, content):
                loading_var = match.group(1)
                line_num = content[:match.start()].count('\n') + component["start_line"]

                loading_states.append({
                    "loading_variable": loading_var,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"]
                })

        return loading_states

    def _extract_state_dependencies(self, component: Dict) -> List[Dict]:
        """Extract state dependencies: useEffect dependencies"""
        state_deps = []
        content = component["content"]

        pattern = r'useEffect\s*\(\s*\(\)\s*=>\s*\{[^}]*\}\s*,\s*\[(.*?)\]'

        for match in re.finditer(pattern, content, re.DOTALL):
            deps_str = match.group(1).strip()
            line_num = content[:match.start()].count('\n') + component["start_line"]

            if deps_str:
                dependencies = [d.strip() for d in deps_str.split(',')]

                state_deps.append({
                    "dependencies": dependencies,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"]
                })

        return state_deps

    def _extract_validation_rules(self, component: Dict) -> List[Dict]:
        """Extract validation rules: Yup schemas, validation functions"""
        validations = []
        content = component["content"]

        patterns = [
            (r'Yup\.(\w+)\(\)\.(\w+)\(\)', "yup"),
            (r'\.required\s*\(\s*[`"\']([^`"\']+)[`"\']', "required"),
            (r'\.min\s*\(\s*(\d+)', "min"),
            (r'\.max\s*\(\s*(\d+)', "max"),
            (r'\.email\s*\(\)', "email"),
        ]

        for pattern, validation_type in patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + component["start_line"]

                context_start = max(0, match.start() - 150)
                context_end = min(len(content), match.end() + 150)
                context = content[context_start:context_end]

                validations.append({
                    "validation_type": validation_type,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "context": context
                })

        return validations

    def _extract_search_filter_configs(self, component: Dict) -> List[Dict]:
        """Extract search/filter configs"""
        search_filters = []
        content = component["content"]

        patterns = [
            r'filterBy\s*=\s*[`"\']([^`"\']+)[`"\']',
            r'searchBy\s*=\s*[`"\']([^`"\']+)[`"\']',
        ]

        for pattern in patterns:
            for match in re.finditer(pattern, content):
                filter_field = match.group(1)
                line_num = content[:match.start()].count('\n') + component["start_line"]

                search_filters.append({
                    "filter_field": filter_field,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"]
                })

        return search_filters

    def _extract_pagination_configs(self, component: Dict) -> List[Dict]:
        """Extract pagination configs"""
        pagination = []
        content = component["content"]

        patterns = [
            r'pageSize\s*=\s*(\d+)',
            r'currentPage\s*=\s*\{([^}]+)\}',
            r'totalPages\s*=\s*\{([^}]+)\}',
        ]

        for pattern in patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + component["start_line"]

                pagination.append({
                    "config_value": match.group(1),
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"]
                })

        return pagination

    def _extract_tabs_and_wizards(self, component: Dict) -> List[Dict]:
        """Extract tabs/wizards"""
        tabs_wizards = []
        content = component["content"]

        patterns = [
            r'<Tab\s+label\s*=\s*[`"\']([^`"\']+)[`"\']',
            r'<TabPanel',
            r'activeStep\s*=\s*\{([^}]+)\}',
        ]

        for pattern in patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + component["start_line"]

                tabs_wizards.append({
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"],
                    "match_text": match.group(0)
                })

        return tabs_wizards

    def _extract_keyboard_shortcuts(self, component: Dict) -> List[Dict]:
        """Extract keyboard shortcuts"""
        shortcuts = []
        content = component["content"]

        pattern = r'key\s*===\s*[`"\']([^`"\']+)[`"\']'

        for match in re.finditer(pattern, content):
            key = match.group(1)
            line_num = content[:match.start()].count('\n') + component["start_line"]

            shortcuts.append({
                "key": key,
                "line_number": line_num,
                "component_name": component["name"],
                "file_path": component["file_path"]
            })

        return shortcuts

    def _extract_permission_based_ui(self, component: Dict) -> List[Dict]:
        """Extract permission-based UI: hasPermission, canAccess, etc."""
        permissions = []
        content = component["content"]

        patterns = [
            r'hasPermission\s*\(\s*[`"\']([^`"\']+)[`"\']',
            r'canAccess\s*\(\s*[`"\']([^`"\']+)[`"\']',
            r'checkPermission\s*\(\s*[`"\']([^`"\']+)[`"\']',
        ]

        for pattern in patterns:
            for match in re.finditer(pattern, content):
                permission = match.group(1)
                line_num = content[:match.start()].count('\n') + component["start_line"]

                permissions.append({
                    "permission": permission,
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"]
                })

        return permissions

    def _extract_realtime_websocket_events(self, component: Dict) -> List[Dict]:
        """Extract realtime/WebSocket events"""
        websockets = []
        content = component["content"]

        patterns = [
            (r'new\s+WebSocket\s*\(\s*[`"\']([^`"\']+)[`"\']', "WebSocket"),
            (r'socket\.on\s*\(\s*[`"\']([^`"\']+)[`"\']', "socket.io"),
        ]

        for pattern, ws_type in patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + component["start_line"]

                websockets.append({
                    "websocket_type": ws_type,
                    "event_or_url": match.group(1),
                    "line_number": line_num,
                    "component_name": component["name"],
                    "file_path": component["file_path"]
                })

        return websockets

    def _store_event_handler(self, handler: Dict, comp_id: str) -> str:
        """Store event handler in vector DB"""
        handler_hash = hashlib.md5(json.dumps(handler, sort_keys=True).encode()).hexdigest()
        handler_id = f"event_{handler_hash[:16]}"

        doc = f"{handler['event_type']} handler: {handler['handler_function']} in {handler['component_name']}"

        metadata = {
            "handler_id": handler_id,
            "event_type": handler["event_type"],
            "handler_function": handler["handler_function"],
            "component_name": handler["component_name"],
            "file_path": handler["file_path"],
            "line_number": handler["line_number"],
            "level": "event_handler"
        }

        try:
            self.event_handlers.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[handler_id]
            )
        except Exception as e:
            logger.debug(f"Event handler {handler_id} already exists: {e}")

        return handler_id

    def _store_api_interaction(self, api: Dict, comp_id: str) -> str:
        """Store API interaction in vector DB"""
        api_hash = hashlib.md5(json.dumps(api, sort_keys=True).encode()).hexdigest()
        api_id = f"api_{api_hash[:16]}"

        doc = f"{api['method']} call to {api['endpoint']} in {api['component_name']}"

        metadata = {
            "api_id": api_id,
            "method": api["method"],
            "endpoint": api["endpoint"],
            "component_name": api["component_name"],
            "file_path": api["file_path"],
            "line_number": api["line_number"],
            "level": "api_interaction"
        }

        try:
            self.api_interactions.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[api_id]
            )
        except Exception as e:
            logger.debug(f"API interaction {api_id} already exists: {e}")

        return api_id

    def _store_modal_lifecycle(self, modal: Dict, comp_id: str) -> str:
        """Store modal lifecycle"""
        modal_hash = hashlib.md5(json.dumps(modal, sort_keys=True).encode()).hexdigest()
        modal_id = f"modal_{modal_hash[:16]}"

        doc = f"Modal state: {modal['modal_name']} in {modal['component_name']}"

        metadata = {
            "modal_id": modal_id,
            "modal_name": modal["modal_name"],
            "component_name": modal["component_name"],
            "file_path": modal["file_path"],
            "line_number": modal["line_number"],
            "level": "modal_lifecycle"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[modal_id]
            )
        except Exception as e:
            logger.debug(f"Modal {modal_id} already exists: {e}")

        return modal_id

    def _store_navigation_flow(self, nav: Dict, comp_id: str) -> str:
        """Store navigation flow"""
        nav_hash = hashlib.md5(json.dumps(nav, sort_keys=True).encode()).hexdigest()
        nav_id = f"nav_{nav_hash[:16]}"

        doc = f"{nav['navigation_type']} to {nav['target_route']} in {nav['component_name']}"

        metadata = {
            "nav_id": nav_id,
            "navigation_type": nav["navigation_type"],
            "target_route": nav["target_route"],
            "component_name": nav["component_name"],
            "file_path": nav["file_path"],
            "line_number": nav["line_number"],
            "level": "navigation_flow"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[nav_id]
            )
        except Exception as e:
            logger.debug(f"Navigation {nav_id} already exists: {e}")

        return nav_id

    def _store_conditional_rendering(self, cond: Dict, comp_id: str) -> str:
        """Store conditional rendering"""
        cond_hash = hashlib.md5(json.dumps(cond, sort_keys=True).encode()).hexdigest()
        cond_id = f"cond_{cond_hash[:16]}"

        doc = f"Conditional: {cond['condition']} renders {cond['rendered_component']}"

        metadata = {
            "cond_id": cond_id,
            "condition": cond["condition"],
            "rendered_component": cond["rendered_component"],
            "component_name": cond["component_name"],
            "file_path": cond["file_path"],
            "line_number": cond["line_number"],
            "level": "conditional_rendering"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[cond_id]
            )
        except Exception as e:
            logger.debug(f"Conditional {cond_id} already exists: {e}")

        return cond_id

    def _store_dropdown_options(self, dropdown: Dict, comp_id: str) -> str:
        """Store dropdown options"""
        dd_hash = hashlib.md5(json.dumps(dropdown, sort_keys=True).encode()).hexdigest()
        dd_id = f"dropdown_{dd_hash[:16]}"

        doc = f"Dropdown {dropdown['dropdown_name']} with options: {', '.join(dropdown['options'])}"

        metadata = {
            "dropdown_id": dd_id,
            "dropdown_name": dropdown["dropdown_name"],
            "options": dropdown["options"],
            "component_name": dropdown["component_name"],
            "file_path": dropdown["file_path"],
            "line_number": dropdown["line_number"],
            "level": "dropdown_options"
        }

        try:
            self.fields_catalog.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[dd_id]
            )
        except Exception as e:
            logger.debug(f"Dropdown {dd_id} already exists: {e}")

        return dd_id

    def _store_notification_mapping(self, notif: Dict, comp_id: str) -> str:
        """Store notification mapping"""
        notif_hash = hashlib.md5(json.dumps(notif, sort_keys=True).encode()).hexdigest()
        notif_id = f"notif_{notif_hash[:16]}"

        doc = f"{notif['notification_type']}: {notif['message']}"

        metadata = {
            "notif_id": notif_id,
            "notification_type": notif["notification_type"],
            "message": notif["message"],
            "component_name": notif["component_name"],
            "file_path": notif["file_path"],
            "line_number": notif["line_number"],
            "level": "notification"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[notif_id]
            )
        except Exception as e:
            logger.debug(f"Notification {notif_id} already exists: {e}")

        return notif_id

    def _store_loading_state(self, loading: Dict, comp_id: str) -> str:
        """Store loading state"""
        loading_hash = hashlib.md5(json.dumps(loading, sort_keys=True).encode()).hexdigest()
        loading_id = f"loading_{loading_hash[:16]}"

        doc = f"Loading state: {loading['loading_variable']} in {loading['component_name']}"

        metadata = {
            "loading_id": loading_id,
            "loading_variable": loading["loading_variable"],
            "component_name": loading["component_name"],
            "file_path": loading["file_path"],
            "line_number": loading["line_number"],
            "level": "loading_state"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[loading_id]
            )
        except Exception as e:
            logger.debug(f"Loading state {loading_id} already exists: {e}")

        return loading_id

    def _store_state_dependency(self, dep: Dict, comp_id: str) -> str:
        """Store state dependency"""
        dep_hash = hashlib.md5(json.dumps(dep, sort_keys=True).encode()).hexdigest()
        dep_id = f"dep_{dep_hash[:16]}"

        doc = f"Dependencies: {', '.join(dep['dependencies'])} in {dep['component_name']}"

        metadata = {
            "dep_id": dep_id,
            "dependencies": dep["dependencies"],
            "component_name": dep["component_name"],
            "file_path": dep["file_path"],
            "line_number": dep["line_number"],
            "level": "state_dependency"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[dep_id]
            )
        except Exception as e:
            logger.debug(f"State dependency {dep_id} already exists: {e}")

        return dep_id

    def _store_validation_rule(self, val: Dict, comp_id: str) -> str:
        """Store validation rule"""
        val_hash = hashlib.md5(json.dumps(val, sort_keys=True).encode()).hexdigest()
        val_id = f"val_{val_hash[:16]}"

        doc = f"Validation: {val['validation_type']} in {val['component_name']}"

        metadata = {
            "val_id": val_id,
            "validation_type": val["validation_type"],
            "component_name": val["component_name"],
            "file_path": val["file_path"],
            "line_number": val["line_number"],
            "level": "validation_rule"
        }

        try:
            self.validation_rules.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[val_id]
            )
        except Exception as e:
            logger.debug(f"Validation {val_id} already exists: {e}")

        return val_id

    def _store_search_filter_config(self, sf: Dict, comp_id: str) -> str:
        """Store search/filter config"""
        sf_hash = hashlib.md5(json.dumps(sf, sort_keys=True).encode()).hexdigest()
        sf_id = f"search_{sf_hash[:16]}"

        doc = f"Search filter: {sf['filter_field']} in {sf['component_name']}"

        metadata = {
            "sf_id": sf_id,
            "filter_field": sf["filter_field"],
            "component_name": sf["component_name"],
            "file_path": sf["file_path"],
            "line_number": sf["line_number"],
            "level": "search_filter"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[sf_id]
            )
        except Exception as e:
            logger.debug(f"Search filter {sf_id} already exists: {e}")

        return sf_id

    def _store_pagination_config(self, page: Dict, comp_id: str) -> str:
        """Store pagination config"""
        page_hash = hashlib.md5(json.dumps(page, sort_keys=True).encode()).hexdigest()
        page_id = f"page_{page_hash[:16]}"

        doc = f"Pagination config: {page['config_value']} in {page['component_name']}"

        metadata = {
            "page_id": page_id,
            "config_value": page["config_value"],
            "component_name": page["component_name"],
            "file_path": page["file_path"],
            "line_number": page["line_number"],
            "level": "pagination"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[page_id]
            )
        except Exception as e:
            logger.debug(f"Pagination {page_id} already exists: {e}")

        return page_id

    def _store_tabs_wizard(self, tw: Dict, comp_id: str) -> str:
        """Store tabs/wizard"""
        tw_hash = hashlib.md5(json.dumps(tw, sort_keys=True).encode()).hexdigest()
        tw_id = f"tabs_{tw_hash[:16]}"

        doc = f"Tabs/Wizard: {tw['match_text']} in {tw['component_name']}"

        metadata = {
            "tw_id": tw_id,
            "component_name": tw["component_name"],
            "file_path": tw["file_path"],
            "line_number": tw["line_number"],
            "level": "tabs_wizard"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[tw_id]
            )
        except Exception as e:
            logger.debug(f"Tabs/wizard {tw_id} already exists: {e}")

        return tw_id

    def _store_keyboard_shortcut(self, shortcut: Dict, comp_id: str) -> str:
        """Store keyboard shortcut"""
        sc_hash = hashlib.md5(json.dumps(shortcut, sort_keys=True).encode()).hexdigest()
        sc_id = f"shortcut_{sc_hash[:16]}"

        doc = f"Keyboard shortcut: {shortcut['key']} in {shortcut['component_name']}"

        metadata = {
            "sc_id": sc_id,
            "key": shortcut["key"],
            "component_name": shortcut["component_name"],
            "file_path": shortcut["file_path"],
            "line_number": shortcut["line_number"],
            "level": "keyboard_shortcut"
        }

        try:
            self.event_handlers.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[sc_id]
            )
        except Exception as e:
            logger.debug(f"Keyboard shortcut {sc_id} already exists: {e}")

        return sc_id

    def _store_permission_ui(self, perm: Dict, comp_id: str) -> str:
        """Store permission UI"""
        perm_hash = hashlib.md5(json.dumps(perm, sort_keys=True).encode()).hexdigest()
        perm_id = f"perm_{perm_hash[:16]}"

        doc = f"Permission check: {perm['permission']} in {perm['component_name']}"

        metadata = {
            "perm_id": perm_id,
            "permission": perm["permission"],
            "component_name": perm["component_name"],
            "file_path": perm["file_path"],
            "line_number": perm["line_number"],
            "level": "permission_ui"
        }

        try:
            self.state_patterns.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[perm_id]
            )
        except Exception as e:
            logger.debug(f"Permission {perm_id} already exists: {e}")

        return perm_id

    def _store_websocket_event(self, ws: Dict, comp_id: str) -> str:
        """Store WebSocket event"""
        ws_hash = hashlib.md5(json.dumps(ws, sort_keys=True).encode()).hexdigest()
        ws_id = f"ws_{ws_hash[:16]}"

        doc = f"WebSocket {ws['websocket_type']}: {ws['event_or_url']} in {ws['component_name']}"

        metadata = {
            "ws_id": ws_id,
            "websocket_type": ws["websocket_type"],
            "event_or_url": ws["event_or_url"],
            "component_name": ws["component_name"],
            "file_path": ws["file_path"],
            "line_number": ws["line_number"],
            "level": "websocket_event"
        }

        try:
            self.api_interactions.add(
                documents=[doc],
                metadatas=[metadata],
                ids=[ws_id]
            )
        except Exception as e:
            logger.debug(f"WebSocket {ws_id} already exists: {e}")

        return ws_id
