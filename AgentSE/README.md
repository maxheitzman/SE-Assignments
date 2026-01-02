# AgentSE: AI Agent Development Portfolio

**Course:** Software Engineering (SE) - Fall 2025  
**Author:** Max Heitzman

## 📋 Overview

AgentSE is a comprehensive collection of AI agents developed throughout the Software Engineering course. This portfolio demonstrates progressive learning and mastery of agentic AI development, from simple single-agent systems to complex multi-tool agents and collaborative workflows.

## 🎯 Portfolio Objectives

This collection showcases:
- **Progressive Complexity:** From basic agents to advanced multi-tool systems
- **Real-World Applications:** Currency conversion, weather, stock prices, food ordering
- **Technical Mastery:** MCP protocol, tool integration, multi-agent collaboration
- **Best Practices:** Code organization, documentation, error handling

## 🤖 Agent Collection

### 1. 🌤️ Weather Agent
**File:** `weatherAgent.py`

A simple agent that provides weather information using custom tools.

**Features:**
- Basic AssistantAgent implementation
- Custom weather tool integration
- Local LLM (Ollama) integration

**Learning Outcomes:**
- Introduction to AutoGen AssistantAgent
- Tool creation and integration
- Basic agent configuration

### 2. 💱 Currency Agent
**Directory:** `currency_agent/`

A specialized agent for currency conversion with real-time exchange rates.

**Features:**
- Currency conversion functionality
- Exchange rate lookups
- Error handling for invalid currencies
- Complete README documentation

**Technical Details:**
- Uses external APIs for exchange rates
- Validates currency codes
- Provides formatted output

**Learning Outcomes:**
- External API integration
- Data validation
- Error handling patterns

### 3. 📈 Stock Price Agent
**Directory:** `stock_price_agent/`

An agent that retrieves and analyzes stock market data.

**Features:**
- Real-time stock price queries
- Stock symbol validation
- Market data analysis

**Learning Outcomes:**
- Financial data integration
- Data parsing and formatting
- User-friendly output design

### 4. 🛠️ Multi-Tool Agent
**Directory:** `multi_tool_agent/`

A sophisticated agent demonstrating multiple tool integration.

**Features:**
- Multiple custom tools
- Tool selection and execution
- Complex task handling
- Stock agent integration

**Technical Details:**
- Tool orchestration
- Conditional tool usage
- Result aggregation

**Learning Outcomes:**
- Multi-tool architecture
- Tool composition patterns
- Advanced agent configuration

### 5. 🍔 Food Ordering Agent
**File:** `food_ordering_agent.py`

A use case analysis agent for food ordering applications (also in Quiz 6).

**Features:**
- Use case diagram generation (DOT format)
- Use case specification creation
- UML compliance
- Graphviz visualization

**Learning Outcomes:**
- Software engineering analysis
- UML diagram generation
- Requirements specification

### 6. 🎓 Quiz 1 Agent
**Directory:** `quiz1/`

Early course quiz agent demonstrating basic agent concepts.

**Features:**
- Basic agent structure
- Simple tool integration
- Learning foundation

### 7. 🏠 Local Agent Chat - First Agent
**File:** `Local_AgentChat_First_Agent.py`

The first agent developed, demonstrating foundational concepts.

**Features:**
- Basic AssistantAgent setup
- Local model configuration
- Simple interaction patterns

## 🏗️ Technical Architecture

### Common Patterns

All agents share these architectural patterns:

1. **AssistantAgent Base**
   - Consistent agent structure
   - Standardized configuration
   - Reusable patterns

2. **Local LLM Integration**
   - Ollama llama3.2 model
   - No API costs
   - Complete privacy

3. **Tool-Based Architecture**
   - Custom tool functions
   - Tool registration
   - Tool execution handling

4. **Error Handling**
   - Try-catch blocks
   - Graceful degradation
   - User-friendly error messages

### Technology Stack

- **Framework:** AutoGen AgentChat
- **Model:** Ollama llama3.2 (local)
- **Language:** Python 3.14
- **Protocol:** MCP (Model Context Protocol)

## 📁 Project Structure

```
AgentSE/
├── weatherAgent.py                  # Weather information agent
├── currency_agent/                  # Currency conversion agent
│   ├── agent.py
│   └── README.md
├── stock_price_agent/                # Stock market agent
│   └── agent.py
├── multi_tool_agent/                 # Multi-tool agent
│   ├── agent.py
│   ├── stock_agent.py
│   └── README.md
├── food_ordering_agent.py            # Food ordering use case agent
├── quiz1/                           # Quiz 1 agent
│   ├── agent.py
│   └── README.md
├── Local_AgentChat_First_Agent.py   # First agent (learning)
├── Quiz references/                 # Reference materials
└── README.md                        # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Ollama installed with llama3.2 model

### Installation

```bash
# Install dependencies
pip install autogen-agentchat autogen-ext[ollama]

# Ensure Ollama is running
ollama pull llama3.2
ollama serve
```

### Running an Agent

Each agent can be run independently:

```bash
# Weather Agent
python weatherAgent.py

# Currency Agent
cd currency_agent
python agent.py

# Multi-Tool Agent
cd multi_tool_agent
python agent.py

# Food Ordering Agent
python food_ordering_agent.py
```

## 💡 Key Learnings & Progression

### Learning Journey

1. **Foundation (Weather Agent)**
   - Basic agent creation
   - Simple tool integration
   - Local LLM setup

2. **External Integration (Currency Agent)**
   - API integration
   - Data validation
   - Error handling

3. **Multi-Tool Systems (Multi-Tool Agent)**
   - Tool orchestration
   - Complex workflows
   - Result aggregation

4. **Software Engineering (Food Ordering Agent)**
   - UML generation
   - Requirements analysis
   - Design documentation

### Technical Skills Demonstrated

- ✅ **Agent Development:** Creating AI agents from scratch
- ✅ **Tool Integration:** Custom tool design and implementation
- ✅ **API Integration:** External service connectivity
- ✅ **Error Handling:** Robust error management
- ✅ **Code Organization:** Modular, reusable structure
- ✅ **Documentation:** Comprehensive README files
- ✅ **Local LLM:** Ollama integration and management
- ✅ **MCP Protocol:** Model Context Protocol understanding

### Understanding Demonstrated

This portfolio shows I can:
- **Build agents from scratch** with proper architecture
- **Integrate external services** through APIs
- **Design multi-tool systems** effectively
- **Handle errors gracefully** in production scenarios
- **Organize code** for maintainability
- **Document projects** comprehensively
- **Progress from simple to complex** systems
- **Apply software engineering principles** to AI development

## 🎓 Educational Value

### Progressive Complexity

The agents demonstrate increasing complexity:
- **Simple:** Single tool, basic functionality
- **Intermediate:** Multiple tools, external APIs
- **Advanced:** Multi-agent collaboration, complex workflows

### Real-World Applications

Each agent solves a real-world problem:
- **Weather:** Information retrieval
- **Currency:** Financial calculations
- **Stock:** Market data analysis
- **Food Ordering:** Software design analysis

### Best Practices

All agents follow:
- Clean code principles
- Proper error handling
- Comprehensive documentation
- Modular architecture

## 📚 Resources

- [AutoGen Documentation](https://microsoft.github.io/autogen/)
- [Ollama Documentation](https://ollama.ai/)
- [MCP Protocol](https://modelcontextprotocol.io/)

## 👤 Author

**Max Heitzman**

---

*AgentSE portfolio - Software Engineering (SE) - Fall 2025*
