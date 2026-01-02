from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
#from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.models.ollama import OllamaChatCompletionClient

import asyncio

# This model runs locally so it does not need any payment.
model_client = OllamaChatCompletionClient(model="llama3.2",)

# the following code uses openAI API Key which needs payment.if you have a paid key, you can use this code. 
# Define a model client. You can use other model client that implements
# the `ChatCompletionClient` interface.
#model_client = OpenAIChatCompletionClient(
#    model="gpt-4o",
#    api_key="sk-proj-...",
#)



# Run the agent and stream the messages to the console.
async def main() -> None:
    assistant = AssistantAgent(name = "assistant",model_client=model_client,description='A Basic first Agent')
    result = await assistant.run(task="What's the capital of USA & write some more about the same ?")
    print(result.messages[-1].content)
    await model_client.close()



# NOTE: if running this inside a Python script you'll need to use asyncio.run(main()).

asyncio.run(main())


