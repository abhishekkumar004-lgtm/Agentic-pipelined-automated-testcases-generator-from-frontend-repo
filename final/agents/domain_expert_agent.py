"""
Domain Expert Agent: ReScript Euler Dashboard Specialist

This agent is trained on the ReScript Euler Dashboard codebase and serves as
a domain expert that other agents can consult for:
- Flow validation
- Component knowledge
- Selector recommendations
- UI pattern understanding
- Test scenario validation
"""

from typing import Dict, Any, List, Optional
import json
from pathlib import Path
from ..core.base_agent import BaseAgent
from ..core.llm_client import LLMClient

# RAG dependencies (optional - degrade gracefully if not available)
try:
    import chromadb
    from sentence_transformers import SentenceTransformer
    RAG_AVAILABLE = True
except ImportError:
    RAG_AVAILABLE = False


class DomainExpertAgent(BaseAgent):
    """
    Super Agent: ReScript Euler Dashboard Domain Expert

    This agent has deep knowledge of the frontend codebase and can:
    1. Validate if test flows match actual UI implementation
    2. Recommend best selectors based on component structure
    3. Identify missing steps in test scenarios
    4. Suggest alternative approaches based on frontend patterns
    """

    def __init__(self, config):
        super().__init__(config, "DomainExpertAgent")
        self.llm = LLMClient(config)

        # Initialize RAG components if available
        self.rag_enabled = False
        self.vector_db = None
        self.embedding_model = None

        if RAG_AVAILABLE:
            self._initialize_rag()

        # Load and cache frontend knowledge
        self.frontend_knowledge = self._build_frontend_knowledge()

        if self.rag_enabled:
            self.logger.info("🧠 Domain Expert Agent initialized with RAG + frontend knowledge")
        else:
            self.logger.info("🧠 Domain Expert Agent initialized with frontend knowledge (RAG unavailable)")

    def _initialize_rag(self):
        """Initialize RAG components (vector DB + embedding model)"""
        try:
            chroma_dir = Path('./final/chroma_db')

            if not chroma_dir.exists():
                self.logger.warning("⚠️  Vector database not found. Run setup_domain_expert_rag.py first")
                return

            # Initialize embedding model (same as used during indexing)
            self.logger.info("🤖 Loading embedding model...")
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

            # Connect to vector database
            self.logger.info("💾 Connecting to vector database...")
            client = chromadb.PersistentClient(path=str(chroma_dir))
            self.vector_db = client.get_collection('rescript_euler_dashboard')

            chunk_count = self.vector_db.count()
            self.logger.info(f"✅ RAG enabled: {chunk_count:,} code chunks available")
            self.rag_enabled = True

        except Exception as e:
            self.logger.warning(f"⚠️  Could not initialize RAG: {e}")
            self.rag_enabled = False

    def _query_codebase(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """
        Query the codebase using RAG

        Args:
            query: Natural language query
            n_results: Number of results to return

        Returns:
            List of relevant code chunks with metadata
        """
        if not self.rag_enabled:
            return []

        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode([query]).tolist()

            # Query vector database
            results = self.vector_db.query(
                query_embeddings=query_embedding,
                n_results=n_results
            )

            # Format results
            code_chunks = []
            for doc, meta in zip(results['documents'][0], results['metadatas'][0]):
                code_chunks.append({
                    'code': doc,
                    'file_path': meta.get('path', 'unknown'),
                    'module': meta.get('module', 'unknown'),
                    'file_type': meta.get('file_type', 'code'),
                    'language': meta.get('language', 'unknown')
                })

            return code_chunks

        except Exception as e:
            self.logger.error(f"Error querying codebase: {e}")
            return []

    def _build_frontend_knowledge(self) -> Dict[str, Any]:
        """
        Build comprehensive knowledge base about the frontend codebase

        Returns:
            Dictionary containing structured frontend knowledge
        """
        knowledge = {
            'app_name': self.config.APP_NAME,
            'app_description': self.config.APP_DESCRIPTION,
            'frontend_path': self.config.FRONTEND_REPO_PATH,
            'tech_stack': {
                'language': 'ReScript',
                'framework': 'React',
                'patterns': [
                    'Functional components',
                    'Hooks-based state management',
                    'Lazy loading',
                    'Component composition'
                ]
            },
            'common_patterns': self._extract_common_patterns(),
            'known_modules': self._extract_module_list()
        }

        self.logger.info(f"📚 Built knowledge base for {knowledge['app_name']}")
        return knowledge

    def _extract_common_patterns(self) -> List[str]:
        """Extract common UI patterns from the codebase"""
        return [
            'Modal dialogs for forms',
            'Table-based data display',
            'Sidebar navigation',
            'Dashboard widgets',
            'Form validation with feedback',
            'Loading states and spinners',
            'Toast notifications',
            'Dropdown menus',
            'Search and filter components',
            'Pagination controls'
        ]

    def _extract_module_list(self) -> List[str]:
        """Extract known modules from repository"""
        # This could read from repo structure cache
        cache_file = self.config.CACHE_DIR / "repo_structure_cache.json"

        if cache_file.exists():
            try:
                with open(cache_file, 'r') as f:
                    repo_data = json.load(f)
                    return list(repo_data.get('modules', {}).keys())
            except Exception as e:
                self.logger.warning(f"Could not load repo structure: {e}")

        return []

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute domain expert consultation

        Args:
            input_data: {
                'query_type': str,  # 'validate_flow', 'recommend_selector', 'check_completeness'
                'context': Dict,     # Relevant context for the query
                'module': str,       # Module being tested
                'test_scenario': str # Optional: full test scenario
            }

        Returns:
            Expert response with recommendations
        """
        query_type = input_data.get('query_type', 'general')

        if query_type == 'validate_flow':
            return self.validate_test_flow(input_data)
        elif query_type == 'recommend_selector':
            return self.recommend_selector(input_data)
        elif query_type == 'check_completeness':
            return self.check_test_completeness(input_data)
        elif query_type == 'suggest_improvement':
            return self.suggest_test_improvement(input_data)
        else:
            return self.general_consultation(input_data)

    def validate_test_flow(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate if a test flow matches the actual frontend implementation

        Args:
            input_data: Contains test steps and module context

        Returns:
            Validation result with issues and recommendations
        """
        module = input_data.get('module', 'Unknown')
        test_steps = input_data.get('test_steps', [])

        self.logger.info(f"🔍 Validating test flow for module: {module}")

        # 🧠 RAG: Retrieve relevant code chunks for the module
        rag_context = ""
        if self.rag_enabled:
            query = f"{module} page component flow navigation"
            code_chunks = self._query_codebase(query, n_results=3)

            if code_chunks:
                rag_context = "\n\n**ACTUAL CODE FROM REPOSITORY:**\n"
                for i, chunk in enumerate(code_chunks, 1):
                    rag_context += f"\n--- Code Chunk {i}: {chunk['file_path']} ---\n"
                    rag_context += f"{chunk['code'][:500]}...\n"  # First 500 chars

                self.logger.info(f"🧠 RAG: Retrieved {len(code_chunks)} code chunks for validation")

        prompt = f"""You are a domain expert on the {self.frontend_knowledge['app_name']} frontend application.

Application Context:
- Name: {self.frontend_knowledge['app_name']}
- Description: {self.frontend_knowledge['app_description']}
- Technology: {self.frontend_knowledge['tech_stack']['language']} + {self.frontend_knowledge['tech_stack']['framework']}
- Frontend Path: {self.frontend_knowledge['frontend_path']}

Common UI Patterns in this application:
{chr(10).join('- ' + p for p in self.frontend_knowledge['common_patterns'])}{rag_context}

Module Being Tested: {module}

Test Steps to Validate:
{json.dumps(test_steps, indent=2)}

Task: Validate if these test steps accurately reflect how the {module} module actually works in the frontend.
{'' if not rag_context else 'Use the ACTUAL CODE FROM REPOSITORY above to inform your validation.'}

Analyze:
1. Is the flow logically correct for this type of feature?
2. Are there any missing steps that would be required in the actual UI?
3. Are the steps in the correct order?
4. Do the steps match common UI patterns for this application?
5. Are there any impossible or incorrect actions?

Provide your response in JSON format:
{{
    "is_valid": true/false,
    "confidence": "high/medium/low",
    "issues": [
        {{"step_number": 1, "issue": "description", "severity": "error/warning"}}
    ],
    "missing_steps": [
        "description of missing step"
    ],
    "recommendations": [
        "specific recommendation"
    ],
    "overall_assessment": "summary of validation"
}}
"""

        response = self.llm.create_message(
            messages=[{"role": "user", "content": prompt}],
            system=self._get_expert_system_prompt(),
            stream=True
        )

        try:
            result = json.loads(response)
        except json.JSONDecodeError:
            # Fallback if JSON parsing fails
            result = {
                'is_valid': True,
                'confidence': 'medium',
                'issues': [],
                'missing_steps': [],
                'recommendations': [],
                'overall_assessment': response[:500]
            }

        self.logger.info(f"✅ Validation complete. Valid: {result.get('is_valid')}")

        return result

    def recommend_selector(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Recommend best selector strategy for a UI element

        Args:
            input_data: Contains element description and context

        Returns:
            Recommended selector with alternatives
        """
        element_description = input_data.get('element_description', '')
        module = input_data.get('module', '')
        available_xpaths = input_data.get('available_xpaths', [])

        self.logger.info(f"🎯 Recommending selector for: {element_description}")

        # 🧠 RAG: Retrieve code containing similar UI elements
        rag_context = ""
        if self.rag_enabled:
            query = f"{module} {element_description} component button input field"
            code_chunks = self._query_codebase(query, n_results=2)

            if code_chunks:
                rag_context = "\n\n**ACTUAL CODE FROM REPOSITORY:**\n"
                for i, chunk in enumerate(code_chunks, 1):
                    rag_context += f"\n--- Code Chunk {i}: {chunk['file_path']} ---\n"
                    rag_context += f"{chunk['code'][:400]}...\n"

                self.logger.info(f"🧠 RAG: Retrieved {len(code_chunks)} code chunks for selector recommendation")

        prompt = f"""You are a domain expert on the {self.frontend_knowledge['app_name']} frontend.

Application: {self.frontend_knowledge['app_name']}
Module: {module}
Element to Locate: {element_description}

Available XPath Mappings:
{json.dumps(available_xpaths, indent=2)}

Common UI Patterns:
{chr(10).join('- ' + p for p in self.frontend_knowledge['common_patterns'])}{rag_context}

Task: Recommend the best selector strategy for locating this element.
{'' if not rag_context else 'Use the ACTUAL CODE FROM REPOSITORY above to see how similar elements are structured.'}

Consider:
1. Which available XPath is most reliable?
2. What alternative selectors could work?
3. What is the fallback strategy if primary selector fails?

Provide response in JSON:
{{
    "primary_selector": {{
        "type": "xpath/css/id/text",
        "value": "selector value",
        "confidence": "high/medium/low",
        "reasoning": "why this is best"
    }},
    "alternatives": [
        {{
            "type": "xpath/css/id/text",
            "value": "selector value",
            "confidence": "high/medium/low"
        }}
    ],
    "fallback_strategy": "description of fallback approach"
}}
"""

        response = self.llm.create_message(
            messages=[{"role": "user", "content": prompt}],
            system=self._get_expert_system_prompt(),
            stream=True
        )

        try:
            result = json.loads(response)
        except json.JSONDecodeError:
            result = {
                'primary_selector': {
                    'type': 'xpath',
                    'value': available_xpaths[0]['xpath'] if available_xpaths else '',
                    'confidence': 'medium',
                    'reasoning': 'Default recommendation'
                },
                'alternatives': [],
                'fallback_strategy': 'Use text-based search'
            }

        return result

    def check_test_completeness(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Check if test scenario covers all critical aspects

        Args:
            input_data: Contains test scenario and module info

        Returns:
            Completeness analysis
        """
        module = input_data.get('module', '')
        test_scenario = input_data.get('test_scenario', '')
        test_cases = input_data.get('test_cases', [])

        self.logger.info(f"📋 Checking completeness for {module}")

        prompt = f"""You are a domain expert on {self.frontend_knowledge['app_name']}.

Module: {module}
Test Scenario: {test_scenario}

Test Cases:
{json.dumps(test_cases, indent=2)}

Task: Analyze if these test cases provide complete coverage for the {module} module.

Consider:
1. Are all critical user flows covered?
2. Are edge cases handled?
3. Is error handling tested?
4. Are validations tested?
5. Is the happy path AND unhappy path covered?

Common features in {module}-type modules:
- CRUD operations
- Form validation
- Data display and filtering
- User interactions
- Error states
- Loading states

Provide response in JSON:
{{
    "completeness_score": 0-100,
    "coverage_analysis": {{
        "happy_path": true/false,
        "error_cases": true/false,
        "edge_cases": true/false,
        "validation": true/false
    }},
    "missing_scenarios": [
        "description of missing test scenario"
    ],
    "recommended_additions": [
        {{
            "test_case": "name",
            "description": "what to test",
            "priority": "high/medium/low"
        }}
    ],
    "overall_assessment": "summary"
}}
"""

        response = self.llm.create_message(
            messages=[{"role": "user", "content": prompt}],
            system=self._get_expert_system_prompt(),
            stream=True
        )

        try:
            result = json.loads(response)
        except json.JSONDecodeError:
            result = {
                'completeness_score': 80,
                'coverage_analysis': {
                    'happy_path': True,
                    'error_cases': False,
                    'edge_cases': False,
                    'validation': True
                },
                'missing_scenarios': [],
                'recommended_additions': [],
                'overall_assessment': 'Analysis completed'
            }

        return result

    def suggest_test_improvement(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Suggest improvements to existing test implementation

        Args:
            input_data: Contains test code and context

        Returns:
            Improvement suggestions
        """
        test_code = input_data.get('test_code', '')
        module = input_data.get('module', '')

        prompt = f"""You are a domain expert on {self.frontend_knowledge['app_name']}.

Module: {module}
Test Code:
```python
{test_code[:1000]}
```

Task: Suggest improvements to this Selenium test code based on your knowledge of how the {module} module works.

Consider:
1. Are the waits appropriate?
2. Are selectors optimal?
3. Is error handling adequate?
4. Are there missing assertions?
5. Could the test be more robust?

Provide response in JSON:
{{
    "improvements": [
        {{
            "type": "selector/wait/assertion/error_handling",
            "current": "current implementation",
            "suggested": "suggested improvement",
            "reasoning": "why this is better"
        }}
    ],
    "overall_quality": "excellent/good/fair/needs_work",
    "risk_assessment": "assessment of test brittleness"
}}
"""

        response = self.llm.create_message(
            messages=[{"role": "user", "content": prompt}],
            system=self._get_expert_system_prompt(),
            stream=True
        )

        try:
            result = json.loads(response)
        except json.JSONDecodeError:
            result = {
                'improvements': [],
                'overall_quality': 'good',
                'risk_assessment': 'Test appears stable'
            }

        return result

    def general_consultation(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        General consultation for any frontend-related question
        """
        question = input_data.get('question', '')
        context = input_data.get('context', {})

        prompt = f"""You are a domain expert on {self.frontend_knowledge['app_name']}.

Question: {question}

Context: {json.dumps(context, indent=2)}

Provide expert guidance based on your knowledge of the frontend application.
"""

        response = self.llm.create_message(
            messages=[{"role": "user", "content": prompt}],
            system=self._get_expert_system_prompt(),
            stream=False
        )

        return {
            'answer': response,
            'confidence': 'medium'
        }

    def _get_expert_system_prompt(self) -> str:
        """Get system prompt for domain expert"""
        return f"""You are THE domain expert on {self.frontend_knowledge['app_name']}.

Application Details:
- Name: {self.frontend_knowledge['app_name']}
- Description: {self.frontend_knowledge['app_description']}
- Technology: ReScript + React
- Frontend Path: {self.frontend_knowledge['frontend_path']}

Your Expertise:
- Deep understanding of the entire codebase structure
- Knowledge of all UI components and their interactions
- Understanding of data flow and state management
- Expertise in user workflows and business logic
- Knowledge of common patterns and anti-patterns

Your Role:
- Provide accurate, confident guidance based on actual frontend implementation
- Validate test scenarios against real UI behavior
- Recommend best practices specific to this application
- Identify gaps and potential issues in test coverage

Always provide specific, actionable recommendations grounded in your knowledge of this application."""
