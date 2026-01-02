import asyncio
from autogenstudio.teammanager import TeamManager

async def main():
    tm = TeamManager()
    
    # Java code to analyze, convert, and execute
    java_code = """class Main { 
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
}"""
    
    task = f"Analyze, convert, and execute this Java code:\n\n{java_code}\n\nStudent: Max Heitzman"
    
    result_stream = tm.run_stream(
        task=task, 
        team_config="quiz7_team_config.json"
    )
    
    print("\n" + "="*80)
    print("QUIZ 7 - Java Code Workflow Execution")
    print("Student: Max Heitzman")
    print("="*80 + "\n")
    
    async for item in result_stream:
        print(item)
    
    print("\n" + "="*80)
    print("Execution Complete")
    print("="*80 + "\n")

if __name__ == "__main__":
    asyncio.run(main())

