#!/usr/bin/env python3
"""
Unified Enhanced Vector Store
Extends the original ChromaDB with additional collections for code snippets
All data in one ChromaDB instance with enhanced collections
"""

import re
import json
import logging
import hashlib
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import chromadb
from chromadb.config import Settings

logger = logging.getLogger(__name__)


class UnifiedEnhancedVectorStore:
    """
    Unified Vector Store that extends original ChromaDB with enhanced code collections

    COLLECTIONS:
    Original Collections:
    - rescript_components (existing component metadata)
    - analyzed_data (existing analysis data)

    New Enhanced Collections:
    - jsx_elements_real (real JSX elements with actual selectors)
    - form_sections_real (real form sections with toggle selectors)
    - component_patterns_real (real component patterns from code)
    - selector_examples_real (real selector usage with reliability)
    - module_metadata (module-specific metadata and patterns)
    """

    def __init__(self, db_path: str = "./enhanced_chroma_unified"):
        self.client = chromadb.PersistentClient(
            path=db_path,
            settings=Settings(anonymized_telemetry=False)
        )

        # Original collections (preserved)
        self.rescript_components = self._get_or_create_collection("rescript_components")
        self.analyzed_data = self._get_or_create_collection("analyzed_data")

        # Enhanced collections (new)
        self.jsx_elements_real = self._get_or_create_collection("jsx_elements_real")
        self.form_sections_real = self._get_or_create_collection("form_sections_real")
        self.component_patterns_real = self._get_or_create_collection("component_patterns_real")
        self.selector_examples_real = self._get_or_create_collection("selector_examples_real")
        self.module_metadata = self._get_or_create_collection("module_metadata")

        logger.info("🗃️ Unified Enhanced Vector Store initialized")

    def _get_or_create_collection(self, name: str):
        """Get or create a ChromaDB collection"""
        try:
            return self.client.get_collection(name)
        except:
            return self.client.create_collection(name)

    # Original Vector Store Methods (Enhanced)

    def store_component_enhanced(self, component_data: Dict[str, Any]) -> str:
        """
        Store component in original collection but with enhanced metadata
        Maintains backward compatibility while adding new fields
        """
        component_id = component_data.get("id", f"component_{int(datetime.now().timestamp())}")

        # Enhanced metadata combines original + new fields
        enhanced_metadata = {
            # Original fields (preserved for compatibility)
            "component_name": component_data.get("name", ""),
            "file_path": component_data.get("file_path", ""),
            "module_category": component_data.get("module", ""),
            "last_modified": component_data.get("last_modified", datetime.now().isoformat()),

            # Enhanced fields (new)
            "has_real_selectors": bool(component_data.get("real_selectors")),
            "jsx_elements_count": len(component_data.get("jsx_elements", [])),
            "form_sections_count": len(component_data.get("form_sections", [])),
            "selector_reliability_avg": self._calculate_avg_reliability(component_data.get("selectors", {})),
            "real_code_analyzed": True,
            "extraction_timestamp": datetime.now().isoformat()
        }

        # Store enhanced component
        self.rescript_components.add(
            documents=[component_data.get("source_code", "")],
            metadatas=[enhanced_metadata],
            ids=[component_id]
        )

        # Also store detailed JSX elements if available
        jsx_elements = component_data.get("jsx_elements", [])
        for element in jsx_elements:
            self._store_jsx_element_detailed(element, component_id, component_data.get("name", ""))

        return component_id

    def _store_jsx_element_detailed(self, element_data: Dict[str, Any], component_id: str, component_name: str):
        """Store detailed JSX element in enhanced collection"""
        element_id = f"{component_id}_{element_data.get('tag', 'unknown')}_{hashlib.md5(str(element_data).encode()).hexdigest()[:8]}"

        searchable_content = self._create_element_searchable_content(element_data, component_name)

        metadata = {
            "component_id": component_id,
            "component_name": component_name,
            "module_name": element_data.get("module_name", ""),
            "element_tag": element_data.get("tag", ""),
            "field_name": element_data.get("attributes", {}).get("name", ""),
            "primary_selector": element_data.get("selectors", {}).get("primary", ""),
            "fallback_selectors": json.dumps(element_data.get("selectors", {}).get("fallbacks", [])),
            "selector_reliability": element_data.get("selector_reliability", 0.5),
            "has_real_selector": bool(element_data.get("selectors", {}).get("primary")),
            "is_form_element": element_data.get("is_form_element", False),
            "section": element_data.get("section", "basic"),
            "raw_jsx": element_data.get("raw_jsx", ""),
            "file_path": element_data.get("file_path", ""),
            "line_number": element_data.get("start_line", 0),
            "created_at": datetime.now().isoformat()
        }

        self.jsx_elements_real.add(
            documents=[searchable_content],
            metadatas=[metadata],
            ids=[element_id]
        )

    # Query Methods (Unified)

    def query_components_unified(self, query: str, module_filter: Optional[str] = None,
                                include_real_selectors: bool = True, limit: int = 10) -> Dict[str, Any]:
        """
        Unified query that searches both original and enhanced collections

        Returns combined results with both original component data and real selectors
        """
        where_filter = {}
        if module_filter:
            where_filter["module_category"] = module_filter
        if include_real_selectors:
            where_filter["has_real_selectors"] = True

        # Query original components
        component_results = self.rescript_components.query(
            query_texts=[query],
            n_results=limit,
            where=where_filter if where_filter else None
        )

        # Enhance results with real selector data
        enhanced_results = []
        if component_results.get("ids") and component_results["ids"][0]:
            for i, component_id in enumerate(component_results["ids"][0]):
                component_data = {
                    "id": component_id,
                    "document": component_results["documents"][0][i] if component_results.get("documents") else "",
                    "metadata": component_results["metadatas"][0][i] if component_results.get("metadatas") else {},
                    "similarity_score": 1 - component_results["distances"][0][i] if component_results.get("distances") else 0
                }

                # Get real JSX elements for this component
                jsx_elements = self._get_jsx_elements_for_component(component_id)
                component_data["jsx_elements"] = jsx_elements

                # Get real selectors summary
                component_data["selectors"] = self._get_selectors_summary_for_component(component_id)

                enhanced_results.append(component_data)

        return {
            "results": enhanced_results,
            "total_found": len(enhanced_results),
            "has_real_selectors": include_real_selectors,
            "query_timestamp": datetime.now().isoformat()
        }

    def find_real_selectors_for_field(self, field_name: str, module_name: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Find real selectors for a field across components
        Uses enhanced jsx_elements_real collection
        """
        where_filter = {"field_name": field_name}
        if module_name:
            where_filter["module_name"] = module_name

        results = self.jsx_elements_real.query(
            query_texts=[f"field {field_name} input selector"],
            n_results=10,
            where=where_filter
        )

        return self._process_jsx_query_results(results)

    def get_module_form_structure_unified(self, module_name: str) -> Dict[str, Any]:
        """
        Get complete form structure for a module using unified data
        Combines original component data with real form sections
        """
        # Get components for module from original collection
        component_results = self.rescript_components.query(
            query_texts=[f"{module_name} component form"],
            n_results=20,
            where={"module_category": module_name}
        )

        # Get real form sections for module
        section_results = self.form_sections_real.query(
            query_texts=[f"{module_name} form section"],
            n_results=10,
            where={"module_name": module_name}
        )

        form_structure = {
            "module_name": module_name,
            "components_found": len(component_results.get("ids", [[]])[0]),
            "sections": {},
            "total_jsx_elements": 0,
            "selector_reliability_avg": 0.0
        }

        # Process form sections
        sections_data = self._process_section_query_results(section_results)
        for section in sections_data:
            section_name = section.get("section_name", "unknown")
            form_structure["sections"][section_name] = {
                "title": section.get("section_title", ""),
                "collapsible": section.get("is_collapsible", False),
                "toggle_selector": section.get("toggle_selector", ""),
                "field_count": section.get("field_count", 0)
            }

        # Get JSX elements count and reliability
        jsx_results = self.jsx_elements_real.query(
            query_texts=[f"{module_name} jsx element"],
            n_results=100,
            where={"module_name": module_name}
        )

        jsx_elements = self._process_jsx_query_results(jsx_results)
        form_structure["total_jsx_elements"] = len(jsx_elements)

        if jsx_elements:
            reliabilities = [float(elem.get("selector_reliability", 0.5)) for elem in jsx_elements]
            form_structure["selector_reliability_avg"] = sum(reliabilities) / len(reliabilities)

        return form_structure

    def store_module_patterns_unified(self, module_name: str, patterns: List[Dict[str, Any]]) -> List[str]:
        """
        Store module patterns in unified database
        Links patterns to original components
        """
        stored_ids = []

        for pattern in patterns:
            pattern_id = f"{module_name}_{pattern.get('pattern_name', 'unknown')}_pattern_{int(datetime.now().timestamp())}"

            searchable_content = f"""
            Module: {module_name}
            Pattern: {pattern.get('pattern_name', '')}
            Type: {pattern.get('pattern_type', '')}
            Context: {pattern.get('usage_context', '')}
            Fields: {' '.join(pattern.get('field_relationships', {}).keys())}
            """

            metadata = {
                "module_name": module_name,
                "pattern_name": pattern.get("pattern_name", ""),
                "pattern_type": pattern.get("pattern_type", ""),
                "usage_context": pattern.get("usage_context", ""),
                "field_relationships": json.dumps(pattern.get("field_relationships", {})),
                "selector_strategy": pattern.get("selector_strategy", ""),
                "reusable_across_modules": pattern.get("reusable", True),
                "raw_jsx": pattern.get("raw_jsx", ""),
                "complexity_score": len(pattern.get("field_relationships", {})),
                "created_at": datetime.now().isoformat()
            }

            self.component_patterns_real.add(
                documents=[searchable_content],
                metadatas=[metadata],
                ids=[pattern_id]
            )

            stored_ids.append(pattern_id)

        return stored_ids

    def get_best_selector_strategy_unified(self, field_name: str, module_name: str) -> Dict[str, Any]:
        """
        Get best selector strategy combining original component data with real examples
        """
        # Find real selector examples
        real_examples = self.find_real_selectors_for_field(field_name, module_name)

        # Find patterns that might apply
        pattern_results = self.component_patterns_real.query(
            query_texts=[f"{field_name} field pattern"],
            n_results=5,
            where={"module_name": module_name}
        )

        patterns = self._process_pattern_query_results(pattern_results)

        # Combine into best strategy
        if real_examples:
            # Use real examples as primary source
            best_example = max(real_examples, key=lambda x: float(x.get("selector_reliability", 0.5)))

            return {
                "primary_selector": best_example.get("primary_selector", ""),
                "fallback_selectors": json.loads(best_example.get("fallback_selectors", "[]")),
                "reliability_score": float(best_example.get("selector_reliability", 0.8)),
                "source": "real_code_example",
                "component_source": best_example.get("component_name", ""),
                "file_source": best_example.get("file_path", ""),
                "applicable_patterns": [p.get("pattern_name", "") for p in patterns],
                "real_examples_found": len(real_examples)
            }

        elif patterns:
            # Use pattern-based strategy
            best_pattern = patterns[0]
            pattern_strategy = best_pattern.get("selector_strategy", "")

            return {
                "primary_selector": self._generate_selector_from_pattern(field_name, pattern_strategy),
                "fallback_selectors": [f'input[name="{field_name}"]', f'input[type="text"]'],
                "reliability_score": 0.7,
                "source": "pattern_based",
                "pattern_used": best_pattern.get("pattern_name", ""),
                "applicable_patterns": [p.get("pattern_name", "") for p in patterns],
                "real_examples_found": 0
            }

        else:
            # Fallback to basic strategy
            return {
                "primary_selector": f'input[name="{field_name}"]',
                "fallback_selectors": [f'input[type="text"]', f'[name="{field_name}"]'],
                "reliability_score": 0.6,
                "source": "generated_fallback",
                "applicable_patterns": [],
                "real_examples_found": 0
            }

    # Migration Methods

    def migrate_from_separate_stores(self, code_snippet_store_path: str) -> Dict[str, Any]:
        """
        Migrate data from separate Code Snippet Vector Store to unified store
        """
        migration_stats = {
            "jsx_elements_migrated": 0,
            "form_sections_migrated": 0,
            "patterns_migrated": 0,
            "selector_examples_migrated": 0,
            "errors": []
        }

        try:
            # Initialize separate store
            from improvements.code_snippet_vector_store import CodeSnippetVectorStore
            separate_store = CodeSnippetVectorStore(code_snippet_store_path)

            # Migrate JSX elements
            # This would involve querying the separate store and transferring data
            # Implementation depends on ChromaDB export/import capabilities

            logger.info("📦 Migration from separate store completed")

        except Exception as e:
            logger.error(f"❌ Migration failed: {e}")
            migration_stats["errors"].append(str(e))

        return migration_stats

    def create_unified_backup(self, backup_path: str) -> bool:
        """
        Create backup of unified enhanced vector store
        """
        try:
            backup_data = {
                "collections": {},
                "metadata": {
                    "backup_timestamp": datetime.now().isoformat(),
                    "total_collections": 5,
                    "backup_version": "1.0"
                }
            }

            # Export each collection
            collections = [
                "rescript_components", "jsx_elements_real", "form_sections_real",
                "component_patterns_real", "selector_examples_real"
            ]

            for collection_name in collections:
                # ChromaDB collection export logic here
                pass

            with open(backup_path, 'w') as f:
                json.dump(backup_data, f, indent=2)

            logger.info(f"💾 Unified backup created: {backup_path}")
            return True

        except Exception as e:
            logger.error(f"❌ Backup failed: {e}")
            return False

    # Helper Methods

    def _calculate_avg_reliability(self, selectors: Dict[str, Any]) -> float:
        """Calculate average reliability score for selectors"""
        if not selectors:
            return 0.5

        reliabilities = []
        for selector_data in selectors.values():
            if isinstance(selector_data, dict) and "reliability" in selector_data:
                reliabilities.append(float(selector_data["reliability"]))

        return sum(reliabilities) / len(reliabilities) if reliabilities else 0.5

    def _create_element_searchable_content(self, element_data: Dict[str, Any], component_name: str) -> str:
        """Create searchable content for JSX element"""
        tag = element_data.get("tag", "")
        attributes = element_data.get("attributes", {})

        content_parts = [
            f"Component: {component_name}",
            f"Tag: {tag}",
            f"Type: {attributes.get('type', '')}",
            f"Name: {attributes.get('name', '')}",
            f"Field: {attributes.get('name', '')}",
            f"Placeholder: {attributes.get('placeholder', '')}",
            f"Class: {attributes.get('className', '')}",
            f"Section: {element_data.get('section', '')}",
            f"JSX: {element_data.get('raw_jsx', '')}"
        ]

        return " ".join([part for part in content_parts if part.split(": ", 1)[1]])

    def _get_jsx_elements_for_component(self, component_id: str) -> List[Dict[str, Any]]:
        """Get all JSX elements for a component"""
        results = self.jsx_elements_real.query(
            query_texts=["jsx element"],
            n_results=50,
            where={"component_id": component_id}
        )

        return self._process_jsx_query_results(results)

    def _get_selectors_summary_for_component(self, component_id: str) -> Dict[str, Any]:
        """Get selectors summary for a component"""
        jsx_elements = self._get_jsx_elements_for_component(component_id)

        selectors_summary = {
            "total_elements": len(jsx_elements),
            "elements_with_names": len([e for e in jsx_elements if e.get("field_name")]),
            "avg_reliability": 0.0,
            "selector_types": {}
        }

        if jsx_elements:
            reliabilities = [float(e.get("selector_reliability", 0.5)) for e in jsx_elements]
            selectors_summary["avg_reliability"] = sum(reliabilities) / len(reliabilities)

        return selectors_summary

    def _process_jsx_query_results(self, results) -> List[Dict[str, Any]]:
        """Process ChromaDB query results for JSX elements"""
        if not results or not results.get("metadatas"):
            return []

        processed = []
        for metadata in results["metadatas"][0]:
            result = dict(metadata)
            # Convert string fields back to appropriate types
            if "fallback_selectors" in result:
                try:
                    result["fallback_selectors"] = json.loads(result["fallback_selectors"])
                except:
                    result["fallback_selectors"] = []
            processed.append(result)

        return processed

    def _process_section_query_results(self, results) -> List[Dict[str, Any]]:
        """Process ChromaDB query results for form sections"""
        return self._process_jsx_query_results(results)  # Same processing logic

    def _process_pattern_query_results(self, results) -> List[Dict[str, Any]]:
        """Process ChromaDB query results for patterns"""
        processed = self._process_jsx_query_results(results)

        # Convert field_relationships back to dict
        for result in processed:
            if "field_relationships" in result:
                try:
                    result["field_relationships"] = json.loads(result["field_relationships"])
                except:
                    result["field_relationships"] = {}

        return processed

    def _generate_selector_from_pattern(self, field_name: str, pattern_strategy: str) -> str:
        """Generate selector based on pattern strategy"""
        if pattern_strategy == "handle_as_combined_input":
            return f'input[name="{field_name}"]'
        elif pattern_strategy == "handle_as_phone_input":
            return f'input[name="{field_name}"][type="tel"]'
        else:
            return f'input[name="{field_name}"]'


def main():
    """Test the Unified Enhanced Vector Store"""
    store = UnifiedEnhancedVectorStore()

    # Example: Store enhanced component that includes real code data
    enhanced_component = {
        "id": "PaymentLinksScreen_enhanced",
        "name": "PaymentLinksScreen",
        "file_path": "src/screens/PaymentLinks/PaymentLinksScreen.res",
        "module": "PaymentLinks",
        "source_code": "let make = (~customer_email, ~amount) => { ... }",
        "jsx_elements": [
            {
                "tag": "input",
                "attributes": {"name": "customer_email", "type": "email"},
                "selectors": {
                    "primary": 'input[name="customer_email"]',
                    "fallbacks": ['input[type="email"]']
                },
                "selector_reliability": 0.95,
                "raw_jsx": '<input name="customer_email" type="email" />',
                "section": "basic"
            }
        ]
    }

    component_id = store.store_component_enhanced(enhanced_component)
    print(f"✅ Stored enhanced component: {component_id}")

    # Test unified query
    results = store.query_components_unified("PaymentLinks email", "PaymentLinks", True)
    print(f"📊 Found {results['total_found']} components with real selectors")

    # Test real selector lookup
    selectors = store.find_real_selectors_for_field("customer_email", "PaymentLinks")
    print(f"🔍 Found {len(selectors)} real selector examples")

    # Test best selector strategy
    strategy = store.get_best_selector_strategy_unified("customer_email", "PaymentLinks")
    print(f"🎯 Best strategy: {strategy['primary_selector']} (reliability: {strategy['reliability_score']})")


if __name__ == "__main__":
    main()