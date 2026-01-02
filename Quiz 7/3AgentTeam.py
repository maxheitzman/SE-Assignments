import asyncio
from autogenstudio.teammanager import TeamManager

async def main():
    tm = TeamManager()

    result_stream = tm.run_stream(
            task="Design a simple to-do list application where a user can add new tasks, view all tasks, and mark a task as complete.",
            team_config="design-code-execute.json"
    )

    #print("Task execution complete.")
    async for item in result_stream:
        print(item)
    print("Task execution complete.")

if __name__=="__main__":
    asyncio.run(main())
