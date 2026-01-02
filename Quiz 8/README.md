# Quiz 8: Advanced Agent Workflow Patterns

**Course:** Software Engineering (SE) - Fall 2025  
**Author:** Max Heitzman

## 📋 Overview

This project demonstrates **advanced agent workflow patterns** using AutoGen's `DiGraphBuilder` and `GraphFlow`. The implementation showcases sequential, parallel, and join patterns in a data analysis pipeline - proving mastery of complex multi-agent orchestration.

## 🎯 Project Objective

Build a data analysis workflow using multiple specialized agents that demonstrates:
1. **Sequential processing** (data cleaning → normalization)
2. **Parallel execution** (multiple statistical calculations)
3. **Join pattern** (aggregating parallel results)

## 🔄 Workflow Architecture

### Data Analysis Pipeline

```
Input Data
    ↓
[DataCleanerAgent] - Remove zeros, negatives, non-numeric
    ↓
[NormalizerAgent] - Min-max normalization (0-1 range)
    ↓
    ├─→ [MeanCalculatorAgent]
    ├─→ [MedianCalculatorAgent]  (Parallel Execution)
    └─→ [StdDevCalculatorAgent]
        ↓
    [SummaryAgent] - Aggregate and report
        ↓
    Final Report
```

### Agent Roles

1. **🧹 DataCleanerAgent**
   - Removes zero values
   - Removes negative values
   - Removes alphabetic data
   - Keeps only numerical data

2. **📊 NormalizerAgent**
   - Performs min-max normalization
   - Formula: `(value - min) / (max - min)`
   - Outputs values between 0 and 1

3. **📈 MeanCalculatorAgent**
   - Calculates arithmetic mean
   - Processes normalized data

4. **📉 MedianCalculatorAgent**
   - Calculates median value
   - Processes normalized data

5. **📐 StdDevCalculatorAgent**
   - Calculates standard deviation
   - Processes normalized data

6. **📋 SummaryAgent**
   - Aggregates all statistical results
   - Creates comprehensive report
   - Provides interpretation

## 🏗️ Technical Architecture

### Workflow Patterns Implemented

1. **Sequential Pattern**
   ```
   DataCleanerAgent → NormalizerAgent
   ```
   - Linear data flow
   - Each agent processes output of previous

2. **Parallel Pattern (Fan-out)**
   ```
   NormalizerAgent → MeanCalculatorAgent
   NormalizerAgent → MedianCalculatorAgent
   NormalizerAgent → StdDevCalculatorAgent
   ```
   - Three agents execute in parallel
   - All receive same input
   - Independent processing

3. **Join Pattern (Fan-in)**
   ```
   MeanCalculatorAgent → SummaryAgent
   MedianCalculatorAgent → SummaryAgent
   StdDevCalculatorAgent → SummaryAgent
   ```
   - Multiple inputs converge
   - SummaryAgent waits for all inputs
   - Aggregates results

### Technology Stack

- **Framework:** AutoGen AgentChat
- **Model:** Ollama llama3.2 (local)
- **Pattern:** DiGraphBuilder + GraphFlow
- **Language:** Python 3.14

## 📁 Project Structure

```
Quiz 8/
├── DataAnalysisWorkflow.py         # Main workflow (submitted)
├── SequentialAgents1.py            # Sequential pattern example
├── ParallelJoin2.py                # Parallel + Join pattern
├── MessageFilter3.py               # Message filtering example
├── ConditionalLoop4.py             # Conditional loop pattern
├── upd_ConditionalLoop4.py         # Updated conditional loop
├── submission/
│   ├── DataAnalysisWorkflow.py     # Submission file
│   └── Screenshot 2025-11-21 at 1.13.47 PM.png
└── README.md                       # This file
```

## 🚀 Setup & Execution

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

### Running the Workflow

```bash
cd "Quiz 8"
python DataAnalysisWorkflow.py
```

### Example Input

The workflow processes:
```python
input_data = [12, 0, 15, -25, 14, 10, 18, 20, 22, 17, "ABC", 16, 19]
```

### Expected Output

1. **Cleaned Data:** `[12, 15, 14, 10, 18, 20, 22, 17, 16, 19]`
2. **Normalized Data:** Values between 0 and 1
3. **Statistics:**
   - Mean value
   - Median value
   - Standard deviation
4. **Summary Report:** Comprehensive analysis

## 💡 Workflow Pattern Details

### DiGraphBuilder Usage

```python
builder = DiGraphBuilder()
builder.add_node(agent1)
builder.add_node(agent2)
builder.add_edge(agent1, agent2)  # Sequential
builder.add_edge(agent1, agent3)  # Parallel (fan-out)
builder.add_edge(agent2, agent4)   # Join (fan-in)
builder.add_edge(agent3, agent4)
graph = builder.build()
```

### GraphFlow Execution

```python
flow = GraphFlow(
    participants=builder.get_participants(),
    graph=graph,
)
await Console(flow.run_stream(task=task))
```

## 🏆 Key Features & Capabilities

### Advanced Patterns Demonstrated

1. **Sequential Processing**
   - Linear workflow
   - Data transformation pipeline
   - Dependency management

2. **Parallel Execution**
   - Concurrent agent execution
   - Independent processing
   - Performance optimization

3. **Join Pattern**
   - Result aggregation
   - Synchronization
   - Data consolidation

### Technical Skills Demonstrated

- ✅ **Graph-Based Workflows:** DiGraphBuilder and GraphFlow
- ✅ **Workflow Patterns:** Sequential, Parallel, Join
- ✅ **Agent Orchestration:** Complex multi-agent coordination
- ✅ **Data Processing:** Pipeline design and implementation
- ✅ **Statistical Analysis:** Mean, median, standard deviation
- ✅ **Local LLM Integration:** Ollama with AutoGen

## 💡 Key Learnings & Challenges

### Challenges Faced

1. **Graph Construction**
   - Challenge: Building correct graph structure with edges
   - Solution: Careful node and edge definition
   - Learning: Graph structure determines execution flow

2. **Parallel Execution**
   - Challenge: Ensuring parallel agents receive correct inputs
   - Solution: Multiple edges from same source node
   - Learning: Fan-out pattern enables true parallelism

3. **Join Synchronization**
   - Challenge: SummaryAgent waiting for all inputs
   - Solution: Multiple edges converging on target node
   - Learning: Fan-in pattern enables result aggregation

4. **Data Format Consistency**
   - Challenge: Ensuring agents output parseable formats
   - Solution: Clear system messages with format specifications
   - Learning: Agent communication requires structured data

### Understanding Demonstrated

This project shows I can:
- **Design complex workflows** with multiple patterns
- **Implement graph-based agent systems** using DiGraphBuilder
- **Orchestrate parallel execution** effectively
- **Aggregate results** from multiple agents
- **Process data pipelines** through agent workflows
- **Apply statistical analysis** in agent-based systems

## 📊 Workflow Examples

### Pattern 1: Sequential
`SequentialAgents1.py` - Simple linear workflow

### Pattern 2: Parallel + Join
`ParallelJoin2.py` - Fan-out and fan-in patterns

### Pattern 3: Message Filtering
`MessageFilter3.py` - Conditional message routing

### Pattern 4: Conditional Loop
`ConditionalLoop4.py` - Loop-based workflows

## 📚 Resources

- [AutoGen GraphFlow Documentation](https://microsoft.github.io/autogen/)
- [DiGraphBuilder API](https://microsoft.github.io/autogen/docs/reference/agentchat/teams/)
- [Ollama Documentation](https://ollama.ai/)

## 👤 Author

**Max Heitzman**

---

*Quiz 8 completed for Software Engineering (SE) - Fall 2025*

