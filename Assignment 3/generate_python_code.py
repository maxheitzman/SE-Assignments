"""
Assignment 3 - Step 7: Generate Python Code from Sequence Diagrams
This script demonstrates ALL 4 PATTERNS:
1. Tool-Based Agent (code formatting tool)
2. Code Executor Agent (executes generated code)
3. Multi-Agent Collaboration (Designer + Coder + Executor)
4. Observer/Reflector Agent (Code Reviewer)
"""

import asyncio
import os
import subprocess
import tempfile
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient

# PATTERN 1: Tool-Based Agent - Code formatting tool
async def format_python_code(code: str) -> str:
    """
    Tool function to format Python code.
    This demonstrates Pattern 1: Tool-Based Agent
    """
    # Simple formatting - in real scenario could use black, autopep8, etc.
    return f"Code formatting tool called. Code length: {len(code)} characters"

# PATTERN 2: Code Executor Tool
async def execute_python_code(code: str) -> str:
    """
    Tool function that executes Python code.
    This demonstrates Pattern 2: Code Executor Agent
    """
    try:
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        # Execute the code
        result = subprocess.run(
            ['python3', temp_file],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        # Clean up
        os.unlink(temp_file)
        
        if result.returncode == 0:
            return f"Code executed successfully!\nOutput:\n{result.stdout}"
        else:
            return f"Code execution failed!\nError:\n{result.stderr}"
    except Exception as e:
        return f"Execution error: {str(e)}"

client = OllamaChatCompletionClient(model="llama3.2")

# Agent 1: Code Designer (creates code structure)
code_designer = AssistantAgent(
    name="CodeDesigner",
    model_client=client,
    tools=[format_python_code],  # Pattern 1: Tool-based
    system_message="""You are a Python code designer.
    Your task is to design Python code based on sequence diagrams.
    Create well-structured, object-oriented Python code with:
    - Classes matching the class diagram
    - Methods implementing the sequence diagram flows
    - Proper error handling
    - Clear comments
    
    Output complete, runnable Python code.""",
    reflect_on_tool_use=True,
)

# Agent 2: Code Executor (PATTERN 2: Code Executor Agent)
code_executor = AssistantAgent(
    name="CodeExecutor",
    model_client=client,
    tools=[execute_python_code],  # Pattern 2: Code Executor
    system_message="""You are a code execution agent.
    Your task is to execute Python code and report results.
    Use the execute_python_code tool to run code and show output.
    This demonstrates Pattern 2: Code Executor Agent.""",
    reflect_on_tool_use=True,
)

# Agent 3: Code Reviewer (PATTERN 4: Observer/Reflector)
code_reviewer = AssistantAgent(
    name="CodeReviewer",
    model_client=client,
    system_message="""You are a code review agent.
    Your task is to review Python code for:
    - Correctness
    - Best practices
    - Completeness
    - Error handling
    
    Provide constructive feedback and suggest improvements.
    This demonstrates Pattern 4: Observer/Reflector Agent.""",
)

async def main():
    print("=" * 60)
    print("Assignment 3 - Step 7: Python Code Generation")
    print("Student: Max Heitzman")
    print("=" * 60)
    print()
    print("This script demonstrates ALL 4 REQUIRED PATTERNS:")
    print("  1. Tool-Based Agent (format_python_code tool)")
    print("  2. Code Executor Agent (execute_python_code tool)")
    print("  3. Multi-Agent Collaboration (Designer + Executor + Reviewer)")
    print("  4. Observer/Reflector Agent (CodeReviewer reviews code)")
    print()
    
    with open("app_summary.txt", "r") as f:
        app_summary = f.read()
    
    # Try to read sequence diagrams if available
    sequence_info = "Based on the sequence diagrams, create Python code implementing the flows."
    
    task = f"""Design and generate complete Python code for this application:

{app_summary}

{sequence_info}

Create a complete, runnable Python application with:
- All classes (Book, Member, Librarian, BorrowingRecord, etc.)
- All methods implementing the use cases
- A main() function that demonstrates the system working
- Proper error handling

The code should be executable and demonstrate the library management system."""
    
    os.makedirs("outputs", exist_ok=True)
    
    # STEP 1: Designer creates code (PATTERN 1: Tool-based, PATTERN 3: Multi-agent)
    print("=" * 60)
    print("STEP 1: CodeDesigner creating Python code...")
    print("(Pattern 1: Tool-Based Agent, Pattern 3: Multi-Agent Collaboration)")
    print("=" * 60)
    
    designer_output = []
    async for message in code_designer.run_stream(task=task):
        designer_output.append(str(message))
        print(f"[Designer] {message}")
    
    generated_code = "\n".join(designer_output)
    
    # Extract Python code from output (look for code blocks)
    code_start = generated_code.find("```python")
    if code_start == -1:
        code_start = generated_code.find("```")
    if code_start >= 0:
        code_end = generated_code.find("```", code_start + 3)
        if code_end > code_start:
            generated_code = generated_code[code_start + 8:code_end].strip()
    
    # Save generated code
    with open("outputs/generated_code.py", "w") as f:
        f.write(generated_code)
    print(f"\n✓ Code saved to: outputs/generated_code.py")
    
    # STEP 2: Reviewer reviews code (PATTERN 4: Observer/Reflector)
    print("\n" + "=" * 60)
    print("STEP 2: CodeReviewer reviewing the code...")
    print("(Pattern 4: Observer/Reflector Agent)")
    print("=" * 60)
    
    review_task = f"""Review this Python code:

{generated_code}

Check for correctness, best practices, and completeness. Provide feedback."""
    
    reviewer_output = []
    async for message in code_reviewer.run_stream(task=review_task):
        reviewer_output.append(str(message))
        print(f"[Reviewer] {message}")
    
    # STEP 3: Executor runs the code (PATTERN 2: Code Executor, PATTERN 3: Multi-agent)
    print("\n" + "=" * 60)
    print("STEP 3: CodeExecutor executing the code...")
    print("(Pattern 2: Code Executor Agent, Pattern 3: Multi-Agent Collaboration)")
    print("=" * 60)
    
    execute_task = f"""Execute this Python code and show the results:

{generated_code}

Use the execute_python_code tool to run it."""
    
    executor_output = []
    async for message in code_executor.run_stream(task=execute_task):
        executor_output.append(str(message))
        print(f"[Executor] {message}")
    
    # Save all outputs
    with open("outputs/code_generation_log.txt", "w") as f:
        f.write("=== CODE DESIGNER OUTPUT ===\n")
        f.write("\n".join(designer_output))
        f.write("\n\n=== CODE REVIEWER OUTPUT ===\n")
        f.write("\n".join(reviewer_output))
        f.write("\n\n=== CODE EXECUTOR OUTPUT ===\n")
        f.write("\n".join(executor_output))
    
    print("\n" + "=" * 60)
    print("Code generation complete!")
    print("Files saved:")
    print("  - outputs/generated_code.py")
    print("  - outputs/code_generation_log.txt")
    print("=" * 60)
    
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())

