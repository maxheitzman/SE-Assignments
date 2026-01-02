"""
Assignment 3 - Step 6: Generate Sequence Diagrams
This script uses MULTI-AGENT COLLABORATION (Pattern 3) to create sequence diagrams.
One agent creates diagrams, another reviews them.
"""

import asyncio
import os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient

# Tool for sequence diagram creation
async def create_sequence_diagram(use_case: str) -> str:
    """
    Tool function for sequence diagram generation.
    This demonstrates Pattern 1: Tool-Based Agent
    """
    return f"Sequence diagram tool called for use case: {use_case}"

client = OllamaChatCompletionClient(model="llama3.2")

# Agent 1: Creates sequence diagrams
sequence_creator = AssistantAgent(
    name="SequenceDiagramCreator",
    model_client=client,
    tools=[create_sequence_diagram],  # Pattern 1: Tool-based
    system_message="""You are a sequence diagram expert.
    Your task is to create sequence diagrams in PlantUML or DOT format.
    For each use case, show:
    - Actors/objects involved
    - Message flow between them
    - Activation boxes
    - Return messages
    
    Output complete sequence diagram code for each use case.""",
    reflect_on_tool_use=True,
)

# Agent 2: Reviews and validates diagrams (PATTERN 4: Observer/Reflector)
sequence_reviewer = AssistantAgent(
    name="SequenceDiagramReviewer",
    model_client=client,
    system_message="""You are a quality assurance agent for sequence diagrams.
    Your task is to review sequence diagrams created by SequenceDiagramCreator.
    Check for:
    - Correct message flow
    - Proper actor/object identification
    - Complete interactions
    - Correct notation
    
    Provide feedback and suggest improvements if needed.
    This demonstrates Pattern 4: Observer/Reflector Agent.""",
)

async def main():
    print("=" * 60)
    print("Assignment 3 - Step 6: Sequence Diagrams")
    print("Student: Max Heitzman")
    print("=" * 60)
    print()
    print("This demonstrates:")
    print("  - Pattern 1: Tool-Based Agent (create_sequence_diagram tool)")
    print("  - Pattern 3: Multi-Agent Collaboration (Creator + Reviewer)")
    print("  - Pattern 4: Observer/Reflector Agent (Reviewer reviews Creator's work)")
    print()
    
    with open("app_summary.txt", "r") as f:
        app_summary = f.read()
    
    use_cases = ["Add Book", "Search Book", "Borrow Book", "Return Book"]
    
    os.makedirs("outputs/sequence_diagrams", exist_ok=True)
    
    for use_case in use_cases:
        print(f"\n{'='*60}")
        print(f"Processing: {use_case}")
        print(f"{'='*60}\n")
        
        # Step 1: Creator agent creates the diagram
        create_task = f"""Create a sequence diagram for the use case: {use_case}

Application context:
{app_summary}

Generate complete sequence diagram code (PlantUML or DOT format).
Show all actors, objects, and message flows."""
        
        print("Step 1: SequenceDiagramCreator creating diagram...")
        creator_output = []
        async for message in sequence_creator.run_stream(task=create_task):
            creator_output.append(str(message))
            print(f"[Creator] {message}")
        
        diagram_code = "\n".join(creator_output)
        
        # Step 2: Reviewer agent reviews it (PATTERN 4: Observer/Reflector)
        review_task = f"""Review this sequence diagram for the use case '{use_case}':

{diagram_code}

Check if it's correct and complete. Provide feedback."""
        
        print(f"\nStep 2: SequenceDiagramReviewer reviewing diagram...")
        print("(This is Pattern 4: Observer/Reflector Agent)")
        reviewer_output = []
        async for message in sequence_reviewer.run_stream(task=review_task):
            reviewer_output.append(str(message))
            print(f"[Reviewer] {message}")
        
        # Save the diagram
        filename = use_case.lower().replace(" ", "_")
        with open(f"outputs/sequence_diagrams/{filename}.txt", "w") as f:
            f.write(f"=== {use_case} Sequence Diagram ===\n\n")
            f.write("CREATOR OUTPUT:\n")
            f.write(diagram_code)
            f.write("\n\nREVIEWER FEEDBACK:\n")
            f.write("\n".join(reviewer_output))
        
        print(f"\n✓ Saved to: outputs/sequence_diagrams/{filename}.txt")
    
    print("\n" + "=" * 60)
    print("All sequence diagrams generated!")
    print("=" * 60)
    
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())

