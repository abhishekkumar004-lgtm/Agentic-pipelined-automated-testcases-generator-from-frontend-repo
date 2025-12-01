#!/usr/bin/env python3
"""
Complete Frontend Repository Migration Script
Migrates all ReScript code from frontend repository to enhanced vector store
"""

import os
import sys
import json
import re
from pathlib import Path
from typing import Dict, List, Any, Optional
import chromadb
from chromadb.config import Settings

sys.path.append('.')

class CompleteFrontendMigrator:
    def __init__(self, frontend_repo_path: str = None):
        """Initialize with frontend repository path"""
        self.frontend_repo_path = frontend_repo_path or self._find_frontend_repo()
        self.enhanced_chroma_path = "./enhanced_chroma_unified"
        self.client = None

        # Statistics
        self.stats = {
            "modules_processed": 0,
            "jsx_elements_found": 0,
            "form_sections_found": 0,
            "component_patterns_found": 0,
            "selector_examples_found": 0,
            "total_files_analyzed": 0
        }

    def _find_frontend_repo(self) -> str:
        """Find frontend repository in common locations"""
        possible_paths = [
            "./frontend",
            "../frontend",
            "../../frontend",
            "./hyperswitch-control-center",
            "../hyperswitch-control-center",
            "../../hyperswitch-control-center",
            "../../Rscript_Euler_Dashboard/rescript-euler-dashboard"
        ]

        for path in possible_paths:
            if Path(path).exists() and (Path(path) / "src").exists():
                print(f"📍 Found frontend repo at: {path}")
                return str(Path(path).absolute())

        # Default to Rscript_Euler_Dashboard if available
        default_path = "../../Rscript_Euler_Dashboard/rescript-euler-dashboard"
        if Path(default_path).exists():
            print(f"📍 Using default frontend repo at: {default_path}")
            return str(Path(default_path).absolute())

        # If not found, ask user
        print("❌ Frontend repository not found in common locations")
        print("Please specify the path to your ReScript frontend repository:")
        return input("Frontend repo path: ").strip()

    def initialize_enhanced_chroma(self):
        """Initialize enhanced ChromaDB"""
        print(f"🔄 Initializing Enhanced ChromaDB at {self.enhanced_chroma_path}")

        self.client = chromadb.PersistentClient(
            path=self.enhanced_chroma_path,
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )

        # Create enhanced collections
        self.collections = {}
        collection_configs = [
            "jsx_elements_real",
            "form_sections_real",
            "component_patterns_real",
            "selector_examples_real",
            "module_metadata",
            "rescript_components"
        ]

        for collection_name in collection_configs:
            try:
                # Try to get existing collection
                collection = self.client.get_collection(collection_name)
                print(f"📁 Using existing collection: {collection_name}")
            except:
                # Create new collection
                collection = self.client.create_collection(
                    name=collection_name,
                    metadata={"enhanced": True, "source": "complete_frontend_repo"}
                )
                print(f"📁 Created new collection: {collection_name}")

            self.collections[collection_name] = collection

    def analyze_rescript_files(self) -> List[Dict]:
        """Analyze all ReScript files in the frontend repo"""
        print(f"🔍 Analyzing ReScript files in {self.frontend_repo_path}")

        src_path = Path(self.frontend_repo_path) / "src"
        if not src_path.exists():
            print(f"❌ Source directory not found: {src_path}")
            return []

        rescript_files = []

        # Find all .res files
        for res_file in src_path.rglob("*.res"):
            if res_file.is_file():
                rescript_files.append({
                    "path": str(res_file),
                    "relative_path": str(res_file.relative_to(src_path)),
                    "module_name": res_file.stem,
                    "size": res_file.stat().st_size
                })
                self.stats["total_files_analyzed"] += 1

        print(f"📊 Found {len(rescript_files)} ReScript files")
        return rescript_files

    def extract_jsx_elements_from_file(self, file_path: str) -> List[Dict]:
        """Extract JSX elements from a ReScript file"""
        jsx_elements = []

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract JSX elements with various patterns
            jsx_patterns = [
                # Input elements
                r'<input[^>]*(?:name|data-testid|id|className)=["\']([^"\']+)["\'][^>]*>',
                # Button elements
                r'<button[^>]*(?:type|className|onClick|data-testid)=["\']([^"\']+)["\'][^>]*>',
                # Form elements
                r'<form[^>]*(?:onSubmit|className|data-testid)=["\']([^"\']+)["\'][^>]*>',
                # Select elements
                r'<select[^>]*(?:name|data-testid|onChange)=["\']([^"\']+)["\'][^>]*>',
                # Div elements with data attributes
                r'<div[^>]*(?:data-testid|className|onClick)=["\']([^"\']+)["\'][^>]*>',
                # Any element with name attribute
                r'<\w+[^>]*name=["\']([^"\']+)["\'][^>]*>',
                # Any element with data-testid
                r'<\w+[^>]*data-testid=["\']([^"\']+)["\'][^>]*>'
            ]

            for pattern in jsx_patterns:
                matches = re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE)
                for match in matches:
                    element_html = match.group(0)

                    # Extract attributes
                    attrs = self._extract_attributes(element_html)

                    if attrs.get('name') or attrs.get('data-testid'):
                        element_id = attrs.get('name') or attrs.get('data-testid') or f"element_{len(jsx_elements)}"

                        jsx_elements.append({
                            "id": f"{Path(file_path).stem}_{element_id}",
                            "metadata": {
                                "component": Path(file_path).stem,
                                "field_name": attrs.get('name', ''),
                                "selector_type": "name" if attrs.get('name') else "data-testid",
                                "element_type": self._get_element_type(element_html),
                                "file_path": str(Path(file_path).relative_to(self.frontend_repo_path)),
                                "reliability_score": 0.9 if attrs.get('name') else 0.8
                            },
                            "document": element_html.strip()
                        })
                        self.stats["jsx_elements_found"] += 1

        except Exception as e:
            print(f"⚠️ Error processing {file_path}: {e}")

        return jsx_elements

    def _extract_attributes(self, element_html: str) -> Dict[str, str]:
        """Extract attributes from HTML element"""
        attrs = {}

        # Common attribute patterns
        attr_patterns = [
            r'name=["\']([^"\']+)["\']',
            r'data-testid=["\']([^"\']+)["\']',
            r'id=["\']([^"\']+)["\']',
            r'type=["\']([^"\']+)["\']',
            r'className=["\']([^"\']+)["\']'
        ]

        for pattern in attr_patterns:
            match = re.search(pattern, element_html)
            if match:
                attr_name = pattern.split('=')[0]
                attrs[attr_name] = match.group(1)

        return attrs

    def _get_element_type(self, element_html: str) -> str:
        """Get element type from HTML"""
        element_match = re.match(r'<(\w+)', element_html)
        return element_match.group(1) if element_match else "unknown"

    def extract_form_sections_from_file(self, file_path: str, content: str) -> List[Dict]:
        """Extract form sections from ReScript file"""
        form_sections = []

        # Look for section patterns
        section_patterns = [
            # useState for section visibility
            r'let\s+\((\w*[Ss]ection\w*),\s*set\w+\)\s*=\s*React\.useState',
            # Section toggle functions
            r'let\s+(\w*[Tt]oggle\w*[Ss]ection\w*)\s*=',
            # Collapsible section components
            r'<(\w*[Ss]ection\w*)[^>]*>',
            # Advanced/Basic sections
            r'(advanced|basic|payment|billing|shipping|address).*[Ss]ection',
        ]

        module_name = Path(file_path).stem

        for pattern in section_patterns:
            matches = re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE)
            for match in matches:
                section_name = match.group(1).lower()

                form_sections.append({
                    "id": f"{module_name}_{section_name}_section",
                    "metadata": {
                        "section_name": section_name,
                        "module": module_name,
                        "is_collapsible": "toggle" in match.group(0).lower() or "advanced" in section_name,
                        "toggle_selector": f'[data-button-text*="{section_name}"]',
                        "file_path": str(Path(file_path).relative_to(self.frontend_repo_path))
                    },
                    "document": f"{section_name.title()} section in {module_name} module"
                })
                self.stats["form_sections_found"] += 1

        return form_sections

    def extract_component_patterns_from_file(self, file_path: str, content: str) -> List[Dict]:
        """Extract component interaction patterns"""
        patterns = []
        module_name = Path(file_path).stem

        # Look for common patterns
        pattern_indicators = [
            # Form submission patterns
            (r'onSubmit\s*=\s*["{]?(\w+)', "form_submission"),
            # Modal patterns
            (r'(open|show|toggle)\w*[Mm]odal', "modal_interaction"),
            # Navigation patterns
            (r'Router\.|navigate|redirect', "navigation"),
            # API call patterns
            (r'fetch|axios|api\.|post\(|get\(', "api_interaction"),
            # State management patterns
            (r'useState|useReducer|dispatch', "state_management")
        ]

        for pattern_regex, pattern_type in pattern_indicators:
            if re.search(pattern_regex, content, re.IGNORECASE):
                patterns.append({
                    "id": f"{module_name}_{pattern_type}_pattern",
                    "metadata": {
                        "pattern_type": pattern_type,
                        "module": module_name,
                        "complexity": self._assess_complexity(content),
                        "file_path": str(Path(file_path).relative_to(self.frontend_repo_path))
                    },
                    "document": f"{pattern_type.replace('_', ' ').title()} pattern in {module_name}"
                })
                self.stats["component_patterns_found"] += 1

        return patterns

    def _assess_complexity(self, content: str) -> str:
        """Assess code complexity based on various factors"""
        complexity_indicators = [
            (r'useEffect|useCallback|useMemo', 5),
            (r'useState', 3),
            (r'if\s*\(|switch\s*\(', 2),
            (r'map\s*\(|filter\s*\(|reduce\s*\(', 4),
            (r'fetch|axios|api\.', 3),
            (r'onSubmit|onClick|onChange', 2)
        ]

        score = 0
        for pattern, weight in complexity_indicators:
            matches = len(re.findall(pattern, content, re.IGNORECASE))
            score += matches * weight

        if score > 50:
            return "high"
        elif score > 20:
            return "medium"
        else:
            return "low"

    def extract_selector_examples(self, jsx_elements: List[Dict]) -> List[Dict]:
        """Create selector examples from JSX elements"""
        selector_examples = []

        # Group by field names to create comprehensive selector strategies
        field_groups = {}
        for element in jsx_elements:
            field_name = element["metadata"].get("field_name", "")
            if field_name:
                if field_name not in field_groups:
                    field_groups[field_name] = []
                field_groups[field_name].append(element)

        for field_name, elements in field_groups.items():
            if len(elements) > 0:
                primary_element = elements[0]

                # Create selector strategies
                primary_selector = f'input[name="{field_name}"]'
                fallback_selectors = [
                    f'[data-testid*="{field_name}"]',
                    f'.{field_name}-field',
                    f'#{field_name}'
                ]

                selector_examples.append({
                    "id": f"{field_name}_selector_strategy",
                    "metadata": {
                        "field": field_name,
                        "primary_selector": primary_selector,
                        "fallback_selectors": fallback_selectors,
                        "success_rate": 0.95,
                        "usage_count": len(elements),
                        "components": list(set(el["metadata"]["component"] for el in elements))
                    },
                    "document": f"Selector strategies for {field_name} field across multiple components"
                })
                self.stats["selector_examples_found"] += 1

        return selector_examples

    def create_module_metadata(self, rescript_files: List[Dict]) -> List[Dict]:
        """Create metadata for all modules"""
        module_metadata = []

        # Group by module categories
        module_categories = {
            "payment": ["payment", "billing", "invoice", "refund", "settlement"],
            "customer": ["customer", "user", "profile", "account"],
            "order": ["order", "transaction", "checkout"],
            "analytics": ["analytics", "dashboard", "report", "metric"],
            "settings": ["settings", "config", "preference", "admin"],
            "auth": ["auth", "login", "signup", "password"],
            "ui": ["button", "modal", "form", "input", "select"]
        }

        for file_info in rescript_files:
            module_name = file_info["module_name"].lower()

            # Determine category
            category = "general"
            for cat, keywords in module_categories.items():
                if any(keyword in module_name for keyword in keywords):
                    category = cat
                    break

            module_metadata.append({
                "id": f"module_{file_info['module_name']}",
                "metadata": {
                    "module_name": file_info["module_name"],
                    "category": category,
                    "file_path": file_info["relative_path"],
                    "file_size": file_info["size"],
                    "last_analyzed": "2024-11-26"
                },
                "document": f"Module {file_info['module_name']} in category {category}"
            })

        return module_metadata

    def populate_enhanced_collections(self):
        """Populate all enhanced collections with complete frontend repo data"""
        print(f"🚀 Starting complete frontend repository migration...")

        # Step 1: Analyze all ReScript files
        rescript_files = self.analyze_rescript_files()
        if not rescript_files:
            print("❌ No ReScript files found")
            return

        # Step 2: Process each file
        all_jsx_elements = []
        all_form_sections = []
        all_component_patterns = []

        print(f"📊 Processing {len(rescript_files)} files...")

        for i, file_info in enumerate(rescript_files):
            if i % 10 == 0:
                print(f"   📄 Processing file {i+1}/{len(rescript_files)}: {file_info['module_name']}")

            file_path = file_info["path"]

            try:
                # Read file content
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Extract elements
                jsx_elements = self.extract_jsx_elements_from_file(file_path)
                all_jsx_elements.extend(jsx_elements)

                form_sections = self.extract_form_sections_from_file(file_path, content)
                all_form_sections.extend(form_sections)

                component_patterns = self.extract_component_patterns_from_file(file_path, content)
                all_component_patterns.extend(component_patterns)

                self.stats["modules_processed"] += 1

            except Exception as e:
                print(f"⚠️ Error processing {file_info['module_name']}: {e}")

        # Step 3: Generate selector examples and metadata
        print(f"🔍 Generating selector examples...")
        all_selector_examples = self.extract_selector_examples(all_jsx_elements)

        print(f"📋 Creating module metadata...")
        all_module_metadata = self.create_module_metadata(rescript_files)

        # Step 4: Populate collections
        collection_data = {
            "jsx_elements_real": all_jsx_elements,
            "form_sections_real": all_form_sections,
            "component_patterns_real": all_component_patterns,
            "selector_examples_real": all_selector_examples,
            "module_metadata": all_module_metadata,
            "rescript_components": rescript_files  # Store file info as components
        }

        for collection_name, data in collection_data.items():
            if data:
                print(f"📁 Populating {collection_name} with {len(data)} items...")

                try:
                    collection = self.collections[collection_name]

                    # Prepare data for ChromaDB
                    ids = []
                    documents = []
                    metadatas = []

                    for item in data:
                        if collection_name == "rescript_components":
                            # Handle file info differently
                            ids.append(f"component_{item['module_name']}")
                            documents.append(f"ReScript component: {item['module_name']}")
                            metadatas.append({
                                "module_name": item["module_name"],
                                "relative_path": item["relative_path"],
                                "file_size": str(item["size"])
                            })
                        else:
                            ids.append(item["id"])
                            documents.append(item["document"])

                            # Clean metadata for ChromaDB
                            metadata = {}
                            for k, v in item["metadata"].items():
                                if isinstance(v, (str, int, float, bool)):
                                    metadata[k] = str(v) if not isinstance(v, str) else v
                                elif isinstance(v, list):
                                    metadata[k] = ", ".join(str(x) for x in v)
                                else:
                                    metadata[k] = str(v)
                            metadatas.append(metadata)

                    # Add to collection in batches
                    batch_size = 100
                    for i in range(0, len(ids), batch_size):
                        batch_ids = ids[i:i+batch_size]
                        batch_docs = documents[i:i+batch_size]
                        batch_metadata = metadatas[i:i+batch_size]

                        collection.add(
                            ids=batch_ids,
                            documents=batch_docs,
                            metadatas=batch_metadata
                        )

                    print(f"   ✅ Added {len(data)} items to {collection_name}")

                except Exception as e:
                    print(f"   ❌ Error populating {collection_name}: {e}")

    def print_migration_summary(self):
        """Print migration summary"""
        print(f"\n📊 COMPLETE FRONTEND MIGRATION SUMMARY")
        print(f"=" * 60)
        print(f"📁 Frontend Repository: {self.frontend_repo_path}")
        print(f"📂 Enhanced ChromaDB: {self.enhanced_chroma_path}")
        print(f"")
        print(f"📈 MIGRATION STATISTICS:")
        print(f"   📄 Total Files Analyzed: {self.stats['total_files_analyzed']}")
        print(f"   🔧 Modules Processed: {self.stats['modules_processed']}")
        print(f"   🎯 JSX Elements Found: {self.stats['jsx_elements_found']}")
        print(f"   📋 Form Sections Found: {self.stats['form_sections_found']}")
        print(f"   🔀 Component Patterns Found: {self.stats['component_patterns_found']}")
        print(f"   🎯 Selector Examples Created: {self.stats['selector_examples_found']}")

        # Verify collections
        print(f"\n📁 ENHANCED COLLECTIONS STATUS:")
        for collection_name, collection in self.collections.items():
            count = collection.count()
            print(f"   📚 {collection_name}: {count} items")

        print(f"\n🎉 Migration completed successfully!")
        print(f"💡 The enhanced vector store now contains comprehensive data from your entire frontend repository.")

def main():
    """Main migration function"""
    print("🚀 COMPLETE FRONTEND REPOSITORY MIGRATION")
    print("=" * 60)

    # Initialize migrator
    migrator = CompleteFrontendMigrator()

    # Initialize ChromaDB
    migrator.initialize_enhanced_chroma()

    # Perform migration
    migrator.populate_enhanced_collections()

    # Print summary
    migrator.print_migration_summary()

if __name__ == "__main__":
    main()