from autogen_agentchat.ui import Console 
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import DiGraphBuilder, GraphFlow
#from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.models.ollama import OllamaChatCompletionClient

import asyncio

# Create a client for local LLM
client = OllamaChatCompletionClient(model="llama3.2",)

# Create DataCleanerAgent
data_cleaner = AssistantAgent(
    "DataCleanerAgent",
    model_client=client,
    system_message="""You are a data cleaning agent. Your task is to clean a sequence of data by:
1. Removing zero values
2. Removing negative values
3. Removing alphabetic data
4. Keeping only numerical data

When you receive data, output only the cleaned list of numbers in a clear format that can be easily parsed.
For example, if you receive [12, 0, 15, -25, 14, 10, 18, 20, 22, 17, ABC, 16, 19], 
you should output: [12, 15, 14, 10, 18, 20, 22, 17, 16, 19]"""
)

# Create NormalizerAgent
normalizer = AssistantAgent(
    "NormalizerAgent",
    model_client=client,
    system_message="""You are a data normalization agent. Your task is to normalize a list of numbers.
Normalize the data by converting each value to a value between 0 and 1 using min-max normalization:
normalized_value = (value - min) / (max - min)

When you receive cleaned data, output the normalized list in a clear format that can be easily parsed.
Output the normalized data as a list of numbers."""
)

# Create MeanCalculatorAgent
mean_calculator = AssistantAgent(
    "MeanCalculatorAgent",
    model_client=client,
    system_message="""You are a mean calculator agent. Your task is to calculate the mean (average) of a list of numbers.
When you receive normalized data, calculate the mean and output it clearly.
Format your output as: Mean: [value]"""
)

# Create MedianCalculatorAgent
median_calculator = AssistantAgent(
    "MedianCalculatorAgent",
    model_client=client,
    system_message="""You are a median calculator agent. Your task is to calculate the median of a list of numbers.
When you receive normalized data, calculate the median and output it clearly.
Format your output as: Median: [value]"""
)

# Create StdDevCalculatorAgent
stddev_calculator = AssistantAgent(
    "StdDevCalculatorAgent",
    model_client=client,
    system_message="""You are a standard deviation calculator agent. Your task is to calculate the standard deviation of a list of numbers.
When you receive normalized data, calculate the standard deviation and output it clearly.
Format your output as: Standard Deviation: [value]"""
)

# Create SummaryAgent
summary_agent = AssistantAgent(
    "SummaryAgent",
    model_client=client,
    system_message="""You are a summary agent. Your task is to produce a comprehensive report summarizing the statistical analysis.
When you receive results from MeanCalculatorAgent, MedianCalculatorAgent, and StdDevCalculatorAgent, 
create a clear summary report that includes:
- The mean value
- The median value
- The standard deviation value
- A brief interpretation of these statistics

Format your output as a clear, professional report."""
)

# Build the workflow graph
builder = DiGraphBuilder()
builder.add_node(data_cleaner)
builder.add_node(normalizer)
builder.add_node(mean_calculator)
builder.add_node(median_calculator)
builder.add_node(stddev_calculator)
builder.add_node(summary_agent)

# Sequential path: DataCleanerAgent → NormalizerAgent
builder.add_edge(data_cleaner, normalizer)

# Parallel fan-out: NormalizerAgent → (MeanCalculatorAgent, MedianCalculatorAgent, StdDevCalculatorAgent)
builder.add_edge(normalizer, mean_calculator)
builder.add_edge(normalizer, median_calculator)
builder.add_edge(normalizer, stddev_calculator)

# Join: All three calculators → SummaryAgent
builder.add_edge(mean_calculator, summary_agent)
builder.add_edge(median_calculator, summary_agent)
builder.add_edge(stddev_calculator, summary_agent)

# Build and validate the graph
graph = builder.build()

# Create the flow
flow = GraphFlow(
    participants=builder.get_participants(),
    graph=graph,
)

# Run the agent and stream the messages to the console using asyncio (script)
async def main() -> None:
    # Display student name for quiz submission
    print("=" * 60)
    print("Quiz 8 - Data Analysis Workflow")
    print("Student: Max Heitzman")
    print("=" * 60)
    print()
    
    # Input data as specified in the prompt
    input_data = [12, 0, 15, -25, 14, 10, 18, 20, 22, 17, "ABC", 16, 19]
    task = f"Process and analyze this data: {input_data}"
    
    # Run and display output
    await Console(flow.run_stream(task=task))
    await client.close()

# NOTE: if running this inside a Python script you'll need to use asyncio.run(main()).
asyncio.run(main())

