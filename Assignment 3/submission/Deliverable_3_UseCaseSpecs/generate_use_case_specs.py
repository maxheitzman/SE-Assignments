"""
Assignment 3 - Step 4: Generate Use Case Specifications
This script uses an AI agent to create detailed use case specifications.
"""

import asyncio
import os
import json
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient

# Tool for formatting specifications
async def format_specification(use_case_name: str, details: str) -> str:
    """
    Tool function to format use case specifications.
    This demonstrates Pattern 1: Tool-Based Agent
    """
    return f"Formatted specification for: {use_case_name}"

client = OllamaChatCompletionClient(model="llama3.2")

# Create specification agent
spec_agent = AssistantAgent(
    name="UseCaseSpecAgent",
    model_client=client,
    tools=[format_specification],  # Tool-based agent
    system_message="""You are a software engineering expert specializing in use case specifications.
    Your task is to create detailed use case specifications for each use case.
    
    For each use case, provide:
    - Use Case Name
    - Actors
    - Preconditions
    - Main Flow (step by step)
    - Alternative Flows
    - Postconditions
    - Exceptions
    
    Output the specifications in JSON format so they can be saved and used later.
    Format as a list of use case objects with all required fields.""",
    reflect_on_tool_use=True,
)

async def main():
    print("=" * 60)
    print("Assignment 3 - Step 4: Use Case Specifications")
    print("Student: Max Heitzman")
    print("=" * 60)
    print()
    
    # Read app summary
    with open("app_summary.txt", "r") as f:
        app_summary = f.read()
    
    # Try to read use case diagram if available
    use_cases = ["Add Book", "Search Book", "Borrow Book", "Return Book", "Manage Members"]
    
    task = f"""Create detailed use case specifications for this application:

{app_summary}

The main use cases are: {', '.join(use_cases)}

For each use case, provide a complete specification in JSON format with:
- use_case_name
- actors
- preconditions
- main_flow (as an array of steps)
- alternative_flows
- postconditions
- exceptions

Output as a JSON array of use case specification objects."""
    
    os.makedirs("outputs", exist_ok=True)
    
    print("Running Use Case Specification Agent...")
    print("(This demonstrates Pattern 1: Tool-Based Agent)")
    print()
    
    result = []
    async for message in spec_agent.run_stream(task=task):
        result.append(str(message))
        print(message)
    
    # Save specifications
    full_output = "\n".join(result)
    with open("outputs/use_case_specs.txt", "w") as f:
        f.write(full_output)
    
    # Try to extract and save as JSON if possible
    try:
        # Look for JSON in the output
        json_start = full_output.find('[')
        json_end = full_output.rfind(']') + 1
        if json_start >= 0 and json_end > json_start:
            json_str = full_output[json_start:json_end]
            specs = json.loads(json_str)
            with open("outputs/use_case_specs.json", "w") as f:
                json.dump(specs, f, indent=2)
            print("\n✓ JSON specifications saved to: outputs/use_case_specs.json")
    except:
        print("\n✓ Specifications saved to: outputs/use_case_specs.txt")
        print("  (You may need to manually extract JSON if needed)")
    
    print("=" * 60)
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())

