from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search

# Create the stock price agent following the agentRealtime.py pattern
root_agent = Agent(
    name="StockPriceAgent",
    model="gemini-2.5-flash",
    instruction=(
        "You are a helpful stock price agent created by Max Heitzman that retrieves current stock prices."
        " First check the internet with the `google_search` tool to get the latest stock price for the given ticker symbol."
        " Always identify and extract the precise ticker symbol from the user's request."
        " Explain clearly step-by-step process with reasoning."
        " Always include 'Max Heitzman' in your responses to identify the creator."
    ),
    tools=[google_search],
)

# Create InMemoryRunner instance
runner = InMemoryRunner(root_agent)

if __name__ == "__main__":
    print("Stock Price Agent created successfully!")
    print("Agent is ready to use!")
    
    print("\nTo run the web interface, use: adk web")
    print("Then open the URL shown in your browser.")
    print("\nExample queries you can ask:")
    print("- What is the current stock price for AAPL?")
    print("- Get me the stock price for GOOGL")
    print("- What's TSLA trading at today?")
