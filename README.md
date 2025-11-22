# BPJS Multi-Agent Agentic AI System

A LangGraph-based multi-agent system for BPJS healthcare assistance with RAG, family context memory, and digital consent.

## Architecture

```
USER INPUT → Intent Classifier → Family Context → Digital Consent Gate
                                                          ↓
                                                    RAG (JKN Rules)
                                                          ↓
                                                  Medical Reasoning
                                                          ↓
                                                       Planner
                                                          ↓
                                                   Action Executor
                                                          ↓
                                                      RESPONSE
```

## Features

- **Intent Classification**: Routes queries to appropriate agents
- **Family Context Memory**: Stores and retrieves family medical history
- **Digital Consent Gate**: Ensures data access permissions
- **RAG System**: Retrieves JKN regulations and policies
- **Medical Reasoning**: LLM-based health analysis
- **Action Executor**: Simulates API calls (appointments, prescriptions)

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment:
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

3. Run the system:
```bash
python main.py
```

## Knowledge Layers

1. **Medical Knowledge**: LLM reasoning capabilities
2. **JKN Rules & Regulations**: RAG-based retrieval
3. **Family Context Memory**: Structured patient data storage
