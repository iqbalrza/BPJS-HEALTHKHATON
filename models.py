from typing import TypedDict, List, Dict, Optional, Annotated
from datetime import datetime
import operator


class FamilyMember(TypedDict):
    """Family member structure"""
    member_id: str
    name: str
    relationship: str  # self, spouse, child, parent
    age: int
    medical_conditions: List[str]
    medications: List[str]
    allergies: List[str]
    last_visit: Optional[str]


class ConsentRecord(TypedDict):
    """Digital consent structure"""
    member_id: str
    consent_given: bool
    consent_type: str  # data_access, treatment, sharing
    timestamp: str
    expires_at: Optional[str]


class RAGDocument(TypedDict):
    """RAG document structure"""
    doc_id: str
    title: str
    content: str
    category: str  # jkn_regulation, medical_guideline, policy
    relevance_score: Optional[float]


class ActionRequest(TypedDict):
    """Action executor request"""
    action_type: str  # appointment, prescription, referral, claim
    parameters: Dict
    member_id: str


class AgentState(TypedDict):
    """Main state for LangGraph workflow"""
    # Input
    user_query: str
    user_id: str
    
    # Intent & routing
    intent: str  # medical_query, appointment, prescription, claim, family_info
    confidence: float
    
    # Family context
    family_context: List[FamilyMember]
    target_member_id: Optional[str]
    
    # Digital consent
    consent_status: bool
    consent_message: Optional[str]
    
    # RAG knowledge
    retrieved_docs: List[RAGDocument]
    jkn_rules: List[str]
    
    # Medical reasoning
    medical_analysis: Optional[str]
    risk_level: Optional[str]  # low, medium, high
    recommendations: List[str]
    
    # Planning
    action_plan: List[str]
    requires_action: bool
    
    # Action execution
    action_results: List[Dict]
    
    # Final output
    final_response: str
    
    # Conversation history (accumulator)
    messages: Annotated[List[str], operator.add]


class IntentClassification(TypedDict):
    """Intent classifier output"""
    intent: str
    confidence: float
    entities: Dict[str, str]
    requires_medical_reasoning: bool
    requires_rag: bool
    requires_action: bool
