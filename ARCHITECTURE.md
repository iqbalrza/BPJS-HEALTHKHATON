# Project Structure

```
BPJS/
├── .env                    # Environment configuration
├── .env.example           # Example environment file
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
│
├── models.py             # Data models (AgentState, TypedDicts)
├── knowledge_base.py     # RAG data + family memory
├── agents.py             # All 7 agent implementations
├── graph.py              # LangGraph workflow + routing
│
├── main.py               # Full demo with 4 scenarios
├── quick_test.py         # Single query test
└── execution_results.json # Output results (generated)
```

# File Descriptions

## Core Files

### `models.py`
- `AgentState`: Main state object for LangGraph
- `FamilyMember`: Family context structure
- `ConsentRecord`: Digital consent tracking
- `RAGDocument`: Knowledge base documents
- `IntentClassification`: Intent detection output

### `knowledge_base.py`
- `FAMILY_MEMORY_DB`: Simulated family medical history
- `JKN_KNOWLEDGE_BASE`: RAG documents (JKN regulations + medical guidelines)
- `get_family_context()`: Retrieve family data
- `search_jkn_knowledge()`: Simple keyword-based RAG

### `agents.py`
Contains 7 agent nodes + response generator:
1. `intent_classifier_agent`: Routes queries by intent
2. `family_context_agent`: Loads family medical history
3. `digital_consent_agent`: Validates data access permissions
4. `rag_agent`: Retrieves JKN rules and medical guidelines
5. `medical_reasoning_agent`: LLM-based health analysis
6. `planner_agent`: Creates action plans
7. `action_executor_agent`: Simulates API calls (appointments, prescriptions)
8. `response_generator_agent`: Consolidates final output

### `graph.py`
- `create_bpjs_agent_graph()`: Builds LangGraph StateGraph
- Conditional routing functions
- Workflow orchestration
- `run_bpjs_agent()`: Main execution function

## Execution Files

### `main.py`
Full demonstration with 4 scenarios:
1. Medical Query (Diabetes)
2. Appointment Booking
3. Prescription Request
4. Family Member Query

### `quick_test.py`
Single-query test for rapid validation

# Workflow Visualization

```
┌─────────────────┐
│  USER INPUT     │
└────────┬────────┘
         │
         ▼
┌─────────────────────────┐
│ IntentClassifierAgent   │ ← Intent: medical_query, appointment, etc.
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│ FamilyContextAgent      │ ← Memory: Patient history, conditions, meds
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│ DigitalConsentAgent     │ ← Gate: Check data access permission
└────────┬────────────────┘
         │
    [Approved?]
         │ Yes
         ▼
┌─────────────────────────┐
│ RAGAgent                │ ← Knowledge: JKN regulations, medical guidelines
└────────┬────────────────┘
         │
   [Needs Medical
    Reasoning?]
         │ Yes
         ▼
┌─────────────────────────┐
│ MedicalReasoningAgent   │ ← LLM: Health analysis, risk assessment
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│ PlannerAgent            │ ← Planning: Action steps
└────────┬────────────────┘
         │
   [Requires Action?]
         │ Yes
         ▼
┌─────────────────────────┐
│ ActionExecutorAgent     │ ← Execute: API calls (appointments, prescriptions)
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│ ResponseGenerator       │ ← Output: Consolidated response
└────────┬────────────────┘
         │
         ▼
┌─────────────────┐
│  FINAL RESPONSE │
└─────────────────┘
```

# Knowledge Layers

## 1. Medical Knowledge (LLM Reasoning)
- Health condition analysis
- Risk assessment
- Treatment recommendations
- Drug interactions

## 2. JKN Regulations (RAG)
- Referral procedures
- Coverage policies
- Claim processes
- Formulary guidelines

## 3. Family Context (Structured Memory)
```json
{
  "member_id": "member001",
  "name": "Ahmad Wijaya",
  "age": 45,
  "medical_conditions": ["Diabetes Type 2", "Hypertension"],
  "medications": ["Metformin 500mg", "Amlodipine 5mg"],
  "allergies": ["Penicillin"]
}
```

# Conditional Routing Logic

1. **should_check_consent()**: Always check consent
2. **consent_approved()**: Route to RAG if approved, else skip to response
3. **needs_medical_reasoning()**: Medical queries and prescriptions → Medical reasoning
4. **needs_action_execution()**: Appointments/prescriptions → Action executor

# Agent Communication

Agents communicate via `AgentState` which includes:
- `messages`: Execution trace (accumulated)
- All input/output fields updated by each agent
- State flows through the graph sequentially

# Mock vs Real LLM

The system auto-detects if `OPENAI_API_KEY` is set:
- **With API key**: Uses GPT-4o-mini for real reasoning
- **Without API key**: Uses mock responses for testing

Mock responses are deterministic and demonstrate the full workflow without API costs.
