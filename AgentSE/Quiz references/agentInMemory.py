from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.models.lite_llm import LiteLlm

def convert_currency(amount: float, from_currency: str, to_currency: str) -> dict:
    """Converts a specified amount from one currency to another.

    Args:
        amount (float): The amount of money to convert.
        from_currency (str): The currency code to convert from (e.g., "USD").
        to_currency (str): The currency code to convert to (e.g., "EUR").

    Returns:
        dict: The conversion result.
    """
    # A hardcoded dictionary of dummy exchange rates for demonstration.
    exchange_rates = {
        "USD": {"EUR": 0.92, "JPY": 158.05},
        "EUR": {"USD": 1.09, "JPY": 172.01},
        "JPY": {"USD": 0.0063, "EUR": 0.0058},
    }

    try:
        from_currency = from_currency.upper()
        to_currency = to_currency.upper()
        numeric_amount = float(amount)

        if from_currency not in exchange_rates or to_currency not in exchange_rates.get(from_currency, {}):
            return {
                "status": "error",
                "error_message": f"Unsupported currency conversion from '{from_currency}' to '{to_currency}'."
            }

        rate = exchange_rates[from_currency][to_currency]
        converted_amount = numeric_amount * rate
        
        return {
            "status": "success",
            "result": f"{numeric_amount} {from_currency} is approximately {converted_amount:.2f} {to_currency}."
        }
    except (ValueError, TypeError) as e:
        return {
            "status": "error",
            "error_message": f"Invalid input for amount: '{amount}'. Please provide a valid number."
        }

root_agent = Agent(
    name="multi_currency_converter_agent",
    model=LiteLlm(model="ollama_chat/llama3.2:1b"),
    description="Agent that can convert an amount between multiple currencies.",
    instruction=(
        "You are a helpful agent that converts an amount from one currency to another using the provided tool."
        " Always identify and extract the precise numerical amount, the source currency, and the target currency"
        " from the user's request and pass them as arguments to the `convert_currency` tool."
    ),
    tools=[convert_currency],
)


user_id = "user_123"
session_id = "conversation_abc"

runner = InMemoryRunner(root_agent)

user_prompt = "Hello"
response = runner.run(user_id = user_id,
                      session_id = session_id,
                      new_message = user_prompt)

#print(response.text)
