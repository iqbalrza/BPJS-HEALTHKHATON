# BPJS Multi-Agent Agentic AI System - Installation & Testing Guide

## ✅ Complete! Your system is ready.

## 📁 Project Structure Created

```
BPJS/
├── Core System Files
│   ├── models.py              # State & data models
│   ├── knowledge_base.py      # RAG + family memory
│   ├── agents.py              # 7 agent implementations
│   └── graph.py               # LangGraph workflow
│
├── Execution Scripts
│   ├── main.py                # Full demo (4 scenarios)
│   ├── quick_test.py          # Single query test
│   └── run_query.py           # Interactive/CLI mode
│
├── Configuration
│   ├── .env                   # Environment variables
│   ├── .env.example           # Example env file
│   └── requirements.txt       # Dependencies
│
└── Documentation
    ├── README.md              # Project overview
    ├── USAGE.md               # Usage guide
    └── ARCHITECTURE.md        # Technical details
```

## 🚀 Next Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- langgraph (multi-agent orchestration)
- langchain (LLM framework)
- langchain-openai (OpenAI integration)
- pydantic (data validation)
- python-dotenv (environment config)

### 2. Run the System

#### Option A: Full Demo (Recommended First Run)
```bash
python main.py
```
Runs 4 complete scenarios demonstrating all capabilities.

#### Option B: Quick Test
```bash
python quick_test.py
```
Single query for fast validation.

#### Option C: Interactive Mode
```bash
python run_query.py
```
Ask multiple questions interactively.

#### Option D: Single Query
```bash
python run_query.py "Saya mau buat janji temu dokter"
```

## 🔑 Configuration

### Using Mock LLM (No API Key - Default)
The system works out-of-the-box without OpenAI API key using mock responses.

### Using Real OpenAI LLM
1. Get OpenAI API key from https://platform.openai.com/
2. Edit `.env` and add:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```
3. Run any script - it will auto-detect and use real LLM

## 📊 What You Built

### 🤖 7 Intelligent Agents
1. **Intent Classifier** - Routes queries by type
2. **Family Context** - Loads patient history
3. **Digital Consent** - Access control gate
4. **RAG Agent** - Retrieves JKN regulations
5. **Medical Reasoning** - LLM health analysis
6. **Planner** - Creates action plans
7. **Action Executor** - Simulates API calls

### 🧠 3 Knowledge Layers
1. **Medical Knowledge** - LLM reasoning
2. **JKN Regulations** - 6 regulation documents
3. **Family Context** - 3 family members with medical history

### 🔄 Complete Workflow
```
USER INPUT → Intent → Family Context → Consent Gate
          → RAG → Medical Reasoning → Planning
          → Action Execution → RESPONSE
```

## ✨ Key Features

✓ Multi-agent orchestration with LangGraph
✓ Conditional routing based on intent
✓ RAG for JKN knowledge retrieval
✓ Family medical history context
✓ Digital consent validation
✓ LLM-based medical reasoning
✓ Action execution (appointments, prescriptions)
✓ Mock mode (works without API key)
✓ Real LLM mode (OpenAI GPT-4)
✓ Interactive query interface
✓ Full execution tracing
✓ JSON output support

## 🎯 Example Queries to Try

```bash
# Medical queries
python run_query.py "Saya punya diabetes, apa yang harus dilakukan?"

# Appointments
python run_query.py "Saya mau buat janji temu dokter minggu depan"

# Prescriptions
python run_query.py "Obat diabetes saya habis, bisa minta resep?"

# Family queries
python run_query.py "Istri saya punya asma, bagaimana penanganannya?"

# Claims
python run_query.py "Bagaimana cara klaim biaya rumah sakit?"
```

## 📖 Documentation

- **README.md** - Project overview
- **USAGE.md** - Comprehensive usage guide
- **ARCHITECTURE.md** - Technical architecture details

## 🔍 Testing Without Installation

If you want to verify the code without installing packages:

```python
# Check models
python -c "import ast; ast.parse(open('models.py').read()); print('✓ models.py syntax OK')"

# Check knowledge base
python -c "import ast; ast.parse(open('knowledge_base.py').read()); print('✓ knowledge_base.py syntax OK')"

# Check agents
python -c "import ast; ast.parse(open('agents.py').read()); print('✓ agents.py syntax OK')"
```

## 🎉 You're All Set!

Your BPJS Multi-Agent AI System is complete and ready to run.

### Quick Start Command:
```bash
pip install -r requirements.txt && python main.py
```

This will install dependencies and run the full demo with all 4 scenarios.

---

**Built with:**
- LangGraph for multi-agent orchestration
- LangChain for LLM framework
- Python 3.12+
- Mock LLM for testing without API costs
- Optional OpenAI integration

**Developed as:** Educational demonstration of agentic AI for healthcare
