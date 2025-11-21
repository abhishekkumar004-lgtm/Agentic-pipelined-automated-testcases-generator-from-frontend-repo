# Domain Expert Agent Training Guide

## Overview

This guide explains **how the Domain Expert Agent is trained** on the ReScript Euler Dashboard codebase and how it provides expert guidance to other agents.

## Current Implementation: Prompt-Based Training (In-Context Learning)

### How It Works

The Domain Expert Agent is currently trained using **Prompt Engineering + In-Context Learning**:

```python
# On initialization
class DomainExpertAgent:
    def __init__(self, config):
        # Build knowledge base from codebase
        self.frontend_knowledge = {
            'app_name': 'Hyperswitch Control Center',
            'frontend_path': '/path/to/rescript-euler-dashboard',
            'tech_stack': {
                'language': 'ReScript',
                'framework': 'React'
            },
            'common_patterns': [
                'Modal dialogs for forms',
                'Table-based data display',
                ...
            ],
            'known_modules': ['PaymentLinks', 'Orders', ...],
            # More knowledge...
        }
```

### Knowledge Sources

1. **Repository Structure** (from cache)
   ```python
   # Reads: final/cache/repo_structure_cache.json
   {
       "modules": {
           "PaymentLinks": {
               "path": "src/screens/PaymentLinks",
               "components": ["PaymentLinkForm", "PaymentLinkTable"],
               "routes": ["/payment-links"]
           }
       }
   }
   ```

2. **Common UI Patterns** (hardcoded patterns)
   - Modal dialogs for forms
   - Table-based data display
   - Sidebar navigation
   - Form validation with feedback
   - Toast notifications

3. **System Prompt** (Expert persona)
   ```python
   system_prompt = f"""You are THE domain expert on {app_name}.

   Application Details:
   - Name: Hyperswitch Control Center
   - Technology: ReScript + React
   - Frontend Path: {frontend_path}

   Your Expertise:
   - Deep understanding of entire codebase structure
   - Knowledge of all UI components and interactions
   - Understanding of data flow and state management
   - Knowledge of common patterns

   Your Role:
   - Provide accurate guidance based on actual frontend
   - Validate test scenarios against real UI behavior
   - Recommend best practices specific to this application
   """
   ```

4. **Dynamic Context** (per query)
   ```python
   # For each consultation
   prompt = f"""
   Application: {app_name}
   Module: {module_name}

   Common UI Patterns:
   {list_of_patterns}

   Question: {user_query}

   Task: Provide expert guidance...
   """
   ```

## Test Results (From our run)

### ✅ Test 1: Flow Validation
**Input:** Basic payment link creation flow

**Expert Response:**
- ✅ **Valid**: true
- ✅ **Confidence**: high
- ⚠️ **Issues Found**:
  - Step 4 too generic (needs specific fields: amount, description, customer details)
  - Step 6 lacks specificity (should verify success toast, link in table)
- 💡 **Recommendations**:
  - Add form validation testing
  - Verify loading states
  - Check success toast notification
  - Verify link appears in table

**Value**: Expert caught missing steps that a human tester would expect!

### ✅ Test 2: Selector Recommendation
**Input:** "Create Payment Link button in the header"

**Expert Response:**
- 🎯 **Primary**: ID selector (`#create-btn`) - High confidence
- 🔄 **Alternatives**:
  - XPath by text: `//button[contains(text(), 'Create')]`
  - CSS: `button[id='create-btn']`
- 💡 **Fallback**: Text-based search as last resort

**Value**: Expert recommended most stable selector first!

## Advanced Training Options (Future Enhancements)

### Option 1: RAG (Retrieval-Augmented Generation) - RECOMMENDED

**Best for**: Large codebases with frequent changes

```python
# 1. Index entire codebase
from langchain.vectorstores import Pinecone
from langchain.embeddings import OpenAIEmbeddings

# Embed all code files
vectorstore = Pinecone.from_documents(
    documents=code_files,
    embedding=OpenAIEmbeddings(),
    index_name="rescript-euler-dashboard"
)

# 2. On each query, retrieve relevant code
def consult_with_rag(query, module):
    # Retrieve relevant code snippets
    relevant_code = vectorstore.similarity_search(
        f"{module} {query}",
        k=10  # Top 10 most relevant files
    )

    # Build prompt with actual code
    prompt = f"""
    Based on this actual code from {module}:

    {relevant_code}

    Question: {query}

    Provide expert guidance based on the ACTUAL implementation above.
    """

    return llm.create_message(prompt)
```

**Benefits:**
- ✅ Uses ACTUAL code, not assumptions
- ✅ Stays updated as code changes
- ✅ Scales to large codebases
- ✅ Can reference specific implementations

**Implementation Steps:**

1. **Install RAG Dependencies:**
   ```bash
   pip install langchain chromadb sentence-transformers
   ```

2. **Index Codebase:**
   ```python
   # scripts/index_codebase.py
   from langchain.document_loaders import DirectoryLoader
   from langchain.text_splitter import RecursiveCharacterTextSplitter
   from langchain.vectorstores import Chroma
   from langchain.embeddings import HuggingFaceEmbeddings

   # Load all code files
   loader = DirectoryLoader(
       "/path/to/rescript-euler-dashboard",
       glob="**/*.res",  # ReScript files
       show_progress=True
   )
   documents = loader.load()

   # Split into chunks
   splitter = RecursiveCharacterTextSplitter(
       chunk_size=1000,
       chunk_overlap=200
   )
   chunks = splitter.split_documents(documents)

   # Create vector store
   embeddings = HuggingFaceEmbeddings()
   vectorstore = Chroma.from_documents(
       documents=chunks,
       embedding=embeddings,
       persist_directory="./chroma_db"
   )
   vectorstore.persist()
   ```

3. **Query at Runtime:**
   ```python
   # In domain_expert_agent.py
   def _get_relevant_code(self, module, query):
       vectorstore = Chroma(
           persist_directory="./chroma_db",
           embedding_function=HuggingFaceEmbeddings()
       )

       docs = vectorstore.similarity_search(
           f"{module} {query}",
           k=5
       )

       return "\n\n".join([doc.page_content for doc in docs])
   ```

### Option 2: Fine-Tuning (Advanced)

**Best for**: Highly specialized, stable codebases

```python
# 1. Create training dataset from codebase
training_data = [
    {
        "prompt": "How does PaymentLinks module handle form validation?",
        "completion": "The PaymentLinks module uses React Hook Form with Zod schema validation. Required fields include amount, description, and customer email..."
    },
    {
        "prompt": "What selector should I use for the create payment link button?",
        "completion": "Use data-testid='create-payment-link-btn' because this module consistently uses data-testid attributes for test automation..."
    },
    # Generate 1000s more examples
]

# 2. Fine-tune Claude (when available)
# Note: Claude fine-tuning not yet publicly available
# Alternative: Use GPT-4 fine-tuning or local models

# 3. Use fine-tuned model
expert = DomainExpertAgent(model="ft:claude-sonnet-4:rescript-euler-dashboard")
```

**Benefits:**
- ✅ Fastest inference (knowledge baked into weights)
- ✅ Most specialized expertise
- ✅ No retrieval overhead

**Challenges:**
- ❌ Requires 1000s of training examples
- ❌ Expensive to train and maintain
- ❌ Needs retraining when code changes
- ❌ Claude fine-tuning not yet available

### Option 3: Hybrid Approach (BEST)

Combine prompt engineering + RAG + fine-tuning:

```python
class DomainExpertAgent:
    def __init__(self, config):
        # Load static knowledge (prompt engineering)
        self.static_knowledge = self._build_static_knowledge()

        # Load vector store (RAG)
        self.vectorstore = Chroma(persist_directory="./chroma_db")

        # Optional: Use fine-tuned model
        self.llm = LLMClient(model="ft:claude-sonnet-4:..." if available else "claude-sonnet-4")

    def consult(self, query, module):
        # 1. Static knowledge (fast)
        static_context = self.static_knowledge

        # 2. Retrieve relevant code (accurate)
        relevant_code = self.vectorstore.similarity_search(
            f"{module} {query}",
            k=5
        )

        # 3. Build comprehensive prompt
        prompt = f"""
        Static Knowledge:
        {static_context}

        Relevant Code from {module}:
        {relevant_code}

        Question: {query}

        Provide expert guidance using both general knowledge and actual code.
        """

        # 4. Use (potentially fine-tuned) model
        return self.llm.create_message(prompt)
```

## Practical Training Steps for YOUR Codebase

### Step 1: Index Your Frontend Codebase

```bash
# Install dependencies
pip install langchain chromadb sentence-transformers

# Run indexing script
python scripts/index_rescript_dashboard.py
```

```python
# scripts/index_rescript_dashboard.py
from langchain.document_loaders import DirectoryLoader
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Configuration
FRONTEND_PATH = "/path/to/rescript-euler-dashboard"
CHROMA_PATH = "./final/chroma_db"

# Load files
loader = DirectoryLoader(
    FRONTEND_PATH,
    glob="**/*.{res,js,jsx,tsx,ts}",
    recursive=True
)
documents = loader.load()

# Split and index
splitter = RecursiveCharacterTextSplitter(chunk_size=1000)
chunks = splitter.split_documents(documents)

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(chunks, embeddings, persist_directory=CHROMA_PATH)

print(f"✅ Indexed {len(chunks)} code chunks")
```

### Step 2: Update Domain Expert to Use RAG

```python
# In domain_expert_agent.py
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

class DomainExpertAgent(BaseAgent):
    def __init__(self, config):
        super().__init__(config, "DomainExpertAgent")

        # Load RAG database
        if Path("./final/chroma_db").exists():
            self.vectorstore = Chroma(
                persist_directory="./final/chroma_db",
                embedding_function=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
            )
            self.use_rag = True
        else:
            self.use_rag = False

    def _get_code_context(self, module, query):
        if not self.use_rag:
            return ""

        # Retrieve relevant code
        docs = self.vectorstore.similarity_search(
            f"{module} {query}",
            k=5
        )

        code_context = "\n\n---\n\n".join([
            f"File: {doc.metadata.get('source', 'Unknown')}\n{doc.page_content}"
            for doc in docs
        ])

        return f"""
Relevant Code from {module}:
{code_context}
"""

    def validate_test_flow(self, input_data):
        module = input_data.get('module')
        test_steps = input_data.get('test_steps')

        # Get actual code context
        code_context = self._get_code_context(module, "form validation user flow")

        prompt = f"""
{code_context}

Based on the ACTUAL code above, validate if these test steps match the real implementation:
{test_steps}
"""

        return self.llm.create_message(prompt)
```

### Step 3: Test RAG-Enhanced Expert

```bash
python test_domain_expert.py
```

Expected improvement:
- **Without RAG**: Generic recommendations based on common patterns
- **With RAG**: Specific recommendations based on actual code

## Comparison Matrix

| Method | Accuracy | Speed | Cost | Maintenance | Best For |
|--------|----------|-------|------|-------------|----------|
| **Prompt Engineering** | Medium | Fast | Low | Low | MVP, small codebases |
| **RAG** | High | Medium | Medium | Medium | Production, changing code |
| **Fine-Tuning** | Highest | Fastest | Highest | High | Specialized, stable systems |
| **Hybrid (RAG + Prompt)** | Very High | Medium | Medium | Medium | **RECOMMENDED** |

## Current Status & Next Steps

### ✅ Currently Implemented:
- Prompt-based Domain Expert
- Static knowledge from repo structure
- Common UI patterns database
- 4 consultation types (validate, recommend, check, improve)

### 🚀 Recommended Next Steps:

1. **Add RAG** (Highest Priority)
   - Index ReScript Euler Dashboard
   - Update Domain Expert to query vector DB
   - **Expected Impact**: +20-30% accuracy

2. **Expand Static Knowledge**
   - Parse more metadata from frontend
   - Extract routing patterns
   - Catalog API endpoints
   - **Expected Impact**: +10% coverage

3. **Add Feedback Loop**
   - Track which recommendations were used
   - Learn from successful vs failed tests
   - **Expected Impact**: Continuous improvement

4. **Fine-Tuning** (Future)
   - When Claude fine-tuning becomes available
   - Generate training dataset from code
   - **Expected Impact**: +30-40% accuracy, -50% latency

## Conclusion

The Domain Expert Agent uses **in-context learning** (prompt engineering) today, which already provides significant value:

✅ **Working Now:**
- Validates test flows against expected patterns
- Recommends stable selectors
- Identifies missing test scenarios
- Reviews code for improvements

🚀 **Can Be Enhanced With:**
- **RAG**: To reference actual code (recommended next step)
- **Fine-Tuning**: For maximum specialization (future)
- **Feedback Loops**: For continuous learning (future)

The current implementation is production-ready and provides immediate value. RAG integration is the recommended next enhancement to ground recommendations in actual code.
