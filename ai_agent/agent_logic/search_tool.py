#import modules
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
from tavily import TavilyClient

load_dotenv()

#Tavily API setup
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY environment variable not set")

tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

# create a function to search the web using Tavily API
def search_web(topic: str) -> str:
    """
    Yeh function ek topic lega, pichle 6 mahine ki date calculate karega,
    aur Tavily se data fetch karke ek single context string return karega.
    """
    try:
        # Date calculation
        today = datetime.now()
        six_months_ago = today - timedelta(days=180)

        formatted_today = today.strftime('%Y-%m-%d')# Tavily API ke liye date format
        formatted_date = six_months_ago.strftime("%Y-%m-%d")

        print(f"Researching from {formatted_date} to {formatted_today}...\n")

        # Dynamic query construction for search 
        dynamic_query = f"{topic} latest news developments from {formatted_date} to {formatted_today}"

        # API Call
        response = tavily_client.search(query=dynamic_query, search_depth="advanced", max_results=5)
        
        results = response.get("results", [])
        context_parts = []

        # Loop sirf array ko bharne ke liye hai
        for item in results:
             source_info = f"SOURCE: {item['url']}\nCONTENT: {item['content']}\n"
             context_parts.append(source_info)

        # Loop ke bahar, sabko ek baar mein jod do
        final_context = "\n---\n".join(context_parts)
        
        return final_context # Data bahar bheja

    except Exception as e:
        print(f"Error occurred during search: {e}")
        return "Could not find reliable data at the moment."

# --- TEST DRIVE WALA BLOCK ---
if __name__ == "__main__":
    test_result = search_web("Generative AI latest models")
    print(test_result)