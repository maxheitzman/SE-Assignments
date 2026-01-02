from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient
import asyncio

# This model runs locally so it does not need any payment.
model_client = OllamaChatCompletionClient(model="llama3.2")

# Define tools for the food ordering use case agent
async def generate_use_case_diagram(scenario: str) -> str:
    """Generate a DOT code for use case diagram based on the given scenario."""
    return f"Generating DOT code for use case diagram based on scenario: {scenario}"

async def create_use_case_specification(use_case_name: str) -> str:
    """Create detailed use case specification for a given use case."""
    return f"Creating use case specification for: {use_case_name}"

# Define the AssistantAgent for food ordering use case generation
agent = AssistantAgent(
    name="food_ordering_agent",
    model_client=model_client,
    tools=[generate_use_case_diagram, create_use_case_specification],
    system_message="""You are a software engineering expert specializing in UML and use case analysis. 
    Your task is to analyze the given food ordering mobile app scenario and generate:
    1. A comprehensive use case diagram in DOT format for Graphviz visualization
    2. Detailed use case specifications for each identified use case
    
    The scenario: A mobile app lets customers browse restaurants, view menus, place orders, and make payments using a credit card or mobile wallet. Restaurant owners can update their menu and see incoming orders. The system notifies customers when their order is ready.
    
    Please identify all actors (Customer, Restaurant Owner, System) and their interactions.
    Generate DOT code that can be used with Graphviz to create a visual use case diagram.
    Provide detailed specifications for each use case including preconditions, main flow, alternative flows, and postconditions.""",
    reflect_on_tool_use=True,
    model_client_stream=True,
)

# Run the agent
async def main() -> None:
    print("=== Food Ordering Use Case Analysis Agent ===")
    print("Agent Name: Max Heitzman's Food Ordering Assistant")
    print("=" * 50)
    
    task = """Analyze the food ordering mobile app scenario and generate:
    1. A complete use case diagram in DOT format for Graphviz visualization
    2. Detailed use case specifications for each identified use case
    
    Scenario: A mobile app lets customers browse restaurants, view menus, place orders, and make payments using a credit card or mobile wallet. Restaurant owners can update their menu and see incoming orders. The system notifies customers when their order is ready.
    
    Please provide:
    - DOT code for the use case diagram
    - Use case specifications for each use case identified
    - Actor identification and their relationships"""
    
    await Console(agent.run_stream(task=task))
    await model_client.close()

if __name__ == "__main__":
    asyncio.run(main())

