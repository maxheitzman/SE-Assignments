#from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.models.ollama import OllamaChatCompletionClient
from autogen_agentchat.agents import AssistantAgent, MessageFilterAgent, MessageFilterConfig, PerSourceFilter
from autogen_agentchat.teams import DiGraphBuilder, GraphFlow
from autogen_agentchat.ui import Console
from autogen_agentchat.conditions import MaxMessageTermination



import asyncio

# Create an OpenAI model client
# client = OpenAIChatCompletionClient(model="gpt-4.1-nano")

# Create a client for local LLM, llama3.2
model_client = OllamaChatCompletionClient(model="gpt-oss",)#llama3.2",)


# Agents
generator = AssistantAgent("generator", model_client=model_client, system_message="Generate a list of creative ideas.")

reviewer = AssistantAgent(
    "reviewer",
    model_client=model_client,
    system_message="Review ideas and provide feedbacks. Approve it after three rounds."#, or just 'APPROVE' for final approval." 
)

summarizer_core = AssistantAgent(
    "summary", model_client=model_client, system_message="Summarize the user request and the final feedback."
)

# Filtered summarizer
filtered_summarizer = MessageFilterAgent(
    name="summary",
    wrapped_agent=summarizer_core,
    filter=MessageFilterConfig(
        per_source=[
            PerSourceFilter(source="user", position="first", count=1),
            PerSourceFilter(source="reviewer", position="last", count=1),
        ]
    ),
)

# Exact fix lines:
def is_approved(msg):
    return "APPROVE" in msg.to_model_text()

def is_not_approved(msg):
    return "APPROVE" not in msg.to_model_text()

# Build graph with conditional loop
builder = DiGraphBuilder()
builder.add_node(generator).add_node(reviewer).add_node(filtered_summarizer)
builder.add_edge(generator, reviewer)
builder.add_edge(reviewer, filtered_summarizer, condition="is_approved")
builder.add_edge(reviewer, generator, condition="is_not_approved")
builder.set_entry_point(generator)  # Set entry point to generator. Required if there are no source nodes.
graph = builder.build()

termination_condition = MaxMessageTermination(10)

# Create the flow
flow = GraphFlow(
    participants=builder.get_participants(),
    graph=graph,
    termination_condition=termination_condition
)










# Run the agent and stream the messeges to the console using asyncio (script)
async def main() -> None:

    # Run the flow 
    # Run the flow and pretty print the output in the console
    await Console(flow.run_stream(task="Brainstorm ways to reduce plastic waste."))

    await client.close()


# NOTE: if running this inside a Python script you'll need to use asyncio.run(ma
#in()).

asyncio.run(main())
