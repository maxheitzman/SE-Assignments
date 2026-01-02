# Quiz 3 & Quiz 4 Combined Solution
**JohnHeitzman's MCP-Based Number Analysis Agent**

## Overview
This solution combines Quiz 3 and Quiz 4 requirements into a single MCP-based agent that analyzes numerical lists to count odd and even numbers.

## Requirements Fulfilled

### 1. Number Analysis (1 point)
- ✅ Takes a numerical list of integer values
- ✅ Returns the count of odd and even numbers in the list
- ✅ Uses Python code execution to solve the problem

### 2. Event Capture (0.5 points)
- ✅ Captures major events during execution:
  - **Author**: Event author information
  - **Timestamp**: When each event occurred
  - **Content Type**: Type of content (Python Code Generation, Code Execution Result, Text Response)

### 3. Local Code Execution (0.5 points)
- ✅ Agent executes synthesized Python code on the local machine
- ✅ Shows both the generated code and execution results
- ✅ Uses `BuiltInCodeExecutor()` from Google ADK

### 4. Agent Naming
- ✅ Agent properly named as "JohnHeitzman"
- ✅ Avoids zero points penalty for improper naming

## Files
- `agent.py` - Main MCP-based agent implementation
- `README.md` - This documentation file

## Reference Files Used
- `codeexecutor.py` - Referenced from Quiz references folder for implementation pattern
- `multiagent.py` - Referenced for event handling structure
- `builtintoolsinfo.txt` - Referenced for built-in tools documentation

## How to Run
```bash
cd "Quiz 3/4"
python agent.py
```

## Expected Output
The agent will:
1. Display synthesized Python code for counting odd/even numbers
2. Show code execution results
3. Capture and display event details (Author, Timestamp, Content Type)
4. Provide final analysis results

## Test Cases Included
- Mixed numbers: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
- Larger numbers: [15, 22, 33, 44, 55, 66, 77, 88]
- All odd: [1, 3, 5, 7, 9, 11, 13, 15]
- All even: [2, 4, 6, 8, 10, 12, 14, 16]

## Architecture
- Uses Google ADK (Agent Development Kit)
- Leverages Gemini 2.0 Flash model
- Implements BuiltInCodeExecutor for local code execution
- InMemorySessionService for session management
- Comprehensive event logging and analysis
