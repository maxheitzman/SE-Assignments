# SuperAgent - Assignment 1 Section A
**Created by: Max Heitzman**

## How to Execute the Agent

1. **Prerequisites:**
   - Python 3.x installed
   - Google ADK installed
   - Gemini API Key configured

2. **Setup:**
   - Navigate to the Assignment1-SectionA directory
   - Ensure your Gemini API key is set in the environment

3. **Run the Agent:**
   ```bash
   cd "/Users/maxheitzman/Desktop/FINAL SEMESTER (FALL 2025)/SE/Assignment 1 "
   adk web
   ```

4. **Access the Web Interface:**
   - Open browser to `http://127.0.0.1:8000`
   - Select "Assignment1-SectionA" from the dropdown
   - Start interacting with SuperAgent

## Agent Features

**SuperAgent** is an MCP-based Agentic AI with three custom tools:

1. **search_celebrity_news** - Searches the web for real-time news about celebrities using web scraping
2. **reverse_string_capitalize** - Reverses strings with the first character capitalized (e.g., "Book" → "Koob")  
3. **sort_numerical_list** - Sorts numerical lists using quicksort algorithm

## Example Interactions

- **Introduction:** "Hello, please introduce yourself"
- **Celebrity News:** "What is Taylor Swift up to?"
- **String Reversal:** "Reverse the word Hello"
- **Number Sorting:** "Sort these numbers: 5,2,8,1,9"

## Technical Details

- **Model:** gemini-2.0-flash
- **Runner:** InMemoryRunner (stateless - agent doesn't remember previous interactions)
- **Real Web Search:** Uses BeautifulSoup and DuckDuckGo for actual web scraping
- **Architecture:** MCP-based with custom tools exposed to the agent