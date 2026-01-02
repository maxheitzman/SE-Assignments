from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search

def get_stock_price(ticker: str) -> dict:
    """
    Retrieves the current stock price for a given ticker symbol.
    
    Args:
        ticker (str): The stock ticker symbol (e.g., "AAPL", "GOOGL", "MSFT")
    
    Returns:
        dict: The stock price information
    """
    try:
        ticker = ticker.upper().strip()
        
        # Search for current stock price
        search_query = f"{ticker} stock price today current"
        search_results = google_search(search_query)
        
        return {
            "status": "success",
            "ticker": ticker,
            "search_results": search_results,
            "message": f"Retrieved current stock information for {ticker}"
        }
    except Exception as e:
        return {
            "status": "error",
            "ticker": ticker,
            "error_message": f"Failed to retrieve stock price for {ticker}: {str(e)}"
        }

# Create the stock price agent
stock_agent = Agent(
    name="StockPriceAgent",
    model="gemini-2.5-flash",
    description="Agent that retrieves current stock prices for given ticker symbols",
    instruction=(
        "You are a helpful stock price agent that retrieves current stock prices."
        " When a user provides a stock ticker symbol, use the `get_stock_price` tool to search for the current price."
        " Always extract the ticker symbol from the user's request and search for the most recent stock price information."
        " Provide clear, helpful responses with the current stock price data."
    ),
    tools=[get_stock_price],
)

# Create InMemoryRunner instance
user_id = "user_123"
session_id = "stock_session_001"
runner = InMemoryRunner(stock_agent)

def run_stock_query(ticker: str) -> str:
    """
    Run a stock price query using the InMemoryRunner.
    
    Args:
        ticker (str): Stock ticker symbol to look up
    
    Returns:
        str: Agent response
    """
    user_prompt = f"What is the current stock price for {ticker}?"
    response_generator = runner.run(
        user_id=user_id,
        session_id=session_id,
        new_message=user_prompt
    )
    
    # Extract the final response from the generator
    final_response = ""
    for response in response_generator:
        if hasattr(response, 'text'):
            final_response = response.text
        elif hasattr(response, 'content'):
            final_response = response.content
    
    return final_response

if __name__ == "__main__":
    # Example usage
    print("Stock Price Agent created successfully!")
    print("Agent is ready to use!")
    
    print("\nTo run the web interface, use: adk web")
    print("Then open the URL shown in your browser.")
    print("\nExample queries you can ask:")
    print("- What is the current stock price for AAPL?")
    print("- Get me the stock price for GOOGL")
    print("- What's TSLA trading at today?")
