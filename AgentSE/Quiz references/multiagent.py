import asyncio
import os
from dotenv import load_dotenv
from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# Load environment variables
load_dotenv()

if not os.getenv('GOOGLE_API_KEY'):
    print("Error: GOOGLE_API_KEY not found!")
    exit(1)

print("API key loaded successfully")

# --- Define two agents so ADK yields two separate Events ---

planning_agent = LlmAgent(
    name="Planner",
    model="gemini-2.0-flash",
    instruction=(
        "You are a planning helper. For the user's question, output ONLY a brief plan "
        "starting with '[PLANNING]'. 2–4 bullets max. "
        "Do NOT include any final answer content."
    ),
    description="Emits a short [PLANNING] plan only"
)

answer_agent = LlmAgent(
    name="Responder",
    model="gemini-2.0-flash",
    instruction=(
        "Answer the user's last question clearly and completely. "
        "Do NOT include any '[PLANNING]' text. Provide the final answer only."
    ),
    description="Emits the final answer only"
)

# Chain them to force two events on each turn
root_agent = SequentialAgent(
    name="StreamingBot",
    sub_agents=[planning_agent, answer_agent],
    description="Plan first, then answer"
)

def analyze_event_content(event, event_number):
    print(f"--- Received Event #{event_number} ---")
    print(f"  ID: {event.id}")
    print(f"  Timestamp: {event.timestamp}")
    print(f"  Author: {event.author}")

    if event.content and event.content.parts:
        for part in event.content.parts:
            if part.text:
                text_content = part.text.strip()
                print(f"  Content Type: Text")
                # classify
                if text_content.startswith("[PLANNING]"):
                    print("  Response Type: Planning Phase")
                else:
                    print("  Response Type: Main Response")
                display_text = text_content[:80] + "..." if len(text_content) > 80 else text_content
                print(f"  Content Text: '{display_text}'")
                print(f"  Full Length: {len(text_content)} chars")

    print("  Status: FINAL RESPONSE" if event.is_final_response() else "  Status: Processing")
    print()

async def ask_streaming_question(runner, question, question_number):
    print(f"\nQUESTION #{question_number}: {question}")
    print("Monitoring event stream for 2-step response...\n")

    user_message = types.Content(role='user', parts=[types.Part(text=question)])

    event_count = 0
    planning_events = 0
    response_events = 0

    async for event in runner.run_async(
        user_id="student",
        session_id="streaming_session",
        new_message=user_message
    ):
        event_count += 1
        if event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    if part.text.strip().startswith("[PLANNING]"):
                        planning_events += 1
                    else:
                        response_events += 1

        analyze_event_content(event, event_count)
        await asyncio.sleep(0.1)

    print("SUMMARY:")
    print(f"  Total events: {event_count}")
    print(f"  Planning events: {planning_events}")
    print(f"  Response events: {response_events}")
    print(f"  Two-step process: {planning_events >= 1 and response_events >= 1}")
    print("-" * 60)

async def main():
    try:
        print("SIMPLE 2-EVENT DEMONSTRATION")
        print("Shows planning phase followed by main response")
        print("=" * 60)

        # Session + runner
        session_service = InMemorySessionService()
        await session_service.create_session(app_name="streaming_demo", user_id="student", session_id="streaming_session")
        print("Session created: streaming_session")

        runner = Runner(agent=root_agent, app_name="streaming_demo", session_service=session_service)
        print("Runner initialized with StreamingBot\n")

        questions = [
            "What is Python programming language?",
            "Why is teamwork important?"
        ]

        for i, q in enumerate(questions, 1):
            await ask_streaming_question(runner, q, i)
            if i < len(questions):
                print("Pausing before next question...\n")
                await asyncio.sleep(1)

        print("DEMO COMPLETED!")
        print("\nKEY LEARNING POINTS:")
        print("• Two distinct ADK Events come from two agent runs in one turn.")
        print("• Planning and answer are cleanly separated.")
        print("• Your UI counters now reflect a true two-step workflow.")

    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())

