# Stock Price Agent - MCP Implementation

## Description
This is an MCP-based agent that retrieves today's stock prices for given stock ticker symbols using web search capabilities. The agent is implemented using InMemoryRunner, which means it doesn't remember conversations and performs specific actions independently.

## Features
- **Real-time stock price extraction** - Parses web search results to extract actual stock prices
- **Smart price parsing** - Uses regex patterns to find and validate stock prices from search results
- **Fallback information** - Provides direct links to financial websites when search fails
- **InMemoryRunner implementation** - Stateless operation as required
- **Creator identification** - Includes "Max Heitzman" in all responses
- **Enhanced formatting** - Uses emojis and clear formatting for better readability

## How to Execute

### Prerequisites
1. Ensure you have the Google ADK installed
2. Set up your Google API key in a `.env` file:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```

### Running the Agent

#### Method 1: Direct Python Execution
```bash
cd multi_tool_agent
python stock_agent.py
```

#### Method 2: Web Interface (Recommended for interaction)
```bash
cd multi_tool_agent
adk web
```
Then open the URL shown in your browser to interact with the agent through the web interface.

### Usage Examples
Once running, you can ask the agent questions like:
- "What is the current stock price for AAPL?"
- "Get me the stock price for GOOGL"
- "What's TSLA trading at today?"

## File Structure
- `stock_agent.py` - Main agent implementation with InMemoryRunner
- `README.md` - This documentation file

## Technical Details
- **Model**: Uses Gemini 2.5 Flash for natural language processing
- **Runner**: InMemoryRunner for stateless operation
- **Tool**: Google Search for real-time stock price retrieval
- **Architecture**: MCP (Model Context Protocol) based agent

## Author
Max Heitzman - Stock Price Agent Implementation
