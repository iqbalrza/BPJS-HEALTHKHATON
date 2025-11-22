import os
from dotenv import load_dotenv
from typing import Dict, Any
from models import AgentState, IntentClassification
from knowledge_base import get_family_context, search_jkn_knowledge
import json

# Load environment
load_dotenv()

# Mock LLM for demonstration (replace with actual OpenAI in production)
USE_MOCK_LLM = not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your_openai_api_key_here"

if not USE_MOCK_LLM:
    from langchain_openai import ChatOpenAI
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
else:
    llm = None


def mock_llm_call(prompt: str, intent_mode=False) -> str:
    """Mock LLM responses for testing without API key"""
    if intent_mode:
        if "appointment" in prompt.lower() or "janji temu" in prompt.lower():
            return json.dumps({
                "intent": "appointment",
                "confidence": 0.95,
                "entities": {"member": "self"},
                "requires_medical_reasoning": False,
                "requires_rag": True,
                "requires_action": True
            })
        elif "obat" in prompt.lower() or "resep" in prompt.lower():
            return json.dumps({
                "intent": "prescription",
                "confidence": 0.92,
                "entities": {"member": "self"},
                "requires_medical_reasoning": True,
                "requires_rag": True,
                "requires_action": True
            })
        else:
            return json.dumps({
                "intent": "medical_query",
                "confidence": 0.88,
                "entities": {},
                "requires_medical_reasoning": True,
                "requires_rag": True,
                "requires_action": False
            })
    return "Mock LLM response: Analysis completed successfully."


# ============================================
# AGENT 1: INTENT CLASSIFIER
# ============================================

def intent_classifier_agent(state: AgentState) -> Dict[str, Any]:
    """Classifies user intent and routes to appropriate agents"""
    query = state["user_query"]
    
    prompt = f"""Analyze this user query and classify the intent.

User Query: {query}

Classify into one of:
- medical_query: General health questions
- appointment: Booking/managing appointments
- prescription: Medication related
- claim: Insurance claim questions
- family_info: Family member information queries

Return JSON with:
- intent: string
- confidence: float (0-1)
- entities: dict (extracted entities like member name/id)
- requires_medical_reasoning: bool
- requires_rag: bool (needs JKN knowledge)
- requires_action: bool (needs API call)
"""
    
    if USE_MOCK_LLM:
        response = mock_llm_call(prompt, intent_mode=True)
    else:
        response = llm.invoke(prompt).content
    
    # Parse response
    try:
        classification = json.loads(response)
    except:
        classification = {
            "intent": "medical_query",
            "confidence": 0.7,
            "entities": {},
            "requires_medical_reasoning": True,
            "requires_rag": True,
            "requires_action": False
        }
    
    return {
        "intent": classification["intent"],
        "confidence": classification["confidence"],
        "messages": [f"[IntentClassifier] Detected intent: {classification['intent']} (confidence: {classification['confidence']:.2f})"]
    }


# ============================================
# AGENT 2: FAMILY CONTEXT AGENT
# ============================================

def family_context_agent(state: AgentState) -> Dict[str, Any]:
    """Retrieves family context and medical history"""
    user_id = state["user_id"]
    query = state["user_query"]
    
    # Get family context from memory
    family_members = get_family_context(user_id)
    
    # Determine target member from query
    target_member_id = None
    query_lower = query.lower()
    
    if "istri" in query_lower or "wife" in query_lower:
        for member in family_members:
            if member["relationship"] == "spouse":
                target_member_id = member["member_id"]
                break
    elif "anak" in query_lower or "child" in query_lower:
        for member in family_members:
            if member["relationship"] == "child":
                target_member_id = member["member_id"]
                break
    else:
        # Default to self
        for member in family_members:
            if member["relationship"] == "self":
                target_member_id = member["member_id"]
                break
    
    context_summary = f"Found {len(family_members)} family members in memory."
    if target_member_id:
        member = next((m for m in family_members if m["member_id"] == target_member_id), None)
        if member:
            context_summary += f" Target: {member['name']}, {member['age']}y, Conditions: {', '.join(member['medical_conditions']) if member['medical_conditions'] else 'None'}"
    
    return {
        "family_context": family_members,
        "target_member_id": target_member_id,
        "messages": [f"[FamilyContext] {context_summary}"]
    }


# ============================================
# AGENT 3: DIGITAL CONSENT AGENT
# ============================================

def digital_consent_agent(state: AgentState) -> Dict[str, Any]:
    """Validates digital consent for data access"""
    target_member_id = state.get("target_member_id")
    user_id = state["user_id"]
    
    # Simulate consent check (in production, check consent database)
    # For now, assume self always has consent, others need explicit consent
    family_context = state.get("family_context", [])
    
    if not target_member_id:
        return {
            "consent_status": True,
            "consent_message": "No specific member targeted, proceeding.",
            "messages": ["[DigitalConsent] No specific consent required"]
        }
    
    target_member = next((m for m in family_context if m["member_id"] == target_member_id), None)
    
    if target_member and target_member["relationship"] == "self":
        consent_status = True
        message = "Access granted: self data"
    else:
        # In production, check consent table
        # For demo, grant consent for family members
        consent_status = True
        member_name = target_member["name"] if target_member else "Unknown"
        message = f"Access granted: family member ({member_name})"
    
    return {
        "consent_status": consent_status,
        "consent_message": message,
        "messages": [f"[DigitalConsent] {message}"]
    }


# ============================================
# AGENT 4: RAG AGENT
# ============================================

def rag_agent(state: AgentState) -> Dict[str, Any]:
    """Retrieves relevant JKN rules and medical guidelines"""
    query = state["user_query"]
    intent = state.get("intent", "medical_query")
    
    # Search knowledge base
    retrieved_docs = search_jkn_knowledge(query, top_k=3)
    
    # Extract key rules
    jkn_rules = []
    for doc in retrieved_docs:
        jkn_rules.append(f"{doc['title']}: {doc['content'][:200]}...")
    
    doc_titles = [doc["title"] for doc in retrieved_docs]
    
    return {
        "retrieved_docs": retrieved_docs,
        "jkn_rules": jkn_rules,
        "messages": [f"[RAG] Retrieved {len(retrieved_docs)} documents: {', '.join(doc_titles)}"]
    }


# ============================================
# AGENT 5: MEDICAL REASONING AGENT
# ============================================

def medical_reasoning_agent(state: AgentState) -> Dict[str, Any]:
    """Performs medical analysis using LLM reasoning"""
    query = state["user_query"]
    family_context = state.get("family_context", [])
    target_member_id = state.get("target_member_id")
    jkn_rules = state.get("jkn_rules", [])
    
    # Get target member info
    target_member = None
    if target_member_id and family_context:
        target_member = next((m for m in family_context if m["member_id"] == target_member_id), None)
    
    # Build context for medical reasoning
    context = f"User Query: {query}\n\n"
    
    if target_member:
        context += f"Patient: {target_member['name']}, {target_member['age']}y\n"
        context += f"Medical Conditions: {', '.join(target_member['medical_conditions']) if target_member['medical_conditions'] else 'None'}\n"
        context += f"Current Medications: {', '.join(target_member['medications']) if target_member['medications'] else 'None'}\n"
        context += f"Allergies: {', '.join(target_member['allergies']) if target_member['allergies'] else 'None'}\n\n"
    
    if jkn_rules:
        context += "Relevant JKN Knowledge:\n"
        for rule in jkn_rules[:2]:
            context += f"- {rule}\n"
        context += "\n"
    
    prompt = f"""{context}

Provide medical analysis and recommendations considering:
1. Patient's medical history
2. Current medications and potential interactions
3. JKN coverage and regulations
4. Risk assessment

Return analysis in this format:
ANALYSIS: [your medical analysis]
RISK_LEVEL: [low/medium/high]
RECOMMENDATIONS: [numbered list of recommendations]
"""
    
    if USE_MOCK_LLM:
        analysis = f"""ANALYSIS: Based on the patient's diabetes and hypertension, regular monitoring is essential. Current medications are appropriate.
RISK_LEVEL: medium
RECOMMENDATIONS: 
1. Continue current medications as prescribed
2. Monitor blood glucose levels daily
3. Check blood pressure weekly
4. Schedule follow-up in 3 months
5. Maintain healthy diet and exercise routine"""
    else:
        analysis = llm.invoke(prompt).content
    
    # Parse analysis
    risk_level = "medium"
    if "RISK_LEVEL:" in analysis:
        risk_part = analysis.split("RISK_LEVEL:")[1].split("\n")[0].strip()
        risk_level = risk_part.lower()
    
    recommendations = []
    if "RECOMMENDATIONS:" in analysis:
        rec_part = analysis.split("RECOMMENDATIONS:")[1]
        for line in rec_part.split("\n"):
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith("-")):
                recommendations.append(line)
    
    return {
        "medical_analysis": analysis,
        "risk_level": risk_level,
        "recommendations": recommendations,
        "messages": [f"[MedicalReasoning] Analysis completed. Risk level: {risk_level}"]
    }


# ============================================
# AGENT 6: PLANNER AGENT
# ============================================

def planner_agent(state: AgentState) -> Dict[str, Any]:
    """Creates action plan based on intent and analysis"""
    intent = state.get("intent", "medical_query")
    recommendations = state.get("recommendations", [])
    risk_level = state.get("risk_level", "low")
    
    action_plan = []
    requires_action = False
    
    if intent == "appointment":
        action_plan.append("Book appointment at appropriate facility")
        action_plan.append("Generate referral if needed")
        requires_action = True
    elif intent == "prescription":
        action_plan.append("Verify prescription against formularium")
        action_plan.append("Check medication interactions")
        action_plan.append("Generate prescription order")
        requires_action = True
    elif intent == "claim":
        action_plan.append("Verify claim eligibility")
        action_plan.append("Check required documents")
        requires_action = False
    else:
        # Medical query - may or may not need action
        if risk_level == "high":
            action_plan.append("Recommend immediate medical consultation")
            requires_action = True
        else:
            action_plan.append("Provide medical guidance")
            action_plan.append("Schedule follow-up if needed")
    
    return {
        "action_plan": action_plan,
        "requires_action": requires_action,
        "messages": [f"[Planner] Created plan with {len(action_plan)} steps. Requires action: {requires_action}"]
    }


# ============================================
# AGENT 7: ACTION EXECUTOR AGENT
# ============================================

def action_executor_agent(state: AgentState) -> Dict[str, Any]:
    """Executes actions (simulated API calls)"""
    intent = state.get("intent", "medical_query")
    requires_action = state.get("requires_action", False)
    target_member_id = state.get("target_member_id", "member001")
    
    action_results = []
    
    if not requires_action:
        return {
            "action_results": [],
            "messages": ["[ActionExecutor] No action required"]
        }
    
    # Simulate API calls based on intent
    if intent == "appointment":
        result = {
            "action": "create_appointment",
            "status": "success",
            "data": {
                "appointment_id": "APT2025112201",
                "member_id": target_member_id,
                "facility": "Puskesmas Kecamatan Jakarta Pusat",
                "doctor": "dr. Siti Rahma, Sp.PD",
                "date": "2025-11-25",
                "time": "10:00",
                "type": "konsultasi_rutin"
            }
        }
        action_results.append(result)
    
    elif intent == "prescription":
        result = {
            "action": "create_prescription",
            "status": "success",
            "data": {
                "prescription_id": "RX2025112201",
                "member_id": target_member_id,
                "medications": [
                    {"name": "Metformin 500mg", "dosage": "2x1 tablet", "duration": "30 days"},
                    {"name": "Amlodipine 5mg", "dosage": "1x1 tablet", "duration": "30 days"}
                ],
                "pharmacy": "Apotek Kimia Farma - Cabang Jakarta",
                "valid_until": "2025-12-22"
            }
        }
        action_results.append(result)
    
    return {
        "action_results": action_results,
        "messages": [f"[ActionExecutor] Executed {len(action_results)} actions successfully"]
    }


# ============================================
# RESPONSE GENERATOR
# ============================================

def response_generator_agent(state: AgentState) -> Dict[str, Any]:
    """Generates final consolidated response"""
    intent = state.get("intent", "medical_query")
    medical_analysis = state.get("medical_analysis", "")
    recommendations = state.get("recommendations", [])
    action_results = state.get("action_results", [])
    jkn_rules = state.get("jkn_rules", [])
    
    # Build response
    response_parts = []
    
    response_parts.append(f"📋 **Analisis untuk permintaan Anda ({intent}):**\n")
    
    if medical_analysis:
        analysis_summary = medical_analysis.split("RECOMMENDATIONS:")[0].replace("ANALYSIS:", "").strip()
        response_parts.append(f"**Analisis Medis:**\n{analysis_summary}\n")
    
    if recommendations:
        response_parts.append("**Rekomendasi:**")
        for i, rec in enumerate(recommendations, 1):
            response_parts.append(f"{i}. {rec.lstrip('0123456789.-) ')}")
        response_parts.append("")
    
    if action_results:
        response_parts.append("**Tindakan yang Telah Dilakukan:**")
        for result in action_results:
            if result["action"] == "create_appointment":
                data = result["data"]
                response_parts.append(f"✅ Janji temu berhasil dibuat:")
                response_parts.append(f"   - ID: {data['appointment_id']}")
                response_parts.append(f"   - Tanggal: {data['date']} pukul {data['time']}")
                response_parts.append(f"   - Lokasi: {data['facility']}")
                response_parts.append(f"   - Dokter: {data['doctor']}")
            elif result["action"] == "create_prescription":
                data = result["data"]
                response_parts.append(f"✅ Resep berhasil dibuat:")
                response_parts.append(f"   - ID: {data['prescription_id']}")
                response_parts.append(f"   - Obat: {', '.join([m['name'] for m in data['medications']])}")
                response_parts.append(f"   - Apotek: {data['pharmacy']}")
                response_parts.append(f"   - Berlaku hingga: {data['valid_until']}")
        response_parts.append("")
    
    if jkn_rules:
        response_parts.append("📚 **Informasi JKN terkait:**")
        for rule in jkn_rules[:1]:
            response_parts.append(f"- {rule[:150]}...")
        response_parts.append("")
    
    response_parts.append("ℹ️ Untuk informasi lebih lanjut, hubungi BPJS Care Center 1500 400.")
    
    final_response = "\n".join(response_parts)
    
    return {
        "final_response": final_response,
        "messages": ["[ResponseGenerator] Final response generated"]
    }
