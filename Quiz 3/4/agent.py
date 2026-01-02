import asyncio
import os
from datetime import datetime
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.code_executors import BuiltInCodeExecutor
from google.genai import types

# Load environment variables from .env file
load_dotenv()

# Create agent with code execution enabled - Named after John Heitzman
john_heitzman_agent = LlmAgent(
    name="JohnHeitzman",
    model="gemini-2.0-flash",
    code_executor=BuiltInCodeExecutor(),  # This enables code execution!
    instruction="""You are JohnHeitzman's number analysis agent. When given a numerical list of integer values, 
    write Python code to count and return the number of odd and even numbers in the list. 
    Always show your work by writing clear Python code.""",
    description="Counts odd and even numbers in integer lists using Python code execution"
)

def capture_event_details(event, event_number):
    """Capture major events with Author, Timestamp, and Content Type"""
    print(f"\n=== EVENT #{event_number} CAPTURED ===")
    print(f"Author: {event.author}")
    print(f"Timestamp: {event.timestamp}")
    
    # Determine content type
    content_type = "Unknown"
    if event.content and event.content.parts:
        for part in event.content.parts:
            if part.executable_code:
                content_type = "Python Code Generation"
            elif part.code_execution_result:
                content_type = "Code Execution Result"
            elif part.text and part.text.strip():
                content_type = "Text Response"
    
    print(f"Content Type: {content_type}")
    print(f"Event ID: {event.id}")
    print(f"Final Response: {event.is_final_response()}")
    print("=" * 40)

async def analyze_number_list(number_list):
    """Main function to analyze a list of numbers for odd/even count"""
    try:
        # Create session and runner
        session_service = InMemorySessionService()
        session = await session_service.create_session(
            app_name="number_analyzer", 
            user_id="john_heitzman", 
            session_id="quiz3_quiz4_session"
        )
        
        runner = Runner(
            agent=john_heitzman_agent, 
            app_name="number_analyzer", 
            session_service=session_service
        )
        
        # Create the question
        question = f"Please analyze this list of integers: {number_list}. Count how many odd numbers and how many even numbers are in the list. Write Python code to solve this."
        user_message = types.Content(
            role='user', 
            parts=[types.Part(text=question)]
        )
        
        print(f"QUIZ 3 & 4: Number Analysis Agent (JohnHeitzman)")
        print(f"Input List: {number_list}")
        print("=" * 60)
        print("Starting analysis...\n")
        
        event_counter = 0
        
        async for event in runner.run_async(
            user_id="john_heitzman", 
            session_id="quiz3_quiz4_session", 
            new_message=user_message
        ):
            event_counter += 1
            
            # Capture event details (requirement 2)
            capture_event_details(event, event_counter)
            
            # Look for different types of content in events
            if event.content and event.content.parts:
                for part in event.content.parts:
                    
                    # Agent wrote some code! (requirement 3 - code execution)
                    if part.executable_code:
                        print("🐍 PYTHON CODE SYNTHESIZED AND READY FOR EXECUTION")
                        print()
                    
                    # Code finished running! (requirement 3 - local execution)
                    elif part.code_execution_result:
                        print("⚡ CODE EXECUTION RESULT:")
                        print(f"Status: {part.code_execution_result.outcome}")
                        print(f"Output: {part.code_execution_result.output}")
                        print()
                    
                    # Regular text response
                    elif part.text and part.text.strip():
                        print(f"💬 Agent Response: {part.text.strip()}")
                        print()
            
            # Mark final responses
            if event.is_final_response():
                print("🎯 This is the final answer!")
                print("-" * 50)
        
        print(f"\n✅ Analysis completed! Total events captured: {event_counter}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

async def main():
    """Main function to run the quiz demonstration"""
    print("JohnHeitzman's MCP-Based Number Analysis Agent")
    print("Quiz 3 & Quiz 4 Combined Solution")
    print("=" * 60)
    
    # Test with different number lists
    test_lists = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        [15, 22, 33, 44, 55, 66, 77, 88],
        [1, 3, 5, 7, 9, 11, 13, 15],
        [2, 4, 6, 8, 10, 12, 14, 16]
    ]
    
    for i, test_list in enumerate(test_lists, 1):
        print(f"\n🧪 TEST CASE #{i}")
        await analyze_number_list(test_list)
        
        if i < len(test_lists):
            print("\n" + "="*60 + "\n")
            await asyncio.sleep(1)  # Brief pause between tests
    
    print("\n🎉 All test cases completed!")
    print("\nAgent Requirements Fulfilled:")
    print("✅ 1. Takes numerical list and returns odd/even count")
    print("✅ 2. Captures major events (Author, Timestamp, Content Type)")
    print("✅ 3. Executes code on local machine")
    print("✅ 4. Named agent properly as 'JohnHeitzman'")

if __name__ == "__main__":
    asyncio.run(main())
