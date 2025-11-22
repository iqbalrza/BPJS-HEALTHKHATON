from langgraph.graph import StateGraph, END
from models import AgentState
from agents import (
    intent_classifier_agent,
    family_context_agent,
    digital_consent_agent,
    rag_agent,
    medical_reasoning_agent,
    planner_agent,
    action_executor_agent,
    response_generator_agent
)
from typing import Literal


# ============================================
# CONDITIONAL ROUTING FUNCTIONS
# ============================================

def should_check_consent(state: AgentState) -> Literal["check_consent", "retrieve_knowledge"]:
    """Route based on whether consent check is needed"""
    # Always check consent for safety
    return "check_consent"


def consent_approved(state: AgentState) -> Literal["retrieve_knowledge", "generate_response"]:
    """Route based on consent status"""
    if state.get("consent_status", False):
        return "retrieve_knowledge"
    else:
        # Consent denied, skip to response with error message
        return "generate_response"


def needs_medical_reasoning(state: AgentState) -> Literal["medical_reasoning", "planning"]:
    """Route based on whether medical reasoning is needed"""
    intent = state.get("intent", "medical_query")
    
    # Medical queries and prescriptions need medical reasoning
    if intent in ["medical_query", "prescription"]:
        return "medical_reasoning"
    else:
        return "planning"


def needs_action_execution(state: AgentState) -> Literal["execute_action", "generate_response"]:
    """Route based on whether action execution is needed"""
    if state.get("requires_action", False):
        return "execute_action"
    else:
        return "generate_response"


# ============================================
# BUILD LANGGRAPH WORKFLOW
# ============================================

def create_bpjs_agent_graph():
    """Creates the complete LangGraph workflow"""
    
    # Initialize graph with AgentState
    workflow = StateGraph(AgentState)
    
    # Add nodes (agents)
    workflow.add_node("classify_intent", intent_classifier_agent)
    workflow.add_node("get_family_context", family_context_agent)
    workflow.add_node("check_consent", digital_consent_agent)
    workflow.add_node("retrieve_knowledge", rag_agent)
    workflow.add_node("medical_reasoning", medical_reasoning_agent)
    workflow.add_node("planning", planner_agent)
    workflow.add_node("execute_action", action_executor_agent)
    workflow.add_node("generate_response", response_generator_agent)
    
    # Set entry point
    workflow.set_entry_point("classify_intent")
    
    # Add edges (workflow)
    # 1. Intent Classification → Family Context
    workflow.add_edge("classify_intent", "get_family_context")
    
    # 2. Family Context → Consent Check (conditional)
    workflow.add_conditional_edges(
        "get_family_context",
        should_check_consent,
        {
            "check_consent": "check_consent",
            "retrieve_knowledge": "retrieve_knowledge"
        }
    )
    
    # 3. Consent Check → RAG or Response (conditional)
    workflow.add_conditional_edges(
        "check_consent",
        consent_approved,
        {
            "retrieve_knowledge": "retrieve_knowledge",
            "generate_response": "generate_response"
        }
    )
    
    # 4. RAG → Medical Reasoning or Planning (conditional)
    workflow.add_conditional_edges(
        "retrieve_knowledge",
        needs_medical_reasoning,
        {
            "medical_reasoning": "medical_reasoning",
            "planning": "planning"
        }
    )
    
    # 5. Medical Reasoning → Planning
    workflow.add_edge("medical_reasoning", "planning")
    
    # 6. Planning → Action Execution or Response (conditional)
    workflow.add_conditional_edges(
        "planning",
        needs_action_execution,
        {
            "execute_action": "execute_action",
            "generate_response": "generate_response"
        }
    )
    
    # 7. Action Execution → Response Generation
    workflow.add_edge("execute_action", "generate_response")
    
    # 8. Response Generation → END
    workflow.add_edge("generate_response", END)
    
    # Compile the graph
    app = workflow.compile()
    
    return app


# ============================================
# RUN WORKFLOW FUNCTION
# ============================================

def run_bpjs_agent(user_query: str, user_id: str = "user123") -> dict:
    """
    Run the complete BPJS agent workflow
    
    Args:
        user_query: The user's question or request
        user_id: User identifier for context retrieval
    
    Returns:
        Final state with response and execution trace
    """
    # Create graph
    app = create_bpjs_agent_graph()
    
    # Initialize state
    initial_state = {
        "user_query": user_query,
        "user_id": user_id,
        "intent": "",
        "confidence": 0.0,
        "family_context": [],
        "target_member_id": None,
        "consent_status": False,
        "consent_message": None,
        "retrieved_docs": [],
        "jkn_rules": [],
        "medical_analysis": None,
        "risk_level": None,
        "recommendations": [],
        "action_plan": [],
        "requires_action": False,
        "action_results": [],
        "final_response": "",
        "messages": []
    }
    
    # Execute workflow
    final_state = app.invoke(initial_state)
    
    return final_state


# ============================================
# VISUALIZATION (Optional)
# ============================================

def visualize_graph():
    """Generate graph visualization (requires pygraphviz)"""
    try:
        app = create_bpjs_agent_graph()
        from IPython.display import Image, display
        display(Image(app.get_graph().draw_mermaid_png()))
    except Exception as e:
        print(f"Visualization requires pygraphviz or mermaid: {e}")
        print("\nGraph structure:")
        print("Intent → FamilyContext → Consent → RAG → MedicalReasoning → Planning → ActionExecutor → Response")


if __name__ == "__main__":
    # Test the graph creation
    app = create_bpjs_agent_graph()
    print("✅ BPJS Agent Graph created successfully!")
    print(f"   Nodes: {len(app.get_graph().nodes)}")
    print(f"   Entry: classify_intent")
    print(f"   Exit: END")
