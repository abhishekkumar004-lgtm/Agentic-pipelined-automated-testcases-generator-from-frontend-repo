# Final Updated Probably - New Vector + Graph DB Pipeline

Streamlined pipeline focusing on the new vector and graph database systems.

## 🚀 Features

- **Hybrid Vector + Graph DB**: Enhanced field queries with relationship traversal
- **Dual Pipeline Modes**: PR-based and Summary-based test generation
- **New Database Architecture**: Chroma (vector) + Neo4j (graph) + PostgreSQL (metadata)
- **Integration Engine**: Advanced integration with automation repository

## 📁 Structure

```
final_updated_probably/
├── main.py                                    # Main pipeline
├── core/                                      # Core orchestration
├── agents/                                    # Agent system
├── improvements/                              # New vector/graph systems
│   ├── comprehensive_vector_graph_system.py   # Main hybrid system
│   ├── hybrid_vector_graph_query.py          # Query interface
│   ├── integration_engine.py                # Automation integration
│   └── unified_enhanced_vector_store.py     # Enhanced vector store
├── databases/                                 # DB managers
├── data_updated/                              # Empty directories for fresh DBs
│   ├── vector/                               # Chroma vector DB
│   ├── automation/                           # Automation vector DB
│   └── graph/                                # Graph DB
├── run_automation_repo_migration.py           # Migration script
├── run_enhanced_ingestion.py                  # Ingestion script
├── check_automation_migration_progress.py     # Progress checker
├── check_ingestion_progress.py               # Ingestion progress
├── .env + .env.example                       # Environment
├── requirements.txt                          # Dependencies
└── db_config.json                            # DB configuration
```

## 🎯 Quick Start

### 1. Setup Environment
```bash
cp .env.example .env
# Edit .env with your configurations (especially AUTOMATION_REPO_PATH)
pip install -r requirements.txt
```

### 2. Start Database Services
```bash
# Start Neo4j and PostgreSQL (only needed once)
docker-compose up -d

# Note: If port 5432 conflicts, use existing PostgreSQL on port 5433
# The .env is pre-configured to use port 5433
```

### 3. Initialize New Databases
```bash
python3 databases/init_databases.py
```
✅ This creates the vector, automation, and graph database directories and initializes schemas.

### 4. Run Migration (Fresh)
```bash
# Update YOUR_AUTOMATION_REPO_PATH with your actual path
python3 db_injestion/run_automation_repo_migration.py \
  --repo "/path/to/your/automation/repo" \
  --vector-db-path "./data_updated/automation/chroma_data"
```
✅ Example: `--repo "/Users/username/PycharmProjects/data-automation-testing"`

### 5. Run Ingestion (Fresh)
```bash
python3 db_injestion/run_enhanced_ingestion.py
```
✅ This processes frontend code and adds fields to the vector database.

### 6. Check Progress
```bash
python3 db_injestion/check_automation_migration_progress.py
python3 db_injestion/check_ingestion_progress.py
```

### 7. Quick Setup Option (All-in-One)
```bash
# Update run_all.py in db_injestion/ to include your repo path first, then:
cd db_injestion && python3 run_all.py
```

### 6. Run Pipeline

#### PR Mode:
```bash
python3 main.py --pr-mode --pr-id 28106 --vector-db-path "./data_updated/vector/chroma_data" --automation-db-path "./data_updated/automation/chroma_data"
```

#### Summary Mode:
```bash
python3 main.py --module deals --summary "Test agreement execution stage" --vector-db-path "./data_updated/vector/chroma_data"
```

#### Integration Mode:
```bash
python3 main.py --pr-mode --pr-id 28106 --integrate-mode --automation-db-path "./data_updated/automation/chroma_data" --enable-backfeed
```

## 🔧 New Database Components

### Vector DB (Chroma)
- Semantic field search
- Enhanced field metadata
- Module-based organization

### Graph DB (Neo4j)
- Field relationships
- Component dependencies
- Structural mapping

### Automation DB (Chroma)
- Test file indexing
- Page object mapping
- Common function extraction

## 📊 Key Improvements

1. **Fresh Database Setup**: Clean directories ready for new ingestion
2. **Hybrid Architecture**: Vector similarity + graph relationships
3. **Streamlined Dependencies**: Only essential files for new systems
4. **Enhanced Integration**: Better automation repo compatibility
5. **Progress Tracking**: Monitor ingestion and migration status

## ⚡ Commands

```bash
# Complete fresh setup (with example repo path)
docker-compose up -d
python3 databases/init_databases.py
python3 db_injestion/run_automation_repo_migration.py --repo "/Users/abhishek.kumar.004/PycharmProjects/data-automation-testing" --vector-db-path "./data_updated/automation/chroma_data"
python3 db_injestion/run_enhanced_ingestion.py

# Quick test
python3 main.py --help

# Run on specific PR
python3 main.py --pr-mode --pr-id 28106 --vector-db-path "./data_updated/vector/chroma_data" --automation-db-path "./data_updated/automation/chroma_data"

# Check ingestion progress
python3 db_injestion/check_automation_migration_progress.py
python3 db_injestion/check_ingestion_progress.py
```

## 📖 Key Files

- `main.py` - Main pipeline entry point
- `improvements/comprehensive_vector_graph_system.py` - Core hybrid system
- `run_enhanced_ingestion.py` - Database ingestion
- `check_ingestion_progress.py` - Progress monitoring