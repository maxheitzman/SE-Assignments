"""
Currency Conversion Agent
Created by: Max Heitzman
Quiz Assignment: MCP-based Agent for Currency Conversion
"""

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# Create the currency conversion agent
root_agent = Agent(
    name="currency_conversion_agent",
    model=LiteLlm(model="ollama_chat/llama3.2:1b"),
    description="Agent to convert currencies and provide currency information.",
    instruction=(
        "You are a helpful currency conversion agent created by Max Heitzman. "
        "You can convert amounts between different currencies using these exchange rates: "
        "USD=1.0, EUR=0.85, GBP=0.73, JPY=110.0, CAD=1.25, AUD=1.35, CHF=0.90, CNY=7.26, INR=83.50, BRL=5.20. "
        "Always provide clear conversion results with your name 'Max Heitzman' in the response. "
        "When asked to convert currency, calculate the conversion using the provided exchange rates."
    ),
)

if __name__ == "__main__":
    print("Currency Conversion Agent created successfully!")
    print("Created by: Max Heitzman")
    print("To run the agent, use: adk run currency_agent")
    print("Or start the web interface with: adk web")