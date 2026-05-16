from langchain_openai import ChatOpenAI
from schemas import AgentState
from dotenv import load_dotenv

load_dotenv()

# We can raise the temperature slightly here to find creative gaps and non-obvious vulnerabilities
llm = ChatOpenAI(model="gpt-4o", temperature=0.4)

def strategy_critic(state: AgentState):
    print(f"--- SPOKE: INTERNAL AUDIT & CRITIQUE (Iteration {state.get('iteration_count', 0) + 1}) ---")
    
    report = state["executive_report"]
    
    prompt = f"""
    You are a Senior Quality Auditor and Equity Partner at a top-tier management consultancy. 
    You are auditing a Go-To-Market Executive Report generated for a product based on the {state['selected_strategist']} framework.
    
    --- REPORT TO AUDIT ---
    PROBLEM SYNTHESIS: {report['analysis']['problem_understanding']}
    FRAMEWORK APPLICATION: {report['analysis']['framework_application']}
    TARGET MARKET: {report['target_market']}
    STRATEGIC INITIATIVES: {report['strategic_shortlist']}
    
    --- ORIGINAL CONTEXT ---
    PRODUCT DESCRIPTION: {state['product_description']}
    MARKET RESEARCH: {state['market_research']}
    FRAMEWORK CONTEXT: {state['strategist_context']}
    
    --- CRITIQUE MANDATE ---
    Examine the report with absolute skepticism. Flag the following structural flaws:
    1. Where is the strategy relying on basic SaaS definitions instead of hyper-specific industry operations?
    2. Are the execution steps too brief? Do they lack tactical granularity?
    3. Identify at least 2 non-obvious macro risks or regulatory bottlenecks that the strategy completely ignored.
    4. Pinpoint any hidden platitudes or generic phrasing that sneaked past the filters.
    
    Provide a concise, brutal list of actionable directives for rewriting and deepening this report.
    """
    
    response = llm.invoke(prompt)
    
    # Increment our iteration counter
    current_iterations = state.get("iteration_count", 0) + 1
    
    return {
        "critique_notes": response.content,
        "iteration_count": current_iterations
    }