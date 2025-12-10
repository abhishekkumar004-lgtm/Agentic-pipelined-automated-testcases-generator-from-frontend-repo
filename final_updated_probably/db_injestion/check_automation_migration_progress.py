#!/usr/bin/env python3
"""
Check automation repository migration progress

Usage:
    python3 check_automation_migration_progress.py
"""

import re
import subprocess
from datetime import datetime, timedelta
from pathlib import Path


def get_process_runtime(pid):
    """Get process runtime in minutes"""
    try:
        result = subprocess.run(['ps', '-p', str(pid), '-o', 'etime='],
                              capture_output=True, text=True)
        if result.returncode == 0:
            etime = result.stdout.strip()
            parts = etime.split(':')
            if len(parts) == 2:
                minutes, seconds = map(int, parts)
                return minutes + seconds / 60
            elif len(parts) == 3:
                hours, minutes, seconds = map(int, parts)
                return hours * 60 + minutes + seconds / 60
    except:
        pass
    return None


def parse_log_file(log_path='automation_migration_progress.log'):
    """Parse log file to get progress"""
    log_file = Path(log_path)

    if not log_file.exists():
        print(f"❌ Log file not found: {log_path}")
        return None

    with open(log_file, 'r') as f:
        content = f.read()

    test_files = len(re.findall(r'✅ test_\w+\.py:', content))

    page_objects = len(re.findall(r'✅ \w+: \d+ methods', content))

    utils = len(re.findall(r'✅ \w+\.py: \d+ utilities', content))

    test_functions = re.findall(r'✅ test_\w+\.py: (\d+) functions', content)
    total_test_funcs = sum(int(n) for n in test_functions)

    is_complete = 'MIGRATION COMPLETE' in content

    stats_match = re.search(r'Test files: (\d+)', content)
    final_test_files = int(stats_match.group(1)) if stats_match else None

    return {
        'test_files': test_files,
        'test_functions': total_test_funcs,
        'page_objects': page_objects,
        'utilities': utils,
        'is_complete': is_complete,
        'final_stats': final_test_files
    }


def check_process_status(process_name='run_automation_repo_migration.py'):
    """Check if migration process is running"""
    try:
        result = subprocess.run(['pgrep', '-f', process_name],
                              capture_output=True, text=True)
        if result.returncode == 0:
            pid = int(result.stdout.strip().split()[0])
            return pid
    except:
        pass
    return None


def get_db_size(db_path='./data_updated/automation/chroma_data'):
    """Get current database size"""
    db_dir = Path(db_path)
    if not db_dir.exists():
        return 0

    try:
        result = subprocess.run(['du', '-sh', str(db_dir)],
                              capture_output=True, text=True)
        if result.returncode == 0:
            size = result.stdout.split()[0]
            return size
    except:
        pass
    return "Unknown"


def get_collection_counts(db_path='./data_updated/automation/chroma_data'):
    """Get collection counts if DB exists"""
    db_dir = Path(db_path)
    if not db_dir.exists():
        return None

    try:
        import chromadb
        client = chromadb.PersistentClient(path=db_path)
        collections = client.list_collections()

        counts = {}
        for coll in collections:
            counts[coll.name] = coll.count()

        return counts
    except:
        return None


def main():
    print("=" * 80)
    print("🤖 AUTOMATION REPOSITORY MIGRATION PROGRESS")
    print("=" * 80)

    pid = check_process_status()

    if pid:
        print(f"✅ Process running (PID: {pid})")
        runtime_min = get_process_runtime(pid)
        if runtime_min:
            print(f"⏱️  Runtime: {runtime_min:.1f} minutes ({runtime_min/60:.1f} hours)")
    else:
        print("⚠️  Migration process not running")
        print("\nTo start migration:")
        print("  nohup python3 run_automation_repo_migration.py \\")
        print("    --repo /Users/abhishek.kumar.004/PycharmProjects/data-automation-testing \\")
        print("    > automation_migration_progress.log 2>&1 &")

    print()

    progress = parse_log_file()

    if progress:
        print(f"📊 PROGRESS:")
        print(f"  Test files processed: {progress['test_files']}")
        print(f"  Test functions extracted: {progress['test_functions']:,}")
        print(f"  Page objects extracted: {progress['page_objects']}")
        print(f"  Utilities extracted: {progress['utilities']}")

        if progress['is_complete']:
            print(f"\n✅ MIGRATION COMPLETE!")
            if progress['final_stats']:
                print(f"  Final test files: {progress['final_stats']}")
        else:
            print(f"\n⏳ Migration in progress...")

            if runtime_min and progress['test_files'] > 0:
                files_per_min = progress['test_files'] / runtime_min
                remaining_files = 125 - progress['test_files']

                if remaining_files > 0:
                    remaining_min = remaining_files / files_per_min
                    eta = datetime.now() + timedelta(minutes=remaining_min)

                    print(f"\n⚡ Processing speed: {files_per_min:.1f} files/min")
                    print(f"⏳ Estimated remaining: {remaining_min:.0f} minutes ({remaining_min/60:.1f} hours)")
                    print(f"📅 Estimated completion: {eta.strftime('%I:%M %p')}")
    else:
        print("⚠️  Could not parse progress from log file")

    print()
    db_size = get_db_size()
    print(f"💾 Current database size: {db_size}")

    counts = get_collection_counts()
    if counts:
        print(f"\n📚 COLLECTION COUNTS:")
        for name, count in sorted(counts.items()):
            print(f"  {name}: {count:,}")

    print()
    print("=" * 80)
    print("📋 MONITORING COMMANDS:")
    print("=" * 80)
    print("Watch live progress:")
    print("  tail -f automation_migration_progress.log")
    print()
    print("Check last 20 lines:")
    print("  tail -20 automation_migration_progress.log")
    print()
    if pid:
        print("Stop migration (if needed):")
        print(f"  kill {pid}")
    print("=" * 80)


if __name__ == "__main__":
    main()
