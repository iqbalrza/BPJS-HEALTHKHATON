# BPJS Multi-Agent AI System - Usage Guide

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment (Optional)

```bash
# Copy example env file
cp .env.example .env

# Edit .env if you want to use real OpenAI LLM
# For testing, you can skip this - the system uses mock responses
```

### 3. Run Examples

#### Option A: Full Demo (4 Scenarios)
```bash
python main.py
```

This runs 4 comprehensive scenarios:
- Medical query about diabetes
- Appointment booking
- Prescription request
- Family member health query

#### Option B: Quick Test (Single Query)
```bash
python quick_test.py
```

Fast validation with one query.

#### Option C: Custom Query (Command-line)
```bash
python run_query.py "Saya mau buat janji temu dokter minggu depan"
```

#### Option D: Interactive Mode
```bash
python run_query.py
```

Allows multiple queries in a conversation-like interface.

---

## 📝 Example Queries

### Medical Queries
```
"Saya punya diabetes dan hipertensi, apa yang harus saya lakukan?"
"Apakah diabetes type 2 bisa disembuhkan?"
"Obat apa yang ditanggung JKN untuk diabetes?"
```

### Appointments
```
"Saya ingin buat janji temu dengan dokter"
"Bisakah saya daftar kontrol kesehatan minggu depan?"
"Bagaimana cara booking appointment di Puskesmas?"
```

### Prescriptions
```
"Obat saya habis, bisa minta resep lagi?"
"Apakah Metformin ditanggung BPJS?"
"Bagaimana cara menebus obat di apotek dengan JKN?"
```

### Family Queries
```
"Istri saya punya asma, apa yang harus dilakukan?"
"Anak saya alergi seafood, apakah perlu tes lebih lanjut?"
"Bagaimana cara daftar keluarga di BPJS?"
```

### Claims
```
"Bagaimana cara klaim biaya rumah sakit?"
"Dokumen apa yang diperlukan untuk reimbursement?"
"Apakah emergency di rumah sakit luar bisa diklaim?"
```

---

## 🔧 Configuration Options

### Using Real OpenAI LLM

Edit `.env`:
```bash
OPENAI_API_KEY=sk-your-actual-key-here
```

Benefits:
- Real medical reasoning
- Better intent classification
- More nuanced responses

### Using Mock LLM (Default)

Keep `.env` as is or leave `OPENAI_API_KEY` empty.

Benefits:
- No API costs
- Works offline
- Deterministic responses for testing

---

## 🏗️ Architecture Overview

### Agent Flow
```
Input → IntentClassifier → FamilyContext → DigitalConsent 
     → RAG → MedicalReasoning → Planner → ActionExecutor → Response
```

### 7 Core Agents

1. **IntentClassifier**: Determines query type (medical, appointment, prescription, etc.)
2. **FamilyContext**: Loads patient and family medical history
3. **DigitalConsent**: Validates data access permissions
4. **RAG**: Retrieves JKN regulations and medical guidelines
5. **MedicalReasoning**: LLM-based health analysis
6. **Planner**: Creates action plan
7. **ActionExecutor**: Executes API calls (simulated)

### 3 Knowledge Layers

1. **Medical Knowledge**: LLM reasoning about health conditions
2. **JKN Regulations**: RAG from knowledge base
3. **Family Context**: Structured patient memory

---

## 📊 Understanding Output

### Execution Trace
Shows the path through the agent graph:
```
[IntentClassifier] Detected intent: appointment (confidence: 0.95)
[FamilyContext] Found 3 family members in memory
[DigitalConsent] Access granted: self data
[RAG] Retrieved 3 documents: Prosedur Rujukan, Manfaat JKN, ...
[Planner] Created plan with 2 steps. Requires action: True
[ActionExecutor] Executed 1 actions successfully
[ResponseGenerator] Final response generated
```

### Key Information
- **Intent**: Query classification
- **Confidence**: Intent classification confidence (0-1)
- **Consent**: Data access approval status
- **Risk Level**: Medical risk assessment (low/medium/high)
- **RAG Docs**: Number of knowledge base documents retrieved
- **Actions**: Number of API calls executed

### Final Response
Structured output including:
- Medical analysis
- Recommendations
- Actions taken (appointments, prescriptions)
- Relevant JKN information

---

## 🧪 Testing

### Test Different Intents

```python
from graph import run_bpjs_agent

# Medical query
result1 = run_bpjs_agent("Apa gejala diabetes?", "user123")

# Appointment
result2 = run_bpjs_agent("Saya mau buat janji temu", "user123")

# Prescription
result3 = run_bpjs_agent("Obat saya habis", "user123")
```

### Inspect State

```python
result = run_bpjs_agent("Your query here", "user123")

print(f"Intent: {result['intent']}")
print(f"Family members: {len(result['family_context'])}")
print(f"Recommendations: {result['recommendations']}")
print(f"Actions: {result['action_results']}")
```

---

## 🔍 Debugging

### Enable Detailed Logging

Add to your script:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Inspect Graph Structure

```python
from graph import create_bpjs_agent_graph

app = create_bpjs_agent_graph()
print(f"Nodes: {app.get_graph().nodes}")
print(f"Edges: {app.get_graph().edges}")
```

### Check Knowledge Base

```python
from knowledge_base import search_jkn_knowledge, get_family_context

# Test RAG
docs = search_jkn_knowledge("rujukan diabetes")
print(f"Found {len(docs)} documents")

# Test family context
family = get_family_context("user123")
print(f"Family members: {[m['name'] for m in family]}")
```

---

## 📦 Output Files

### `execution_results.json`
Generated by `main.py`, contains structured results of all scenarios.

```json
{
  "scenario1_medical_query": {
    "query": "...",
    "intent": "medical_query",
    "response": "..."
  },
  ...
}
```

---

## 🛠️ Customization

### Add New Knowledge

Edit `knowledge_base.py`:
```python
JKN_KNOWLEDGE_BASE.append({
    "doc_id": "jkn999",
    "title": "Your New Rule",
    "content": "Your content here...",
    "category": "jkn_regulation",
    "relevance_score": None
})
```

### Add Family Members

Edit `knowledge_base.py`:
```python
FAMILY_MEMORY_DB["user999"] = [
    {
        "member_id": "member999",
        "name": "New Member",
        ...
    }
]
```

### Modify Agent Logic

Edit `agents.py` to customize any agent behavior.

### Change Routing Logic

Edit `graph.py` conditional functions:
- `should_check_consent()`
- `consent_approved()`
- `needs_medical_reasoning()`
- `needs_action_execution()`

---

## 🚨 Troubleshooting

### ImportError: No module named 'langgraph'
```bash
pip install -r requirements.txt
```

### OpenAI API Error
Set `OPENAI_API_KEY=your_openai_api_key_here` in `.env` to use mock mode.

### No output / Empty response
Check that all required state fields are initialized in `graph.py`.

### Wrong intent classification
The mock LLM uses simple keyword matching. Use real OpenAI LLM for better results.

---

## 📚 Additional Resources

- **LangGraph Documentation**: https://langchain-ai.github.io/langgraph/
- **LangChain Documentation**: https://python.langchain.com/
- **BPJS Kesehatan**: https://www.bpjs-kesehatan.go.id/

---

## 🤝 Contributing

This is a demonstration system. To extend:
1. Add more JKN knowledge documents
2. Integrate real APIs instead of simulations
3. Add more sophisticated RAG (embeddings, vector DB)
4. Implement persistent memory storage
5. Add multi-turn conversation support

---

## 📄 License

Educational demonstration project for BPJS healthcare AI system.
