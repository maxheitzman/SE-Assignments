# SuperAgent - Assignment 1 Section A
## How to Execute the Agent

**Created by: Max Heitzman**

### Requirements Met:
- ✅ MCP-based Agentic AI named "SuperAgent"
- ✅ Three custom tools as specified
- ✅ Uses InMemoryRunner (agent does not remember previous interactions)
- ✅ Python implementation with proper tool functions

### Execution Methods:

#### Method 1: Direct Python Execution (Shows InMemoryRunner)
```bash
cd Assignment1-SectionA
python agent.py
```
This will demonstrate the agent with InMemoryRunner and show that it doesn't remember previous interactions.

#### Method 2: Web Interface Testing
```bash
cd Assignment1-SectionA
adk web
```
Then open http://127.0.0.1:8000 and navigate to Assignment1-SectionA to test all three tools.

### Three Tools Available:
1. **Celebrity News Search** - Search the web for recent celebrity news
2. **String Reversal** - Reverse strings with first character capitalized (e.g., Book -> Koob)  
3. **Numerical List Sorting** - Sort numerical lists with dynamic length using quicksort

### Test Examples:
- "What's the latest news about Taylor Swift?"
- "Reverse the word 'Book'"
- "Sort these numbers: 5,2,8,1"

**✅ Created by Max Heitzman for Assignment 1 - Section A**
