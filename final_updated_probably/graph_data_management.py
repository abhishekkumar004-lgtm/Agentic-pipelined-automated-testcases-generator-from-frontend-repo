#!/usr/bin/env python3
"""
Graph Data Management Utility
Manages persistent graph data for the comprehensive vector+graph system
"""

import os
import json
import shutil
from pathlib import Path
from datetime import datetime
import glob

class GraphDataManager:
    """Manages persistent graph data lifecycle"""

    def __init__(self, graph_dir: str = "./data_updated/graph"):
        self.graph_dir = Path(graph_dir)
        self.graph_dir.mkdir(parents=True, exist_ok=True)

    def get_latest_graph_file(self) -> Path:
        """Get the most recent graph file"""
        # Look for main file first
        main_file = self.graph_dir / "relationship_graph.json"
        if main_file.exists():
            return main_file

        # Look for latest intermediate file
        intermediate_files = list(self.graph_dir.glob("relationship_graph_intermediate_*.json"))
        if intermediate_files:
            return max(intermediate_files, key=os.path.getctime)

        raise FileNotFoundError("No graph data files found")

    def restore_from_checkpoint(self, target_file: Path = None):
        """Restore graph to main file from latest checkpoint"""
        if target_file is None:
            try:
                latest_file = self.get_latest_graph_file()
                target_path = self.graph_dir / "relationship_graph.json"

                shutil.copy2(latest_file, target_path)
                print(f"✅ Restored graph from: {latest_file}")
                print(f"📁 Target: {target_path}")
                return True
            except FileNotFoundError:
                print("❌ No checkpoint files found to restore")
                return False
        else:
            shutil.copy2(target_file, self.graph_dir / "relationship_graph.json")
            print(f"✅ Restored graph from: {target_file}")
            return True

    def cleanup_intermediate_files(self, keep_last: int = 5):
        """Clean up old intermediate checkpoint files, keeping the last N"""
        intermediate_files = sorted(
            list(self.graph_dir.glob("relationship_graph_intermediate_*.json")),
            key=os.path.getctime,
            reverse=True
        )

        files_to_delete = intermediate_files[keep_last:]
        for file in files_to_delete:
            file.unlink()
            print(f"🗑️  Deleted old checkpoint: {file.name}")

        print(f"🧹 Cleanup complete. Kept last {keep_last} checkpoints.")

    def get_graph_stats(self) -> dict:
        """Get statistics about the current graph data"""
        try:
            latest_file = self.get_latest_graph_file()
            with open(latest_file, 'r') as f:
                graph_data = json.load(f)

            return {
                "file": str(latest_file.name),
                "nodes_count": len(graph_data.get('nodes', {})),
                "edges_count": len(graph_data.get('edges', [])),
                "file_size_mb": latest_file.stat().st_size / (1024 * 1024),
                "last_modified": datetime.fromtimestamp(latest_file.stat().st_mtime).isoformat()
            }
        except Exception as e:
            return {"error": str(e)}

    def backup_graph_data(self, backup_dir: str = "./data_updated/graph_backup"):
        """Create backup of graph data"""
        backup_path = Path(backup_dir)
        backup_path.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = backup_path / f"graph_backup_{timestamp}.json"

        try:
            latest_file = self.get_latest_graph_file()
            shutil.copy2(latest_file, backup_file)
            print(f"💾 Graph backed up to: {backup_file}")
            return True
        except Exception as e:
            print(f"❌ Backup failed: {e}")
            return False

def main():
    """CLI interface for graph data management"""
    import argparse

    parser = argparse.ArgumentParser(description="Manage graph data")
    parser.add_argument("action", choices=["stats", "restore", "cleanup", "backup"], help="Action to perform")
    parser.add_argument("--keep", type=int, default=5, help="How many intermediate files to keep (for cleanup)")
    parser.add_argument("--file", help="Specific file to restore (for restore)")

    args = parser.parse_args()

    manager = GraphDataManager()

    if args.action == "stats":
        stats = manager.get_graph_stats()
        print("📊 Graph Data Statistics:")
        print("=" * 40)
        for key, value in stats.items():
            print(f"{key}: {value}")

    elif args.action == "restore":
        if args.file:
            success = manager.restore_from_checkpoint(Path(args.file))
        else:
            success = manager.restore_from_checkpoint()

        if success:
            print("✅ Graph restored successfully")
        else:
            print("❌ Graph restore failed")

    elif args.action == "cleanup":
        manager.cleanup_intermediate_files(args.keep)

    elif args.action == "backup":
        manager.backup_graph_data()

if __name__ == "__main__":
    main()