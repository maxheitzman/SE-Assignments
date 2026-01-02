# Currency Conversion Agent

**Created by: Max Heitzman**  
**Quiz Assignment: MCP-based Agent for Currency Conversion**

## Overview
This agent converts specified amounts from one currency to another using predefined exchange rates. It supports 10 major currencies and provides detailed conversion information.

## Features
- Convert between 10 major currencies (USD, EUR, GBP, JPY, CAD, AUD, CHF, CNY, INR, BRL)
- Input validation for amounts and currency codes
- Detailed conversion results with exchange rates
- List of supported currencies

## How to Execute

### Prerequisites
- Python 3.10+ installed
- Virtual environment activated
- Google ADK and LiteLLM installed
- Ollama running with llama3.1 model

### Step 1: Activate Environment
```bash
cd ~/AgentSE
source .venv/bin/activate
```

### Step 2: Start Ollama (if not already running)
```bash
ollama run llama3.1
```

### Step 3: Run the Agent
```bash
# Option 1: Interactive CLI
adk run currency_agent

# Option 2: Web Interface
adk web
# Then open http://127.0.0.1:8000 in your browser
```

## Usage Examples

### Interactive CLI Examples:
```
[user]: Convert 100 USD to EUR
[user]: What currencies are supported?
[user]: Convert 50 GBP to JPY
[user]: Convert 1000 INR to USD
```

### Web Interface:
1. Open http://127.0.0.1:8000
2. Select "currency_agent" from the apps list
3. Type your conversion requests in the chat interface

## Supported Currencies
- USD (US Dollar)
- EUR (Euro)
- GBP (British Pound)
- JPY (Japanese Yen)
- CAD (Canadian Dollar)
- AUD (Australian Dollar)
- CHF (Swiss Franc)
- CNY (Chinese Yuan)
- INR (Indian Rupee)
- BRL (Brazilian Real)

## File Structure
```
currency_agent/
├── agent.py      # Main agent with currency conversion tools
└── README.md     # This documentation
```

## Technical Details
- Uses LiteLlm with Ollama for local execution
- Implements proper error handling and input validation
- Returns structured data with conversion details
- Follows the same pattern as the reference weather agent

## Author
Max Heitzman - Quiz Assignment Submission
