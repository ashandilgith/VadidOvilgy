from langchain_community.tools import DuckDuckGoSearchRun
from langchain_openai import ChatOpenAI
from schemas import AgentState
from dotenv import load_dotenv

# Load env variables BEFORE initializing the LLM or Search tools
load_dotenv()

search = DuckDuckGoSearchRun()
llm = ChatOpenAI(model="gpt-4o", temperature=0.2)

def market_researcher(state: AgentState):
    print("--- SPOKE: MARKET RESEARCH ---")
    query = f"Market spend, buyer habits, competitors for {state['product_description']}"
    
    raw_data = search.invoke(query)
    
    prompt = f"Summarize this market data for a GTM strategy: {raw_data}"
    summary = llm.invoke(prompt).content
    
    return {"market_research": summary}