# Quiz 7 - Screenshot Instructions

## Step 1: Import the Team Configuration

1. Open AutoGen Studio at http://127.0.0.1:8081
2. Click "Team Builder" in the left sidebar
3. Click "+ New Team"
4. Toggle from "Visual Builder" to "View JSON"
5. Open the file `quiz7_team_config.json`
6. Copy ALL contents (Cmd+A, Cmd+C)
7. Paste into the JSON editor (Cmd+V)
8. Click Save button

## Step 2: Test in AutoGen Studio (SCREENSHOT 1)

**TAKE THIS SCREENSHOT:**
1. Click "Playground" in the left sidebar
2. Click "+ New Session"
3. Select "Java Code Workflow Team" from the dropdown
4. In the message box, paste this:

```
Analyze, convert, and execute this Java code:

class Main { 
public static void main(String[] args) {
    int n = 10, firstTerm = 0, secondTerm = 1;
    System.out.println("The XYZ Series till " + n + " terms:");
    for (int i = 1; i <= n; ++i) {
      System.out.print(firstTerm + ", ");
      int nextTerm = firstTerm + secondTerm;
      firstTerm = secondTerm;
      secondTerm = nextTerm;
    }
  }
}

Student: Max Heitzman
```

5. Click Send (right arrow button)
6. **WAIT for all 3 agents to complete their work:**
   - AnalyzerAgent should explain what the Java code does
   - ConvertorAgent should generate Python code
   - ExecuterAgent should execute the Python code
7. **TAKE SCREENSHOT when the workflow completes** - Make sure your name "Max Heitzman" is visible somewhere on the screen

## Step 3: Run via Python Script (SCREENSHOT 2)

**TAKE THIS SCREENSHOT:**
1. Open Terminal
2. Navigate to the Quiz 7 folder
3. Activate virtual environment: `source venv/bin/activate`
4. Run the script: `python quiz7_execute.py`
5. **TAKE SCREENSHOT of the terminal output** - Make sure your name "Max Heitzman" appears in the output

## Screenshot Requirements

- **Screenshot 1:** AutoGen Studio UI showing the completed workflow
- **Screenshot 2:** Terminal showing the Python script execution output
- **Both screenshots MUST have "Max Heitzman" visible**

## Submission Files

You need to submit:
1. Screenshot 1 (AutoGen Studio UI)
2. Screenshot 2 (Terminal output)
3. `quiz7_team_config.json` (JSON file)
4. `quiz7_execute.py` (Python file)

