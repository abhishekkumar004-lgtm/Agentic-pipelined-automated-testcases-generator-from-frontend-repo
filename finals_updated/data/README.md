# Data Storage Directory

This directory contains all persistent data for the Test Intelligence Platform.

## Directory Structure

```
data/
├── vector/          # ChromaDB vector database files
├── graph/           # Neo4j graph database data (if using embedded mode)
├── teststore/       # PostgreSQL data files (if using local instance)
├── logs/            # Database operation logs
└── backups/         # Database backups
```

## Storage Types

### 📊 Vector Database (ChromaDB)
- **Location:** `data/vector/`
- **Purpose:** Stores semantic embeddings for components, DOM elements, tests, and PR changes
- **Storage:** Local file-based storage with HNSW indexing
- **Size:** Grows with number of components and tests (~1-10MB per 1000 components)

### 🕸️ Graph Database (Neo4j)
- **Location:** `data/graph/` (if using embedded mode)
- **Purpose:** Component relationships, navigation flows, dependencies
- **Storage:** Can use external Neo4j instance or embedded mode
- **Size:** Depends on component complexity (~1-5MB per 100 components with relationships)

### 🗃️ TestStore Database (PostgreSQL)
- **Location:** `data/teststore/` (if using local instance)
- **Purpose:** Test cases, execution results, versioning, feedback
- **Storage:** Can use external PostgreSQL or local instance
- **Size:** Grows with test executions (~10-50MB per 1000 test runs)

## Configuration

Default paths are configured in:
- `databases/db_manager.py`
- `databases/init_databases.py`
- Environment variables (`.env` file)

## Backup Strategy

Regular backups are stored in `data/backups/` with timestamps:
- `vector_backup_YYYYMMDD_HHMMSS.tar.gz`
- `graph_backup_YYYYMMDD_HHMMSS.dump`
- `teststore_backup_YYYYMMDD_HHMMSS.sql`

## Environment Variables

Override default paths using:
```bash
# Vector DB path
CHROMA_PERSIST_DIRECTORY=/path/to/data/vector

# Neo4j data (if embedded)
NEO4J_DATA_DIRECTORY=/path/to/data/graph

# PostgreSQL data (if local)
POSTGRES_DATA_DIRECTORY=/path/to/data/teststore
```

## Maintenance

- **Cleanup:** Old logs and backups are retained for 30 days
- **Optimization:** Vector DB periodically optimizes indexes
- **Monitoring:** Health checks run automatically every hour