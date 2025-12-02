# 🗄️ Vector DB & Graph DB Storage and Retrieval System

## Complete Guide: How Data is Stored and Retrieved by Agents

---

## 📊 ARCHITECTURE OVERVIEW

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      HYBRID DATABASE SYSTEM                             │
│                                                                         │
│  ┌───────────────────────────────┐   ┌──────────────────────────────┐  │
│  │   VECTOR DATABASE (ChromaDB)  │   │  GRAPH DATABASE (Neo4j)      │  │
│  │   Semantic Search             │   │  Relationship Traversal      │  │
│  │   18 Collections              │   │  Component Relationships     │  │
│  │   Embeddings-based            │   │  Import Graph                │  │
│  └───────────────────────────────┘   └──────────────────────────────┘  │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │   POSTGRESQL (Optional)                                         │   │
│  │   Test Metadata Storage                                         │   │
│  │   Test Execution History                                        │   │
│  └─────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 1️⃣ VECTOR DATABASE (ChromaDB) - STORAGE STRUCTURE

### **18 Collections for Multi-Level Storage**

ChromaDB stores code at different granularity levels for comprehensive semantic search:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                  CHROMADB - 18 COLLECTIONS                              │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  LEVEL 1: FILE-LEVEL STORAGE                                            │
│  ───────────────────────────                                            │
│  Collection: files_complete                                             │
│                                                                         │
│  Stores: Complete file contents                                        │
│  Purpose: Full-file semantic search                                    │
│                                                                         │
│  Example Document:                                                      │
│  ┌─────────────────────────────────────────────────────────────┐       │
│  │ @react.component                                            │       │
│  │ let PaymentLinksForm = () => {                              │       │
│  │   let (amount, setAmount) = React.useState("")              │       │
│  │   <div>                                                     │       │
│  │     <input name="PaymentAmount" type="text" />              │       │
│  │   </div>                                                    │       │
│  │ }                                                           │       │
│  └─────────────────────────────────────────────────────────────┘       │
│                                                                         │
│  Metadata Stored:                                                      │
│  {                                                                      │
│    "file_id": "file_abc123",                                            │
│    "file_path": "/repo/src/PaymentLinksForm.res",                       │
│    "file_name": "PaymentLinksForm.res",                                 │
│    "extension": ".res",                                                 │
│    "total_lines": 150,                                                  │
│    "file_hash": "md5_hash",                                             │
│    "level": "file"                                                      │
│  }                                                                      │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  LEVEL 2: COMPONENT-LEVEL STORAGE                                       │
│  ─────────────────────────────────                                      │
│  Collection: components_detailed                                        │
│                                                                         │
│  Stores: Individual React components                                   │
│  Purpose: Component-specific semantic search                           │
│                                                                         │
│  Example Document:                                                      │
│  ┌─────────────────────────────────────────────────────────────┐       │
│  │ @react.component                                            │       │
│  │ let PaymentLinksForm = () => {                              │       │
│  │   let (amount, setAmount) = React.useState("")              │       │
│  │   <div className="payment-form">                            │       │
│  │     <input name="PaymentAmount" />                          │       │
│  │   </div>                                                    │       │
│  │ }                                                           │       │
│  └─────────────────────────────────────────────────────────────┘       │
│                                                                         │
│  Metadata Stored:                                                      │
│  {                                                                      │
│    "component_id": "comp_PaymentLinksForm_xyz789",                      │
│    "component_name": "PaymentLinksForm",                                │
│    "file_path": "/repo/src/PaymentLinksForm.res",                       │
│    "file_id": "file_abc123",                                            │
│    "start_line": 10,                                                    │
│    "end_line": 150,                                                     │
│    "line_count": 140,                                                   │
│    "level": "component"                                                 │
│  }                                                                      │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  LEVEL 3: FUNCTION-LEVEL STORAGE                                        │
│  ─────────────────────────────────                                      │
│  Collection: functions_granular                                         │
│                                                                         │
│  Stores: Individual functions/methods                                  │
│  Purpose: Function-specific semantic search                            │
│                                                                         │
│  Example Document:                                                      │
│  ┌─────────────────────────────────────────────────────────────┐       │
│  │ let handleAmountChange = (event) => {                       │       │
│  │   let value = event->ReactEvent.Form.target["value"]        │       │
│  │   setAmount(_ => value)                                     │       │
│  │   validateAmount(value)                                     │       │
│  │ }                                                           │       │
│  └─────────────────────────────────────────────────────────────┘       │
│                                                                         │
│  Metadata:                                                              │
│  {                                                                      │
│    "function_id": "func_handleAmountChange_def456",                     │
│    "function_name": "handleAmountChange",                               │
│    "component_id": "comp_PaymentLinksForm_xyz789",                      │
│    "file_path": "/repo/src/PaymentLinksForm.res",                       │
│    "start_line": 25,                                                    │
│    "end_line": 29,                                                      │
│    "level": "function"                                                  │
│  }                                                                      │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  LEVEL 4: SPECIALIZED COLLECTIONS                                       │
│  ─────────────────────────────────                                      │
│                                                                         │
│  Collection: fields_catalog_exhaustive                                  │
│  ┌─────────────────────────────────────────────────────────────┐       │
│  │ Field: PaymentAmount                                        │       │
│  │ Type: text                                                  │       │
│  │ Required: true                                              │       │
│  │ Component: PaymentLinksForm                                 │       │
│  │ Context: <input name="PaymentAmount" type="text" />         │       │
│  └─────────────────────────────────────────────────────────────┘       │
│  Metadata:                                                              │
│  {                                                                      │
│    "field_id": "field_PaymentAmount_ghi012",                            │
│    "field_name": "PaymentAmount",                                       │
│    "field_type": "text",                                                │
│    "required": true,                                                    │
│    "component_name": "PaymentLinksForm",                                │
│    "line_number": 45,                                                   │
│    "level": "field"                                                     │
│  }                                                                      │
│                                                                         │
│  Collection: jsx_elements_complete                                      │
│  ┌─────────────────────────────────────────────────────────────┐       │
│  │ <button                                                     │       │
│  │   data-testid="create-payment-link-btn"                     │       │
│  │   onClick={handleCreateLink}                                │       │
│  │ >                                                           │       │
│  │   Create Link                                               │       │
│  │ </button>                                                   │       │
│  └─────────────────────────────────────────────────────────────┘       │
│  Metadata:                                                              │
│  {                                                                      │
│    "element_type": "button",                                            │
│    "data-testid": "create-payment-link-btn",                            │
│    "text_content": "Create Link",                                       │
│    "component_name": "PaymentLinksForm",                                │
│    "line_number": 50,                                                   │
│    "level": "jsx_element"                                               │
│  }                                                                      │
│                                                                         │
│  Collection: selectors_verified_scored                                  │
│  ┌─────────────────────────────────────────────────────────────┐       │
│  │ Selector: input[name="PaymentAmount"]                       │       │
│  │ Type: name_attribute                                        │       │
│  │ Confidence: 0.95                                            │       │
│  │ Element: text input                                         │       │
│  │ Verified: true                                              │       │
│  └─────────────────────────────────────────────────────────────┘       │
│  Metadata:                                                              │
│  {                                                                      │
│    "selector": "input[name='PaymentAmount']",                           │
│    "selector_type": "name_attribute",                                   │
│    "confidence": 0.95,                                                  │
│    "field_name": "PaymentAmount",                                       │
│    "verified": true,                                                    │
│    "level": "selector"                                                  │
│  }                                                                      │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  ALL 18 COLLECTIONS:                                                    │
│  ───────────────────                                                    │
│  1.  files_complete              - Complete files                       │
│  2.  components_detailed         - React components                     │
│  3.  functions_granular          - Functions/methods                    │
│  4.  blocks_precise              - Code blocks (JSX, logic)             │
│  5.  lines_contextual            - Individual lines with context        │
│  6.  ast_nodes_complete          - AST nodes                            │
│  7.  fields_catalog_exhaustive   - Form fields                          │
│  8.  selectors_verified_scored   - Selectors with confidence            │
│  9.  jsx_elements_complete       - JSX elements with attributes         │
│  10. imports_complete_graph      - Import statements                    │
│  11. patterns_library_complete   - Reusable patterns                    │
│  12. sections_structure_detailed - Form sections                        │
│  13. validation_rules_complete   - Validation logic                     │
│  14. event_handlers_complete     - Event handlers                       │
│  15. state_patterns_complete     - State management                     │
│  16. api_interactions_complete   - API calls                            │
│  17. dom_snapshots_mapped        - DOM snapshots                        │
│  18. relationships_index         - Relationship metadata                │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 2️⃣ GRAPH DATABASE (Neo4j) - RELATIONSHIP STORAGE

### **Graph Structure for Component Relationships**

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     NEO4J GRAPH DATABASE                                │
│                  Stores Relationships Between Entities                  │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  NODE TYPES:                                                            │
│  ───────────                                                            │
│  1. File          - Represents a source file                            │
│  2. Component     - Represents a React component                        │
│  3. Function      - Represents a function/method                        │
│  4. FormField     - Represents a form field                             │
│  5. JSXElement    - Represents a JSX element                            │
│  6. Selector      - Represents a test selector                          │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  RELATIONSHIP TYPES:                                                    │
│  ───────────────────                                                    │
│  1. CONTAINS          - File contains Component                         │
│  2. IMPORTS           - Component imports another Component             │
│  3. USES              - Component uses another Component                │
│  4. HAS_FIELD         - Component has FormField                         │
│  5. HAS_ELEMENT       - Component has JSXElement                        │
│  6. HAS_SELECTOR      - FormField has Selector                          │
│  7. CALLS             - Function calls another Function                 │
│  8. DEFINES           - Component defines Function                      │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  EXAMPLE GRAPH STRUCTURE:                                               │
│                                                                         │
│       ┌────────────────┐                                                │
│       │  File          │                                                │
│       │  PaymentLinks  │                                                │
│       │  Form.res      │                                                │
│       └────────┬───────┘                                                │
│                │                                                        │
│                │ CONTAINS                                               │
│                ▼                                                        │
│       ┌────────────────┐                                                │
│       │  Component     │                                                │
│       │  PaymentLinks  │                                                │
│       │  Form          │                                                │
│       └────┬────┬──────┘                                                │
│            │    │                                                       │
│  HAS_FIELD│    │IMPORTS                                                 │
│            │    │                                                       │
│            │    └──────────────┐                                        │
│            │                   ▼                                        │
│            │          ┌────────────────┐                                │
│            │          │  Component     │                                │
│            │          │  Button        │                                │
│            │          │  Component     │                                │
│            │          └────────────────┘                                │
│            │                                                            │
│            ▼                                                            │
│       ┌────────────────┐                                                │
│       │  FormField     │                                                │
│       │  PaymentAmount │                                                │
│       └────────┬───────┘                                                │
│                │                                                        │
│                │ HAS_SELECTOR                                           │
│                ▼                                                        │
│       ┌────────────────┐                                                │
│       │  Selector      │                                                │
│       │  input[name=   │                                                │
│       │  "PaymentAmount│                                                │
│       │  "]            │                                                │
│       └────────────────┘                                                │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│  CYPHER QUERY EXAMPLE:                                                  │
│  ────────────────────                                                   │
│                                                                         │
│  Find all fields in PaymentLinksForm component:                        │
│  ┌─────────────────────────────────────────────────────────────┐       │
│  │ MATCH (c:Component {name: "PaymentLinksForm"})              │       │
│  │       -[:HAS_FIELD]->(f:FormField)                          │       │
│  │ RETURN f.field_name, f.field_type, f.required               │       │
│  └─────────────────────────────────────────────────────────────┘       │
│                                                                         │
│  Result:                                                                │
│  ┌───────────────┬────────────┬──────────┐                             │
│  │ field_name    │ field_type │ required │                             │
│  ├───────────────┼────────────┼──────────┤                             │
│  │ PaymentAmount │ text       │ true     │                             │
│  │ Description   │ textarea   │ false    │                             │
│  │ Currency      │ select     │ true     │                             │
│  └───────────────┴────────────┴──────────┘                             │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3️⃣ HOW DATA IS STORED (INGESTION PROCESS)

### **Complete Data Ingestion Flow**

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    REPOSITORY INGESTION PROCESS                         │
└─────────────────────────────────────────────────────────────────────────┘

INPUT: Frontend Repository Path
       └─ /Users/.../rescript-euler-dashboard

STEP 1: DISCOVER FILES
┌─────────────────────────────────────────────────────────────────┐
│  Scan repository for code files:                               │
│  - *.res (ReScript)                                            │
│  - *.resi (ReScript interface)                                 │
│  - *.tsx (TypeScript React)                                    │
│  - *.ts (TypeScript)                                           │
│  - *.jsx (JavaScript React)                                    │
│  - *.js (JavaScript)                                           │
│                                                                │
│  Skip directories:                                             │
│  - node_modules                                                │
│  - dist, build                                                 │
│  - .git                                                        │
│  - coverage, __pycache__                                       │
│                                                                │
│  Result: List of 250 files                                     │
└─────────────────────────────────────────────────────────────────┘
         │
         ▼
STEP 2: PROCESS EACH FILE
┌─────────────────────────────────────────────────────────────────┐
│  For file: PaymentLinksForm.res                                │
│                                                                │
│  2A. Store Complete File                                       │
│  ┌───────────────────────────────────────────────────┐         │
│  │ Read entire file content (150 lines)             │         │
│  │ Generate file_id: "file_abc123"                  │         │
│  │ Calculate MD5 hash                                │         │
│  │ Store in ChromaDB: files_complete collection      │         │
│  │ Add to Neo4j: File node                          │         │
│  └───────────────────────────────────────────────────┘         │
│                                                                │
│  2B. Extract Components                                        │
│  ┌───────────────────────────────────────────────────┐         │
│  │ Pattern: @react.component\s+let\s+(\w+)          │         │
│  │ Found: PaymentLinksForm                          │         │
│  │ Extract lines 10-150 (component code)            │         │
│  │ Generate comp_id: "comp_PaymentLinksForm_xyz789" │         │
│  │ Store in ChromaDB: components_detailed           │         │
│  │ Add to Neo4j: Component node                     │         │
│  │ Create relationship: File --CONTAINS--> Component│         │
│  └───────────────────────────────────────────────────┘         │
│                                                                │
│  2C. Extract Functions                                         │
│  ┌───────────────────────────────────────────────────┐         │
│  │ Pattern: let\s+(\w+)\s*=\s*\([^)]*\)\s*=>        │         │
│  │ Found: handleAmountChange, validateAmount        │         │
│  │ Extract function bodies                          │         │
│  │ Store in ChromaDB: functions_granular            │         │
│  │ Add to Neo4j: Function nodes                     │         │
│  │ Create relationships:                            │         │
│  │   Component --DEFINES--> Function                │         │
│  └───────────────────────────────────────────────────┘         │
│                                                                │
│  2D. Extract Form Fields                                       │
│  ┌───────────────────────────────────────────────────┐         │
│  │ Strategy 1: name= attribute                      │         │
│  │   Pattern: name=["\']([^"\']+)["\']              │         │
│  │   Found: PaymentAmount, Description              │         │
│  │                                                  │         │
│  │ Strategy 2: data-testid                          │         │
│  │   Pattern: data-testid=["\']([^"\']+)["\']      │         │
│  │   Found: amount-field, description-field         │         │
│  │                                                  │         │
│  │ For each field:                                  │         │
│  │   - Extract context (3 lines before/after)       │         │
│  │   - Determine type (input, select, textarea)     │         │
│  │   - Check if required                            │         │
│  │   - Generate field_id                            │         │
│  │   - Store in ChromaDB: fields_catalog_exhaustive │         │
│  │   - Add to Neo4j: FormField node                 │         │
│  │   - Create relationship:                         │         │
│  │     Component --HAS_FIELD--> FormField           │         │
│  └───────────────────────────────────────────────────┘         │
│                                                                │
│  2E. Generate Selectors                                        │
│  ┌───────────────────────────────────────────────────┐         │
│  │ For field: PaymentAmount                         │         │
│  │                                                  │         │
│  │ Generate 10 selector candidates:                 │         │
│  │ 1. input[name="PaymentAmount"]    (conf: 0.95)  │         │
│  │ 2. [data-testid="amount-field"]   (conf: 0.98)  │         │
│  │ 3. #paymentAmount                 (conf: 0.90)  │         │
│  │ 4. text[name="PaymentAmount"]     (conf: 0.92)  │         │
│  │ 5. //input[@name="PaymentAmount"] (conf: 0.88)  │         │
│  │ 6. //label[text()="Amount"]/../input (0.85)     │         │
│  │ 7. [placeholder="Enter amount"]   (conf: 0.80)  │         │
│  │ 8. CSS path (complex selector)    (conf: 0.70)  │         │
│  │ 9. Position-based XPath           (conf: 0.60)  │         │
│  │ 10. Smart combo selector          (conf: 0.85)  │         │
│  │                                                  │         │
│  │ Store ALL candidates in:                         │         │
│  │   ChromaDB: selectors_verified_scored            │         │
│  │   Neo4j: Selector nodes with HAS_SELECTOR edges  │         │
│  └───────────────────────────────────────────────────┘         │
│                                                                │
│  2F. Extract JSX Elements                                      │
│  ┌───────────────────────────────────────────────────┐         │
│  │ Parse JSX tags: <button>, <div>, <input>         │         │
│  │ Extract attributes:                               │         │
│  │   - data-testid                                   │         │
│  │   - id, className                                 │         │
│  │   - onClick, onChange                             │         │
│  │   - text content                                  │         │
│  │ Store in ChromaDB: jsx_elements_complete          │         │
│  │ Add to Neo4j: JSXElement nodes                    │         │
│  └───────────────────────────────────────────────────┘         │
│                                                                │
│  2G. Extract Imports                                           │
│  ┌───────────────────────────────────────────────────┐         │
│  │ Pattern: import\s+.*\s+from\s+["']([^"']+)["']   │         │
│  │ Found: ButtonComponent, InputField               │         │
│  │ Store in ChromaDB: imports_complete_graph         │         │
│  │ Create Neo4j relationships:                       │         │
│  │   PaymentLinksForm --IMPORTS--> ButtonComponent   │         │
│  │   PaymentLinksForm --USES--> InputField           │         │
│  └───────────────────────────────────────────────────┘         │
└─────────────────────────────────────────────────────────────────┘
         │
         ▼
STEP 3: BUILD RELATIONSHIP GRAPH
┌─────────────────────────────────────────────────────────────────┐
│  Connect all entities in Neo4j:                                │
│  - Files → Components → Functions → Fields → Selectors         │
│  - Component → Component (imports)                             │
│  - Component → JSX Elements                                    │
│  - Component → API calls                                       │
│  - Functions → Functions (calls)                               │
└─────────────────────────────────────────────────────────────────┘
         │
         ▼
STEP 4: SAVE GRAPH TO DISK
┌─────────────────────────────────────────────────────────────────┐
│  Persist in-memory graph to:                                   │
│  comprehensive_vector_db/relationship_graph.json                │
│                                                                │
│  Format:                                                        │
│  {                                                              │
│    "nodes": { "node_id": {node_data}, ... },                   │
│    "edges": [ [from_id, type, to_id, metadata], ... ],         │
│    "indexes": {                                                │
│      "by_type": { "Component": ["comp_1", "comp_2"] },         │
│      "by_name": { "PaymentLinksForm": "comp_1" },              │
│      "by_file": { "PaymentLinksForm.res": ["comp_1"] }         │
│    }                                                            │
│  }                                                              │
└─────────────────────────────────────────────────────────────────┘
         │
         ▼
FINAL STATISTICS
┌─────────────────────────────────────────────────────────────────┐
│  Files processed: 250                                           │
│  Components extracted: 450                                      │
│  Functions extracted: 1,200                                     │
│  Fields extracted: 800                                          │
│  Selectors generated: 8,000 (10 per field)                      │
│  JSX elements: 3,500                                            │
│  Relationships mapped: 12,000                                   │
│  Storage size: 2.5 GB                                           │
│  Duration: 180 seconds (1.4 files/sec)                          │
└─────────────────────────────────────────────────────────────────┘
```

---

## 4️⃣ HOW AGENTS RETRIEVE DATA

### **Agent Query Patterns**

```
┌─────────────────────────────────────────────────────────────────────────┐
│              AGENT DATA RETRIEVAL MECHANISMS                            │
└─────────────────────────────────────────────────────────────────────────┘

╔═══════════════════════════════════════════════════════════════════════╗
║  AGENT 1: TestPlannerAgent                                            ║
║  ───────────────────────────                                          ║
║  QUERY: "Find all components and fields for module PaymentLinks"     ║
╚═══════════════════════════════════════════════════════════════════════╝

STEP 1: Query Components Collection
┌─────────────────────────────────────────────────────────────────┐
│  chromadb_client.components_collection.query(                  │
│    query_texts=["PaymentLinks"],                               │
│    n_results=10                                                │
│  )                                                             │
│                                                                │
│  How it works:                                                 │
│  1. Converts "PaymentLinks" to embedding vector (384 dims)     │
│  2. Performs cosine similarity search in vector space          │
│  3. Returns top 10 most semantically similar components        │
│                                                                │
│  Returns:                                                       │
│  {                                                             │
│    'documents': [                                              │
│      "PaymentLinksForm component code...",                     │
│      "PaymentLinksList component code...",                     │
│      "CreatePaymentLink component code..."                     │
│    ],                                                          │
│    'metadatas': [                                              │
│      {'component_name': 'PaymentLinksForm', ...},              │
│      {'component_name': 'PaymentLinksList', ...},              │
│      {'component_name': 'CreatePaymentLink', ...}              │
│    ],                                                          │
│    'distances': [0.12, 0.15, 0.18]  # Lower = more similar     │
│  }                                                             │
└─────────────────────────────────────────────────────────────────┘

STEP 2: Query Fields Collection
┌─────────────────────────────────────────────────────────────────┐
│  chromadb_client.fields_catalog.query(                         │
│    query_texts=["PaymentLinks"],                               │
│    n_results=50,                                               │
│    where={"component_name": {"$in": ["PaymentLinksForm"]}}     │
│  )                                                             │
│                                                                │
│  Returns:                                                       │
│  {                                                             │
│    'metadatas': [                                              │
│      {                                                         │
│        'field_name': 'PaymentAmount',                          │
│        'field_type': 'text',                                   │
│        'component_name': 'PaymentLinksForm'                    │
│      },                                                        │
│      {                                                         │
│        'field_name': 'Description',                            │
│        'field_type': 'textarea',                               │
│        'component_name': 'PaymentLinksForm'                    │
│      }                                                         │
│    ]                                                           │
│  }                                                             │
└─────────────────────────────────────────────────────────────────┘

OUTPUT TO NEXT AGENT:
test_plan = {
  "estimated_steps": 5,
  "complexity": "medium",
  "components_found": 10,
  "fields_found": 50
}

╔═══════════════════════════════════════════════════════════════════════╗
║  AGENT 2: FlowGeneratorAgent                                         ║
║  ──────────────────────────                                          ║
║  QUERY: "Find JSX elements and buttons for PaymentLinks"            ║
╚═══════════════════════════════════════════════════════════════════════╝

STEP 1: Query JSX Elements
┌─────────────────────────────────────────────────────────────────┐
│  chromadb_client.jsx_elements_collection.query(                │
│    query_texts=["button", "Create Link"],                      │
│    n_results=30,                                               │
│    where={"component_name": "PaymentLinksForm"}                │
│  )                                                             │
│                                                                │
│  Returns:                                                       │
│  {                                                             │
│    'metadatas': [                                              │
│      {                                                         │
│        'element_type': 'button',                               │
│        'data-testid': 'create-payment-link-btn',               │
│        'text_content': 'Create Link',                          │
│        'line_number': 50                                       │
│      },                                                        │
│      {                                                         │
│        'element_type': 'button',                               │
│        'data-testid': 'submit-payment-link-btn',               │
│        'text_content': 'Submit',                               │
│        'line_number': 85                                       │
│      }                                                         │
│    ]                                                           │
│  }                                                             │
└─────────────────────────────────────────────────────────────────┘

STEP 2: Get Navigation Patterns from Agent 3
(Agent 3 uses Neo4j - see below)

OUTPUT TO NEXT PHASE:
flow_data = {
  "flow_name": "PaymentLinks Complete Flow",
  "steps": [
    {"action": "click", "target": "Create Link button"},
    {"action": "fill", "target": "amount"}
  ],
  "jsx_elements_found": 30
}

╔═══════════════════════════════════════════════════════════════════════╗
║  AGENT 3: NavigationIntelligenceAgent                                ║
║  ───────────────────────────────────                                 ║
║  QUERY: "Find navigation patterns using Graph DB"                   ║
╚═══════════════════════════════════════════════════════════════════════╝

STEP 1: Query Neo4j for Page Relationships
┌─────────────────────────────────────────────────────────────────┐
│  neo4j_session.run("""                                         │
│    MATCH (c:Component {name: 'PaymentLinksForm'})              │
│          -[:IMPORTS|USES*1..2]-(related:Component)             │
│    RETURN related.name                                         │
│  """)                                                          │
│                                                                │
│  How it works:                                                 │
│  1. Find PaymentLinksForm component node                       │
│  2. Traverse IMPORTS/USES relationships (up to 2 hops)         │
│  3. Return all related component names                         │
│                                                                │
│  Returns:                                                       │
│  [                                                             │
│    {"related.name": "CreateLinkModal"},                        │
│    {"related.name": "ButtonComponent"},                        │
│    {"related.name": "InputField"}                              │
│  ]                                                             │
└─────────────────────────────────────────────────────────────────┘

OUTPUT:
navigation_insights = {
  "navigation_steps": 3,
  "transitions": 2,
  "page_sequence": ["PaymentLinks", "CreateLinkModal"]
}

╔═══════════════════════════════════════════════════════════════════════╗
║  AGENT 5: SelectorGeneratorAgent                                     ║
║  ──────────────────────────────                                      ║
║  QUERY: "Get selectors for fields with confidence scores"           ║
╚═══════════════════════════════════════════════════════════════════════╝

STEP 1: Query Selectors Collection
┌─────────────────────────────────────────────────────────────────┐
│  chromadb_client.selectors_verified.query(                     │
│    query_texts=["PaymentAmount"],                              │
│    n_results=10,                                               │
│    where={"field_name": "PaymentAmount"}                       │
│  )                                                             │
│                                                                │
│  Returns ALL selector candidates for this field:               │
│  {                                                             │
│    'metadatas': [                                              │
│      {                                                         │
│        'selector': 'input[name="PaymentAmount"]',              │
│        'selector_type': 'name_attribute',                      │
│        'confidence': 0.95,                                     │
│        'verified': true                                        │
│      },                                                        │
│      {                                                         │
│        'selector': '[data-testid="amount-field"]',             │
│        'selector_type': 'data_testid',                         │
│        'confidence': 0.98,                                     │
│        'verified': true                                        │
│      },                                                        │
│      {                                                         │
│        'selector': '//input[@name="PaymentAmount"]',           │
│        'selector_type': 'xpath_basic',                         │
│        'confidence': 0.88,                                     │
│        'verified': false                                       │
│      }                                                         │
│    ]                                                           │
│  }                                                             │
└─────────────────────────────────────────────────────────────────┘

STEP 2: Rank by Confidence
┌─────────────────────────────────────────────────────────────────┐
│  Sort selectors by confidence score (descending)                │
│  Select highest confidence as primary selector                 │
│  Keep others as fallback selectors                             │
└─────────────────────────────────────────────────────────────────┘

OUTPUT:
fields = [
  {
    "field_name": "PaymentAmount",
    "primary_selector": {
      "selector": "[data-testid='amount-field']",
      "confidence": 0.98
    },
    "fallback_selectors": [
      {"selector": "input[name='PaymentAmount']", "confidence": 0.95},
      {"selector": "#paymentAmount", "confidence": 0.90}
    ]
  }
]

╔═══════════════════════════════════════════════════════════════════════╗
║  HYBRID QUERY: HybridVectorGraphQuery                                ║
║  ─────────────────────────────────────                               ║
║  COMBINES Vector Search + Graph Traversal                           ║
╚═══════════════════════════════════════════════════════════════════════╝

METHOD: query_fields_with_relationships()

STEP 1: Vector Search (ChromaDB)
┌─────────────────────────────────────────────────────────────────┐
│  Query fields_catalog for module: "PaymentLinks"               │
│  Result: 200 fields directly related to PaymentLinks           │
└─────────────────────────────────────────────────────────────────┘
         │
         ▼
STEP 2: Graph Traversal (Neo4j)
┌─────────────────────────────────────────────────────────────────┐
│  CYPHER:                                                        │
│  MATCH (c:Component {name: "PaymentLinks"})                     │
│        -[:IMPORTS|USES*1..2]-(related:Component)                │
│  RETURN related.name                                            │
│                                                                │
│  Result: 5 related components found                             │
│    - CreateLinkModal                                            │
│    - PaymentLinksList                                           │
│    - ButtonComponent                                            │
│    - InputField                                                 │
│    - ValidationHelper                                           │
└─────────────────────────────────────────────────────────────────┘
         │
         ▼
STEP 3: Expand Vector Search
┌─────────────────────────────────────────────────────────────────┐
│  For each related component, query fields_catalog:              │
│  - Query "CreateLinkModal" → 30 fields                          │
│  - Query "PaymentLinksList" → 15 fields                         │
│  - Query "ButtonComponent" → 5 fields                           │
│  - Query "InputField" → 8 fields                                │
│  - Query "ValidationHelper" → 2 fields                          │
│                                                                │
│  Total: 200 + 30 + 15 + 5 + 8 + 2 = 260 fields                  │
└─────────────────────────────────────────────────────────────────┘
         │
         ▼
STEP 4: Deduplicate
┌─────────────────────────────────────────────────────────────────┐
│  Remove duplicates by field_name:                               │
│  - Keep highest confidence version                              │
│  - "PaymentAmount" appears 3 times → keep conf: 0.98            │
│                                                                │
│  Final: 154 unique fields                                       │
└─────────────────────────────────────────────────────────────────┘
         │
         ▼
STEP 5: Get Selectors for All Fields
┌─────────────────────────────────────────────────────────────────┐
│  For each of 154 fields:                                        │
│  - Query selectors_verified collection                          │
│  - Get primary selector + fallbacks                             │
│  - Attach confidence scores                                     │
└─────────────────────────────────────────────────────────────────┘

FINAL OUTPUT:
[
  {
    "field_name": "PaymentAmount",
    "field_type": "text",
    "primary_selector": {
      "selector": "[data-testid='amount-field']",
      "confidence": 0.98
    },
    "fallback_selectors": [...],
    "component_name": "PaymentLinksForm",
    "file_path": "/repo/src/PaymentLinksForm.res"
  },
  ... 153 more fields
]
```

---

## 5️⃣ QUERY OPTIMIZATION STRATEGIES

### **How System Ensures Fast Retrieval**

```
┌─────────────────────────────────────────────────────────────────────────┐
│                   QUERY OPTIMIZATION TECHNIQUES                         │
└─────────────────────────────────────────────────────────────────────────┘

1. VECTOR EMBEDDINGS (ChromaDB)
┌─────────────────────────────────────────────────────────────────┐
│  - Uses sentence-transformers (384-dim vectors)                 │
│  - Cosine similarity search in vector space                     │
│  - HNSW index for O(log N) search complexity                    │
│  - Result: Search 10M documents in <100ms                       │
└─────────────────────────────────────────────────────────────────┘

2. METADATA FILTERING
┌─────────────────────────────────────────────────────────────────┐
│  Pre-filter before vector search:                               │
│  where={"component_name": "PaymentLinksForm"}                   │
│                                                                │
│  Reduces search space from 10,000 to 100 documents              │
│  Then performs vector search on 100 instead of 10,000           │
│  Result: 100x faster queries                                    │
└─────────────────────────────────────────────────────────────────┘

3. GRAPH INDEXES (Neo4j)
┌─────────────────────────────────────────────────────────────────┐
│  CREATE INDEX ON :Component(name)                               │
│  CREATE INDEX ON :FormField(field_name)                         │
│                                                                │
│  Relationship traversal: O(degree) instead of O(N)              │
│  Result: Graph queries complete in <50ms                        │
└─────────────────────────────────────────────────────────────────┘

4. CACHING
┌─────────────────────────────────────────────────────────────────┐
│  - In-memory cache for frequent queries                         │
│  - TTL: 15 minutes                                              │
│  - Cache hit rate: 70-80%                                       │
│  - Result: 10x faster for repeated queries                      │
└─────────────────────────────────────────────────────────────────┘

5. BATCH QUERIES
┌─────────────────────────────────────────────────────────────────┐
│  Instead of:                                                    │
│    for field in fields:                                         │
│      query_selector(field)  # 154 queries                       │
│                                                                │
│  Do:                                                            │
│    query_selectors(fields)  # 1 batch query                     │
│                                                                │
│  Result: 154x reduction in round-trips                          │
└─────────────────────────────────────────────────────────────────┘
```

---

## 6️⃣ EXAMPLE: COMPLETE QUERY FLOW

### **From User Input to Retrieved Data**

```
USER INPUT:
  Module: "PaymentLinks"
  Flow: "Click Create Link button and fill amount with 100"

┌─────────────────────────────────────────────────────────────────┐
│  AGENT 1: TestPlannerAgent                                      │
│  ────────────────────────────                                   │
│  chromadb.components_collection.query(                          │
│    query_texts=["PaymentLinks"],                                │
│    n_results=10                                                 │
│  )                                                              │
│  → Returns: 10 components                                       │
│                                                                 │
│  chromadb.fields_catalog.query(                                 │
│    query_texts=["PaymentLinks"],                                │
│    n_results=50                                                 │
│  )                                                              │
│  → Returns: 50 fields                                           │
│                                                                 │
│  PASSES TO AGENT 2:                                             │
│  {                                                              │
│    "components_found": 10,                                      │
│    "fields_found": 50                                           │
│  }                                                              │
└─────────────────────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│  AGENT 2: FlowGeneratorAgent                                    │
│  ──────────────────────────────                                 │
│  chromadb.jsx_elements_collection.query(                        │
│    query_texts=["button", "Create Link"],                       │
│    n_results=30                                                 │
│  )                                                              │
│  → Returns: 30 JSX elements (buttons, inputs)                   │
│                                                                 │
│  PASSES TO HYBRID QUERY:                                        │
│  flow_data with 3 steps                                         │
└─────────────────────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│  HYBRID QUERY: Vector + Graph                                   │
│  ─────────────────────────────────                              │
│  VECTOR: chromadb.fields_catalog.query(                         │
│    query_texts=["PaymentLinks"], n_results=200                  │
│  )                                                              │
│  → 200 fields found                                             │
│                                                                 │
│  GRAPH: neo4j.run("""                                           │
│    MATCH (c:Component {name: "PaymentLinks"})                   │
│          -[:IMPORTS|USES*1..2]-(related)                        │
│    RETURN related.name                                          │
│  """)                                                           │
│  → 5 related components found                                   │
│                                                                 │
│  EXPAND: Query fields for 5 related components                  │
│  → 60 more fields                                               │
│                                                                 │
│  DEDUPLICATE: 200 + 60 = 260 → 154 unique                       │
│                                                                 │
│  GET SELECTORS: For each of 154 fields, query selectors_verified│
│  → 154 fields with selectors                                    │
│                                                                 │
│  PASSES TO AGENTS:                                              │
│  154 fields with verified selectors                             │
└─────────────────────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│  AGENT 5: SelectorGeneratorAgent                                │
│  ──────────────────────────────────                             │
│  Enhances 154 fields with:                                      │
│  - Confidence scores                                            │
│  - Fallback selectors                                           │
│  - Navigation context                                           │
│                                                                 │
│  PASSES TO PHASE 3.5:                                           │
│  154 enhanced fields                                            │
└─────────────────────────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│  PHASE 3.5: Map Selectors to Test Cases                         │
│  ───────────────────────────────────────                        │
│  For each test case step:                                       │
│    Extract element: "Create Link button"                        │
│    chromadb.jsx_elements_collection.query(                      │
│      query_texts=["Create Link button"],                        │
│      n_results=1                                                │
│    )                                                            │
│    → Found: [data-testid="create-payment-link-btn"]             │
│                                                                 │
│  FINAL OUTPUT:                                                  │
│  20 test cases with 45 verified selectors                       │
└─────────────────────────────────────────────────────────────────┘
```

---

## 7️⃣ SUMMARY

### **Key Takeaways**

```
┌─────────────────────────────────────────────────────────────────────────┐
│  STORAGE:                                                               │
│  ────────                                                               │
│  • ChromaDB: 18 collections for multi-level semantic search             │
│  • Neo4j: Relationship graph for component connections                  │
│  • PostgreSQL: Test metadata and execution history                      │
│                                                                         │
│  INGESTION:                                                             │
│  ──────────                                                             │
│  • Scans repository for all code files                                  │
│  • Extracts: files → components → functions → fields → selectors        │
│  • Generates 10 selector candidates per field                           │
│  • Stores everything in both Vector DB and Graph DB                     │
│  • Builds complete relationship graph                                   │
│                                                                         │
│  RETRIEVAL:                                                             │
│  ──────────                                                             │
│  • Agents query ChromaDB using semantic search (embeddings)             │
│  • Filters by metadata (component_name, field_type, etc.)               │
│  • Neo4j traverses relationships to find related components              │
│  • Hybrid query combines Vector + Graph for maximum coverage            │
│  • Returns ranked results by confidence score                           │
│                                                                         │
│  OPTIMIZATION:                                                          │
│  ─────────────                                                          │
│  • Vector embeddings for fast semantic search (O(log N))                │
│  • Metadata filtering to reduce search space                            │
│  • Graph indexes for fast relationship traversal                        │
│  • Caching for repeated queries                                         │
│  • Batch queries to reduce round-trips                                  │
│                                                                         │
│  PERFORMANCE:                                                           │
│  ────────────                                                           │
│  • Storage: 2.5 GB for 250-file repository                              │
│  • Ingestion: 1.4 files/second                                          │
│  • Query time: <100ms for vector search, <50ms for graph traversal      │
│  • Cache hit rate: 70-80%                                               │
│  • Total fields retrieved: 154 with selectors in <5 seconds             │
└─────────────────────────────────────────────────────────────────────────┘
```

---

**Document Location:** `/finals_updated/DATABASE_STORAGE_AND_RETRIEVAL.md`

This guide provides complete understanding of how data flows from repository → storage → retrieval by agents! 🗄️
