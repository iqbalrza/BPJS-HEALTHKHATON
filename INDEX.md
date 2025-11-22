# 📋 BPJS Multi-Agent AI System - File Index

## 🎯 Start Here

| File | Purpose | When to Use |
|------|---------|-------------|
| **PROJECT_SUMMARY.md** | Complete project overview | First read - understand what was built |
| **QUICKSTART.md** | Installation & first run | Getting started quickly |
| **USAGE.md** | Detailed usage guide | Learning how to use the system |
| **ARCHITECTURE.md** | Technical architecture | Understanding the design |

---

## ▶️ Run the System

| File | Command | Purpose |
|------|---------|---------|
| **main.py** | `python main.py` | Full demo with 4 scenarios (recommended first run) |
| **quick_test.py** | `python quick_test.py` | Single query test |
| **run_query.py** | `python run_query.py` | Interactive mode |
| **run_query.py** | `python run_query.py "your query"` | Custom single query |

---

## 🔧 Core System Files

| File | Lines | Purpose | Edit When |
|------|-------|---------|-----------|
| **models.py** | 107 | State models & TypedDicts | Adding new state fields |
| **knowledge_base.py** | 176 | Family memory + JKN docs + RAG | Adding knowledge or family data |
| **agents.py** | 336 | 7 agent implementations | Modifying agent behavior |
| **graph.py** | 125 | LangGraph workflow | Changing agent flow or routing |

---

## ⚙️ Configuration

| File | Purpose | Edit When |
|------|---------|-----------|
| **.env** | Environment variables | Adding OpenAI API key |
| **.env.example** | Example template | Never (reference only) |
| **requirements.txt** | Python dependencies | Adding new packages |

---

## 📚 Documentation

| File | Purpose | Read When |
|------|---------|-----------|
| **README.md** | Project overview | First time setup |
| **PROJECT_SUMMARY.md** | Complete summary | Understanding everything built |
| **QUICKSTART.md** | Quick installation | Just want to run it quickly |
| **USAGE.md** | Comprehensive guide | Need detailed instructions |
| **ARCHITECTURE.md** | Technical details | Understanding the design |
| **INDEX.md** (this file) | File navigation | Finding the right file |

---

## 🧪 Utilities

| File | Command | Purpose |
|------|---------|---------|
| **verify.py** | `python verify.py` | Verify all Python files are syntactically correct |

---

## 📂 Directory Structure

```
BPJS/
│
├── 📖 Documentation (6 files)
│   ├── README.md              # Project overview
│   ├── PROJECT_SUMMARY.md     # Complete summary
│   ├── QUICKSTART.md          # Quick start guide
│   ├── USAGE.md               # Usage guide
│   ├── ARCHITECTURE.md        # Technical architecture
│   └── INDEX.md               # This file
│
├── ⚙️ Configuration (3 files)
│   ├── .env                   # Environment variables
│   ├── .env.example           # Example template
│   └── requirements.txt       # Dependencies
│
├── 🧠 Core System (4 files)
│   ├── models.py              # State & data models
│   ├── knowledge_base.py      # Memory + RAG
│   ├── agents.py              # 7 agent nodes
│   └── graph.py               # LangGraph workflow
│
├── ▶️ Execution (3 files)
│   ├── main.py                # Full demo
│   ├── quick_test.py          # Quick test
│   └── run_query.py           # Interactive CLI
│
└── 🧪 Utilities (1 file)
    └── verify.py              # Code verification
```

---

## 🚦 Quick Reference

### First Time Setup
1. Read: `PROJECT_SUMMARY.md`
2. Install: `pip install -r requirements.txt`
3. Run: `python main.py`

### Want to Understand the System?
1. Read: `ARCHITECTURE.md` (technical details)
2. Read: `USAGE.md` (usage patterns)
3. Browse: Core system files

### Want to Customize?
1. Add knowledge: Edit `knowledge_base.py`
2. Modify agents: Edit `agents.py`
3. Change workflow: Edit `graph.py`
4. Add state fields: Edit `models.py`

### Testing
```bash
# Verify all files
python verify.py

# Quick test
python quick_test.py

# Full demo
python main.py

# Interactive
python run_query.py
```

---

## 💡 Common Tasks

### Add New JKN Document
**File**: `knowledge_base.py`
```python
JKN_KNOWLEDGE_BASE.append({
    "doc_id": "jkn999",
    "title": "Your Title",
    "content": "Your content...",
    "category": "jkn_regulation",
    "relevance_score": None
})
```

### Add Family Member
**File**: `knowledge_base.py`
```python
FAMILY_MEMORY_DB["user999"] = [
    {
        "member_id": "member999",
        "name": "Name",
        "relationship": "self",
        "age": 45,
        "medical_conditions": [],
        "medications": [],
        "allergies": [],
        "last_visit": None
    }
]
```

### Modify Agent Behavior
**File**: `agents.py`
- Find the agent function (e.g., `medical_reasoning_agent`)
- Modify the logic
- Return updated state dictionary

### Change Routing Logic
**File**: `graph.py`
- Modify conditional functions
- Update `add_conditional_edges` calls

### Use Real OpenAI LLM
**File**: `.env`
```bash
OPENAI_API_KEY=sk-your-actual-key-here
```

---

## 📊 File Sizes

| Category | Files | Total Lines |
|----------|-------|-------------|
| Core System | 4 | ~750 |
| Execution Scripts | 3 | ~300 |
| Documentation | 6 | ~1,500 (formatted) |
| Configuration | 3 | ~10 |
| Utilities | 1 | ~50 |
| **TOTAL** | **17** | **~2,600** |

---

## ✅ Verification Checklist

- [x] All Python files syntax verified
- [x] Documentation complete
- [x] Configuration files present
- [x] Example scenarios implemented
- [x] Mock LLM mode functional
- [x] Real LLM integration ready
- [x] RAG system operational
- [x] All 7 agents implemented
- [x] LangGraph workflow complete
- [x] Multiple execution modes available

---

## 🎉 You're Ready!

Everything is set up and ready to use. Pick a file from above and start exploring!

**Recommended path:**
1. `PROJECT_SUMMARY.md` - See what was built
2. `python main.py` - Run the full demo
3. `USAGE.md` - Learn how to use it
4. Core files - Customize as needed

Happy coding! 🚀
