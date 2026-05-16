from langgraph.graph import StateGraph, START, END
from schemas import AgentState
from supervisor import supervisor_node
from spoke_retriever import framework_retriever
from spoke_researcher import market_researcher
from spoke_strategist import master_strategist
from dotenv import load_dotenv

load_dotenv()

def route_from_hub(state: AgentState):
    """Reads the supervisor's decision from the routing history to direct flow."""
    return state["routing_history"][-1]

def build_workflow():
    workflow = StateGraph(AgentState)

    # 1. Add Nodes
    workflow.add_node("hub", supervisor_node)
    workflow.add_node("retriever", framework_retriever)
    workflow.add_node("researcher", market_researcher)
    workflow.add_node("strategist", master_strategist)

    # 2. Start ALWAYS goes to the Hub
    workflow.add_edge(START, "hub")
    
    # 3. Hub routes to the Spokes dynamically based on the state
    workflow.add_conditional_edges(
        "hub",
        route_from_hub,
        {
            "retriever": "retriever",
            "researcher": "researcher",
            "strategist": "strategist",
            "FINISH": END
        }
    )
    
    # 4. Spokes ALWAYS return to the Hub to await the next decision
    workflow.add_edge("retriever", "hub")
    workflow.add_edge("researcher", "hub")
    workflow.add_edge("strategist", "hub")

    return workflow.compile()