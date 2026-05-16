from langchain_openai import ChatOpenAI
from schemas import AgentState, RouterConfig
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def supervisor_node(state: AgentState):
    print(f"\n[HUB] Evaluating State...")
    structured_llm = llm.with_structured_output(RouterConfig)
    
    # Check what we already have in the state
    has_context = bool(state.get("strategist_context"))
    has_research = bool(state.get("market_research"))
    
    # 🐛 THE FIX: We now check for the new executive_report key
    has_report = bool(state.get("executive_report"))
    
    prompt = f"""
    You are the GTM Agent Supervisor. Route the workflow to the next required specialist.
    Current Status:
    - Framework Context Loaded: {has_context}
    - Market Research Done: {has_research}
    - Executive Report Generated: {has_report}
    
    Rules:
    1. If Context is False -> output 'retriever'
    2. If Research is False -> output 'researcher'
    3. If Context AND Research are True, but Report is False -> output 'strategist'
    4. If Report is True -> output 'FINISH'
    """
    
    decision = structured_llm.invoke(prompt)
    print(f"[HUB] Routing to -> {decision.next_node.upper()}")
    
    # Update the routing history so main.py knows where to direct traffic
    history = state.get("routing_history", [])
    history.append(decision.next_node)
    
    return {"routing_history": history}