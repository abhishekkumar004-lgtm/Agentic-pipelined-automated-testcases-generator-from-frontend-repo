#!/usr/bin/env python3
"""
Complete Database Initialization and Ingestion Runner
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(title, command, description):
    """Run a command and display results"""
    print(f"\n🔧 {title}")
    print("=" * 50)
    print(f"📝 {description}")
    print(f"⚡ Command: {command}")
    print("-" * 50)

    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, cwd="..")

        if result.returncode == 0:
            print(f"✅ {title} completed successfully!")
            if result.stdout:
                print("\nOutput:")
                print(result.stdout)
        else:
            print(f"❌ {title} failed!")
            if result.stderr:
                print("\nError:")
                print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Failed to run {title}: {e}")
        return False

    return True

def check_prerequisites():
    """Check if prerequisites are met"""
    print("🔍 Checking Prerequisites...")

    checks = [
        ("Parent directory accessible", Path("..").exists()),
        ("Databases module exists", Path("../databases").exists()),
        ("Environment config exists", Path("../.env").exists()),
    ]

    all_good = True
    for name, condition in checks:
        if condition:
            print(f"✅ {name}")
        else:
            print(f"❌ {name} - Please fix before proceeding")
            all_good = False

    return all_good

def main():
    """Main runner function"""
    print("🚀 Database Initialization and Ingestion Runner")
    print("==================================================")

    if not check_prerequisites():
        print("\n❌ Prerequisites not met. Please fix the issues above.")
        sys.exit(1)

    steps = [
        ("Database Initialization", "python3 databases/init_databases.py",
         "Initialize vector, automation, and graph databases"),

        ("Automation Repo Migration", "python3 db_injestion/run_automation_repo_migration.py",
         "Migrate automation repository files to vector DB"),

        ("Enhanced Ingestion", "python3 db_injestion/run_enhanced_ingestion.py",
         "Enhanced ingestion with field processing and relationships"),
    ]

    print(f"\n📋 Running {len(steps)} steps in sequence...")

    for i, (title, command, description) in enumerate(steps, 1):
        print(f"\n📍 Step {i}/{len(steps)}")
        if not run_command(title, command, description):
            print(f"\n❌ Step {i} failed. Please check the error above.")
            return False

    print(f"\n🎉 All steps completed successfully!")
    print(f"\n📊 Next steps:")
    print(f"   1. Check migration progress: python3 db_injestion/check_automation_migration_progress.py")
    print(f"   2. Check ingestion progress: python3 db_injestion/check_ingestion_progress.py")
    print(f"   3. Run the pipeline: python3 main.py --help")

    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)