# Food Ordering Use Case Analysis Project

**Author:** Max Heitzman  
**Date:** October 17, 2025  
**Course:** Software Engineering

## Project Overview

This project demonstrates the development of an Autogen-based AssistantAgent for generating use case diagrams and specifications for a food ordering mobile application. The agent analyzes the given scenario and produces both DOT code for visualization and detailed use case specifications.

## Scenario

A mobile app lets customers browse restaurants, view menus, place orders, and make payments using a credit card or mobile wallet. Restaurant owners can update their menu and see incoming orders. The system notifies customers when their order is ready.

## Project Structure

```
AgentSE/
├── food_ordering_agent.py          # Main agent implementation
├── agent_output.txt                 # Agent-generated output
├── improved_dot_code.txt            # Improved DOT code
├── manual_use_case_diagram.txt      # Manual use case diagram
├── design_justification.txt        # Justification document
└── README.md                        # This file
```

## Files Description

### 1. food_ordering_agent.py
- Autogen AssistantAgent implementation
- Uses Ollama local model (llama3.2)
- Generates use case diagrams and specifications
- Includes proper error handling and streaming

### 2. agent_output.txt
- Complete output from the agent execution
- Contains DOT code and use case specifications
- Includes actor identification and relationships

### 3. improved_dot_code.txt
- Corrected DOT code following UML conventions
- Proper actor and use case representation
- System boundary definition

### 4. manual_use_case_diagram.txt
- Manually designed use case diagram
- Follows proper UML 2.0 standards
- Includes complete use case coverage
- Proper include/extend relationships

### 5. design_justification.txt
- Detailed comparison between agent and manual designs
- Technical and business justification
- UML standards compliance analysis

## How to Run

1. Install required dependencies:
```bash
pip install autogen-agentchat autogen-ext ollama tiktoken
```

2. Run the agent:
```bash
python food_ordering_agent.py
```

3. Copy the DOT code to Graphviz Online:
   - Visit: https://dreampuf.github.io/GraphvizOnline/
   - Paste the DOT code
   - Generate visualization

## Key Features

- **Local Model**: Uses Ollama with llama3.2 (no API costs)
- **Streaming Output**: Real-time agent response streaming
- **Tool Integration**: Custom tools for use case generation
- **UML Compliance**: Manual design follows UML standards
- **Complete Coverage**: All scenario requirements addressed

## Deliverables

✅ Agent Python code (0.5 mark)  
✅ Screenshot of running agent with name (0.1 mark)  
✅ Text file with agent output (0.1 mark)  
✅ Use case diagram from agent DOT code (0.1 mark)  
✅ Manual use case diagram (0.1 mark)  
✅ Justification document (0.1 mark)  

## Technical Implementation

- **Framework**: Autogen AgentChat
- **Model**: Ollama llama3.2 (local)
- **Language**: Python 3.14
- **Visualization**: Graphviz DOT language
- **Standards**: UML 2.0 Use Case Diagrams

## Conclusion

This project successfully demonstrates the use of Autogen AssistantAgent for use case analysis while highlighting the importance of manual design review and UML standards compliance. The comparison between agent-generated and manually designed use case diagrams provides valuable insights into the current capabilities and limitations of AI-assisted software engineering tools.