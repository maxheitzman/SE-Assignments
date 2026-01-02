# Quiz 1 - Agent Development Kit (ADK) Agent

## Overview
This agent demonstrates basic ADK functionality with multiple tools including greeting, calculator, temperature conversion, and todo list management.

## Setup Instructions

### Prerequisites
- Python 3.10+ installed
- Virtual environment activated (from parent AgentSE directory)
- Google ADK and LiteLLM installed

### Running the Agent

1. **Activate the virtual environment:**
   ```bash
   cd ~/AgentSE
   source .venv/bin/activate
   ```

2. **Run the agent:**
   ```bash
   python quiz1/agent.py
   ```

3. **Open the web interface:**
   - Copy the URL printed in terminal (e.g., http://127.0.0.1:8000)
   - Open in your browser

## Model Options

### Option 1: Gemini (Online)
- Uses API key from `multi_tool_agent/.env`
- Requires internet connection
- Default configuration (uncomment the gemini line)

### Option 2: Ollama (Offline)
- Run `ollama run llama3.2:1b` in a separate terminal
- Comment out the gemini line and uncomment the ollama lines in agent.py
- Works without internet

## Available Tools

### 1. Greet Tool
- **Function:** `greet(name: str)`
- **Purpose:** Returns a friendly greeting message
- **Example:** "Call the greet tool for name='Max'"

### 2. Calculator Tool
- **Function:** `calculate(expression: str)`
- **Purpose:** Safely evaluates mathematical expressions
- **Supports:** +, -, *, /, //, %, **, parentheses
- **Example:** "Use the calculate tool on '2*(3+4) - 5**2'"

### 3. Temperature Converter Tool
- **Function:** `convert_temperature(value: float, from_unit: str, to_unit: str)`
- **Purpose:** Converts between Celsius, Fahrenheit, and Kelvin
- **Example:** "Convert 32 fahrenheit to celsius"

### 4. Todo List Tools
- **add_todo(item: str):** Add item to todo list
- **list_todos():** Display all todo items
- **clear_todos():** Clear all todo items
- **Example:** "Add 'study for quiz' to my todo list"

## Testing the Agent

Try these commands in the web interface:
1. "Hello, what can you do?"
2. "Calculate 15 * 3 + 7"
3. "Convert 100 celsius to fahrenheit"
4. "Add 'finish homework' to my todo list"
5. "Show me my todo list"

## Submission Notes

- The agent uses the existing virtual environment from the parent AgentSE directory
- API keys are stored in `multi_tool_agent/.env` (not included in submission)
- The agent demonstrates tool calling, model switching, and basic ADK functionality
- All tools are implemented with proper error handling and type hints

## File Structure
```
quiz1/
├── agent.py      # Main agent with all tools
└── README.md     # This documentation
```
