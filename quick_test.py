"""
BPJS Multi-Agent Agentic AI System - Quick Start Guide
"""

# ============================================
# QUICK TEST WITHOUT FULL SCENARIOS
# ============================================

from graph import run_bpjs_agent


def quick_test():
    """Quick single-query test"""
    
    query = "Saya punya diabetes dan hipertensi, apakah saya bisa daftar kontrol rutin?"
    
    print("Running quick test...")
    print(f"Query: {query}\n")
    
    result = run_bpjs_agent(query, user_id="user123")
    
    print("=" * 80)
    print("EXECUTION TRACE:")
    print("=" * 80)
    for msg in result["messages"]:
        print(msg)
    
    print("\n" + "=" * 80)
    print("FINAL RESPONSE:")
    print("=" * 80)
    print(result["final_response"])
    print("\n")
    
    # Show extracted info
    print("=" * 80)
    print("EXTRACTED INFORMATION:")
    print("=" * 80)
    print(f"Intent: {result['intent']}")
    print(f"Confidence: {result['confidence']:.2f}")
    print(f"Consent Status: {result['consent_status']}")
    print(f"Risk Level: {result['risk_level']}")
    print(f"Recommendations: {len(result['recommendations'])} items")
    print(f"Actions Executed: {len(result['action_results'])} items")
    print(f"RAG Documents Retrieved: {len(result['retrieved_docs'])} items")
    
    return result


if __name__ == "__main__":
    quick_test()
