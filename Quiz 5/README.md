# Quiz 5: Concert Planning Multi-Agent System
**JohnHeitzman's Planner + Estimator Agents**

## Overview
This solution implements a multi-agent system with two specialized agents for concert planning and cost estimation, using real-time search capabilities and fact-checking verification.

## Requirements Fulfilled

### 1. Planner Agent (JohnHeitzman_Planner)
- ✅ Takes user input asking for live concerts for favorite singers
- ✅ Provides date and location of live concerts
- ✅ Focuses on concerts in late 2025 or early 2026
- ✅ Uses real-time Google search for current concert information
- ✅ Formats response with Artist, Date, Venue, City, State/Country

### 2. Estimator Agent (JohnHeitzman_Estimator)
- ✅ Takes output from planner agent
- ✅ Provides detailed cost estimation including:
  - Concert ticket prices (range)
  - Travel and transportation costs
  - Hotel accommodation costs
  - Meal costs
- ✅ Uses Google search to verify current prices

### 3. Real-time Search Capability
- ✅ Both agents use `google_search` tool for current information
- ✅ Based on `agentRealtime.py` reference implementation
- ✅ Ensures up-to-date concert and pricing data

### 4. Multi-Agent Architecture
- ✅ Uses `SequentialAgent` from `multiagent.py` reference
- ✅ Planner agent runs first, then estimator agent
- ✅ Clear separation of responsibilities

### 5. Fact-Checking Verification
- ✅ Separate verification agent (JohnHeitzman_Verifier)
- ✅ Checks transportation costs to prevent hallucination
- ✅ Verifies flight prices for major routes
- ✅ Provides screenshot-ready verification results

### 6. Agent Naming
- ✅ All agents properly named with "JohnHeitzman" prefix
- ✅ Clear agent identification in execution output

## Files
- `agent.py` - Main multi-agent system implementation
- `README.md` - This documentation file

## Reference Files Used
- `multiagent.py` - Multi-agent architecture pattern
- `agentRealtime.py` - Real-time search implementation
- `builtintoolsinfo.txt` - Google search tool documentation

## How to Run

### Method 1: Web Interface (Recommended)
```bash
cd "Quiz 5"
adk web
```
Then open the URL shown in your browser (typically http://127.0.0.1:8000) to interact with the agents through the web chat interface.

### Method 2: Direct Python Execution
```bash
cd "Quiz 5"
python agent.py
```
This will show the agent setup information and instructions for running the web interface.

## Expected Output
The system will:
1. **Planner Agent**: Search for and display concert information
2. **Estimator Agent**: Provide detailed cost breakdown
3. **Event Analysis**: Show agent names, timestamps, and content types
4. **Verification**: Fact-check transportation costs
5. **Summary**: Display multi-agent process confirmation

## Test Cases Included
- Taylor Swift concerts (late 2025/early 2026)
- Billie Eilish concerts (late 2025/early 2026)  
- Ed Sheeran concerts (late 2025/early 2026)

## Architecture
- **SequentialAgent**: Chains planner → estimator workflow
- **Google Search Tool**: Real-time information retrieval
- **Event Logging**: Comprehensive event capture and analysis
- **Fact-Checking**: Separate verification agent for accuracy
- **Session Management**: InMemorySessionService for state

## Screenshot Requirements
- **Python File**: Submit `agent.py`
- **Execution Screenshots**: Show agent names in output
- **Verification Screenshot**: Show fact-checking of transportation costs
- **Multi-Agent Process**: Demonstrate planner → estimator workflow
