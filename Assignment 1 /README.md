# Assignment 1: MCP-Based Agentic AI

**Course:** Software Engineering (SE) - Fall 2025  
**Author:** Max Heitzman

## 📋 Overview

This assignment demonstrates the creation of an MCP (Model Context Protocol) based Agentic AI system. The project is divided into two sections:

- **Section A:** Implementation of SuperAgent with three custom tools
- **Section B:** Architecture diagrams and analysis

## 🎯 Section A: SuperAgent Implementation

### Description

SuperAgent is an MCP-based Agentic AI system built using Google ADK (Agent Development Kit). It features three custom tools and uses an InMemoryRunner, meaning the agent does not remember previous interactions (stateless).

### Features

The agent implements three custom tools:

1. **🔍 Celebrity News Search** (`search_celebrity_news`)
   - Searches the web for real-time news about celebrities
   - Uses web scraping with BeautifulSoup and DuckDuckGo
   - Returns recent news articles and headlines

2. **🔄 String Reversal** (`reverse_string_capitalize`)
   - Reverses strings with the first character capitalized
   - Example: "Book" → "Koob"
   - Handles various string inputs

3. **📊 Numerical List Sorting** (`sort_numerical_list`)
   - Sorts numerical lists using quicksort algorithm
   - Handles dynamic list lengths
   - Efficient sorting implementation

### Technical Details

- **Model:** gemini-2.0-flash
- **Runner:** InMemoryRunner (stateless)
- **Framework:** Google ADK (Agent Development Kit)
- **Web Search:** Real web scraping using BeautifulSoup and DuckDuckGo
- **Architecture:** MCP-based with custom tools exposed to the agent

### Prerequisites

- Python 3.x installed
- Google ADK installed
- Gemini API Key configured
- Required Python packages:
  - `beautifulsoup4`
  - `requests`

### Setup

1. Navigate to the Assignment1-SectionA directory:
   ```bash
   cd "Assignment1-SectionA"
   ```

2. Ensure your Gemini API key is set in the environment:
   ```bash
   export GEMINI_API_KEY="your-api-key-here"
   ```

3. Install required dependencies:
   ```bash
   pip install beautifulsoup4 requests
   ```

### Running the Agent

#### Method 1: Direct Python Execution
```bash
cd Assignment1-SectionA
python agent.py
```

This demonstrates the agent with InMemoryRunner and shows that it doesn't remember previous interactions.

#### Method 2: Web Interface (Recommended)
```bash
cd Assignment1-SectionA
adk web
```

Then open your browser to `http://127.0.0.1:8000` and:
- Select "Assignment1-SectionA" from the dropdown
- Start interacting with SuperAgent

### Example Interactions

Try these example prompts:

- **Introduction:** "Hello, please introduce yourself"
- **Celebrity News:** "What is Taylor Swift up to?" or "What's the latest news about [celebrity name]?"
- **String Reversal:** "Reverse the word Hello" or "Reverse 'Book'"
- **Number Sorting:** "Sort these numbers: 5,2,8,1,9"

### Project Structure

```
Assignment 1 /
├── Assignment1-SectionA/
│   ├── agent.py                    # Main agent implementation
│   ├── README.md                   # Section A documentation
│   ├── EXECUTION_INSTRUCTIONS.md   # Detailed execution guide
│   └── Output.png                  # Example output screenshot
├── Assignment1-SectionB/
│   ├── MaxHeitzman-Assignment1-SectionB.pdf
│   ├── Client–Server Architecture.png
│   ├── Layered.png
│   ├── Pipe and Filter Architecture.png
│   └── Repository.png
├── MaxHeitzman-Assignment1-SectionA.zip
├── MaxHeitzman-Assignment1-SectionB.pdf
└── Assignment 1 - Spring 2025.pdf  # Assignment instructions
```

## 📊 Section B: Architecture Diagrams

Section B contains architecture analysis and diagrams including:

- Client–Server Architecture
- Layered Architecture
- Pipe and Filter Architecture
- Repository Architecture

All diagrams are included in the `Assignment1-SectionB` folder along with the complete PDF submission.

## 📄 Deliverables

- ✅ Section A: Complete SuperAgent implementation with three tools
- ✅ Section B: Architecture diagrams and analysis PDF
- ✅ All source code and documentation

## 🏗️ Technical Architecture & Design Decisions

### Why InMemoryRunner?

I chose `InMemoryRunner` specifically to demonstrate stateless agent behavior. This was a deliberate architectural decision to show that:
- The agent doesn't maintain conversation history
- Each interaction is independent
- This is useful for stateless API scenarios

### Tool Implementation Details

**1. Celebrity News Search - Real Web Scraping**
- **Decision:** Implemented actual web scraping instead of using an API
- **Why:** Demonstrates understanding of HTTP requests, HTML parsing, and error handling
- **Implementation:** Used BeautifulSoup + DuckDuckGo (no API key required)
- **Challenge Solved:** Handling rate limits and parsing dynamic HTML structures
- **Learning:** Gained experience with web scraping, user-agent headers, and graceful fallbacks

**2. String Reversal with Capitalization**
- **Decision:** Implemented custom string manipulation algorithm
- **Why:** Shows understanding of Python string slicing (`[::-1]`) and character manipulation
- **Implementation:** Reverses string, then capitalizes first character while lowercasing rest
- **Edge Cases Handled:** Empty strings, non-string inputs, special characters

**3. Quicksort Algorithm**
- **Decision:** Implemented quicksort from scratch instead of using built-in `sorted()`
- **Why:** Demonstrates understanding of divide-and-conquer algorithms
- **Implementation:** Recursive quicksort with pivot selection and partitioning
- **Enhancement:** Added dynamic list expansion to demonstrate algorithm with larger datasets

### MCP Protocol Understanding

The project demonstrates understanding of:
- **Model Context Protocol (MCP):** How to expose tools to AI agents
- **Tool Registration:** Proper function signatures with type hints
- **Agent Configuration:** Model selection, instructions, and tool binding
- **Runner Pattern:** Understanding different runner types and their use cases

## 💡 Key Learnings & Challenges

### Challenges Faced

1. **Web Scraping Reliability**
   - Challenge: DuckDuckGo HTML structure can change
   - Solution: Implemented robust error handling with fallback responses
   - Learning: Always have graceful degradation in production code

2. **Stateless Behavior Verification**
   - Challenge: Proving the agent doesn't remember previous interactions
   - Solution: Tested multiple sequential queries showing no context retention
   - Learning: Understanding the difference between stateless and stateful agents

3. **Tool Integration with Gemini**
   - Challenge: Ensuring tools are properly exposed and called by the agent
   - Solution: Clear function docstrings and proper return types
   - Learning: AI agents need well-structured, documented tools

### Technical Skills Demonstrated

- ✅ **Python Programming:** Advanced string manipulation, algorithms, web requests
- ✅ **Web Scraping:** BeautifulSoup, HTTP requests, HTML parsing
- ✅ **AI/ML Integration:** Google ADK, Gemini API, agent configuration
- ✅ **Software Architecture:** MCP protocol, tool design patterns, stateless design
- ✅ **Error Handling:** Try-catch blocks, graceful fallbacks, input validation
- ✅ **Code Quality:** Type hints, docstrings, clean code structure

## 🔗 Resources

- [Google ADK Documentation](https://ai.google.dev/adk)
- [MCP Protocol](https://modelcontextprotocol.io/)
- [Gemini API](https://ai.google.dev/)

## 👤 Author

**Max Heitzman**

---

*Assignment completed for Software Engineering (SE) - Fall 2025*

