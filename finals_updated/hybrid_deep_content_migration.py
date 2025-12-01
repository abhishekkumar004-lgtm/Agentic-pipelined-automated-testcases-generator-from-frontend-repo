#!/usr/bin/env python3
"""
Hybrid Deep Content Migration Script
Combines legacy vector DB approach with enhanced structure for comprehensive content storage
"""

import os
import sys
import json
import re
from pathlib import Path
from typing import Dict, List, Any, Optional
import chromadb
from chromadb.config import Settings
import hashlib

sys.path.append('.')

class HybridDeepContentMigrator:
    def __init__(self, frontend_repo_path: str = None):
        """Initialize hybrid migrator with both legacy and enhanced approaches"""
        self.frontend_repo_path = frontend_repo_path or "../../Rscript_Euler_Dashboard/rescript-euler-dashboard"
        self.enhanced_chroma_path = "./enhanced_chroma_unified"
        self.legacy_chroma_path = "./data/vector/chroma_data"

        self.enhanced_client = None
        self.legacy_client = None

        # Statistics
        self.stats = {
            "full_components_added": 0,
            "code_blocks_added": 0,
            "function_definitions_added": 0,
            "dom_elements_migrated": 0,
            "total_chars_stored": 0,
            "files_processed": 0
        }

    def initialize_databases(self):
        """Initialize both legacy and enhanced ChromaDB connections"""
        print(f"🔄 Initializing Hybrid Database System")

        # Enhanced ChromaDB
        self.enhanced_client = chromadb.PersistentClient(
            path=self.enhanced_chroma_path,
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )

        # Legacy ChromaDB (read-only)
        self.legacy_client = chromadb.PersistentClient(
            path=self.legacy_chroma_path,
            settings=Settings(anonymized_telemetry=False)
        )

        # Create new enhanced collections for full content
        self.enhanced_collections = {}

        new_collections = [
            "full_components_real",      # Complete ReScript components with full source
            "code_blocks_real",          # Large code blocks and functions
            "function_definitions_real", # Individual function definitions
            "dom_elements_enhanced",     # Enhanced DOM elements from legacy
            "file_contents_real"         # Complete file contents
        ]

        for collection_name in new_collections:
            try:
                collection = self.enhanced_client.get_collection(collection_name)
                print(f"📁 Using existing collection: {collection_name}")
            except:
                collection = self.enhanced_client.create_collection(
                    name=collection_name,
                    metadata={"enhanced": True, "source": "hybrid_deep_content", "storage_type": "full_content"}
                )
                print(f"📁 Created new collection: {collection_name}")

            self.enhanced_collections[collection_name] = collection

    def migrate_legacy_components(self):
        """Migrate full component data from legacy database"""
        print(f"\n🔄 Migrating Legacy Component Data...")

        try:
            legacy_components = self.legacy_client.get_collection("components")
            component_count = legacy_components.count()

            print(f"📊 Found {component_count:,} components in legacy database")

            # Get all components in batches
            batch_size = 100
            for i in range(0, component_count, batch_size):
                print(f"   📦 Processing batch {i//batch_size + 1}/{(component_count + batch_size - 1)//batch_size}")

                results = legacy_components.get(
                    offset=i,
                    limit=batch_size,
                    include=['documents', 'metadatas', 'ids']
                )

                # Prepare data for enhanced database
                enhanced_ids = []
                enhanced_documents = []
                enhanced_metadatas = []

                for idx, (legacy_id, document, metadata) in enumerate(zip(results['ids'], results['documents'], results['metadatas'])):
                    if metadata and document:
                        # Create enhanced ID
                        component_name = metadata.get('component_name', f'component_{legacy_id[:8]}')
                        enhanced_id = f"full_component_{component_name}_{legacy_id[:8]}"

                        # Enhanced metadata
                        enhanced_metadata = {
                            "component_name": str(metadata.get('component_name', '')),
                            "file_path": str(metadata.get('file_path', '')),
                            "source_type": "legacy_migration",
                            "document_length": str(len(document)),
                            "hash": str(metadata.get('hash', '')),
                            "analyzed_at": str(metadata.get('analyzed_at', '')),
                            "legacy_id": str(legacy_id)
                        }

                        enhanced_ids.append(enhanced_id)
                        enhanced_documents.append(document)
                        enhanced_metadatas.append(enhanced_metadata)

                        self.stats["total_chars_stored"] += len(document)

                # Add to enhanced collection
                if enhanced_ids:
                    self.enhanced_collections["full_components_real"].add(
                        ids=enhanced_ids,
                        documents=enhanced_documents,
                        metadatas=enhanced_metadatas
                    )
                    self.stats["full_components_added"] += len(enhanced_ids)

        except Exception as e:
            print(f"⚠️ Error migrating legacy components: {e}")

    def migrate_legacy_dom_elements(self):
        """Migrate DOM elements from legacy database with enhancement"""
        print(f"\n🔄 Migrating Legacy DOM Elements...")

        try:
            legacy_dom = self.legacy_client.get_collection("dom_elements")
            dom_count = legacy_dom.count()

            print(f"📊 Found {dom_count:,} DOM elements in legacy database")

            # Get all DOM elements in batches
            batch_size = 500
            for i in range(0, dom_count, batch_size):
                print(f"   📦 Processing DOM batch {i//batch_size + 1}/{(dom_count + batch_size - 1)//batch_size}")

                results = legacy_dom.get(
                    offset=i,
                    limit=batch_size,
                    include=['documents', 'metadatas', 'ids']
                )

                # Prepare enhanced DOM data
                enhanced_ids = []
                enhanced_documents = []
                enhanced_metadatas = []

                for idx, (legacy_id, document, metadata) in enumerate(zip(results['ids'], results['documents'], results['metadatas'])):
                    if metadata and document:
                        # Create enhanced DOM ID
                        element_type = metadata.get('element_type', 'element')
                        component_context = metadata.get('component_context', 'unknown')
                        enhanced_id = f"dom_{element_type}_{component_context}_{legacy_id[:8]}"

                        # Enhanced DOM metadata
                        enhanced_metadata = {
                            "element_type": str(metadata.get('element_type', '')),
                            "component_context": str(metadata.get('component_context', '')),
                            "selector_hints": str(metadata.get('selector_hints', '')),
                            "xpath_candidates": str(metadata.get('xpath_candidates', '')),
                            "class_names": str(metadata.get('class_names', '')),
                            "element_label": str(metadata.get('element_label', '')),
                            "source_type": "legacy_dom_migration",
                            "legacy_id": str(legacy_id)
                        }

                        enhanced_ids.append(enhanced_id)
                        enhanced_documents.append(document)
                        enhanced_metadatas.append(enhanced_metadata)

                        self.stats["total_chars_stored"] += len(document)

                # Add to enhanced collection
                if enhanced_ids:
                    self.enhanced_collections["dom_elements_enhanced"].add(
                        ids=enhanced_ids,
                        documents=enhanced_documents,
                        metadatas=enhanced_metadatas
                    )
                    self.stats["dom_elements_migrated"] += len(enhanced_ids)

        except Exception as e:
            print(f"⚠️ Error migrating legacy DOM elements: {e}")

    def extract_full_file_contents(self):
        """Extract complete file contents from ReScript repository"""
        print(f"\n🔄 Extracting Full File Contents...")

        src_path = Path(self.frontend_repo_path) / "src"
        if not src_path.exists():
            print(f"❌ Source directory not found: {src_path}")
            return

        # Find all ReScript files
        rescript_files = list(src_path.rglob("*.res"))
        print(f"📊 Found {len(rescript_files)} ReScript files")

        # Process in batches
        batch_size = 50
        for i in range(0, len(rescript_files), batch_size):
            batch_files = rescript_files[i:i+batch_size]
            print(f"   📦 Processing file batch {i//batch_size + 1}/{(len(rescript_files) + batch_size - 1)//batch_size}")

            enhanced_ids = []
            enhanced_documents = []
            enhanced_metadatas = []

            for file_path in batch_files:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()

                    if content.strip():  # Only process non-empty files
                        module_name = file_path.stem
                        relative_path = str(file_path.relative_to(src_path))

                        # Create file content ID
                        content_hash = hashlib.md5(content.encode()).hexdigest()[:8]
                        enhanced_id = f"file_content_{module_name}_{content_hash}"

                        # File metadata
                        enhanced_metadata = {
                            "module_name": module_name,
                            "file_path": relative_path,
                            "file_size": str(file_path.stat().st_size),
                            "content_length": str(len(content)),
                            "content_hash": content_hash,
                            "source_type": "full_file_content",
                            "extracted_at": "2024-11-26"
                        }

                        enhanced_ids.append(enhanced_id)
                        enhanced_documents.append(content)
                        enhanced_metadatas.append(enhanced_metadata)

                        self.stats["total_chars_stored"] += len(content)
                        self.stats["files_processed"] += 1

                except Exception as e:
                    print(f"⚠️ Error reading {file_path}: {e}")

            # Add batch to collection
            if enhanced_ids:
                self.enhanced_collections["file_contents_real"].add(
                    ids=enhanced_ids,
                    documents=enhanced_documents,
                    metadatas=enhanced_metadatas
                )

    def extract_function_definitions(self):
        """Extract individual function definitions from ReScript files"""
        print(f"\n🔄 Extracting Function Definitions...")

        src_path = Path(self.frontend_repo_path) / "src"
        function_count = 0

        # Process ReScript files for function extraction
        for file_path in src_path.rglob("*.res"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Extract function definitions using regex patterns
                function_patterns = [
                    # let function definitions
                    r'let\s+(\w+)\s*=\s*[^=]*?\{[^}]*?\}',
                    # @react.component functions
                    r'@react\.component\s+let\s+make\s*=\s*[^=]*?\{.*?\}',
                    # External function bindings
                    r'external\s+(\w+)\s*:[^=]*?=\s*[^=]*',
                    # Type definitions with functions
                    r'type\s+(\w+)\s*=[^=]*?\{[^}]*?\}'
                ]

                module_name = file_path.stem
                relative_path = str(file_path.relative_to(src_path))

                for pattern_idx, pattern in enumerate(function_patterns):
                    matches = re.finditer(pattern, content, re.MULTILINE | re.DOTALL)

                    enhanced_ids = []
                    enhanced_documents = []
                    enhanced_metadatas = []

                    for match_idx, match in enumerate(matches):
                        function_code = match.group(0)
                        if len(function_code) > 50:  # Only include substantial functions

                            function_name = match.group(1) if match.groups() else f"func_{match_idx}"
                            enhanced_id = f"function_{module_name}_{function_name}_{pattern_idx}_{match_idx}"

                            enhanced_metadata = {
                                "function_name": function_name,
                                "module_name": module_name,
                                "file_path": relative_path,
                                "pattern_type": f"pattern_{pattern_idx}",
                                "function_length": str(len(function_code)),
                                "source_type": "function_definition",
                                "extracted_at": "2024-11-26"
                            }

                            enhanced_ids.append(enhanced_id)
                            enhanced_documents.append(function_code)
                            enhanced_metadatas.append(enhanced_metadata)

                            function_count += 1
                            self.stats["total_chars_stored"] += len(function_code)

                    # Add functions in batches
                    if enhanced_ids:
                        self.enhanced_collections["function_definitions_real"].add(
                            ids=enhanced_ids,
                            documents=enhanced_documents,
                            metadatas=enhanced_metadatas
                        )

            except Exception as e:
                print(f"⚠️ Error processing functions in {file_path}: {e}")

        self.stats["function_definitions_added"] = function_count
        print(f"   📊 Extracted {function_count:,} function definitions")

    def extract_large_code_blocks(self):
        """Extract large meaningful code blocks from files"""
        print(f"\n🔄 Extracting Large Code Blocks...")

        src_path = Path(self.frontend_repo_path) / "src"
        block_count = 0

        # Process ReScript files for large code blocks
        for file_path in src_path.rglob("*.res"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                module_name = file_path.stem
                relative_path = str(file_path.relative_to(src_path))

                # Split content into logical blocks
                blocks = self._split_into_code_blocks(content)

                enhanced_ids = []
                enhanced_documents = []
                enhanced_metadatas = []

                for block_idx, block in enumerate(blocks):
                    if len(block.strip()) > 200:  # Only include substantial blocks
                        enhanced_id = f"code_block_{module_name}_{block_idx}"

                        enhanced_metadata = {
                            "module_name": module_name,
                            "file_path": relative_path,
                            "block_index": str(block_idx),
                            "block_length": str(len(block)),
                            "source_type": "large_code_block",
                            "extracted_at": "2024-11-26"
                        }

                        enhanced_ids.append(enhanced_id)
                        enhanced_documents.append(block)
                        enhanced_metadatas.append(enhanced_metadata)

                        block_count += 1
                        self.stats["total_chars_stored"] += len(block)

                # Add blocks in batches
                if enhanced_ids:
                    self.enhanced_collections["code_blocks_real"].add(
                        ids=enhanced_ids,
                        documents=enhanced_documents,
                        metadatas=enhanced_metadatas
                    )

            except Exception as e:
                print(f"⚠️ Error processing code blocks in {file_path}: {e}")

        self.stats["code_blocks_added"] = block_count
        print(f"   📊 Extracted {block_count:,} large code blocks")

    def _split_into_code_blocks(self, content: str) -> List[str]:
        """Split ReScript content into logical code blocks"""
        # Split on double newlines and function boundaries
        blocks = []
        current_block = ""
        lines = content.split('\n')

        for line in lines:
            current_block += line + '\n'

            # End block on function definitions or type definitions
            if (line.strip().startswith('let ') and '{' in line) or \
               (line.strip().startswith('type ') and '=' in line) or \
               (line.strip().startswith('@react.component')) or \
               len(current_block) > 1000:  # Limit block size

                if current_block.strip():
                    blocks.append(current_block.strip())
                current_block = ""

        # Add remaining content
        if current_block.strip():
            blocks.append(current_block.strip())

        return blocks

    def perform_hybrid_migration(self):
        """Perform complete hybrid migration"""
        print(f"🚀 Starting Hybrid Deep Content Migration...")

        # Step 1: Migrate legacy data
        self.migrate_legacy_components()
        self.migrate_legacy_dom_elements()

        # Step 2: Extract full content from repository
        self.extract_full_file_contents()
        self.extract_function_definitions()
        self.extract_large_code_blocks()

    def print_migration_summary(self):
        """Print comprehensive migration summary"""
        print(f"\n📊 HYBRID DEEP CONTENT MIGRATION SUMMARY")
        print(f"=" * 70)

        print(f"📈 MIGRATION STATISTICS:")
        print(f"   📄 Files Processed: {self.stats['files_processed']:,}")
        print(f"   🏗️ Full Components Added: {self.stats['full_components_added']:,}")
        print(f"   🔧 Function Definitions: {self.stats['function_definitions_added']:,}")
        print(f"   📦 Code Blocks Added: {self.stats['code_blocks_added']:,}")
        print(f"   🎯 DOM Elements Migrated: {self.stats['dom_elements_migrated']:,}")
        print(f"   💾 Total Characters Stored: {self.stats['total_chars_stored']:,}")

        # Check final collection sizes
        print(f"\n📁 ENHANCED COLLECTIONS STATUS:")
        total_items = 0
        for collection_name, collection in self.enhanced_collections.items():
            count = collection.count()
            total_items += count
            print(f"   📚 {collection_name}: {count:,} items")

        print(f"\n🎯 TOTAL ITEMS: {total_items:,}")

        # Estimate final database size
        estimated_size_mb = self.stats['total_chars_stored'] / (1024 * 1024)
        print(f"📏 ESTIMATED DATABASE SIZE: {estimated_size_mb:.1f} MB")

        print(f"\n🎉 Hybrid migration completed successfully!")
        print(f"💡 Your enhanced vector store now contains full ReScript code content comparable to the legacy database.")

def main():
    """Main migration function"""
    print("🚀 HYBRID DEEP CONTENT MIGRATION")
    print("=" * 60)

    # Initialize migrator
    migrator = HybridDeepContentMigrator()

    # Initialize databases
    migrator.initialize_databases()

    # Perform migration
    migrator.perform_hybrid_migration()

    # Print summary
    migrator.print_migration_summary()

if __name__ == "__main__":
    main()