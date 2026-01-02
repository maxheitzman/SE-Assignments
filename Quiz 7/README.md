# Quiz 7 - Multi-Agent Team Setup

This guide explains how to set up and run the multi-agent team for Quiz 7.

## Prerequisites

### 1. Ollama Setup
Make sure Ollama is installed and the llama3.2 model is available:

```bash
# Check if Ollama is installed
which ollama

# Pull the llama3.2 model if not available
ollama pull llama3.2

# Start Ollama (if not running)
ollama serve
```

The llama3.2 model should be available at: https://ollama.com/library/llama3.2

### 2. Virtual Environment Setup

```bash
# Navigate to Quiz 7 directory
cd "/Users/maxheitzman/Desktop/FINAL SEMESTER (FALL 2025)/SE/Quiz 7"

# Activate virtual environment (already created)
source venv/bin/activate

# Install dependencies (if not already installed)
pip install 'pyautogen[autogenstudio]'
pip install 'autogen-ext[ollama]'
```

## Starting AutoGen Studio

```bash
# Make sure you're in the Quiz 7 directory and venv is activated
source venv/bin/activate

# Start AutoGen Studio UI with appdir parameter
autogenstudio ui --appdir my-autogen-data
```

This will start the AutoGen Studio UI. Navigate to `http://127.0.0.1:8081` in your browser.

## Setting Up the Team

### Step 1: Create a New Team
1. Open the AutoGen Studio UI in your browser
2. Click on "Team Builder" in the left sidebar
3. Click the "+ New Team" button
4. A new team will be created with a default name

### Step 2: Switch to JSON View
1. In the team configuration view, find the toggle button
2. Toggle from "Visual Builder" to "View JSON" mode
3. The JSON editor will appear

### Step 3: Import the Team Configuration
1. Copy the entire contents of `design-code-execute.json`
2. Paste it into the JSON editor (replacing all existing content)
3. Click the "Save" button (floppy disk icon)

### Step 4: Test in Playground
1. Navigate to "Playground" in the left sidebar
2. Click "+ New Session"
3. Select "Design Code Execute Team" from the dropdown
4. Enter the following prompt in the message box:
   ```
   Design a simple to-do list application where a user can add new tasks, view all tasks, and mark a task as complete.
   ```
5. Click the send button (right arrow) to execute

## Running the Python Script

After setting up the team in the UI, you can also run it programmatically:

```bash
# Make sure venv is activated
source venv/bin/activate

# Run the Python script
python runnableScript.py
```

This script uses the `TeamManager` to execute the same task programmatically.

## Team Architecture

The team consists of three specialized agents:

1. **Diagrammer**: Generates use case diagrams (in Mermaid format or text) based on specifications
2. **Coder**: Writes complete, runnable Python code based on specifications and diagrams
3. **Executor**: Executes the Python code using the Python Code Execution Tool and reports results

The team uses a RoundRobinGroupChat pattern for communication between agents.

## Files

- `design-code-execute.json`: Team configuration file
- `3AgentTeam.py`: Alternative team definition (19 lines)
- `runnableScript.py`: Python script to run the team programmatically
- `my-autogen-data/`: Directory where AutoGen Studio stores configurations (created by running autogenstudio ui --appdir)

## Notes

- The team is configured to terminate when "TERMINATE" is mentioned or after 10 maximum messages
- All agents use the llama3.2 model via Ollama
- The Executor agent has access to a Python Code Execution Tool for running generated code

## Troubleshooting

### Port Already in Use
If port 8081 is already in use, you can specify a different port:
```bash
autogenstudio ui --appdir my-autogen-data --port 8888
```

### Ollama Not Running
Make sure Ollama is running:
```bash
ollama serve
```

### Model Not Found
If llama3.2 is not available, pull it:
```bash
ollama pull llama3.2
```
