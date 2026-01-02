from google.adk import Agent

# --- OPTION 1: Gemini API key (online) ---
# Uses your API key from .env (GOOGLE_API_KEY or API_KEY)
agent = Agent(model="gemini-2.0-flash")

# --- OPTION 2: Ollama local model (offline) ---
# Uncomment these lines if you want to use Ollama instead:
# from google.adk.models.lite_llm import LiteLlm
# agent = Agent(model=LiteLlm(model="ollama_chat/llama3.2:1b"))

def greet(name: str) -> str:
    return f"Hello, {name}! I am your AI agent."

agent.add_tool(greet)

if __name__ == "__main__":
    agent.run("web")
