"""
Assignment 3 - Step 3: Generate Use Case Diagram
This script uses an AI agent to create a use case diagram from the app summary.
"""

import asyncio
import os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient

# PATTERN 1: Tool-Based Agent - Custom tool for diagram generation
async def create_dot_diagram(description: str) -> str:
    """
    Tool function that helps create DOT format diagrams.
    This demonstrates Pattern 1: Tool-Based Agent
    """
    # This is a simple tool - in real scenario, it could do more processing
    return f"DOT diagram generation tool called for: {description[:50]}..."

# Create the client
client = OllamaChatCompletionClient(model="llama3.2")

# Create agent with tool (PATTERN 1: Tool-Based Agent)
use_case_agent = AssistantAgent(
    name="UseCaseDiagramAgent",
    model_client=client,
    tools=[create_dot_diagram],  # Tool-based agent pattern
    system_message="""You are a software engineering expert specializing in UML diagrams.
    Your task is to:
    1. Read the application summary
    2. Identify actors (users of the system)
    3. Identify use cases (what users can do)
    4. Generate a use case diagram in DOT format (Graphviz syntax)
    
    The DOT format should be complete and ready to visualize.
    Include actors like: Librarian, Member, System
    Include use cases like: Add Book, Search Book, Borrow Book, Return Book, etc.
    
    Output the complete DOT code that can be saved to a .dot file and rendered with Graphviz.
    Format: Use 'digraph' or 'graph' with proper node definitions for actors and use cases.""",
    reflect_on_tool_use=True,
)

async def main():
    print("=" * 60)
    print("Assignment 3 - Step 3: Use Case Diagram Generation")
    print("Student: Max Heitzman")
    print("=" * 60)
    print()
    
    # Read app summary
    with open("app_summary.txt", "r") as f:
        app_summary = f.read()
    
    task = f"""Analyze this application and generate a use case diagram in DOT format:

{app_summary}

Please:
1. Identify all actors (Librarian, Member, System)
2. Identify 4-5 main use cases
3. Generate complete DOT code for Graphviz visualization
4. Save the output in a format that can be rendered as an image"""
    
    # Create output directory
    os.makedirs("outputs", exist_ok=True)
    
    print("Running Use Case Diagram Agent...")
    print("(This demonstrates Pattern 1: Tool-Based Agent)")
    print()
    
    # Run agent and capture output
    result = []
    async for message in use_case_agent.run_stream(task=task):
        result.append(str(message))
        print(message)
    
    # Save DOT code to file
    full_output = "\n".join(result)
    with open("outputs/use_case_diagram.dot", "w") as f:
        f.write(full_output)
    
    print("\n" + "=" * 60)
    print("Use case diagram DOT code saved to: outputs/use_case_diagram.dot")
    print("You can render it with: dot -Tpng outputs/use_case_diagram.dot -o outputs/use_case_diagram.png")
    print("=" * 60)
    
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())

