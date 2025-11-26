"""
ChromaDB Vector Database Manager
Handles all vector storage for components, DOM elements, test cases, and PR diffs
"""

import chromadb
import uuid
from typing import List, Dict, Any, Optional, Tuple
from chromadb.config import Settings
import json
import hashlib
from pathlib import Path
import logging
from datetime import datetime


class ChromaVectorDB:
    """
    Vector database for Test Intelligence System
    Stores and retrieves semantic information about:
    - Code components
    - DOM elements
    - Test cases
    - PR changes
    - Feedback data
    """

    def __init__(self, persist_directory: str = "./data/vector/chroma_data"):
        """Initialize ChromaDB connection"""
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)

        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=str(self.persist_directory),
            settings=Settings(
                anonymized_telemetry=False,
                is_persistent=True
            )
        )

        # Initialize collections
        self._init_collections()

        logging.info(f"ChromaDB initialized at {self.persist_directory}")

    def _init_collections(self):
        """Initialize all required collections"""
        # Components collection - stores ReScript components and their metadata
        self.components_collection = self.client.get_or_create_collection(
            name="components",
            metadata={"description": "ReScript/React components with imports and props"}
        )

        # DOM elements collection - stores semantic DOM structure
        self.dom_collection = self.client.get_or_create_collection(
            name="dom_elements",
            metadata={"description": "DOM elements with selectors and appearance conditions"}
        )

        # Test cases collection - stores generated tests and their context
        self.tests_collection = self.client.get_or_create_collection(
            name="test_cases",
            metadata={"description": "Generated test cases with flows and selectors"}
        )

        # PR changes collection - stores PR diffs and change analysis
        self.pr_changes_collection = self.client.get_or_create_collection(
            name="pr_changes",
            metadata={"description": "PR diffs and component change analysis"}
        )

        # Feedback collection - stores QA feedback and failure patterns
        self.feedback_collection = self.client.get_or_create_collection(
            name="feedback",
            metadata={"description": "QA feedback and test failure patterns"}
        )

        # Navigation flows collection - stores user flows and sequences
        self.flows_collection = self.client.get_or_create_collection(
            name="navigation_flows",
            metadata={"description": "User flows and navigation sequences"}
        )

    def store_component(self,
                       file_path: str,
                       component_name: str,
                       component_code: str,
                       imports: List[str],
                       props: Dict[str, Any],
                       dom_structure: Dict[str, Any],
                       metadata: Optional[Dict] = None) -> str:
        """
        Store a ReScript component with full context

        Args:
            file_path: Path to the component file
            component_name: Name of the component
            component_code: Full component source code
            imports: List of imported modules
            props: Component props schema
            dom_structure: Parsed DOM structure
            metadata: Additional metadata

        Returns:
            Document ID
        """
        doc_id = self._generate_id(file_path, component_name)

        # Create rich metadata
        component_metadata = {
            "type": "component",
            "file_path": file_path,
            "component_name": component_name,
            "imports": ", ".join(imports),
            "props": json.dumps(props),
            "dom_structure": json.dumps(dom_structure),
            "timestamp": datetime.now().isoformat(),
            "hash": hashlib.md5(component_code.encode()).hexdigest()
        }

        # Convert list values to strings in metadata
        if metadata:
            for key, value in metadata.items():
                if isinstance(value, list):
                    component_metadata[key] = ", ".join(str(v) for v in value)
                else:
                    component_metadata[key] = value

        # Create searchable document text
        document_text = f"""
        Component: {component_name}
        File: {file_path}

        Code:
        {component_code}

        Imports: {', '.join(imports)}
        Props: {json.dumps(props, indent=2)}
        DOM Structure: {json.dumps(dom_structure, indent=2)}
        """

        self.components_collection.add(
            documents=[document_text],
            metadatas=[component_metadata],
            ids=[doc_id]
        )

        return doc_id

    def store_dom_element(self,
                         element_label: str,
                         element_type: str,
                         selector_hints: List[str],
                         text_content: str,
                         class_names: List[str],
                         appears_after: List[str],
                         component_context: str,
                         xpath_candidates: List[str],
                         metadata: Optional[Dict] = None) -> str:
        """
        Store DOM element with semantic information

        Args:
            element_label: Semantic label for the element
            element_type: HTML element type
            selector_hints: CSS/XPath selector hints
            text_content: Visible text content
            class_names: CSS classes
            appears_after: Prerequisites for element appearance
            component_context: Parent component context
            xpath_candidates: Generated XPath options
            metadata: Additional metadata

        Returns:
            Document ID
        """
        doc_id = self._generate_id(component_context, element_label)

        dom_metadata = {
            "type": "dom_element",
            "element_label": element_label,
            "element_type": element_type,
            "selector_hints": ", ".join(selector_hints),
            "class_names": ", ".join(class_names),
            "appears_after": ", ".join(appears_after),
            "component_context": component_context,
            "xpath_candidates": ", ".join(xpath_candidates),
            "timestamp": datetime.now().isoformat()
        }

        # Convert list values to strings in metadata
        if metadata:
            for key, value in metadata.items():
                if isinstance(value, list):
                    dom_metadata[key] = ", ".join(str(v) for v in value)
                else:
                    dom_metadata[key] = value

        # Create searchable text
        document_text = f"""
        Element: {element_label}
        Type: {element_type}
        Component: {component_context}
        Text: {text_content}

        Selectors: {', '.join(selector_hints)}
        Classes: {', '.join(class_names)}
        XPath Options: {', '.join(xpath_candidates)}
        Appears After: {', '.join(appears_after)}
        """

        self.dom_collection.add(
            documents=[document_text],
            metadatas=[dom_metadata],
            ids=[doc_id]
        )

        return doc_id

    def store_test_case(self,
                       test_name: str,
                       test_flow: List[str],
                       module_name: str,
                       test_steps: List[Dict],
                       selectors_used: List[str],
                       assertions: List[Dict],
                       test_script: str,
                       generation_mode: str,  # 'fresh' or 'pr_based'
                       pr_number: Optional[int] = None,
                       metadata: Optional[Dict] = None) -> str:
        """
        Store generated test case with full context

        Args:
            test_name: Name of the test case
            test_flow: High-level flow steps
            module_name: Target module name
            test_steps: Detailed test steps with actions
            selectors_used: XPath/CSS selectors used
            assertions: Validation assertions
            test_script: Generated Playwright/Selenium script
            generation_mode: How test was generated
            pr_number: PR number if generated from PR
            metadata: Additional metadata

        Returns:
            Document ID
        """
        doc_id = self._generate_id(module_name, test_name)

        test_metadata = {
            "type": "test_case",
            "test_name": test_name,
            "module_name": module_name,
            "generation_mode": generation_mode,
            "pr_number": pr_number,
            "selectors_used": selectors_used,
            "test_flow": test_flow,
            "timestamp": datetime.now().isoformat(),
            "script_hash": hashlib.md5(test_script.encode()).hexdigest(),
            **(metadata or {})
        }

        # Create searchable text
        document_text = f"""
        Test: {test_name}
        Module: {module_name}
        Generation: {generation_mode}

        Flow: {' → '.join(test_flow)}

        Steps:
        {json.dumps(test_steps, indent=2)}

        Selectors:
        {', '.join(selectors_used)}

        Assertions:
        {json.dumps(assertions, indent=2)}

        Script:
        {test_script}
        """

        self.tests_collection.add(
            documents=[document_text],
            metadatas=[test_metadata],
            ids=[doc_id]
        )

        return doc_id

    def store_pr_changes(self,
                        pr_number: int,
                        changed_files: List[str],
                        diff_content: str,
                        changed_components: List[str],
                        breaking_changes: List[str],
                        affected_tests: List[str],
                        impact_analysis: Dict[str, Any],
                        metadata: Optional[Dict] = None) -> str:
        """
        Store PR change analysis

        Args:
            pr_number: GitHub PR number
            changed_files: List of modified files
            diff_content: Git diff content
            changed_components: Components that were modified
            breaking_changes: Breaking changes detected
            affected_tests: Tests that need updates
            impact_analysis: Full impact analysis
            metadata: Additional metadata

        Returns:
            Document ID
        """
        doc_id = f"pr_{pr_number}"

        pr_metadata = {
            "type": "pr_changes",
            "pr_number": pr_number,
            "changed_files": changed_files,
            "changed_components": changed_components,
            "breaking_changes": breaking_changes,
            "affected_tests": affected_tests,
            "impact_analysis": json.dumps(impact_analysis),
            "timestamp": datetime.now().isoformat(),
            **(metadata or {})
        }

        # Create searchable text
        document_text = f"""
        PR #{pr_number}

        Changed Files:
        {chr(10).join(changed_files)}

        Changed Components:
        {', '.join(changed_components)}

        Breaking Changes:
        {chr(10).join(breaking_changes)}

        Affected Tests:
        {', '.join(affected_tests)}

        Impact Analysis:
        {json.dumps(impact_analysis, indent=2)}

        Diff:
        {diff_content}
        """

        self.pr_changes_collection.add(
            documents=[document_text],
            metadatas=[pr_metadata],
            ids=[doc_id]
        )

        return doc_id

    def store_feedback(self,
                      feedback_type: str,  # 'qa_feedback', 'test_failure', 'selector_broken'
                      content: str,
                      test_id: Optional[str] = None,
                      component_name: Optional[str] = None,
                      selector: Optional[str] = None,
                      suggested_fix: Optional[str] = None,
                      metadata: Optional[Dict] = None) -> str:
        """
        Store feedback for learning and improvement

        Args:
            feedback_type: Type of feedback
            content: Feedback content
            test_id: Related test ID
            component_name: Related component
            selector: Related selector
            suggested_fix: Suggested fix
            metadata: Additional metadata

        Returns:
            Document ID
        """
        doc_id = str(uuid.uuid4())

        feedback_metadata = {
            "type": "feedback",
            "feedback_type": feedback_type,
            "test_id": test_id,
            "component_name": component_name,
            "selector": selector,
            "suggested_fix": suggested_fix,
            "timestamp": datetime.now().isoformat(),
            **(metadata or {})
        }

        # Create searchable text
        document_text = f"""
        Feedback Type: {feedback_type}
        Component: {component_name or 'N/A'}
        Test: {test_id or 'N/A'}
        Selector: {selector or 'N/A'}

        Content: {content}

        Suggested Fix: {suggested_fix or 'None provided'}
        """

        self.feedback_collection.add(
            documents=[document_text],
            metadatas=[feedback_metadata],
            ids=[doc_id]
        )

        return doc_id

    def search_components(self, query: str, n_results: int = 10) -> Dict[str, Any]:
        """Search for components by semantic similarity"""
        results = self.components_collection.query(
            query_texts=[query],
            n_results=n_results,
            include=['metadatas', 'documents', 'distances']
        )
        return self._format_search_results(results)

    def search_dom_elements(self, query: str, n_results: int = 10) -> Dict[str, Any]:
        """Search for DOM elements by semantic similarity"""
        results = self.dom_collection.query(
            query_texts=[query],
            n_results=n_results,
            include=['metadatas', 'documents', 'distances']
        )
        return self._format_search_results(results)

    def search_tests(self, query: str, n_results: int = 10) -> Dict[str, Any]:
        """Search for test cases by semantic similarity"""
        results = self.tests_collection.query(
            query_texts=[query],
            n_results=n_results,
            include=['metadatas', 'documents', 'distances']
        )
        return self._format_search_results(results)

    def search_pr_changes(self, query: str, n_results: int = 10) -> Dict[str, Any]:
        """Search PR changes by semantic similarity"""
        results = self.pr_changes_collection.query(
            query_texts=[query],
            n_results=n_results,
            include=['metadatas', 'documents', 'distances']
        )
        return self._format_search_results(results)

    def get_tests_by_module(self, module_name: str) -> List[Dict[str, Any]]:
        """Get all tests for a specific module"""
        results = self.tests_collection.get(
            where={"module_name": module_name},
            include=['metadatas', 'documents']
        )
        return self._format_get_results(results)

    def get_components_by_file(self, file_path: str) -> List[Dict[str, Any]]:
        """Get components from a specific file"""
        results = self.components_collection.get(
            where={"file_path": file_path},
            include=['metadatas', 'documents']
        )
        return self._format_get_results(results)

    def get_pr_analysis(self, pr_number: int) -> Optional[Dict[str, Any]]:
        """Get PR analysis by number"""
        try:
            results = self.pr_changes_collection.get(
                ids=[f"pr_{pr_number}"],
                include=['metadatas', 'documents']
            )
            if results['documents']:
                return {
                    'metadata': results['metadatas'][0],
                    'content': results['documents'][0],
                    'id': results['ids'][0]
                }
            return None
        except Exception as e:
            logging.error(f"Error getting PR analysis: {e}")
            return None

    def update_test_from_pr(self, test_id: str, pr_number: int, updated_content: str) -> bool:
        """Update a test case based on PR changes"""
        try:
            # Get existing test
            existing = self.tests_collection.get(
                ids=[test_id],
                include=['metadatas']
            )

            if not existing['metadatas']:
                return False

            # Update metadata
            metadata = existing['metadatas'][0]
            metadata['last_updated_pr'] = pr_number
            metadata['updated_timestamp'] = datetime.now().isoformat()

            # Update the test
            self.tests_collection.update(
                ids=[test_id],
                documents=[updated_content],
                metadatas=[metadata]
            )

            return True
        except Exception as e:
            logging.error(f"Error updating test: {e}")
            return False

    def _generate_id(self, *args) -> str:
        """Generate a consistent ID from arguments"""
        content = "_".join(str(arg) for arg in args)
        return hashlib.md5(content.encode()).hexdigest()

    def _format_search_results(self, results: Dict) -> Dict[str, Any]:
        """Format search results for easier consumption"""
        formatted = []

        if results['documents'] and len(results['documents']) > 0:
            for i, doc in enumerate(results['documents'][0]):
                formatted.append({
                    'document': doc,
                    'metadata': results['metadatas'][0][i],
                    'distance': results['distances'][0][i],
                    'id': results['ids'][0][i]
                })

        return {
            'results': formatted,
            'count': len(formatted)
        }

    def _format_get_results(self, results: Dict) -> List[Dict[str, Any]]:
        """Format get results for easier consumption"""
        formatted = []

        if results['documents']:
            for i, doc in enumerate(results['documents']):
                formatted.append({
                    'document': doc,
                    'metadata': results['metadatas'][i],
                    'id': results['ids'][i]
                })

        return formatted

    def health_check(self) -> Dict[str, Any]:
        """Check database health and return statistics"""
        stats = {}

        try:
            stats['components'] = self.components_collection.count()
            stats['dom_elements'] = self.dom_collection.count()
            stats['test_cases'] = self.tests_collection.count()
            stats['pr_changes'] = self.pr_changes_collection.count()
            stats['feedback'] = self.feedback_collection.count()
            stats['navigation_flows'] = self.flows_collection.count()
            stats['status'] = 'healthy'
        except Exception as e:
            stats['status'] = 'error'
            stats['error'] = str(e)

        return stats