#!/usr/bin/env python3
"""
Comprehensive Flow Check - Verifies all files needed for the pipeline
"""

import ast
import re
from pathlib import Path
import json

def find_imports_in_file(file_path):
    """Find all imports in a Python file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        tree = ast.parse(content)
        imports = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)

        return imports
    except Exception as e:
        print(f"⚠️  Could not parse {file_path}: {e}")
        return []

def check_main_dependencies():
    """Check all dependencies of main.py"""
    print("🔍 ANALYZING MAIN.PY DEPENDENCIES")
    print("=" * 50)

    main_path = Path("main.py")
    if not main_path.exists():
        print("❌ main.py not found!")
        return

    print("📖 Analyzing imports in main.py...")
    imports = find_imports_in_file(main_path)

    # Find local imports (from core., from improvements., etc.)
    local_modules = []
    for imp in imports:
        if imp.startswith('core.') or imp.startswith('improvements.') or imp.startswith('agents.'):
            module_name = imp.split('.')[0]
            if module_name not in local_modules:
                local_modules.append(module_name)

    print(f"✅ Found {len(local_modules)} local modules")
    for module in local_modules:
        print(f"   - {module}")

    return local_modules, imports

def check_file_exists(description, file_path, critical=True):
    """Check if file exists and return status"""
    path = Path(file_path)
    exists = path.exists() and path.is_file()
    if exists:
        print(f"✅ {description}: {file_path}")
    else:
        status = "❌" if critical else "⚠️"
        print(f"{status} {description}: {file_path} {'(MISSING)' if critical else '(OPTIONAL)'}")
    return exists

def check_folder_exists(description, folder_path, required=True):
    """Check if folder exists and has content"""
    path = Path(folder_path)
    if path.exists() and path.is_dir():
        files = list(path.glob("*"))
        status = "✅" if len(files) > 0 else "⚠️"
        print(f"{status} {description}: {folder_path} ({len(files)} files)")
        return len(files) > 0
    else:
        status = "❌" if required else "⚠️"
        print(f"{status} {description}: {folder_path} {'(REQUIRED)' if required else '(OPTIONAL)'}")
        return False

def verify_module_structure(module_name):
    """Verify a module has expected structure"""
    module_path = Path(module_name)
    if not module_path.exists():
        print(f"❌ Module {module_name} doesn't exist")
        return False

    print(f"\n🔍 Checking {module_name} module structure:")

    # Check for __init__.py
    init_file = module_path / "__init__.py"
    if init_file.exists():
        print(f"   ✅ {module_name}/__init__.py")
    else:
        print(f"   ⚠️  {module_name}/__init__.py missing")

    # Count Python files
    py_files = list(module_path.glob("**/*.py"))
    print(f"   ✅ {len(py_files)} Python files in {module_name}/")

    # List main files
    main_files = [f for f in py_files if f.stem.startswith(('main', 'config', 'core', 'base')) or
                   f.stem in ['llm_client', 'agent_orchestrator', 'comprehensive_vector_graph_system']]

    for main_file in main_files[:5]:  # Show first 5 main files
        rel_path = str(main_file).replace(str(module_path) + "/", "")
        print(f"      - {rel_path}")

    if len(main_files) > 5:
        print(f"      ... and {len(main_files) - 5} more files")

    return True

def check_environment_files():
    """Check all environment and config files"""
    print("\n🔍 CHECKING ENVIRONMENT & CONFIG FILES")
    print("=" * 50)

    files_to_check = [
        (".env", "Environment configuration"),
        (".env.example", "Environment template"),
        ("requirements.txt", "Python dependencies"),
        ("db_config.json", "Database configuration"),
    ]

    all_good = True
    for file_path, description in files_to_check:
        if not check_file_exists(description, file_path):
            all_good = False

    return all_good

def check_database_structure():
    """Check database directories ready for new setup"""
    print("\n🔍 CHECKING DATABASE STRUCTURE")
    print("=" * 50)

    db_dirs = [
        ("Vector DB directory", "data_updated/vector"),
        ("Automation DB directory", "data_updated/automation"),
        ("Graph DB directory", "data_updated/graph"),
    ]

    for desc, path in db_dirs:
        check_folder_exists(desc, path, required=True)

    # Check db_injestion folder
    check_folder_exists("Database ingestion folder", "db_injestion", required=True)

    req_files = [
        ("DB initialization", "databases/init_databases.py"),
        ("DB manager", "databases/db_manager.py"),
        ("Vector manager", "databases/vector/chroma_manager.py"),
        ("Graph manager", "databases/graph/neo4j_manager.py"),
        ("Postgres manager", "databases/teststore/postgres_manager.py"),
    ]

    print(f"\n🔍 CHECKING DATABASE FILES:")
    all_good = True
    for file_path, description in req_files:
        if not check_file_exists(description, file_path):
            all_good = False

    return all_good

def check_unused_files():
    """Check for potentially unnecessary files"""
    print("\n🔍 CHECKING FOR UNUSED FILES")
    print("=" * 50)

    # Files that might be unnecessary
    potentially_unused = [
        "RUN_OUTPUTS.out",
        "README.md",
        "doc.md",
        "note.txt",
        "thumbs.db",
        ".DS_Store",
        "*.log",
        "*.tmp"
    ]

    unused_found = []
    for pattern in potentially_unused:
        matches = list(Path(".").glob(pattern))
        if matches:
            unused_found.extend(matches)

    if unused_found:
        print("🗑️  Potentially unused files found:")
        for file_path in unused_found[:10]:  # Show first 10
            print(f"   - {file_path}")
        if len(unused_found) > 10:
            print(f"   ... and {len(unused_found) - 10} more")
    else:
        print("✅ No obvious unused files found")

    return len(unused_found) == 0

def run_flow_verification():
    """Run complete flow verification"""
    print("🚀 COMPREHENSIVE FLOW VERIFICATION")
    print("=" * 60)

    # Check main entry point
    print("\n1. MAIN PIPELINE")
    check_file_exists("Main pipeline", "main.py")

    # Check dependencies
    local_modules, all_imports = check_main_dependencies()

    # Check module structure
    print("\n2. MODULE STRUCTURE")
    for module in local_modules:
        verify_module_structure(module)

    # Check environment files
    env_good = check_environment_files()

    # Check database structure
    db_good = check_database_structure()

    # Check for unused files
    unused_good = check_unused_files()

    # Final summary
    print("\n📊 FINAL SUMMARY")
    print("=" * 50)

    total_checks = sum([
        1,  # main.py
        len(local_modules),  # modules
        4,  # environment files
        7,  # database files
        1   # unused files check
    ])

    print(f"✅ Main pipeline found: main.py")
    print(f"✅ Required modules: {len(local_modules)} found")
    print(f"✅ Environment files: {'Complete' if env_good else 'Missing'}")
    print(f"✅ Database structure: {'Ready' if db_good else 'Needs setup'}")
    print(f"✅ File cleanliness: {'Clean' if unused_good else 'Has unused files'}")

    # Ready for use check
    pipeline_ready = all([
        Path("main.py").exists(),
        len(local_modules) >= 2,
        env_good,
        db_good
    ])

    if pipeline_ready:
        print(f"\n🎉 PIPELINE READY! You can now run:")
        print(f"   cd db_injestion && python3 run_all.py")
        print(f"   python3 main.py --help")
    else:
        print(f"\n⚠️  PIPELINE NEEDS SETUP. Please address issues above.")

    return pipeline_ready

if __name__ == "__main__":
    ready = run_flow_verification()
    exit(0 if ready else 1)