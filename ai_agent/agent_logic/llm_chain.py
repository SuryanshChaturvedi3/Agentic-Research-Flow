from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from agent_logic.search_tool import search_web
from agent_logic.drafter import draft_email

class AgentState(TypedDict):
    """
    Yeh humara dibba hai jo pure process mein travel karega.
    Jo bhi data nodes return karenge, wo isme update ho jayega.
    """
    topic: str
    research_data: str
    final_email: str


def node_researcher(state: AgentState):
    """
    Yeh node State se topic lega, web search karega, 
    aur result ko state ke 'research_data' mein save karega.
    """
    print("--- [NODE] RESEARCHER RUNNING ---")
    current_topic = state["topic"]
    
    data_found = search_web(current_topic)
    
    return {"research_data": data_found}

def node_drafter(state: AgentState):
    """
    Yeh node State se topic aur research data lega,
    aur final email draft karke state mein save karega.
    """
    print("--- [NODE] DRAFTER RUNNING ---")
    current_topic = state["topic"]
    data = state["research_data"]
    
    email = draft_email(topic=current_topic, research_context=data)
    
    return {"final_email": email}


def build_agent_graph():
    """
    Yahan hum graph ka blueprint banayenge.
    """
    workflow = StateGraph(AgentState)
    
    workflow.add_node("researcher", node_researcher)
    workflow.add_node("email_writer", node_drafter)
    
    
    workflow.add_edge(START, "researcher")
    workflow.add_edge("researcher", "email_writer")
    workflow.add_edge("email_writer", END)
    
   
    app = workflow.compile()
    return app


if __name__ == "__main__":
    print("Testing LangGraph Agent...")
    
   
    agent_app = build_agent_graph()
    
    test_input: AgentState = {
        "topic": "Impact of Generative AI on jobs in 2026",
        "research_data": "",
        "final_email": "",
    }
    
    print("\nStarting the workflow...\n")
    final_state = agent_app.invoke(test_input)
    
    print("\n================ FINAL OUTPUT ================\n")
    print(final_state["final_email"])
    print("\n==============================================\n")