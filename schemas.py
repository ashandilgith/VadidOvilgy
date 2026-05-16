from typing import TypedDict, List
from pydantic import BaseModel, Field

# --- Foundational Models ---
class JTBD(BaseModel):
    main_job: str = Field(description="The core functional task the user wants to accomplish")
    emotional_job: str = Field(description="How the user wants to feel (e.g., secure, confident)")
    social_job: str = Field(description="How the user wants to be perceived by others")

class RouterConfig(BaseModel):
    next_node: str = Field(
        description="The next node to execute: 'retriever', 'researcher', 'strategist', or 'FINISH'"
    )

# --- Executive Report Models (McKinsey Rigor) ---
class TargetAudience(BaseModel):
    primary_segment: str = Field(description="The exact niche market to target first.")
    buyer_persona: str = Field(description="Who holds the budget and makes the decision.")
    pain_point: str = Field(description="The specific, acute problem this segment faces.")

class AntiTarget(BaseModel):
    segment_to_avoid: str = Field(description="A market segment that seems attractive but should be ignored.")
    reason_to_avoid: str = Field(description="Why this segment is a trap (e.g., long sales cycle, low budget).")

class FrameworkAnalysis(BaseModel):
    problem_understanding: str = Field(description="A deep, 2-3 sentence synthesis of the core business challenge.")
    framework_application: str = Field(description="Exactly how the selected consultant's specific framework solves this problem.")

class StrategyDetails(BaseModel):
    tactic_name: str = Field(description="A highly specific, actionable name for the strategy.")
    execution_steps: List[str] = Field(description="Step-by-step breakdown of how to execute this tactic.")
    estimated_budget: str = Field(description="Realistic budget range with justification.")
    risk_factor: str = Field(description="The primary operational or market risk for this specific tactic.")

class FinalExecutiveReport(BaseModel):
    analysis: FrameworkAnalysis
    target_market: TargetAudience
    areas_to_avoid: AntiTarget
    strategic_shortlist: List[StrategyDetails]


class AgentState(TypedDict):
    # Inputs
    selected_strategist: str       
    product_description: str
    
    # State accumulators for the Hub
    strategist_context: str        
    market_research: str
    
    # New Quality Loop tracking fields
    executive_report: dict
    critique_notes: str            # Stores the critique from the audit spoke
    iteration_count: int           # Tracks how many times it has looped
    
    # Loop tracker for routing
    routing_history: List[str]

