import asyncio
import os
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.code_executors import BuiltInCodeExecutor
from google.genai import types

# Load environment variables from .env file
load_dotenv()

# Create agent with code execution enabled
math_agent = LlmAgent(
    name="MathBot",
    model="gemini-2.0-flash",
    code_executor=BuiltInCodeExecutor(),  # This enables code execution!
    instruction="You are a math helper. When asked to calculate something, write Python code to solve it.",
    description="Solves math problems using Python code"
)

async def main():
    try:
        # Create session and runner
        session_service = InMemorySessionService()
        session = await session_service.create_session(
            app_name="code_demo", 
            user_id="student", 
            session_id="math001"
        )
        
        runner = Runner(
            agent=math_agent, 
            app_name="code_demo", 
            session_service=session_service
        )
        
        # Ask a simple math question
        question = "What is 15 * 23 + 67?"
        user_message = types.Content(
            role='user', 
            parts=[types.Part(text=question)]
        )
        
        print(f"Question: {question}")
        print("=" * 50)
        print("Starting conversation...\n")
        
        async for event in runner.run_async(
            user_id="student", 
            session_id="math001", 
            new_message=user_message
        ):
            print(f"Event from: {event.author}")
            
            # Look for different types of content in events
            if event.content and event.content.parts:
                for part in event.content.parts:
                    
                    # Agent wrote some code!
                    if part.executable_code:
                        print("Agent wrote Python code:")
                        print(f"```python\n{part.executable_code.code}\n```")
                    
                    # Code finished running!
                    elif part.code_execution_result:
                        print("Code execution result:")
                        print(f"Status: {part.code_execution_result.outcome}")
                        print(f"Output: {part.code_execution_result.output}")
                    
                    # Regular text response
                    elif part.text and part.text.strip():
                        print(f"Agent says: {part.text.strip()}")
            
            # Mark final responses
            if event.is_final_response():
                print("This is the final answer!")
            
            print("-" * 30)
        
        print("Demo completed!")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
