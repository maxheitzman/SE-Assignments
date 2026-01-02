from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    name="google_search_agent",
    model="gemini-2.5-flash",
    instruction=(
        "You are a helpful agent that converts an amount from one currency to another."
        " First check the internet with the `google_search` tool to get the latest currency conversion rate."
        " Always identify and extract the precise numerical amount, the source currency, and the target currency"
        " from the user's request. Explain clearly step-by-step process with reasoning."
    ),
    tools=[google_search],
)
