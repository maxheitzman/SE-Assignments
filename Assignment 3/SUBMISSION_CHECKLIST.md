# Assignment 3 - Submission Checklist

## ✅ What to Submit (Check Each Item)

### 1. Team Information (MANDATORY)
- [ ] Document with team member names
- [ ] R# for each member
- [ ] Contribution of each member clearly stated

### 2. Application Summary (0.25 marks)
- [ ] `app_summary.txt` - 10 lines max describing your app

### 3. Use Case Diagram (0.5 marks total)
- [ ] `generate_use_case_diagram.py` - Python script
- [ ] `outputs/use_case_diagram.png` or `.dot` - The actual diagram

### 4. Use Case Specifications (0.5 marks total)
- [ ] `generate_use_case_specs.py` - Python script
- [ ] `outputs/use_case_specs.json` or `.txt` - Specifications file

### 5. Class Diagram (0.5 marks total)
- [ ] `generate_class_diagram.py` - Python script
- [ ] `outputs/class_diagram.png` or `.dot` - The actual diagram

### 6. Sequence Diagrams (0.5 marks total)
- [ ] `generate_sequence_diagrams.py` - Python script
- [ ] `outputs/sequence_diagrams/*.txt` or images - All sequence diagrams

### 7. Python Code Generation (0.25 marks)
- [ ] `generate_python_code.py` - Python script
- [ ] `outputs/generated_code.py` - Generated Python code

### 8. Execution & Evaluation (2.5 marks)
- [ ] Screenshot of running the generated code
- [ ] Screenshot showing test scenarios working
- [ ] Evidence that code executes successfully

### 9. AI Pattern Screenshots (2.5 marks) - CRITICAL!
- [ ] **Pattern 1: Tool-Based Agent**
  - Screenshot showing agent using a tool (like `create_dot_diagram` or `format_python_code`)
  - Screenshot showing tool output/results
  
- [ ] **Pattern 2: Code Executor Agent**
  - Screenshot showing `CodeExecutor` agent executing code
  - Screenshot showing execution results/output
  
- [ ] **Pattern 3: Multi-Agent Collaboration**
  - Screenshot showing multiple agents (Designer, Executor, Reviewer) working together
  - Screenshot showing agents passing messages to each other
  
- [ ] **Pattern 4: Observer/Reflector Agent**
  - Screenshot showing `CodeReviewer` or `SequenceDiagramReviewer` reviewing output
  - Screenshot showing feedback/improvements provided

### 10. Pattern Documentation Report (2.5 marks)
- [ ] Document explaining how each of the 4 patterns was used
- [ ] Code snippets showing each pattern
- [ ] Screenshots referenced in the report

---

## 📸 Screenshot Guide

### Where to Take Screenshots:

1. **Tool-Based Agent Screenshot:**
   - Run `generate_use_case_diagram.py` or `generate_python_code.py`
   - Screenshot the terminal showing the agent calling the tool
   - Example: Shows "create_dot_diagram tool called..."

2. **Code Executor Screenshot:**
   - Run `generate_python_code.py`
   - Screenshot the terminal when `CodeExecutor` runs
   - Shows "Code executed successfully!" with output

3. **Multi-Agent Collaboration Screenshot:**
   - Run `generate_sequence_diagrams.py` or `generate_python_code.py`
   - Screenshot showing multiple agents (Creator, Reviewer, etc.)
   - Shows agents talking to each other

4. **Observer/Reflector Screenshot:**
   - Run `generate_sequence_diagrams.py` or `generate_python_code.py`
   - Screenshot showing Reviewer agent providing feedback
   - Shows review comments/improvements

5. **Execution Screenshot:**
   - Run the generated code: `python3 outputs/generated_code.py`
   - Screenshot showing the code running and producing output

---

## 📁 Folder Structure for Submission

```
Assignment 3/
├── Team_Info.txt (or .docx)
├── app_summary.txt
├── generate_use_case_diagram.py
├── generate_use_case_specs.py
├── generate_class_diagram.py
├── generate_sequence_diagrams.py
├── generate_python_code.py
├── outputs/
│   ├── use_case_diagram.png (or .dot)
│   ├── use_case_specs.json
│   ├── class_diagram.png (or .dot)
│   ├── sequence_diagrams/
│   │   ├── add_book.txt
│   │   ├── search_book.txt
│   │   ├── borrow_book.txt
│   │   └── return_book.txt
│   └── generated_code.py
├── screenshots/
│   ├── pattern1_tool_agent.png
│   ├── pattern2_code_executor.png
│   ├── pattern3_multi_agent.png
│   ├── pattern4_observer.png
│   └── execution.png
└── Pattern_Report.docx (or .md)
```

---

## 🚀 Quick Run Guide

1. **Setup** (one time):
   ```bash
   cd "Assignment 3"
   # Make sure you have autogen installed
   pip install pyautogen-agentchat pyautogen-ext[ollama]
   ```

2. **Run scripts in order**:
   ```bash
   python3 generate_use_case_diagram.py
   python3 generate_use_case_specs.py
   python3 generate_class_diagram.py
   python3 generate_sequence_diagrams.py
   python3 generate_python_code.py
   ```

3. **Take screenshots** as you run each script

4. **Test the generated code**:
   ```bash
   python3 outputs/generated_code.py
   ```

5. **Create the report** explaining the 4 patterns

---

## ⚠️ Important Notes

- **Screenshots are worth 2.5 marks** - Don't forget them!
- **Pattern documentation is worth 2.5 marks** - Explain clearly how each pattern is used
- **Team info is mandatory** - Submission will be rejected without it
- **All scripts must be agentic** - They should use AI agents, not just manual code
- **Generated code must run** - Test it before submitting

