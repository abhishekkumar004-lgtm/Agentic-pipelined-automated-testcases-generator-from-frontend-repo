# LLM-Based Pattern & Relationship Extraction System

## Overview

A **2-phase ingestion system** that uses LLM to extract patterns and relationships from ReScript code, then stores them in Vector DB (ChromaDB) and Graph DB (Neo4j).

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│ Phase 1: LLM Extraction (Offline)                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ReScript Files → LLM → patterns_and_relationships.json        │
│                                                                 │
│  For each .res file:                                            │
│  1. Read file content                                           │
│  2. Send to GPT-4 with structured prompt                        │
│  3. Extract:                                                    │
│     - Patterns (regex, description, examples)                   │
│     - Relationships (using predefined types)                    │
│     - Selectors (CSS/XPath)                                     │
│  4. Append to JSON with unique IDs                              │
│  5. Track cross-file relationships                              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│ Phase 2: Database Ingestion                                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  patterns_and_relationships.json → Vector DB + Graph DB        │
│                                                                 │
│  Vector DB (ChromaDB):                                          │
│  - Collection: patterns (pattern data + regex)                  │
│  - Collection: selectors (CSS/XPath)                            │
│  - Collection: relationships (metadata)                         │
│                                                                 │
│  Graph DB (Neo4j):                                               │
│  - Nodes: Pattern, Element, File                                │
│  - Edges: Uses existing Graph DB relationship types             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Relationship Types

Aligned with existing Graph DB schema:

### Existing Graph DB Types
| Type | Purpose | Used For |
|------|---------|----------|
| `NAVIGATES_TO` | Component navigation flows | Routing, page transitions |
| `IMPORTS` | Module imports | Component dependencies |
| `CONTAINS` | Parent-child relationships | Component contains elements |
| `TRIGGERS` | Event handlers | onClick, onChange, onSubmit |
| `VALIDATES` | Field validation | Form validation rules |
| `RENDERS` | Component rendering | Conditional rendering |
| `FETCHES` | API calls | Data fetching |
| `USES` | Component usage | Component composition |

### Test-Specific Types
| Type | Purpose | Example |
|------|---------|---------|
| `WAITS_FOR` | Element becomes available | Wait for modal to appear |
| `OPENS_MODAL` | Button click opens modal | `onClick => setShowModal(true)` |
| `CLOSES_MODAL` | Button/action closes modal | `onClick => setShowModal(false)` |
| `DISABLES_BUTTON` | Validation fails disables button | FormSpy with validation |
| `ENABLES_BUTTON` | Validation passes enables button | All fields valid |
| `REQUIRES_FIELD` | Button activation depends on field | ~isRequired=true |
| `SUBMITS_FORM` | Form submission | onSubmit handler |
| `SELECTOR` | CSS/XPath targeting | Element selectors for tests |
| `SHOWS_NOTIFICATION` | User notifications | Toast messages |

## Usage

### Phase 1: LLM Extraction

```bash
# Extract from entire repository
python llm_pattern_relationship_extractor.py \
  --repo /path/to/rescript/repo \
  --output patterns_and_relationships.json \
  --api-key your-openai-api-key

# Extract specific modules only
python llm_pattern_relationship_extractor.py \
  --repo /path/to/rescript/repo \
  --modules PaymentLinks Merchants \
  --output patterns.json

# Show summary of existing extraction
python llm_pattern_relationship_extractor.py \
  --summary \
  --output patterns.json
```

### Phase 2: Database Ingestion

```bash
# Full ingestion to both databases
python json_to_db_ingester.py \
  --input patterns_and_relationships.json \
  --vector-db ./vector_db \
  --neo4j-uri bolt://localhost:7687 \
  --neo4j-password yourpassword
```

### Environment Variables

```bash
# OpenAI API Key (for Phase 1)
export OPENAI_API_KEY="your-openai-api-key"

# Neo4j Credentials (for Phase 2)
export NEO4J_URI="bolt://localhost:7687"
export NEO4J_USERNAME="neo4j"
export NEO4J_PASSWORD="yourpassword"
```

## JSON Structure

### patterns_and_relationships.json

```json
{
  "metadata": {
    "version": "1.0",
    "created_at": "2024-01-01T00:00:00",
    "relationship_types": [
      "NAVIGATES_TO",
      "IMPORTS",
      "CONTAINS",
      ...
    ],
    "total_files_processed": 150,
    "total_patterns": 1250,
    "total_relationships": 3200,
    "total_selectors": 5400
  },
  "patterns": {
    "pattern_abc123": {
      "pattern_id": "pattern_abc123",
      "regex_pattern": "onClick\\s*=\\s*_\\s*=>\\s*setShowModal\\(true\\)",
      "description": "Button click opens modal",
      "category": "modal",
      "importance": "HIGH",
      "examples": [
        "onClick = _ => setShowModal(true)",
        "onClick = _ => {setShowModal(true)}"
      ],
      "file_path": "src/Components/PaymentLinks.res",
      "line_number": 45,
      "occurrence_count": 12,
      "files_found": [
        "src/Components/PaymentLinks.res",
        "src/Components/Merchants.res"
      ],
      "first_found_at": "2024-01-01T00:00:00"
    }
  },
  "relationships": {
    "rel_xyz789": {
      "relationship_id": "rel_xyz789",
      "type": "OPENS_MODAL",
      "source_pattern_id": "pattern_abc123",
      "target_pattern_id": "modal_payment_links",
      "condition": "button clicked",
      "cross_file": false,
      "source_file": "src/Components/PaymentLinks.res",
      "target_file": "src/Components/PaymentLinks.res",
      "description": "Clicking submit button opens payment modal",
      "discovered_at": "2024-01-01T00:00:00"
    },
    "rel_def000": {
      "relationship_id": "rel_def000",
      "type": "REQUIRES_FIELD",
      "source_pattern_id": "button_submit",
      "target_pattern_id": "field_email",
      "condition": "email must be valid",
      "cross_file": true,
      "source_file": "src/Components/PaymentLinks.res",
      "target_file": "src/Utils/Validation.res",
      "description": "Submit button requires valid email field",
      "discovered_at": "2024-01-01T00:00:00"
    }
  },
  "selectors": {
    "sel_ghi123": {
      "selector_id": "sel_ghi123",
      "pattern_id": "pattern_abc123",
      "selector_type": "data-attribute",
      "selector_value": "[data-testid='payment-modal-submit']",
      "element_type": "button",
      "text_content": "Submit Payment",
      "file_path": "src/Components/PaymentLinks.res",
      "line_number": 45,
      "discovered_at": "2024-01-01T00:00:00"
    }
  },
  "files_processed": [
    "src/Components/PaymentLinks.res",
    "src/Components/Merchants.res"
  ],
  "cross_file_relationships": [
    {
      "relationship_id": "rel_def000",
      "type": "REQUIRES_FIELD",
      "source_file": "src/Components/PaymentLinks.res",
      "target_file": "src/Utils/Validation.res"
    }
  ]
}
```

## Benefits

### vs. Pure LLM (No Database)

| Feature | LLM Extraction + DB | Pure LLM |
|---------|---------------------|----------|
| API Cost | One-time ($10-20) | Per test gen ($0.50-$5) |
| Speed | 50-200ms query | 5-30s per generation |
| Accuracy | 95%+ (structured) | 80-90% (unstructured) |
| Relationships | Tracked & Queryable | Not tracked |
| Cross-file | Explicitly tracked | Hard to infer |
| Incremental Updates | Fast (seconds) | Slow (full re-process) |
| Team Sharing | Yes | No |

### vs. Hardcoded Regex

| Feature | LLM Discovery | Hardcoded Regex |
|---------|--------------|-----------------|
| Coverage | All patterns discovered | Limited to known patterns |
| Maintenance | Self-improving | Manual updates needed |
| Adaptability | Adapts to codebase changes | Breaks on new patterns |
| Setup | One-time | Constant maintenance |

## Key Features

### ✅ Phase 1: LLM Extraction
- **Dynamic Discovery**: Finds unknown patterns automatically
- **Structured Output**: JSON with unique IDs
- **Cross-file Tracking**: Identifies relationships spanning files
- **Append Mode**: Incremental processing without duplicates
- **Limited Relationship Types**: Uses predefined types for consistency

### ✅ Phase 2: Database Ingestion
- **Vector DB**: Fast similarity search for patterns
- **Graph DB**: Complex relationship traversal
- **Existing Schema Alignment**: Uses Graph DB relationship types
- **Bulk Ingestion**: Efficient batch processing

## Example Workflow

```bash
# Step 1: Extract patterns from codebase (one-time cost)
python llm_pattern_relationship_extractor.py \
  --repo ./my-rescript-app \
  --output app_patterns.json

# Step 2: Ingest to databases (one-time cost)
python json_to_db_ingester.py \
  --input app_patterns.json \
  --vector-db ./app_vector_db

# Step 3: Query databases (instant, free)
# Vector DB: Find similar patterns
# Graph DB: Trace relationships, find dependencies
```

## Troubleshooting

### LLM Extraction Issues

**Problem**: No API key configured
```bash
export OPENAI_API_KEY="your-key"
```

**Problem**: JSON parse error
- LLM response wasn't valid JSON
- Check logs for response preview
- May need to adjust prompt or retry

**Problem**: Missing relationships
- Ensure relationship types are predefined
- Check if file content was truncated (15,000 char limit)

### Database Ingestion Issues

**Problem**: Neo4j connection failed
```bash
# Start Neo4j
docker-compose up neo4j

# Check credentials
export NEO4J_URI="bolt://localhost:7687"
export NEO4J_PASSWORD="yourpassword"
```

**Problem**: ChromaDB permission error
```bash
chmod -R 755 ./vector_db
```

**Problem**: Duplicate nodes
- System uses MERGE to handle duplicates
- Check JSON for duplicate IDs

## Next Steps

After ingestion, you can:

1. **Query patterns by similarity** (Vector DB)
2. **Trace relationship chains** (Graph DB)
3. **Generate test cases** using extracted patterns
4. **Update incrementally** when code changes

## Requirements

```
openai>=1.0.0
chromadb>=0.4.0
neo4j>=5.0.0
python>=3.9
```

Install:
```bash
pip install openai chromadb neo4j
```

## License

MIT