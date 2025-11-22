"""
Interactive BPJS Agent - Custom Query Runner
"""

from graph import run_bpjs_agent
import sys


def run_custom_query(query: str, user_id: str = "user123"):
    """Run a custom user query through the agent system"""
    
    print("\n" + "="*80)
    print("BPJS AGENT - PROCESSING QUERY")
    print("="*80)
    print(f"\n📝 Query: {query}")
    print(f"👤 User ID: {user_id}\n")
    
    # Execute
    result = run_bpjs_agent(query, user_id)
    
    # Display execution trace
    print("─" * 80)
    print("🔍 EXECUTION TRACE:")
    print("─" * 80)
    for msg in result["messages"]:
        print(f"  {msg}")
    
    # Display key information
    print("\n" + "─" * 80)
    print("📊 KEY INFORMATION:")
    print("─" * 80)
    print(f"  Intent: {result['intent']}")
    print(f"  Confidence: {result['confidence']:.2f}")
    print(f"  Consent: {'✓ Approved' if result['consent_status'] else '✗ Denied'}")
    
    if result.get('target_member_id'):
        member = next((m for m in result['family_context'] if m['member_id'] == result['target_member_id']), None)
        if member:
            print(f"  Target: {member['name']} ({member['relationship']})")
    
    if result.get('risk_level'):
        print(f"  Risk Level: {result['risk_level'].upper()}")
    
    print(f"  RAG Docs: {len(result['retrieved_docs'])} retrieved")
    print(f"  Actions: {len(result['action_results'])} executed")
    
    # Display final response
    print("\n" + "="*80)
    print("💬 FINAL RESPONSE:")
    print("="*80)
    print(result['final_response'])
    print("\n" + "="*80 + "\n")
    
    return result


def interactive_mode():
    """Run in interactive mode with multiple queries"""
    
    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║       BPJS AGENT - INTERACTIVE MODE                                      ║
║                                                                          ║
║  Type your query in Indonesian or English                                ║
║  Type 'exit' or 'quit' to stop                                          ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
""")
    
    query_count = 0
    
    while True:
        try:
            print(f"\n[Query {query_count + 1}]")
            query = input("🔹 Your query: ").strip()
            
            if query.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Thank you for using BPJS Agent!")
                break
            
            if not query:
                print("⚠️  Please enter a query")
                continue
            
            run_custom_query(query)
            query_count += 1
            
        except KeyboardInterrupt:
            print("\n\n👋 Session interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again.\n")


def main():
    """Main entry point"""
    
    if len(sys.argv) > 1:
        # Command-line query mode
        query = " ".join(sys.argv[1:])
        run_custom_query(query)
    else:
        # Interactive mode
        interactive_mode()


if __name__ == "__main__":
    main()
