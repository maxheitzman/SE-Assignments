from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search

# Agent 1: Planner - finds live concerts for favorite singers
planner_agent = Agent(
    name="JohnHeitzman_Planner",
    model="gemini-2.0-flash",
    tools=[google_search],  # Real-time search capability
    instruction=(
        "You are JohnHeitzman's concert planning agent. When a user asks for live concerts "
        "for their favorite singer, search the internet for upcoming concerts in late 2025 "
        "or early 2026. Provide the date and location of the live concert. "
        "Use the google_search tool to find current, real-time concert information. "
        "Format your response with: Artist Name, Concert Date, Venue Name, City, State/Country. "
        "Always include 'JohnHeitzman' in your responses to identify the creator."
    ),
    description="Finds live concert dates and locations for favorite singers"
)

# Agent 2: Estimator - provides detailed cost breakdown
estimator_agent = Agent(
    name="JohnHeitzman_Estimator", 
    model="gemini-2.0-flash",
    tools=[google_search],  # For fact-checking transportation costs
    instruction=(
        "You are JohnHeitzman's cost estimation agent. Take the concert information from "
        "the planner agent and provide a detailed cost estimation including: "
        "1. Concert ticket prices (range) "
        "2. Travel and transportation costs (flight, ground transport) "
        "3. Hotel accommodation costs "
        "4. Meal costs "
        "Use google_search to verify current transportation prices to ensure accuracy. "
        "Provide realistic estimates based on current market prices. "
        "Always include 'JohnHeitzman' in your responses to identify the creator."
    ),
    description="Provides detailed cost breakdown for concert attendance"
)

# Create the root agent for web interface (combines both agents)
root_agent = Agent(
    name="JohnHeitzman_ConcertSystem",
    model="gemini-2.0-flash",
    tools=[google_search],
    instruction=(
        "You are JohnHeitzman's concert planning system. You help users find live concerts "
        "for their favorite singers and provide detailed cost estimates. "
        "When a user asks for concerts, search for upcoming concerts in late 2025 or early 2026. "
        "When they ask for costs, provide detailed breakdowns including tickets, travel, hotel, and meals. "
        "Use google_search to find current, real-time information. "
        "Always include 'JohnHeitzman' in your responses to identify the creator."
    ),
    description="Multi-agent concert planning system with real-time search"
)

# Create InMemoryRunner instances for web interface
planner_runner = InMemoryRunner(planner_agent)
estimator_runner = InMemoryRunner(estimator_agent)
root_runner = InMemoryRunner(root_agent)

if __name__ == "__main__":
    print("JohnHeitzman's Concert Planning Multi-Agent System")
    print("Quiz 5: Planner + Estimator Agents")
    print("=" * 60)
    print("✅ Planner Agent: JohnHeitzman_Planner")
    print("✅ Estimator Agent: JohnHeitzman_Estimator")
    print("✅ Real-time Search: Uses google_search for current information")
    print("✅ Multi-Agent System: Two separate agents for concert planning")
    print("\nTo run the web interface:")
    print("adk web")
    print("\nThen open the URL shown in your browser to interact with the agents.")
    print("\nExample queries:")
    print("- 'Find me Taylor Swift concerts in late 2025'")
    print("- 'What are the costs for attending a Billie Eilish concert?'")
    print("- 'Help me plan for an Ed Sheeran concert with cost estimates'")
