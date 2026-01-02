# Quiz 1 - Agent Development Kit (ADK) Agent
# This agent can work with either Gemini (online) or Ollama (offline)
# Switch between options by commenting/uncommenting the model lines below

from google.adk import Agent

# Currency converter tool
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """
    Convert a specified amount from one currency to another.
    
    Args:
        amount: The amount to convert (float)
        from_currency: Source currency code (e.g., 'USD', 'EUR', 'GBP')
        to_currency: Target currency code (e.g., 'USD', 'EUR', 'GBP')
    
    Returns:
        String with conversion result
    """
    # Simple exchange rates (for demo purposes - in real app, use live API)
    exchange_rates = {
        'USD': {'EUR': 0.85, 'GBP': 0.73, 'JPY': 110.0, 'CAD': 1.25, 'AUD': 1.35},
        'EUR': {'USD': 1.18, 'GBP': 0.86, 'JPY': 129.0, 'CAD': 1.47, 'AUD': 1.59},
        'GBP': {'USD': 1.37, 'EUR': 1.16, 'JPY': 150.0, 'CAD': 1.71, 'AUD': 1.85},
        'JPY': {'USD': 0.0091, 'EUR': 0.0078, 'GBP': 0.0067, 'CAD': 0.011, 'AUD': 0.012},
        'CAD': {'USD': 0.80, 'EUR': 0.68, 'GBP': 0.58, 'JPY': 88.0, 'AUD': 1.08},
        'AUD': {'USD': 0.74, 'EUR': 0.63, 'GBP': 0.54, 'JPY': 81.0, 'CAD': 0.93}
    }
    
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()
    
    if from_currency == to_currency:
        return f"{amount} {from_currency} = {amount} {to_currency} (same currency)"
    
    if from_currency not in exchange_rates:
        return f"Error: Unsupported currency '{from_currency}'. Supported: {list(exchange_rates.keys())}"
    
    if to_currency not in exchange_rates[from_currency]:
        return f"Error: Cannot convert from '{from_currency}' to '{to_currency}'. Supported targets: {list(exchange_rates[from_currency].keys())}"
    
    rate = exchange_rates[from_currency][to_currency]
    converted_amount = amount * rate
    
    return f"{amount} {from_currency} = {converted_amount:.2f} {to_currency} (rate: {rate})"

# Calculator tool (safe evaluation)
import ast
import operator as op
from typing import Union

_BIN_OPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.FloorDiv: op.floordiv,
    ast.Mod: op.mod,
    ast.Pow: op.pow,
}
_UNARY_OPS = {ast.UAdd: op.pos, ast.USub: op.neg}

def _eval_expr(node: ast.AST) -> Union[int, float]:
    if isinstance(node, ast.Num):  # Python 3.7 and earlier
        return node.n
    if isinstance(node, ast.Constant):  # Python 3.8+
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numbers are allowed.")
    if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
        return _BIN_OPS[type(node.op)](_eval_expr(node.left), _eval_expr(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return _UNARY_OPS[type(node.op)](_eval_expr(node.operand))
    if isinstance(node, ast.Expr):
        return _eval_expr(node.value)
    raise ValueError("Unsupported expression.")

def calculate(expression: str) -> Union[int, float]:
    """
    Safely evaluate a mathematical expression.
    Supports: +, -, *, /, //, %, **, parentheses
    Example: "2*(3+4) - 5**2"
    """
    try:
        tree = ast.parse(expression, mode="eval")
        return _eval_expr(tree.body)
    except Exception as e:
        return f"Error: {str(e)}"

# Unit converter tool
def convert_temperature(value: float, from_unit: str, to_unit: str) -> str:
    """
    Convert temperature between Celsius, Fahrenheit, and Kelvin.
    Example: convert_temperature(32, "fahrenheit", "celsius")
    """
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()
    
    # Convert to Celsius first
    if from_unit in ["fahrenheit", "f"]:
        celsius = (value - 32) * 5/9
    elif from_unit in ["kelvin", "k"]:
        celsius = value - 273.15
    elif from_unit in ["celsius", "c"]:
        celsius = value
    else:
        return f"Error: Unknown unit '{from_unit}'. Use celsius/c, fahrenheit/f, or kelvin/k"
    
    # Convert from Celsius to target unit
    if to_unit in ["fahrenheit", "f"]:
        result = celsius * 9/5 + 32
        return f"{value}°{from_unit[0].upper()} = {result:.2f}°F"
    elif to_unit in ["kelvin", "k"]:
        result = celsius + 273.15
        return f"{value}°{from_unit[0].upper()} = {result:.2f}K"
    elif to_unit in ["celsius", "c"]:
        return f"{value}°{from_unit[0].upper()} = {celsius:.2f}°C"
    else:
        return f"Error: Unknown unit '{to_unit}'. Use celsius/c, fahrenheit/f, or kelvin/k"

# Simple todo list tool
_todo_list = []

def add_todo(item: str) -> str:
    """Add an item to the todo list."""
    _todo_list.append(item)
    return f"Added '{item}' to todo list. Total items: {len(_todo_list)}"

def list_todos() -> str:
    """Get all items in the todo list."""
    if not _todo_list:
        return "Todo list is empty."
    return "Todo list:\n" + "\n".join(f"{i+1}. {item}" for i, item in enumerate(_todo_list))

def clear_todos() -> str:
    """Clear all items from the todo list."""
    global _todo_list
    count = len(_todo_list)
    _todo_list = []
    return f"Cleared {count} items from todo list."

# --- OPTION 1: Gemini (online, needs API key in multi_tool_agent/.env) ---
agent = Agent(
    name="QuizAgent", 
    model="gemini-2.0-flash",
    tools=[greet, calculate, convert_temperature, add_todo, list_todos, clear_todos]
)

# --- OPTION 2: Ollama (offline, run 'ollama run llama3.2:1b' in another terminal) ---
# from google.adk.models.lite_llm import LiteLlm
# agent = Agent(
#     name="QuizAgent", 
#     model=LiteLlm(model="ollama_chat/llama3.2:1b"),
#     tools=[greet, calculate, convert_temperature, add_todo, list_todos, clear_todos]
# )

if __name__ == "__main__":
    # The agent is ready to be used with 'adk web' command
    print("Agent created successfully!")
    print("To run the web interface, use: adk web")
    print("Then open the URL shown in your browser.")
