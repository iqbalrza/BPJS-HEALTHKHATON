"""
BPJS Multi-Agent AI System - Code Verification
This script verifies the syntax and structure of all Python files
"""

import ast
import os


def verify_python_file(filepath):
    """Verify Python file syntax"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
        ast.parse(code)
        return True, "OK"
    except SyntaxError as e:
        return False, f"Syntax Error: {e}"
    except Exception as e:
        return False, f"Error: {e}"


def main():
    """Verify all Python files"""
    
    files_to_check = [
        "models.py",
        "knowledge_base.py",
        "agents.py",
        "graph.py",
        "main.py",
        "quick_test.py",
        "run_query.py"
    ]
    
    print("="*80)
    print("BPJS MULTI-AGENT AI SYSTEM - CODE VERIFICATION")
    print("="*80)
    print()
    
    all_ok = True
    
    for filename in files_to_check:
        if os.path.exists(filename):
            success, message = verify_python_file(filename)
            status = "✓" if success else "✗"
            print(f"{status} {filename:25s} {message}")
            if not success:
                all_ok = False
        else:
            print(f"✗ {filename:25s} File not found")
            all_ok = False
    
    print()
    print("="*80)
    
    if all_ok:
        print("✅ ALL FILES VERIFIED SUCCESSFULLY!")
        print()
        print("Your BPJS Multi-Agent AI System is ready to run.")
        print()
        print("Next steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run full demo:        python main.py")
        print("3. Run quick test:       python quick_test.py")
        print("4. Interactive mode:     python run_query.py")
    else:
        print("❌ SOME FILES HAVE ERRORS")
        print("Please review the errors above.")
    
    print("="*80)
    print()


if __name__ == "__main__":
    main()
