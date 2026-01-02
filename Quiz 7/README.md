# Quiz 7: Multi-Agent Team for Software Development

**Course:** Software Engineering (SE) - Fall 2025  
**Author:** Max Heitzman

## 📋 Overview

This project demonstrates a **multi-agent collaborative system** using AutoGen Studio. The team consists of three specialized agents that work together to design, code, and execute software applications - showcasing the power of AI-assisted software development through agent collaboration.

## 🎯 Project Objective

Build a multi-agent team that can:
1. **Design** software applications (use case diagrams, specifications)
2. **Generate** complete, runnable Python code
3. **Execute** and validate the generated code

## 🤖 Multi-Agent Architecture

### Team Composition

The **Design-Code-Execute Team** consists of three specialized agents:

1. **📐 Diagrammer Agent**
   - Generates use case diagrams (Mermaid format or text)
   - Creates software specifications based on requirements
   - Focuses on design and architecture

2. **💻 Coder Agent**
   - Writes complete, runnable Python code
   - Implements functionality based on specifications
   - Ensures code quality and completeness

3. **⚙️ Executor Agent**
   - Executes Python code using Code Execution Tool
   - Validates code correctness
   - Reports execution results and errors

### Communication Pattern

- **Pattern:** RoundRobinGroupChat
- **Flow:** Agents take turns, building on each other's work
- **Termination:** When "TERMINATE" is mentioned or max messages reached

## 🏗️ Technical Architecture

### Technology Stack

- **Framework:** AutoGen Studio
- **Model:** Ollama llama3.2 (local LLM)
- **Language:** Python 3.14
- **Communication:** RoundRobinGroupChat pattern

### Key Features

- **Local Execution:** No API costs, complete privacy
- **Streaming Output:** Real-time agent collaboration
- **Code Execution:** Built-in Python code execution tool
- **Team Orchestration:** Automatic agent coordination

## 📁 Project Structure

```
Quiz 7/
├── design-code-execute.json        # Team configuration (JSON)
├── 3AgentTeam.py                   # Alternative team definition
├── runnableScript.py               # Programmatic execution script
├── quiz7_execute.py                # Execution script
├── quiz7_team_config.json          # Team config alternative
├── my-autogen-data/                # AutoGen Studio data directory
│   ├── configs/                    # Team configurations
│   └── files/                       # Generated files
├── screenshots/                    # Execution screenshots
├── setup.sh                        # Setup script
├── start_autogenstudio.sh          # AutoGen Studio launcher
└── README.md                       # This file
```

## 🚀 Setup & Execution

### Prerequisites

- Python 3.8+
- Ollama installed with llama3.2 model

### Installation

```bash
# Navigate to Quiz 7 directory
cd "Quiz 7"

# Run setup script
./setup.sh

# Or manually:
pip install 'pyautogen[autogenstudio]'
pip install 'autogen-ext[ollama]'

# Ensure Ollama is running
ollama pull llama3.2
ollama serve
```

### Method 1: AutoGen Studio UI (Recommended)

```bash
# Start AutoGen Studio
./start_autogenstudio.sh

# Or manually:
autogenstudio ui --appdir my-autogen-data
```

Then:
1. Open browser to `http://127.0.0.1:8081`
2. Go to **Team Builder** → **+ New Team**
3. Toggle to **"View JSON"** mode
4. Copy contents of `design-code-execute.json`
5. Paste and save
6. Go to **Playground** → **+ New Session**
7. Select your team and enter a task prompt

### Method 2: Programmatic Execution

```bash
# Activate virtual environment
source venv/bin/activate

# Run the script
python runnableScript.py
```

Or use the alternative:
```bash
python quiz7_execute.py
```

## 💡 Example Usage

### Task Prompt Example

```
Design a simple to-do list application where a user can add new tasks, 
view all tasks, and mark a task as complete.
```

### Expected Workflow

1. **Diagrammer** creates use case diagram and specifications
2. **Coder** writes complete Python implementation
3. **Executor** runs the code and reports results
4. **Team** iterates until complete

## 🏆 Key Features & Capabilities

### Multi-Agent Collaboration

- **Sequential Workflow:** Design → Code → Execute
- **Iterative Refinement:** Agents can request changes
- **Error Handling:** Executor reports issues, team fixes them
- **Quality Assurance:** Built-in validation through execution

### Technical Skills Demonstrated

- ✅ **Multi-Agent Systems:** Team configuration and orchestration
- ✅ **AutoGen Studio:** UI and programmatic usage
- ✅ **Agent Communication:** RoundRobinGroupChat pattern
- ✅ **Code Generation:** AI-assisted software development
- ✅ **Code Execution:** Dynamic Python code validation
- ✅ **Local LLM:** Ollama integration and management

## 💡 Key Learnings & Challenges

### Challenges Faced

1. **Team Configuration**
   - Challenge: Configuring three agents to work together effectively
   - Solution: Used RoundRobinGroupChat for sequential collaboration
   - Learning: Agent communication patterns are crucial for success

2. **Code Execution**
   - Challenge: Ensuring generated code is executable
   - Solution: Built-in Code Execution Tool validates in real-time
   - Learning: Immediate feedback improves code quality

3. **AutoGen Studio Setup**
   - Challenge: Setting up local environment with appdir
   - Solution: Used `--appdir` parameter for data persistence
   - Learning: Proper configuration enables workflow persistence

### Understanding Demonstrated

This project shows I can:
- **Design multi-agent systems** with specialized roles
- **Configure agent teams** for collaborative workflows
- **Orchestrate agent communication** effectively
- **Generate executable code** using AI agents
- **Validate AI outputs** through execution
- **Use AutoGen Studio** both UI and programmatically

## 📸 Screenshots

Screenshots demonstrate:
- Team configuration in AutoGen Studio
- Agent collaboration in action
- Code generation and execution
- Successful task completion

## 🔧 Configuration Details

### Team JSON Structure

The `design-code-execute.json` file contains:
- Agent definitions with system messages
- Model configuration (Ollama llama3.2)
- Communication pattern (RoundRobinGroupChat)
- Tool assignments (Code Execution Tool)
- Termination conditions

### Agent System Messages

Each agent has a specialized system message:
- **Diagrammer:** Focus on UML and software design
- **Coder:** Focus on Python implementation
- **Executor:** Focus on code execution and validation

## 📚 Resources

- [AutoGen Studio Documentation](https://microsoft.github.io/autogen/)
- [Ollama Documentation](https://ollama.ai/)
- [Multi-Agent Systems Guide](https://microsoft.github.io/autogen/docs/topics/agent-chat/)

## 👤 Author

**Max Heitzman**

---

*Quiz 7 completed for Software Engineering (SE) - Fall 2025*
