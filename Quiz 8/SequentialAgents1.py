from autogen_agentchat.ui import Console 
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import DiGraphBuilder, GraphFlow
#from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.models.ollama import OllamaChatCompletionClient

import asyncio

# Create an OpenAI model client
# client = OpenAIChatCompletionClient(model="gpt-4.1-nano")

# Create a client for local LLM, llama3.2
client = OllamaChatCompletionClient(model="llama3.2",)



# Create the writer agent
writer = AssistantAgent("writer", model_client=client, system_message="Draft a short paragraph on climate change.")

# Create the reviewer agent
reviewer = AssistantAgent("reviewer", model_client=client, system_message="Review the draft and suggest improvements.")

# Build the graph
builder = DiGraphBuilder()
builder.add_node(writer).add_node(reviewer)
builder.add_edge(writer, reviewer)

# Build and validate the graph
graph = builder.build()

# Create the flow
flow = GraphFlow([writer, reviewer], graph=graph)


#i## Use `asyncio.run(...)` and wrap the below in a async function when running in a script.
#stream = flow.run_stream(task="Write a short paragraph about climate change.")
#async for event in stream:  # type: ignore
#    print(event)
### Use Console(flow.run_stream(...)) for better formatting in console.


# Run the agent and stream the messeges to the console using asyncio (script)
async def main() -> None:
    await Console(flow.run_stream(task="Write a short paragraph about climate change."))
    await client.close()


# NOTE: if running this inside a Python script you'll need to use asyncio.run(ma
#in()).

asyncio.run(main())

