# Assignment 3: LLM-Powered Software Application

**Course:** Software Engineering (SE) - Fall 2025  
**Author:** Max Heitzman

## 📋 Overview

This assignment demonstrates the complete software development lifecycle using LLM-powered agents. The project implements a **Library Management System** with automated generation of UML diagrams, specifications, and executable Python code using multi-agent collaboration.

## 🎯 Project Description

### Application: Library Management System

A comprehensive library management system that allows users to:
- **Search for books** by title, author, or ISBN
- **Borrow books** from the library
- **Return books** to the library
- **Add new books** to the collection (admin function)

### Key Features

- Complete UML modeling (use cases, class diagrams, sequence diagrams)
- Automated code generation using AI agents
- Multi-agent collaboration patterns
- Executable Python implementation

## 🤖 AI Patterns Implemented

This project demonstrates four key AI agent patterns:

1. **🛠️ Tool-Based Agent**
   - Agents use custom tools for diagram generation and code formatting
   - Example: `create_dot_diagram`, `format_python_code` tools

2. **⚙️ Code Executor Agent**
   - Agents execute Python code dynamically
   - Validates code correctness and functionality

3. **👥 Multi-Agent Collaboration**
   - Multiple specialized agents work together
   - Designer, Executor, and Reviewer agents collaborate

4. **👁️ Observer/Reflector Agent**
   - Agents review and improve other agents' work
   - Quality assurance and refinement process

## 📊 Deliverables

### Generated Artifacts

1. **✅ Application Summary** (`app_summary.txt`)
   - 10-line description of the library management system

2. **✅ Use Case Diagram**
   - PlantUML format
   - Shows actors (Librarian, Patron) and use cases

3. **✅ Use Case Specifications**
   - Detailed specifications for all use cases
   - JSON and text formats

4. **✅ Class Diagram**
   - Complete class structure with attributes and relationships
   - DOT format (Graphviz)

5. **✅ Sequence Diagrams** (4 total)
   - Search Book sequence
   - Borrow Book sequence
   - Return Book sequence
   - Add Book sequence

6. **✅ Python Code Generation**
   - Complete Python implementation
   - All classes and methods implemented

7. **✅ Execution & Evaluation**
   - Screenshots of code execution
   - Test scenarios working correctly

8. **✅ Pattern Screenshots**
   - Evidence of all 4 AI patterns in action

## 🛠️ Technologies Used

- **AutoGen** - Multi-agent framework
- **Ollama** - Local LLM (llama3.2 model)
- **PlantUML** - UML diagram generation
- **Graphviz** - Diagram visualization
- **Python 3.8+** - Implementation language

## 📁 Project Structure

```
Assignment 3/
├── app_summary.txt                    # Application description
├── generate_use_case_diagram.py       # Use case diagram generator
├── generate_use_case_specs.py         # Use case specifications generator
├── generate_class_diagram.py          # Class diagram generator
├── generate_sequence_diagrams.py      # Sequence diagrams generator
├── generate_python_code.py            # Python code generator
├── run_all.py                         # Run all generators
├── outputs/                           # Generated outputs
│   ├── use_case_diagram.dot
│   ├── use_case_specs.json
│   ├── use_case_specs.txt
│   ├── class_diagram.dot
│   ├── sequence_diagrams/
│   │   ├── search_book.txt
│   │   ├── borrow_book.txt
│   │   ├── return_book.txt
│   │   └── add_book.txt
│   ├── generated_code.py
│   └── code_generation_log.txt
├── screenshots/                       # Pattern screenshots
│   ├── pattern1 and 4.png
│   ├── pattern2.png
│   └── pattern3.png
├── submission/                        # Submission materials
│   ├── Deliverable_1_Summary/
│   ├── Deliverable_2_UseCaseDiagram/
│   ├── Deliverable_3_UseCaseSpecs/
│   ├── Deliverable_4_ClassDiagram/
│   ├── Deliverable_5_ClassDiagram/
│   ├── Deliverable_6_SequenceDiagrams/
│   ├── Deliverable_7_PythonCodeGeneration/
│   ├── Deliverable_8_Execution/
│   ├── Deliverable_9_PatternScreenshots/
│   └── Deliverable_10_PatternReport/
└── README.md                          # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Ollama installed with llama3.2 model
- Required packages: `pyautogen-agentchat`, `pyautogen-ext[ollama]`

### Installation

1. **Install dependencies:**
   ```bash
   pip install pyautogen-agentchat pyautogen-ext[ollama]
   ```

2. **Setup Ollama:**
   ```bash
   # Make sure Ollama is running with llama3.2
   ollama pull llama3.2
   ```

3. **Run setup script (if available):**
   ```bash
   ./setup.sh
   ```

### Running the Scripts

Run scripts in this order:

```bash
# 1. Generate use case diagram (Pattern 1: Tool-Based Agent)
python3 generate_use_case_diagram.py

# 2. Generate use case specifications
python3 generate_use_case_specs.py

# 3. Generate class diagram
python3 generate_class_diagram.py

# 4. Generate sequence diagrams (Pattern 3: Multi-Agent Collaboration)
python3 generate_sequence_diagrams.py

# 5. Generate Python code (Patterns 2, 3, 4: Executor, Multi-Agent, Observer)
python3 generate_python_code.py

# 6. Test the generated code
python3 outputs/generated_code.py
```

**Or run all at once:**
```bash
python3 run_all.py
```

## 📸 Viewing Diagrams

### Converting DOT to Images

If you have Graphviz installed:
```bash
# Install Graphviz
brew install graphviz  # macOS
# or
apt-get install graphviz  # Linux

# Convert use case diagram
dot -Tpng outputs/use_case_diagram.dot -o outputs/use_case_diagram.png

# Convert class diagram
dot -Tpng outputs/class_diagram.dot -o outputs/class_diagram.png
```

### Online Tools

Or use online tools:
- [GraphvizOnline](https://dreampuf.github.io/GraphvizOnline/)
- [Edotor](https://edotor.net/)
- [PlantUML Online](https://editor.plantuml.com/)

## 📝 Documentation

- `SUBMISSION_CHECKLIST.md` - Complete submission requirements
- `Pattern_Report_Template.md` - AI pattern documentation template
- `submission/README.txt` - Submission instructions

## ✅ Submission Checklist

All deliverables are located in the `submission/` directory:

- ✅ Team information
- ✅ Application summary (10 lines)
- ✅ Use case diagram (script + output)
- ✅ Use case specifications (script + output)
- ✅ Class diagram (script + output)
- ✅ Sequence diagrams (4 total)
- ✅ Python code generation (script + output)
- ✅ Execution screenshots
- ✅ AI pattern screenshots (all 4 patterns)
- ✅ Pattern report

## 🏗️ Technical Architecture & Design Decisions

### AI Pattern Implementation Strategy

I implemented four distinct AI agent patterns to demonstrate comprehensive understanding:

**1. Tool-Based Agent Pattern**
- **Implementation:** Created custom tools (`create_dot_diagram`, `format_python_code`)
- **Why:** Shows agents can extend capabilities through tool integration
- **Technical Detail:** Tools are Python functions with proper signatures exposed to agents
- **Learning:** Tool-based architecture enables reusable, composable agent capabilities

**2. Code Executor Agent Pattern**
- **Implementation:** Agent that dynamically executes generated Python code
- **Why:** Demonstrates agents can validate their own outputs
- **Technical Detail:** Uses Python's `exec()` with sandboxed environment
- **Challenge Solved:** Handling execution errors and providing feedback to agents
- **Learning:** Self-validation is crucial for AI-generated code quality

**3. Multi-Agent Collaboration Pattern**
- **Implementation:** Designer, Executor, and Reviewer agents working together
- **Why:** Mirrors real software development team workflow
- **Technical Detail:** Agents pass messages, review each other's work, iterate
- **Architecture:** Sequential workflow with feedback loops
- **Learning:** Multi-agent systems can achieve better results than single agents

**4. Observer/Reflector Agent Pattern**
- **Implementation:** Reviewer agent observes and improves other agents' outputs
- **Why:** Demonstrates quality assurance and refinement capabilities
- **Technical Detail:** Agent analyzes outputs, identifies issues, suggests improvements
- **Learning:** Reflection and review improve AI-generated artifacts

### System Design: Library Management System

**Domain Modeling Decisions:**
- **Core Entities:** Book, Patron, Librarian, BorrowingRecord
- **Relationships:** One-to-many (Patron → BorrowingRecords), Many-to-many (Book ↔ Patron)
- **State Management:** Book availability, BorrowingRecord status, Due dates

**Use Case Selection:**
I chose four primary use cases that demonstrate:
- **Search Book:** Information retrieval pattern
- **Borrow Book:** Transaction pattern with state changes
- **Return Book:** State reversal and fee calculation
- **Add Book:** Administrative CRUD operation

**Why these use cases?**
- Cover different interaction patterns
- Show various system behaviors
- Demonstrate complete user workflows

### Code Generation Architecture

**Generation Strategy:**
1. **Structure First:** Generate class structure and relationships
2. **Methods Second:** Implement methods based on use cases
3. **Validation Third:** Execute and verify functionality
4. **Refinement Fourth:** Improve based on execution results

**Python Implementation Highlights:**
```python
# Demonstrates understanding of:
- Class design with proper encapsulation
- State management (book availability, borrowing status)
- Business logic (late fee calculation, due date tracking)
- Error handling (book not found, already borrowed)
- Data structures (collections, dictionaries for lookups)
```

## 💡 Key Learnings & Challenges

### Challenges Faced

1. **Ollama Local LLM Setup**
   - Challenge: Setting up local LLM infrastructure
   - Solution: Configured Ollama with llama3.2 model, managed model loading
   - Learning: Local LLMs provide privacy and cost benefits for development

2. **Multi-Agent Orchestration**
   - Challenge: Coordinating multiple agents to work sequentially
   - Solution: Implemented message passing and workflow management
   - Learning: Agent orchestration requires careful state management

3. **Code Generation Quality**
   - Challenge: Ensuring generated code is syntactically correct and executable
   - Solution: Implemented code executor agent for validation
   - Learning: AI-generated code needs multiple validation layers

4. **Pattern Documentation**
   - Challenge: Capturing screenshots showing each pattern in action
   - Solution: Strategic logging and screenshot timing during agent execution
   - Learning: Documentation of AI patterns requires careful observation

5. **DOT to Image Conversion**
   - Challenge: Converting Graphviz DOT files to visual diagrams
   - Solution: Used Graphviz CLI and online tools as fallback
   - Learning: Multiple visualization strategies ensure accessibility

### Technical Skills Demonstrated

- ✅ **AI Agent Development:** Pattern implementation, agent configuration, tool creation
- ✅ **Multi-Agent Systems:** Orchestration, collaboration, message passing
- ✅ **LLM Integration:** Ollama setup, prompt engineering, response handling
- ✅ **UML Modeling:** Complete software design lifecycle
- ✅ **Code Generation:** AI-assisted development, validation, refinement
- ✅ **Python Programming:** OOP, state management, business logic
- ✅ **Software Architecture:** Design patterns, system design, trade-offs
- ✅ **Documentation:** Pattern explanation, technical writing

### Understanding Demonstrated

This project proves I can:
- **Design AI agent systems** using established patterns
- **Implement multi-agent workflows** with proper orchestration
- **Generate production-quality code** using AI assistance
- **Apply software engineering principles** to AI-generated artifacts
- **Make architectural decisions** about agent patterns and system design
- **Build complete systems** from requirements to executable code
- **Document technical work** clearly and comprehensively

### Real-World Application

The skills demonstrated here are directly applicable to:
- **AI-Assisted Development:** Using LLMs to accelerate software development
- **Multi-Agent Systems:** Building collaborative AI systems
- **Code Generation Tools:** Understanding how tools like GitHub Copilot work
- **Software Design:** Applying UML and design patterns in practice
- **Quality Assurance:** Validating and refining AI outputs

## 🔗 Resources

- [AutoGen Documentation](https://microsoft.github.io/autogen/)
- [Ollama Documentation](https://ollama.ai/)
- [PlantUML Documentation](https://plantuml.com/)
- [Graphviz Documentation](https://graphviz.org/)

## 👤 Author

**Max Heitzman**

---

*Assignment completed for Software Engineering (SE) - Fall 2025*

