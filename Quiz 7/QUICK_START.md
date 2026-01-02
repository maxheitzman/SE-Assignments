# Quick Start Guide - Quiz 7 Multi-Agent Team

## ✅ Setup Complete!

AutoGen Studio is now running on: **http://127.0.0.1:8081**

## Next Steps

### 1. Open AutoGen Studio in Your Browser
- Navigate to: **http://127.0.0.1:8081**

### 2. Import the Team Configuration

Follow these steps in the UI:

1. **Click "Team Builder"** in the left sidebar
2. **Click "+ New Team"** button
3. **Toggle to "View JSON"** mode (switch from "Visual Builder" to "View JSON")
4. **Open the file** `design-code-execute.json` from this directory
5. **Copy ALL contents** of the JSON file
6. **Paste** into the JSON editor (replacing all existing content)
7. **Click the Save button** (floppy disk icon)

### 3. Test the Team

1. **Navigate to "Playground"** in the left sidebar
2. **Click "+ New Session"**
3. **Select "Design Code Execute Team"** from the dropdown menu
4. **Enter this prompt**:
   ```
   Design a simple to-do list application where a user can add new tasks, view all tasks, and mark a task as complete.
   ```
5. **Click Send** (right arrow button)

### 4. Run Programmatically (Alternative)

You can also run the team using Python:

```bash
# Activate virtual environment
source venv/bin/activate

# Run the script
python runnableScript.py
```

## Team Configuration

The team consists of 3 specialized agents:
- **Diagrammer**: Generates use case diagrams (Mermaid or text)
- **Coder**: Writes complete Python code
- **Executor**: Executes the code and reports results

## File Reference

- `design-code-execute.json` - Team configuration to import
- `runnableScript.py` - Python script to run the team
- `README.md` - Detailed documentation

## Stopping AutoGen Studio

To stop the currently running server, run:
```bash
pkill -f autogenstudio
```

Or to restart it:
```bash
./start_autogenstudio.sh
```
