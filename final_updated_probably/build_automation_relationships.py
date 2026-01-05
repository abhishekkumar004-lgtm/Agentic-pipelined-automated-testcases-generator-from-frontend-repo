#!/usr/bin/env python3
"""
Build module_coverage_map and page_object_relationships collections
Post-processing step for automation repo migration
"""

import chromadb
import json
import logging
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Set

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def build_relationships(db_path: str = "./data_updated/automation/chroma_data"):
    """Build relationship collections from existing data"""

    logger.info("=" * 80)
    logger.info("🔗 BUILDING AUTOMATION REPO RELATIONSHIPS")
    logger.info("=" * 80)

    client = chromadb.PersistentClient(path=db_path)

    test_files_coll = client.get_collection("test_files_complete")
    test_funcs_coll = client.get_collection("test_functions_detailed")
    page_objects_coll = client.get_collection("page_objects_complete")

    try:
        coverage_coll = client.get_collection("module_coverage_map")
        logger.info("✅ Found existing module_coverage_map collection")
    except:
        coverage_coll = client.create_collection("module_coverage_map")
        logger.info("✨ Created module_coverage_map collection")

    try:
        relationship_coll = client.get_collection("page_object_relationships")
        logger.info("✅ Found existing page_object_relationships collection")
    except:
        relationship_coll = client.create_collection("page_object_relationships")
        logger.info("✨ Created page_object_relationships collection")

    logger.info("\n📊 Phase 1: Building Module Coverage Map")
    logger.info("-" * 80)

    test_files = test_files_coll.get(limit=10000)

    module_to_tests: Dict[str, List[str]] = defaultdict(list)
    test_to_modules: Dict[str, List[str]] = {}

    for idx, (file_id, meta, doc) in enumerate(zip(test_files['ids'], test_files['metadatas'], test_files['documents'])):
        file_name = meta.get('file_name', '')
        file_path = meta.get('file_path', '')
        modules = meta.get('modules_covered', '[]')

        if isinstance(modules, str):
            try:
                modules = json.loads(modules)
            except:
                modules = []

        if not modules:
            file_stem = Path(file_name).stem.replace('test_', '')
            module = ''.join(word.capitalize() for word in file_stem.split('_'))
            modules = [module]

        test_to_modules[file_name] = modules

        for module in modules:
            module_to_tests[module].append(file_name)

    coverage_count = 0
    for module, test_list in module_to_tests.items():
        coverage_id = f"coverage_{module}_{hash(module) % 10000}"

        coverage_coll.add(
            ids=[coverage_id],
            documents=[f"""
Module Coverage Map: {module}

Covered by {len(test_list)} test files:
{chr(10).join(f'  - {test}' for test in test_list[:20])}

Test functions using this module: [extracted from test_functions]
Page objects for this module: [extracted from page_objects]
            """],
            metadatas=[{
                'module_name': module,
                'test_count': len(test_list),
                'test_files': json.dumps(test_list),
                'type': 'module_coverage'
            }]
        )
        coverage_count += 1

        if coverage_count % 10 == 0:
            logger.info(f"  Processed {coverage_count} modules...")

    logger.info(f"✅ Created {coverage_count} module coverage mappings")

    logger.info("\n📊 Phase 2: Building Page Object Relationships")
    logger.info("-" * 80)

    page_objects = page_objects_coll.get(limit=10000)
    test_functions = test_funcs_coll.get(limit=10000)

    page_to_tests: Dict[str, Set[str]] = defaultdict(set)
    test_to_pages: Dict[str, Set[str]] = defaultdict(set)

    for idx, (func_id, meta, doc) in enumerate(zip(test_functions['ids'], test_functions['metadatas'], test_functions['documents'])):
        test_file = meta.get('test_file', '')
        imports = meta.get('imports', '{}')

        if isinstance(imports, str):
            try:
                imports = json.loads(imports)
            except:
                imports = {}

        page_imports = imports.get('page_objects', [])

        for page in page_imports:
            page_to_tests[page].add(test_file)
            test_to_pages[test_file].add(page)

    relationship_count = 0
    for page_name, test_set in page_to_tests.items():
        rel_id = f"rel_{page_name}_{hash(page_name) % 10000}"

        test_list = list(test_set)

        relationship_coll.add(
            ids=[rel_id],
            documents=[f"""
Page Object Relationships: {page_name}

Used by {len(test_list)} test files:
{chr(10).join(f'  - {test}' for test in test_list[:20])}

Methods in this page object: [extracted from page_methods_detailed]
Common usage patterns: [extracted from code analysis]
            """],
            metadatas=[{
                'page_object': page_name,
                'test_count': len(test_list),
                'test_files': json.dumps(test_list),
                'type': 'page_relationship'
            }]
        )
        relationship_count += 1

        if relationship_count % 10 == 0:
            logger.info(f"  Processed {relationship_count} page objects...")

    logger.info(f"✅ Created {relationship_count} page object relationships")

    logger.info("\n📊 Phase 3: Building Test-to-Page Reverse Mappings")
    logger.info("-" * 80)

    test_rel_count = 0
    for test_file, page_set in test_to_pages.items():
        rel_id = f"test_rel_{test_file}_{hash(test_file) % 10000}"

        page_list = list(page_set)

        relationship_coll.add(
            ids=[rel_id],
            documents=[f"""
Test File Relationships: {test_file}

Uses {len(page_list)} page objects:
{chr(10).join(f'  - {page}' for page in page_list[:20])}

Module coverage: {test_to_modules.get(test_file, [])}
            """],
            metadatas=[{
                'test_file': test_file,
                'page_count': len(page_list),
                'page_objects': json.dumps(page_list),
                'modules': json.dumps(test_to_modules.get(test_file, [])),
                'type': 'test_relationship'
            }]
        )
        test_rel_count += 1

        if test_rel_count % 20 == 0:
            logger.info(f"  Processed {test_rel_count} test files...")

    logger.info(f"✅ Created {test_rel_count} test file relationships")

    logger.info("\n" + "=" * 80)
    logger.info("✅ RELATIONSHIP BUILDING COMPLETE!")
    logger.info("=" * 80)
    logger.info(f"📊 SUMMARY:")
    logger.info(f"  Module Coverage Maps: {coverage_count}")
    logger.info(f"  Page Object Relationships: {relationship_count}")
    logger.info(f"  Test File Relationships: {test_rel_count}")
    logger.info(f"  Total: {coverage_count + relationship_count + test_rel_count}")
    logger.info("=" * 80)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Build automation repo relationships')
    parser.add_argument('--db-path', default='./data_updated/automation/chroma_data',
                       help='Automation DB path')

    args = parser.parse_args()

    build_relationships(args.db_path)
