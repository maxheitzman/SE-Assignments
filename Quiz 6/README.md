# Quiz 6: Food Ordering Use Case Analysis with AI Agents

**Course:** Software Engineering (SE) - Fall 2025  
**Author:** Max Heitzman  
**Date:** October 17, 2025

## 📋 Overview

This project demonstrates the use of **AutoGen AssistantAgent** to generate use case diagrams and specifications for a food ordering mobile application. The project showcases AI-assisted software engineering while highlighting the importance of manual design review and UML standards compliance.

## 🎯 Project Objective

Develop an AI agent that can analyze a software scenario and generate:
1. **Use case diagrams** in DOT format (Graphviz)
2. **Detailed use case specifications** for each identified use case
3. **Manual refinement** to ensure UML 2.0 compliance

## 📱 Scenario

A mobile app that allows:
- **Customers** to browse restaurants, view menus, place orders, and make payments (credit card or mobile wallet)
- **Restaurant Owners** to update their menu and see incoming orders
- **System** to notify customers when their order is ready

## 🏗️ Technical Architecture

### Agent Implementation

**Framework:** AutoGen AgentChat  
**Model:** Ollama llama3.2 (local, no API costs)  
**Language:** Python 3.14

### Key Components

1. **AssistantAgent Configuration**
   - Custom system message for UML expertise
   - Tool integration for diagram generation
   - Streaming output for real-time feedback

2. **Custom Tools**
   - `generate_use_case_diagram()`: Generates DOT code for Graphviz
   - `create_use_case_specification()`: Creates detailed use case specs

3. **Local LLM Integration**
   - Uses Ollama for privacy and cost-effectiveness
   - No external API dependencies
   - Full control over model execution

## 📁 Project Structure

```
Quiz 6/
├── food_ordering_agent.py          # Main agent implementation
├── agent_output.txt                 # Complete agent-generated output
├── improved_dot_code.txt            # Corrected DOT code (UML compliant)
├── manual_use_case_diagram.txt      # Manually designed use case diagram
├── design_justification.txt         # Comparison and justification document
├── graphviz.svg                     # Visualized use case diagram
├── Screenshot 2025-10-17 at 1.14.34 PM.png
└── README.md                        # This file
```

## 🚀 Setup & Execution

### Prerequisites

- Python 3.8+
- Ollama installed with llama3.2 model

### Installation

```bash
# Install Ollama (if not installed)
# macOS: brew install ollama
# Or download from: https://ollama.ai

# Pull the llama3.2 model
ollama pull llama3.2

# Install Python dependencies
pip install autogen-agentchat autogen-ext[ollama] tiktoken
```

### Running the Agent

```bash
cd "Quiz 6"
python food_ordering_agent.py
```

The agent will:
1. Analyze the food ordering scenario
2. Generate DOT code for the use case diagram
3. Create detailed use case specifications
4. Output results to console and `agent_output.txt`

### Visualizing the Diagram

1. Copy the DOT code from `agent_output.txt` or `improved_dot_code.txt`
2. Visit [Graphviz Online](https://dreampuf.github.io/GraphvizOnline/)
3. Paste the DOT code
4. Generate the visualization

## 📊 Deliverables

### ✅ Agent-Generated Artifacts

1. **Python Agent Code** (`food_ordering_agent.py`)
   - Complete AutoGen AssistantAgent implementation
   - Custom tools for use case generation
   - Proper error handling and streaming

2. **Agent Output** (`agent_output.txt`)
   - Complete agent execution log
   - DOT code for use case diagram
   - Use case specifications

3. **Use Case Diagram** (from DOT code)
   - Visual representation of actors and use cases
   - Relationships (include/extend)
   - System boundary definition

### ✅ Manual Refinements

4. **Improved DOT Code** (`improved_dot_code.txt`)
   - UML 2.0 compliant
   - Proper actor representation
   - Correct relationship syntax

5. **Manual Use Case Diagram** (`manual_use_case_diagram.txt`)
   - Expert-designed following UML standards
   - Complete use case coverage
   - Proper include/extend relationships

6. **Design Justification** (`design_justification.txt`)
   - Comparison between agent and manual designs
   - Technical and business justification
   - UML standards compliance analysis

## 💡 Key Learnings & Technical Insights

### Challenges Faced

1. **DOT Code Syntax**
   - Challenge: Agent-generated DOT code needed refinement
   - Solution: Manual review and correction following Graphviz conventions
   - Learning: AI outputs require expert validation

2. **UML Standards Compliance**
   - Challenge: Ensuring proper UML 2.0 use case diagram structure
   - Solution: Manual design following UML specifications
   - Learning: Standards compliance requires domain expertise

3. **Tool Integration**
   - Challenge: Creating effective tools for the agent
   - Solution: Designed tools that provide clear structure for agent output
   - Learning: Tool design impacts agent performance

### Technical Skills Demonstrated

- ✅ **AI Agent Development:** AutoGen AssistantAgent configuration
- ✅ **Local LLM Integration:** Ollama setup and model management
- ✅ **UML Modeling:** Use case diagrams and specifications
- ✅ **Graphviz/DOT:** Diagram generation and visualization
- ✅ **Software Engineering:** Requirements analysis and design
- ✅ **Quality Assurance:** Manual review and refinement process

### Understanding Demonstrated

This project shows I can:
- **Configure AI agents** for software engineering tasks
- **Generate UML artifacts** using AI assistance
- **Validate and refine** AI-generated outputs
- **Apply UML standards** correctly
- **Compare AI vs manual** design approaches
- **Document technical work** comprehensively

## 🔍 Use Case Analysis

### Actors Identified

1. **Customer** - Primary user of the mobile app
2. **Restaurant Owner** - Manages restaurant information
3. **System** - Automated notification system

### Use Cases

- Browse Restaurants
- View Menu
- Place Order
- Make Payment (Credit Card)
- Make Payment (Mobile Wallet)
- Update Menu (Restaurant Owner)
- View Incoming Orders (Restaurant Owner)
- Receive Order Notification (System)

## 📚 Resources

- [AutoGen Documentation](https://microsoft.github.io/autogen/)
- [Ollama Documentation](https://ollama.ai/)
- [Graphviz Documentation](https://graphviz.org/)
- [UML Use Case Diagrams](https://www.uml-diagrams.org/use-case-diagrams.html)

## 👤 Author

**Max Heitzman**

---

*Quiz 6 completed for Software Engineering (SE) - Fall 2025*
