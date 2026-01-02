"""
Convenience script to run all assignment scripts in sequence.
This helps ensure everything runs correctly before submission.
"""

import asyncio
import subprocess
import sys
import os

def run_script(script_name, description):
    """Run a Python script and display results."""
    print("\n" + "=" * 70)
    print(f"Running: {description}")
    print(f"Script: {script_name}")
    print("=" * 70)
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=False,
            text=True
        )
        
        if result.returncode == 0:
            print(f"\n✅ {description} completed successfully!")
            return True
        else:
            print(f"\n❌ {description} failed with exit code {result.returncode}")
            return False
    except Exception as e:
        print(f"\n❌ Error running {script_name}: {e}")
        return False

def check_outputs():
    """Check if required output files exist."""
    print("\n" + "=" * 70)
    print("Checking Output Files")
    print("=" * 70)
    
    required_files = [
        "outputs/use_case_diagram.dot",
        "outputs/use_case_specs.txt",
        "outputs/class_diagram.dot",
        "outputs/generated_code.py",
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            all_exist = False
    
    # Check sequence diagrams
    seq_dir = "outputs/sequence_diagrams"
    if os.path.exists(seq_dir):
        seq_files = os.listdir(seq_dir)
        if seq_files:
            print(f"✅ {seq_dir}/ ({len(seq_files)} files)")
        else:
            print(f"❌ {seq_dir}/ - EMPTY")
            all_exist = False
    else:
        print(f"❌ {seq_dir}/ - MISSING")
        all_exist = False
    
    return all_exist

def main():
    print("=" * 70)
    print("Assignment 3 - Complete Workflow Runner")
    print("Student: Max Heitzman")
    print("=" * 70)
    
    # Create outputs directory
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("outputs/sequence_diagrams", exist_ok=True)
    
    scripts = [
        ("generate_use_case_diagram.py", "Step 3: Use Case Diagram Generation"),
        ("generate_use_case_specs.py", "Step 4: Use Case Specifications"),
        ("generate_class_diagram.py", "Step 5: Class Diagram Generation"),
        ("generate_sequence_diagrams.py", "Step 6: Sequence Diagrams (Multi-Agent)"),
        ("generate_python_code.py", "Step 7: Python Code Generation (All Patterns)"),
    ]
    
    results = []
    for script, description in scripts:
        if not os.path.exists(script):
            print(f"\n⚠️  Warning: {script} not found. Skipping...")
            results.append(False)
            continue
        
        success = run_script(script, description)
        results.append(success)
        
        # Ask if user wants to continue
        if not success:
            response = input("\nContinue with next script? (y/n): ")
            if response.lower() != 'y':
                break
    
    # Check outputs
    print("\n" + "=" * 70)
    print("Summary")
    print("=" * 70)
    
    all_success = all(results)
    outputs_exist = check_outputs()
    
    if all_success and outputs_exist:
        print("\n✅ All scripts completed successfully!")
        print("✅ All required output files exist!")
        print("\nNext steps:")
        print("  1. Test the generated code: python3 outputs/generated_code.py")
        print("  2. Take screenshots of agent interactions")
        print("  3. Create the pattern documentation report")
        print("  4. Review SUBMISSION_CHECKLIST.md")
    else:
        print("\n⚠️  Some issues detected:")
        if not all_success:
            print("  - Some scripts failed to run")
        if not outputs_exist:
            print("  - Some output files are missing")
        print("\nPlease review the errors above and fix them before submission.")

if __name__ == "__main__":
    main()

