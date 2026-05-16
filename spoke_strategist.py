from langchain_openai import ChatOpenAI
from schemas import AgentState, FinalExecutiveReport
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4o", temperature=0.2)

def master_strategist(state: AgentState):
    print("--- SPOKE: SYNTHESIS & REFINEMENT ENGINE ---")
    structured_llm = llm.with_structured_output(FinalExecutiveReport)
    
    critique_history = state.get("critique_notes", "No previous critique. This is the baseline draft.")
    previous_report = state.get("executive_report", "No previous draft available.")
    
    prompt = f"""
    You are a Senior Managing Director executing a definitive Go-To-Market framework based on the proprietary methodologies of {state['selected_strategist']}.
    
    PRODUCT CONCEPT: {state['product_description']}
    MACRO MARKET DATA: {state['market_research']}
    CONSULTING CONTEXT: {state['strategist_context']}
    
    --- ITERATIVE REFINEMENT PROTOCOL ---
    PREVIOUS DRAFT: {previous_report}
    INTERNAL AUDIT FEEDBACK: {critique_history}
    
    Your task is to rewrite, expand, and dramatically deepen the GTM Executive Report by directly addressing every single gap exposed in the 'INTERNAL AUDIT FEEDBACK'. 
    Inject concrete engineering, operational, or industry-specific steps into the initiatives. Explode the depth of your analysis.
    
    Generate the revised Final Executive Report.
    """
    
    result = structured_llm.invoke(prompt)
    return {"executive_report": result.model_dump()}