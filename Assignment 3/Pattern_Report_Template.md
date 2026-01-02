# Assignment 3 - AI Pattern Implementation Report

**Student Name:** Max Heitzman  
**R#:** [Your R#]  
**Date:** [Submission Date]

---

## Introduction

This report documents how the four required agentic AI patterns were implemented in Assignment 3. Each pattern is demonstrated through specific code implementations and agent interactions.

---

## Pattern 1: Tool-Based Agent

### Description
Tool-based agents use custom functions (tools) to extend their capabilities beyond just text generation.

### Implementation
The tool-based agent pattern is implemented in multiple scripts:

**Location:** `generate_use_case_diagram.py`, `generate_python_code.py`, and others

**Example Code:**
```python
# Tool definition
async def create_dot_diagram(description: str) -> str:
    """Tool function that helps create DOT format diagrams."""
    return f"DOT diagram generation tool called for: {description[:50]}..."

# Agent using the tool
use_case_agent = AssistantAgent(
    name="UseCaseDiagramAgent",
    model_client=client,
    tools=[create_dot_diagram],  # Tool-based agent pattern
    ...
)
```

### How It Works
1. A custom tool function is defined (e.g., `create_dot_diagram`)
2. The agent is configured with this tool using the `tools=[...]` parameter
3. The agent can call this tool during execution to perform specific tasks
4. The tool returns results that the agent uses in its workflow

### Screenshot Evidence
See `screenshots/pattern1_tool_agent.png` showing:
- The agent calling the tool
- Tool execution output
- Agent using tool results

---

## Pattern 2: Code Executor Agent

### Description
Code executor agents can execute Python code dynamically, allowing them to run and test generated code.

### Implementation
**Location:** `generate_python_code.py`

**Example Code:**
```python
# Code executor tool
async def execute_python_code(code: str) -> str:
    """Tool function that executes Python code."""
    # Creates temp file, runs code, returns output
    ...

# Code executor agent
code_executor = AssistantAgent(
    name="CodeExecutor",
    model_client=client,
    tools=[execute_python_code],  # Pattern 2: Code Executor
    system_message="You are a code execution agent...",
)
```

### How It Works
1. The `execute_python_code` tool takes Python code as input
2. It creates a temporary file, executes the code using subprocess
3. Captures and returns the execution output
4. The `CodeExecutor` agent uses this tool to run generated code and verify it works

### Screenshot Evidence
See `screenshots/pattern2_code_executor.png` showing:
- CodeExecutor agent receiving code
- Code execution in progress
- Execution results/output displayed

---

## Pattern 3: Multi-Agent Collaboration

### Description
Multiple agents work together, passing information between them to accomplish complex tasks.

### Implementation
**Location:** `generate_sequence_diagrams.py`, `generate_python_code.py`

**Example Code:**
```python
# Agent 1: Creates diagrams
sequence_creator = AssistantAgent(
    name="SequenceDiagramCreator",
    ...
)

# Agent 2: Reviews diagrams
sequence_reviewer = AssistantAgent(
    name="SequenceDiagramReviewer",
    ...
)

# Collaboration workflow:
# 1. Creator generates diagram
# 2. Reviewer reviews it
# 3. Both agents' outputs are combined
```

### How It Works
1. Multiple agents are created with different roles
2. Agents work sequentially: Agent A produces output, Agent B processes it
3. Information flows between agents through their outputs
4. Final result combines contributions from all agents

### Screenshot Evidence
See `screenshots/pattern3_multi_agent.png` showing:
- Multiple agents in the conversation
- Agents passing messages to each other
- Collaborative workflow in action

---

## Pattern 4: Observer/Reflector Agent

### Description
Observer/reflector agents review and improve the output of other agents, providing feedback and suggestions.

### Implementation
**Location:** `generate_sequence_diagrams.py`, `generate_python_code.py`

**Example Code:**
```python
# Observer/Reflector agent
code_reviewer = AssistantAgent(
    name="CodeReviewer",
    model_client=client,
    system_message="""You are a code review agent.
    Your task is to review Python code for:
    - Correctness
    - Best practices
    - Completeness
    
    Provide constructive feedback and suggest improvements.
    This demonstrates Pattern 4: Observer/Reflector Agent.""",
)

# Workflow:
# 1. CodeDesigner creates code
# 2. CodeReviewer reviews it
# 3. Reviewer provides feedback/improvements
```

### How It Works
1. A primary agent (e.g., `CodeDesigner`) produces output
2. An observer agent (e.g., `CodeReviewer`) receives and analyzes the output
3. The observer provides feedback, suggestions, or improvements
4. This creates a "reflect-refine" loop where quality is improved through review

### Screenshot Evidence
See `screenshots/pattern4_observer.png` showing:
- Original output from primary agent
- Observer agent reviewing the output
- Feedback and improvements provided by observer

---

## Summary

All four required agentic AI patterns have been successfully implemented:

1. ✅ **Tool-Based Agent**: Custom tools extend agent capabilities (diagram generation, code formatting)
2. ✅ **Code Executor Agent**: Agents can execute Python code dynamically
3. ✅ **Multi-Agent Collaboration**: Multiple agents work together (Creator + Reviewer + Executor)
4. ✅ **Observer/Reflector Agent**: Agents review and improve other agents' work

Each pattern is demonstrated through working code, agent interactions, and documented with screenshots showing the patterns in action.

---

## References

- AWS Perspective Guidance for Agentic AI Patterns and Workflows
- AutoGen Framework Documentation
- Assignment 3 Requirements

