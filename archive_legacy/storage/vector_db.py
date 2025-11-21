"""
Vector Database for storing and retrieving frontend/automation catalogs
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, List, Optional


class VectorStore:
    """
    Vector store for catalog data
    Uses ChromaDB for vector similarity search
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize vector store

        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.provider = config.get('vector_db', {}).get('provider', 'chromadb')
        self.persist_directory = config.get('vector_db', {}).get('persist_directory', './vector_store')

        # Create persist directory
        Path(self.persist_directory).mkdir(parents=True, exist_ok=True)

        # Initialize vector DB client
        self.client = None
        self._init_client()

    def _init_client(self):
        """Initialize vector DB client based on provider"""
        if self.provider == 'chromadb':
            try:
                import chromadb
                self.client = chromadb.PersistentClient(path=self.persist_directory)
            except ImportError:
                print("ChromaDB not installed. Run: pip install chromadb")
                self.client = None
        elif self.provider == 'faiss':
            try:
                import faiss
                # FAISS setup would go here
                print("FAISS support coming soon")
                self.client = None
            except ImportError:
                print("FAISS not installed. Run: pip install faiss-cpu")
                self.client = None
        else:
            print(f"Unsupported vector DB provider: {self.provider}")
            self.client = None

    def store_frontend_catalog(self, catalog: Dict[str, Any]) -> bool:
        """
        Store frontend navigation catalog

        Args:
            catalog: Frontend catalog data

        Returns:
            True if successful
        """
        if not self.client:
            # Fallback to file storage
            return self._store_to_file('frontend_catalog.json', catalog)

        try:
            # Get or create collection
            collection = self.client.get_or_create_collection(
                name="frontend_catalog",
                metadata={"description": "Frontend navigation and selectors"}
            )

            # Store each module as a document
            modules = catalog.get('modules', {})

            for module_name, module_data in modules.items():
                # Create document
                doc_id = f"module_{module_name}"
                doc_text = json.dumps(module_data)

                # Add to collection
                collection.upsert(
                    ids=[doc_id],
                    documents=[doc_text],
                    metadatas=[{"module": module_name, "type": "frontend"}]
                )

            return True

        except Exception as e:
            print(f"Error storing frontend catalog: {e}")
            return self._store_to_file('frontend_catalog.json', catalog)

    def store_automation_catalog(self, catalog: Dict[str, Any]) -> bool:
        """
        Store automation framework catalog

        Args:
            catalog: Automation catalog data

        Returns:
            True if successful
        """
        if not self.client:
            # Fallback to file storage
            return self._store_to_file('automation_catalog.json', catalog)

        try:
            # Get or create collection
            collection = self.client.get_or_create_collection(
                name="automation_catalog",
                metadata={"description": "Automation framework functions and patterns"}
            )

            # Store common functions
            common_functions = catalog.get('common_functions', {})
            for func_name, func_info in common_functions.items():
                doc_id = f"func_{func_name}"
                doc_text = json.dumps(func_info)

                collection.upsert(
                    ids=[doc_id],
                    documents=[doc_text],
                    metadatas={"function": func_name, "type": "common_function"}
                )

            # Store page objects
            page_objects = catalog.get('page_objects', {})
            for class_name, class_info in page_objects.items():
                doc_id = f"page_{class_name}"
                doc_text = json.dumps(class_info)

                collection.upsert(
                    ids=[doc_id],
                    documents=[doc_text],
                    metadatas={"class": class_name, "type": "page_object"}
                )

            # NEW: Store XPath strategies
            xpath_strategies = catalog.get('xpath_strategies', {})
            if xpath_strategies:
                self._store_xpath_strategies(xpath_strategies)

            return True

        except Exception as e:
            print(f"Error storing automation catalog: {e}")
            return self._store_to_file('automation_catalog.json', catalog)

    def get_frontend_catalog(self, module: Optional[str] = None) -> Dict[str, Any]:
        """
        Retrieve frontend catalog

        Args:
            module: Optional specific module to retrieve

        Returns:
            Frontend catalog data
        """
        if not self.client:
            # Fallback to file storage
            return self._load_from_file('frontend_catalog.json')

        try:
            collection = self.client.get_collection(name="frontend_catalog")

            if module:
                # Get specific module
                results = collection.get(
                    ids=[f"module_{module}"]
                )

                if results and results['documents']:
                    return json.loads(results['documents'][0])
                return {}
            else:
                # Get all modules
                results = collection.get()

                catalog = {"modules": {}}
                for doc_id, doc_text in zip(results['ids'], results['documents']):
                    module_name = doc_id.replace('module_', '')
                    catalog['modules'][module_name] = json.loads(doc_text)

                return catalog

        except Exception as e:
            print(f"Error retrieving frontend catalog: {e}")
            return self._load_from_file('frontend_catalog.json')

    def get_automation_catalog(self) -> Dict[str, Any]:
        """
        Retrieve automation catalog

        Returns:
            Automation catalog data
        """
        if not self.client:
            # Fallback to file storage
            return self._load_from_file('automation_catalog.json')

        try:
            collection = self.client.get_collection(name="automation_catalog")
            results = collection.get()

            catalog = {
                "common_functions": {},
                "page_objects": {}
            }

            for doc_id, doc_text, metadata in zip(results['ids'], results['documents'], results['metadatas']):
                doc_type = metadata.get('type')

                if doc_type == 'common_function':
                    func_name = metadata.get('function')
                    catalog['common_functions'][func_name] = json.loads(doc_text)
                elif doc_type == 'page_object':
                    class_name = metadata.get('class')
                    catalog['page_objects'][class_name] = json.loads(doc_text)

            return catalog

        except Exception as e:
            print(f"Error retrieving automation catalog: {e}")
            return self._load_from_file('automation_catalog.json')

    def search_selectors(self, query: str, module: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Search for selectors using semantic search

        Args:
            query: Search query
            module: Optional module to limit search

        Returns:
            List of matching selectors
        """
        if not self.client:
            return []

        try:
            collection = self.client.get_collection(name="frontend_catalog")

            results = collection.query(
                query_texts=[query],
                n_results=5,
                where={"module": module} if module else None
            )

            selectors = []
            if results and results['documents']:
                for doc_text in results['documents'][0]:
                    data = json.loads(doc_text)
                    selectors.append(data)

            return selectors

        except Exception as e:
            print(f"Error searching selectors: {e}")
            return []

    def _store_to_file(self, filename: str, data: Dict[str, Any]) -> bool:
        """
        Fallback file storage

        Args:
            filename: File name
            data: Data to store

        Returns:
            True if successful
        """
        try:
            filepath = Path(self.persist_directory) / filename
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error storing to file: {e}")
            return False

    def _load_from_file(self, filename: str) -> Dict[str, Any]:
        """
        Fallback file loading

        Args:
            filename: File name

        Returns:
            Loaded data or empty dict
        """
        try:
            filepath = Path(self.persist_directory) / filename
            if filepath.exists():
                with open(filepath, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading from file: {e}")

        return {}

    def _store_xpath_strategies(self, xpath_strategies: Dict[str, Any]) -> bool:
        """
        Store XPath strategies in dedicated collection

        Args:
            xpath_strategies: Dictionary of XPath strategies from Agent 2

        Returns:
            True if successful
        """
        if not self.client:
            return self._store_to_file('xpath_strategies.json', xpath_strategies)

        try:
            # Get or create collection for XPath strategies
            collection = self.client.get_or_create_collection(
                name="xpath_strategies",
                metadata={"description": "DOM graph-based XPath strategies"}
            )

            for catalog_key, strategy_data in xpath_strategies.items():
                doc_id = f"xpath_{catalog_key}"
                doc_text = json.dumps(strategy_data)

                # Create metadata for better querying
                metadata = {
                    "module": strategy_data.get('module', ''),
                    "selector_name": strategy_data.get('selector_name', ''),
                    "element_type": strategy_data.get('element_type', ''),
                    "type": "xpath_strategy"
                }

                collection.upsert(
                    ids=[doc_id],
                    documents=[doc_text],
                    metadatas=[metadata]
                )

            return True

        except Exception as e:
            print(f"Error storing XPath strategies: {e}")
            return self._store_to_file('xpath_strategies.json', xpath_strategies)

    def get_xpath_strategies(self, module: Optional[str] = None,
                            selector_name: Optional[str] = None,
                            element_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Retrieve XPath strategies with optional filtering

        Args:
            module: Filter by module name
            selector_name: Filter by selector name
            element_type: Filter by element type (button, input, etc.)

        Returns:
            Dictionary of matching XPath strategies
        """
        if not self.client:
            all_strategies = self._load_from_file('xpath_strategies.json')
            # Apply filters manually if needed
            return self._filter_strategies(all_strategies, module, selector_name, element_type)

        try:
            collection = self.client.get_collection(name="xpath_strategies")

            # Build where clause
            where_clause = {}
            if module:
                where_clause["module"] = module
            if selector_name:
                where_clause["selector_name"] = selector_name
            if element_type:
                where_clause["element_type"] = element_type

            # Get results
            if where_clause:
                results = collection.get(where=where_clause)
            else:
                results = collection.get()

            # Parse results
            strategies = {}
            for doc_id, doc_text in zip(results['ids'], results['documents']):
                catalog_key = doc_id.replace('xpath_', '')
                strategies[catalog_key] = json.loads(doc_text)

            return strategies

        except Exception as e:
            print(f"Error retrieving XPath strategies: {e}")
            return self._load_from_file('xpath_strategies.json')

    def search_xpath_strategies(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """
        Semantic search for XPath strategies

        Args:
            query: Natural language query (e.g., "button to submit form")
            n_results: Number of results to return

        Returns:
            List of matching XPath strategy dictionaries
        """
        if not self.client:
            return []

        try:
            collection = self.client.get_collection(name="xpath_strategies")

            results = collection.query(
                query_texts=[query],
                n_results=n_results
            )

            strategies = []
            if results and results['documents']:
                for doc_text in results['documents'][0]:
                    strategies.append(json.loads(doc_text))

            return strategies

        except Exception as e:
            print(f"Error searching XPath strategies: {e}")
            return []

    def _filter_strategies(self, strategies: Dict[str, Any],
                          module: Optional[str],
                          selector_name: Optional[str],
                          element_type: Optional[str]) -> Dict[str, Any]:
        """
        Manually filter strategies (fallback when vector DB not available)

        Args:
            strategies: All strategies
            module: Module filter
            selector_name: Selector name filter
            element_type: Element type filter

        Returns:
            Filtered strategies
        """
        filtered = {}

        for key, strategy in strategies.items():
            if module and strategy.get('module') != module:
                continue
            if selector_name and strategy.get('selector_name') != selector_name:
                continue
            if element_type and strategy.get('element_type') != element_type:
                continue

            filtered[key] = strategy

        return filtered
