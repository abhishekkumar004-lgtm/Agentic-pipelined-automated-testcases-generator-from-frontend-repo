#!/usr/bin/env python3
"""
Check status of new fresh databases (not migrated ones)
"""

import os
from pathlib import Path
import json

def check_db_status():
    """Check if new databases are initialized and ready"""
    print("🔍 Checking New Database Status")
    print("=" * 40)

    base_dir = Path("data_updated")
    dbs = {
        "Vector DB": base_dir / "vector" / "chroma_data",
        "Automation DB": base_dir / "automation" / "chroma_data",
        "Graph DB": base_dir / "graph" / "chroma_data"
    }

    total_ready = 0

    for name, db_path in dbs.items():
        if db_path.exists() and db_path.is_dir():
            files = list(db_path.glob("*"))
            if files:
                print(f"✅ {name}: Ready ({len(files)}+ files)")
                total_ready += 1
            else:
                print(f"📁 {name}: Directory exists, but empty")
        else:
            print(f"❌ {name}: Not found")

    print(f"\n📊 Summary: {total_ready}/{len(dbs)} databases ready")

    # Check main components
    print("\n🔧 Checking Components...")
    components = ["main.py", "databases/", "improvements/", "core/", "agents/", "db_injestion/"]
    for comp in components:
        if Path(comp).exists():
            print(f"✅ {comp}")
        else:
            print(f"❌ {comp}")

    # Check env
    if Path(".env").exists():
        print("✅ .env configuration")
    else:
        print("❌ .env file missing")

    return total_ready == len(dbs)

if __name__ == "__main__":
    ready = check_db_status()
    if ready:
        print("\n🎉 All databases ready! You can now run the pipeline.")
    else:
        print("\n⚠️  Some databases need to be initialized first.")