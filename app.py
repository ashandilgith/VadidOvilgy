import streamlit as st
from main import build_workflow

st.set_page_config(page_title="Agentic GTM Strategist", layout="wide")

st.title("Vadid Ovilgy - Agentic GTM Strategist")

with st.sidebar:
    st.header("1. Strategy Settings")
    frameworks = ["consultant_a", "consultant_b", "consultant_c", "consultant_d"] 
    selected_framework = st.selectbox("Select Strategist Framework", frameworks)

st.header("2. Product Definition")
product_input = st.text_area("Describe your product:", height=150)

if st.button("Generate GTM Strategy", type="primary"):
    if not product_input:
        st.warning("Please provide a product description.")
    else:
        app = build_workflow()
        
        initial_input = {
            "selected_strategist": selected_framework,
            "product_description": product_input,
            "routing_history": []
        }
        
        with st.status("Hub is coordinating the agents...", expanded=True) as status:
            final_state = app.invoke(initial_input)
            status.update(label="Strategy Finalized!", state="complete", expanded=False)

        # --- THE FIX: Rendering the new Executive Report ---
        report = final_state.get("executive_report", {})
        
        if not report:
            st.error("Failed to generate the executive report.")
        else:
            # Section 1: Framework Analysis
            st.header("Executive Summary")
            st.info(f"**Problem Synthesis:**\n\n{report['analysis']['problem_understanding']}")
            st.success(f"**Framework Application:**\n\n{report['analysis']['framework_application']}")
            
            st.divider()
            
            # Section 2: Market Targeting
            st.header("Market Positioning")
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Primary Target")
                st.write(f"**Segment:** {report['target_market']['primary_segment']}")
                st.write(f"**Persona:** {report['target_market']['buyer_persona']}")
                st.write(f"**Core Pain Point:** {report['target_market']['pain_point']}")
                
            with col2:
                st.subheader("Anti-Target (Avoid)")
                st.write(f"**Segment:** {report['areas_to_avoid']['segment_to_avoid']}")
                st.write(f"**Reason:** {report['areas_to_avoid']['reason_to_avoid']}")

            st.divider()
            
            # Section 3: Tactical Execution
            st.header("Strategic Initiatives")
            for item in report.get("strategic_shortlist", []):
                with st.expander(f"📍 {item['tactic_name']}", expanded=True):
                    c1, c2 = st.columns([2, 1])
                    
                    with c1:
                        st.write("**Execution Steps:**")
                        for step in item['execution_steps']:
                            st.write(f"- {step}")
                            
                    with c2:
                        st.metric("Est. Budget", item['estimated_budget'])
                        st.warning(f"**Primary Risk:**\n\n{item['risk_factor']}")
                
        with st.expander("View Raw Market Research"):
            st.write(final_state.get("market_research", "No research generated."))