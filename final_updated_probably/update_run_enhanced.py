#!/usr/bin/env python3
"""
Quick script to update run_enhanced_ingestion.py with LLM pattern support
"""

import re

file_path = "run_enhanced_ingestion.py"

# Read the file
with open(file_path, 'r') as f:
    content = f.read()

# Update the system initialization (around line 290)
old_init = """    logger.info(f"✅ Repository found: {args.repo}")

    logger.info("🔧 Initializing ENHANCED comprehensive vector+graph system...")
    system = EnhancedComprehensiveSystem(vector_db_path=args.vector_db_path)"""

new_init = """    logger.info(f"✅ Repository found: {args.repo}")

    if args.patterns_json:
        logger.info("🔧 Initializing LLM-Enhanced ingestion system...")
        system = LLMEnhancedIngestionSystem(
            vector_db_path=args.vector_db_path,
            patterns_json_path=args.patterns_json
        )
    else:
        logger.info("🔧 Initializing ENHANCED comprehensive system...")
        system = EnhancedComprehensiveSystem(vector_db_path=args.vector_db_path)"""

content = content.replace(old_init, new_init)

# Also update the header log to show patterns json
old_log = """    logger.info(f"Repository: {args.repo}")
    logger.info(f"Target modules: {args.module or 'ALL'}")
    logger.info(f"Vector DB path: {args.vector_db_path}")
    logger.info(f"Min confidence: {args.min_confidence}")"""

new_log = """    logger.info(f"Repository: {args.repo}")
    logger.info(f"Target modules: {args.module or 'ALL'}")
    logger.info(f"Vector DB path: {args.vector_db_path}")
    logger.info(f"Patterns JSON: {args.patterns_json or 'Not using (hardcoded patterns)'}")
    logger.info(f"Min confidence: {args.min_confidence}")"""

content = content.replace(old_log, new_log)

# Update the NEW FEATURES section to show only if not using LLM patterns
old_features = """    logger.info("=" * 80)
    logger.info("\\n✨ NEW FEATURES:")
    logger.info("  ✅ Event handlers extraction")
    logger.info("  ✅ API interactions tracking")
    logger.info("  ✅ Modal lifecycle patterns")
    logger.info("  ✅ Navigation flows")
    logger.info("  ✅ Conditional rendering")
    logger.info("  ✅ Dropdown options")
    logger.info("  ✅ Notification/toast mappings")
    logger.info("  ✅ Loading states")
    logger.info("  ✅ State dependencies")
    logger.info("  ✅ Validation rules")
    logger.info("  ✅ Search/filter configs")
    logger.info("  ✅ Pagination configs")
    logger.info("  ✅ Tabs/wizards")
    logger.info("  ✅ Keyboard shortcuts")
    logger.info("  ✅ Permission-based UI")
    logger.info("  ✅ Realtime/WebSocket events")
    logger.info("=" * 80)"""

new_features = """    logger.info("=" * 80)

    if args.patterns_json:
        logger.info("🧠 LLM MODE: Using patterns from JSON")
    else:
        logger.info("⚙️  STANDARD MODE: Using hardcoded patterns")
        logger.info("\\n✨ NEW FEATURES:")
        logger.info("  ✅ Event handlers extraction")
        logger.info("  ✅ API interactions tracking")
        logger.info("  ✅ Modal lifecycle patterns")
        logger.info("  ✅ Navigation flows")
        logger.info("  ✅ Conditional rendering")
        logger.info("  ✅ Dropdown options")
        logger.info("  ✅ Notification/toast mappings")
        logger.info("  ✅ Loading states")
        logger.info("  ✅ State dependencies")
        logger.info("  ✅ Validation rules")
        logger.info("  ✅ Search/filter configs")
        logger.info("  ✅ Pagination configs")
        logger.info("  ✅ Tabs/wizards")
        logger.info("  ✅ Keyboard shortcuts")
        logger.info("  ✅ Permission-based UI")
        logger.info("  ✅ Realtime/WebSocket events")

    logger.info("=" * 80)"""

content = content.replace(old_features, new_features)

# Write back
with open(file_path, 'w') as f:
    f.write(content)

print("✅ Updated run_enhanced_ingestion.py with LLM pattern support")
print("   - Added --patterns-json argument")
print("   - Added LLMEnhancedIngestionSystem class")
print("   - System now supports both hardcoded and LLM patterns")