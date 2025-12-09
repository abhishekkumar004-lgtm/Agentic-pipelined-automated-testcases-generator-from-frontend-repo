#!/usr/bin/env python3
"""
Quick script to check enhanced ingestion progress and estimate completion time.

Usage:
    python3 check_ingestion_progress.py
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

def parse_log_file(log_path='enhanced_ingestion_progress.log'):
    """Parse log file to get current progress"""
    log_file = Path(log_path)

    if not log_file.exists():
        print(f"❌ Log file not found: {log_path}")
        return None

    progress_lines = []
    with open(log_file, 'r') as f:
        for line in f:
            if 'Progress:' in line:
                progress_lines.append(line)

    if not progress_lines:
        print("⚠️  No progress lines found in log yet")
        return None

    last_progress = progress_lines[-1]
    match = re.search(r'Progress: (\d+)/(\d+) files', last_progress)

    if match:
        current = int(match.group(1))
        total = int(match.group(2))
        return current, total

    return None

def check_process_status(process_name='run_enhanced_ingestion.py'):
    """Check if the ingestion process is running"""
    try:
        result = subprocess.run(['pgrep', '-f', process_name],
                              capture_output=True, text=True)
        if result.returncode == 0:
            pid = int(result.stdout.strip().split()[0])
            return pid
    except:
        pass
    return None

def get_db_size(db_path='./data_updated/vector/chroma_data'):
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

def main():
    print("=" * 80)
    print("📊 ENHANCED INGESTION PROGRESS CHECK")
    print("=" * 80)

    pid = check_process_status()

    if pid:
        print(f"✅ Process running (PID: {pid})")
        runtime_min = get_process_runtime(pid)
        if runtime_min:
            print(f"⏱️  Runtime: {runtime_min:.1f} minutes ({runtime_min/60:.1f} hours)")
    else:
        print("⚠️  Ingestion process not running")
        print("\nTo start ingestion:")
        print("  nohup python3 run_enhanced_ingestion.py \\")
        print("    --repo /Users/abhishek.kumar.004/Desktop/Rscript_Euler_Dashboard/rescript-euler-dashboard \\")
        print("    > enhanced_ingestion_progress.log 2>&1 &")
        return

    print()

    progress = parse_log_file()

    if progress:
        current, total = progress
        percent = (current / total) * 100

        print(f"📈 Progress: {current:,}/{total:,} files ({percent:.2f}%)")
        print()

        if runtime_min and current > 0:
            files_per_min = current / runtime_min
            remaining_files = total - current
            remaining_min = remaining_files / files_per_min
            total_min = runtime_min + remaining_min

            eta = datetime.now() + timedelta(minutes=remaining_min)

            print(f"⚡ Processing speed: {files_per_min:.1f} files/min")
            print()
            print(f"⏳ Estimated remaining time:")
            print(f"   {remaining_min:.0f} minutes ({remaining_min/60:.1f} hours)")
            print()
            print(f"📅 Estimated completion:")
            print(f"   {eta.strftime('%I:%M %p')} ({eta.strftime('%B %d, %Y')})")
            print()
            print(f"🕐 Total estimated runtime:")
            print(f"   {total_min:.0f} minutes ({total_min/60:.1f} hours)")
    else:
        print("⚠️  Could not parse progress from log file")

    print()
    db_size = get_db_size()
    print(f"💾 Current database size: {db_size}")

    print()
    print("=" * 80)
    print("📋 MONITORING COMMANDS:")
    print("=" * 80)
    print("Watch live progress:")
    print("  tail -f enhanced_ingestion_progress.log")
    print()
    print("Check progress updates:")
    print("  grep 'Progress:' enhanced_ingestion_progress.log | tail -10")
    print()
    print("Check collections created:")
    print("  python3 -c \"import chromadb; c=chromadb.PersistentClient(path='./data_updated/vector/chroma_data'); print(f'Collections: {len(c.list_collections())}')\"")
    print()
    print("Stop ingestion (if needed):")
    print(f"  kill {pid}")
    print("=" * 80)

if __name__ == "__main__":
    main()
