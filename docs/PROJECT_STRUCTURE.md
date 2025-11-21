# Project Structure

```
text-to-sql-powerhouse/
├── agents/                           # 8 Specialized AI Agents
│   ├── __init__.py
│   ├── base_agent.py                # Base class for all agents
│   ├── agent1_frontend_scanner.py   # Scans ReScript frontend repo
│   ├── agent2_automation_cataloger.py # Catalogs Python automation repo
│   ├── agent3_prompt_elaborator.py  # Converts human prompt to detailed scenario
│   ├── agent4_testcase_divider.py   # Divides into test cases
│   ├── agent5_step_generator.py     # Generates detailed steps with XPaths
│   ├── agent6_function_generator.py # Generates Python functions
│   ├── agent7_code_optimizer.py     # Optimizes using common functions
│   └── agent8_test_generator.py     # Creates test files
│
├── storage/                          # Data Storage Layer
│   ├── __init__.py
│   ├── vector_db.py                 # Vector database for catalogs
│   └── cache_manager.py             # Caching system
│
├── orchestrator/                     # Pipeline Coordination
│   ├── __init__.py
│   ├── pipeline.py                  # Main orchestrator
│   └── config_loader.py             # Configuration loader
│
├── text_to_sql.py                   # LLM integration utility
├── main.py                          # Entry point for users
│
├── config.example.yaml              # Example configuration
├── requirements-agents.txt          # Python dependencies
├── requirements.txt                 # LLM dependencies
│
├── README.md                        # Quick start guide
├── SOLUTION.md                      # Detailed architecture docs
└── PROJECT_STRUCTURE.md            # This file

Generated at runtime:
├── vector_store/                    # Vector database files
├── cache/                           # Cache directory
├── output/                          # Generated test files
│   ├── pages/                       # Page object files
│   └── tests/                       # Test files
└── config.yaml                      # Your configuration (gitignored)
```

## File Descriptions

### Core Entry Point
- **main.py** - User-facing CLI interface

### Agents (agents/)
1. **agent1_frontend_scanner.py** - Scans frontend repo, extracts navigation tree and XPath selectors
2. **agent2_automation_cataloger.py** - Catalogs automation repo, extracts common functions and patterns
3. **agent3_prompt_elaborator.py** - Uses LLM to convert casual description to detailed test scenario
4. **agent4_testcase_divider.py** - Divides scenario into discrete, reusable test cases
5. **agent5_step_generator.py** - Adds detailed implementation steps with selectors
6. **agent6_function_generator.py** - Generates Python page object functions
7. **agent7_code_optimizer.py** - Optimizes code using existing framework functions
8. **agent8_test_generator.py** - Creates proper pytest test files

### Storage (storage/)
- **vector_db.py** - Vector database for fast catalog retrieval (ChromaDB)
- **cache_manager.py** - Caches intermediate results

### Orchestrator (orchestrator/)
- **pipeline.py** - Coordinates all 8 agents in sequence
- **config_loader.py** - Loads and validates configuration

### Utilities
- **text_to_sql.py** - LLM integration for calling OpenAI/Anthropic APIs

## Usage Flow

```
User Input → main.py → Pipeline → [8 Agents] → Output Files
```

1. User runs: `python main.py --module UserManagement --input "login create delete"`
2. Pipeline loads catalogs from vector_store (or creates them)
3. Agents 3-8 process the input sequentially
4. Output files written to output/pages/ and output/tests/
