#!/usr/bin/env python3
"""
BPJS Multi-Agent Agentic AI System
Main execution script with example scenarios
"""

from graph import run_bpjs_agent
import json


def print_separator(title=""):
    """Print a visual separator"""
    if title:
        print(f"\n{'='*80}")
        print(f"  {title}")
        print(f"{'='*80}\n")
    else:
        print(f"\n{'-'*80}\n")


def print_execution_trace(messages):
    """Print execution trace from agent messages"""
    print("🔍 **Execution Trace:**")
    for msg in messages:
        print(f"   {msg}")
    print()


def run_scenario(scenario_name: str, user_query: str, user_id: str = "user123"):
    """Run a single test scenario"""
    print_separator(f"SCENARIO: {scenario_name}")
    
    print(f"📝 **User Query:** {user_query}\n")
    
    # Run the agent workflow
    result = run_bpjs_agent(user_query, user_id)
    
    # Print execution trace
    print_execution_trace(result.get("messages", []))
    
    # Print final response
    print("💬 **Final Response:**")
    print(result.get("final_response", "No response generated"))
    
    print_separator()
    
    return result


def main():
    """Main execution with multiple scenarios"""
    
    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║       BPJS MULTI-AGENT AGENTIC AI SYSTEM WITH LANGGRAPH                 ║
║                                                                          ║
║  • Intent Classification                                                 ║
║  • Family Context Memory                                                 ║
║  • Digital Consent Gate                                                  ║
║  • RAG (JKN Rules & Regulations)                                         ║
║  • Medical Reasoning (LLM)                                               ║
║  • Action Planning & Execution                                           ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
""")
    
    # ============================================
    # SCENARIO 1: Medical Query (Diabetes)
    # ============================================
    
    scenario1 = run_scenario(
        scenario_name="Medical Query - Diabetes Management",
        user_query="Saya penderita diabetes, apakah saya perlu kontrol rutin setiap bulan? Apa yang ditanggung JKN?",
        user_id="user123"
    )
    
    # ============================================
    # SCENARIO 2: Appointment Booking
    # ============================================
    
    scenario2 = run_scenario(
        scenario_name="Appointment Booking",
        user_query="Saya ingin buat janji temu dengan dokter untuk cek kesehatan diabetes saya minggu depan",
        user_id="user123"
    )
    
    # ============================================
    # SCENARIO 3: Prescription Query
    # ============================================
    
    scenario3 = run_scenario(
        scenario_name="Prescription & Medication Query",
        user_query="Obat diabetes saya hampir habis, bisakah saya minta resep untuk bulan depan? Apakah ditanggung JKN?",
        user_id="user123"
    )
    
    # ============================================
    # SCENARIO 4: Family Member Query
    # ============================================
    
    scenario4 = run_scenario(
        scenario_name="Family Member Health Query",
        user_query="Istri saya punya asma, apakah dia perlu inhaler cadangan? Bagaimana cara klaimnya?",
        user_id="user123"
    )
    
    # ============================================
    # SUMMARY
    # ============================================
    
    print_separator("EXECUTION SUMMARY")
    
    print("✅ **All scenarios executed successfully!**\n")
    
    print("**Key Features Demonstrated:**")
    print("1. ✓ Intent Classification across multiple query types")
    print("2. ✓ Family Context Memory retrieval")
    print("3. ✓ Digital Consent validation")
    print("4. ✓ RAG-based JKN knowledge retrieval")
    print("5. ✓ Medical reasoning with patient history")
    print("6. ✓ Action planning and execution (appointments, prescriptions)")
    print("7. ✓ Consolidated response generation")
    
    print("\n**Knowledge Layers Used:**")
    print("• Medical Knowledge: LLM reasoning on health conditions")
    print("• JKN Regulations: RAG from knowledge base")
    print("• Family Context: Structured memory (diabetes, hypertension, asthma)")
    
    print("\n**Agent Flow:**")
    print("USER INPUT → IntentClassifier → FamilyContext → DigitalConsent")
    print("          → RAG → MedicalReasoning → Planner → ActionExecutor → RESPONSE")
    
    print_separator()
    
    # Optional: Save results to file
    results = {
        "scenario1_medical_query": {
            "query": scenario1["user_query"],
            "intent": scenario1["intent"],
            "response": scenario1["final_response"]
        },
        "scenario2_appointment": {
            "query": scenario2["user_query"],
            "intent": scenario2["intent"],
            "response": scenario2["final_response"],
            "actions": scenario2["action_results"]
        },
        "scenario3_prescription": {
            "query": scenario3["user_query"],
            "intent": scenario3["intent"],
            "response": scenario3["final_response"],
            "actions": scenario3["action_results"]
        },
        "scenario4_family": {
            "query": scenario4["user_query"],
            "intent": scenario4["intent"],
            "response": scenario4["final_response"]
        }
    }
    
    with open("execution_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print("📄 Results saved to: execution_results.json")
    print()


if __name__ == "__main__":
    main()
