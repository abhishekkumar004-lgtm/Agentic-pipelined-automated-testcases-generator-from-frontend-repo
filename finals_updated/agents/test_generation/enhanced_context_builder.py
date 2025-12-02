"""
Enhanced Context Builder
Queries multiple vector DB collections to build comprehensive test context
"""

import chromadb
from typing import Dict, List, Any
import logging

logger = logging.getLogger(__name__)


class EnhancedContextBuilder:
    """Builds rich context for test generation by querying multiple collections"""

    def __init__(self, vector_db_path: str = "./comprehensive_vector_db", chroma_client=None):
        if chroma_client:
            self.client = chroma_client
            logger.info(f"🔍 Enhanced Context Builder initialized with existing ChromaDB client")
        else:
            self.client = chromadb.PersistentClient(path=vector_db_path)
            logger.info(f"🔍 Enhanced Context Builder initialized with {vector_db_path}")

    def build_test_context(self, module_name: str, flow_description: str) -> Dict[str, Any]:
        """
        Build comprehensive test context by querying all relevant collections

        Args:
            module_name: Name of the module (e.g., "PaymentLinks")
            flow_description: User's flow description

        Returns:
            Dictionary with fields, components, jsx_elements, and UI patterns
        """
        logger.info(f"🔍 Building enhanced context for {module_name}")

        context = {
            "module": module_name,
            "fields": self._get_fields(module_name),
            "components": self._get_components(module_name, flow_description),
            "jsx_elements": self._get_jsx_elements(module_name, flow_description),
            "buttons": self._get_buttons(module_name, flow_description),
            "modals": self._get_modals(module_name),
            "forms": self._get_forms(module_name)
        }

        logger.info(f"✅ Context built: {len(context['fields'])} fields, "
                   f"{len(context['components'])} components, "
                   f"{len(context['jsx_elements'])} JSX elements")

        return context

    def _get_fields(self, module_name: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Get form fields for the module"""
        try:
            coll = self.client.get_collection("fields_catalog_exhaustive")
            results = coll.query(
                query_texts=[module_name],
                n_results=limit
            )

            fields = []
            if results and results['metadatas']:
                for metadata in results['metadatas'][0]:
                    fields.append({
                        'name': metadata.get('field_name', ''),
                        'type': metadata.get('field_type', ''),
                        'selector': metadata.get('selector', ''),
                        'component': metadata.get('component_name', ''),
                        'file': metadata.get('file_path', '').split('/')[-1]
                    })

            return fields
        except Exception as e:
            logger.error(f"Error getting fields: {e}")
            return []

    def _get_components(self, module_name: str, flow_desc: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get relevant components for the module"""
        try:
            coll = self.client.get_collection("components_detailed")
            results = coll.query(
                query_texts=[f"{module_name} {flow_desc}"],
                n_results=limit
            )

            components = []
            if results and results['metadatas'] and results['documents']:
                for metadata, doc in zip(results['metadatas'][0], results['documents'][0]):
                    components.append({
                        'name': metadata.get('component_name', 'unknown'),
                        'file': metadata.get('file_path', '').split('/')[-1],
                        'code_preview': doc[:300],  # First 300 chars
                        'type': metadata.get('component_type', 'unknown')
                    })

            return components
        except Exception as e:
            logger.error(f"Error getting components: {e}")
            return []

    def _get_jsx_elements(self, module_name: str, flow_desc: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get JSX elements (buttons, inputs, etc.)"""
        try:
            coll = self.client.get_collection("jsx_elements_complete")
            results = coll.query(
                query_texts=[f"{module_name} {flow_desc}"],
                n_results=limit
            )

            elements = []
            if results and results['metadatas']:
                for metadata in results['metadatas'][0]:
                    elements.append({
                        'type': metadata.get('element_type', 'unknown'),
                        'text': metadata.get('text_content', ''),
                        'component': metadata.get('component_name', ''),
                        'file': metadata.get('file_path', '').split('/')[-1]
                    })

            return elements
        except Exception as e:
            logger.error(f"Error getting JSX elements: {e}")
            return []

    def _get_buttons(self, module_name: str, flow_desc: str) -> List[Dict[str, str]]:
        """Extract button information from JSX elements"""
        buttons = []
        jsx_elements = self._get_jsx_elements(module_name, f"{flow_desc} button submit create", limit=20)

        for elem in jsx_elements:
            if 'button' in elem.get('type', '').lower() or elem.get('text', ''):
                buttons.append({
                    'text': elem.get('text', ''),
                    'file': elem.get('file', '')
                })

        return buttons

    def _get_modals(self, module_name: str) -> List[Dict[str, str]]:
        """Get modal components"""
        modals = []
        components = self._get_components(module_name, "modal dialog", limit=10)

        for comp in components:
            if 'modal' in comp.get('name', '').lower() or 'Modal' in comp.get('code_preview', ''):
                modals.append({
                    'name': comp.get('name', ''),
                    'file': comp.get('file', ''),
                    'preview': comp.get('code_preview', '')[:200]
                })

        return modals

    def _get_forms(self, module_name: str) -> List[Dict[str, str]]:
        """Get form components"""
        forms = []
        components = self._get_components(module_name, "form input submit", limit=10)

        for comp in components:
            if 'form' in comp.get('name', '').lower() or 'Form' in comp.get('code_preview', ''):
                forms.append({
                    'name': comp.get('name', ''),
                    'file': comp.get('file', ''),
                    'preview': comp.get('code_preview', '')[:200]
                })

        return forms
