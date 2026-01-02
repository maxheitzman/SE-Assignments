"""
Assignment 3 - Step 5: Generate Class Diagram
This script uses an AI agent to create a class diagram.
"""

import asyncio
import os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient

# Tool for class diagram generation
async def generate_class_structure(description: str) -> str:
    """
    Tool function for class diagram generation.
    This demonstrates Pattern 1: Tool-Based Agent
    """
    return f"Class structure tool called for: {description[:50]}..."

client = OllamaChatCompletionClient(model="llama3.2")

class_diagram_agent = AssistantAgent(
    name="ClassDiagramAgent",
    model_client=client,
    tools=[generate_class_structure],  # Tool-based agent
    system_message="""You are a software engineering expert specializing in UML class diagrams.
    Your task is to:
    1. Analyze the application requirements
    2. Identify all classes needed
    3. Identify attributes for each class
    4. Identify methods for each class
    5. Identify relationships (inheritance, association, composition, etc.)
    6. Generate a class diagram in DOT format (Graphviz syntax)
    
    Output complete DOT code that can be rendered as an image.
    Include classes like: Book, Member, Librarian, BorrowingRecord, etc.
    Show relationships clearly with proper UML notation.""",
    reflect_on_tool_use=True,
)

async def main():
    print("=" * 60)
    print("Assignment 3 - Step 5: Class Diagram Generation")
    print("Student: Max Heitzman")
    print("=" * 60)
    print()
    
    with open("app_summary.txt", "r") as f:
        app_summary = f.read()
    
    task = f"""Analyze this application and generate a class diagram in DOT format:

{app_summary}

Please:
1. Identify all classes (Book, Member, Librarian, BorrowingRecord, etc.)
2. Identify attributes and methods for each class
3. Identify relationships between classes
4. Generate complete DOT code for Graphviz visualization"""
    
    os.makedirs("outputs", exist_ok=True)
    
    print("Running Class Diagram Agent...")
    print("(This demonstrates Pattern 1: Tool-Based Agent)")
    print()
    
    result = []
    async for message in class_diagram_agent.run_stream(task=task):
        result.append(str(message))
        print(message)
    
    full_output = "\n".join(result)
    with open("outputs/class_diagram.dot", "w") as f:
        f.write(full_output)
    
    print("\n" + "=" * 60)
    print("Class diagram DOT code saved to: outputs/class_diagram.dot")
    print("Render with: dot -Tpng outputs/class_diagram.dot -o outputs/class_diagram.png")
    print("=" * 60)
    
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())

