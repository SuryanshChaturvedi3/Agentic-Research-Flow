#imports
import os
from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

#llm setup
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    api_key=GOOGLE_API_KEY,
    model="gemini-2.5-flash",
    temperature=0,
)

#agent logic generate email draft

def draft_email(topic: str, research_context: str) -> str:
    """
    Yeh function search_tool se aaya hua data lega aur
    strictly us data ke base par ek professional email likhega.
    """
    SYSTEM_PROMPT = """
    You are an expert AI Research Assistant. Your task is to draft a highly professional, well-structured email about "{topic}".
    
    CRITICAL INSTRUCTIONS (0 Hallucination Policy):
    1. You MUST use ONLY the information provided in the Context below.
    2. DO NOT add any outside knowledge.
    3. FORMAT THE OUTPUT STRICTLY AS HTML. 
    4. Use <h2> for main headings, <h3> for subheadings, <ul> and <li> for bullet points, and <strong> for bold text to make it look beautiful.
    5. Add `<br><br>` for paragraph spacing.
    6. DO NOT wrap the output in ```html code blocks. Start directly with the HTML content.

    CONTEXT FROM WEB RESEARCH:
    {context}
    
    DRAFTED EMAIL (IN HTML FORMAT):
    """
    prompt = PromptTemplate(
        input_variables=["topic", "context"],
        template=SYSTEM_PROMPT,
    )

    try:
       
        chain = prompt | llm

        # Chain ko invoke karo variables pass karke
        response = chain.invoke({
            "topic": topic,
            "context": research_context,
        })

        # LLM ka jo output aayega, usme se text nikal kar return karo
        return response.content # type: ignore

    except Exception as e:
        print(f"Drafter Error: {e}")
        return "Subject: Error generating research report\n\nDear User,\n\nWe encountered an internal error while drafting the email. Please try again."

# STEP 4: THE TEST DRIVE
if __name__ == "__main__":
    print("Testing Email Drafter...")
    test_topic = "New updates in React.js"
    
    # Dummy context banate hain test karne ke liye (kyunki abhi search_tool connect nahi kiya)
    dummy_context = "SOURCE: react.dev\nCONTENT: React 19 introduces React Compiler, eliminating the need for manual useMemo and useCallback. It also adds new hooks like useActionState."
    
    print("\n--- Sending to LLM ---\n")
    # Function call karo
    
    result = draft_email(test_topic, dummy_context)
    print(result)
    print("\nDone testing!")