import streamlit as st
import pandas as pd
import plotly.express as px
import datetime
import os
from engine import ARCH_LOGIC, identify_bottleneck

# Separate explanations:
# This is the final, integrated arch.py script.
# It handles the UI, the radar chart visualization, and uses engine.py for logic.
# It includes a data persistence layer to log all diagnostic runs for future analysis.

def save_data(scores_dict):
    # Appends the diagnostic run to a local CSV file for data science tracking
    file_name = "arch_diagnostic_log.csv"
    data_to_log = scores_dict.copy()
    data_to_log['timestamp'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    df = pd.DataFrame([data_to_log])
    
    if not os.path.isfile(file_name):
        df.to_csv(file_name, index=False)
    else:
        df.to_csv(file_name, mode='a', header=False, index=False)

def main():
    st.set_page_config(page_title="ARCH Framework Diagnostic", layout="wide")
    
    st.title("ARCH Systemic L&D Framework")
    st.markdown("### Organizational Capability Design System")

    # Sidebar: Input Scorecard
    with st.sidebar:
        st.header("1. System Scorecard")
        st.write("Rate each layer from 1 (Fragile) to 5 (Antifragile)")
        
        l1 = st.slider("L1: Strategic Alignment", 1, 5, 3)
        l2 = st.slider("L2: Governance & Ops", 1, 5, 3)
        l3 = st.slider("L3: Capability Architecture", 1, 5, 3)
        l4 = st.slider("L4: Experience & Performance", 1, 5, 3)
        l5 = st.slider("L5: Platform & AI Enablement", 1, 5, 3)
        
        scores = {
            "Alignment": l1, 
            "Governance": l2, 
            "Architecture": l3, 
            "Experience": l4, 
            "Enablement": l5
        }

        if st.button("Run Diagnostic & Log Results"):
            save_data(scores)
            st.success("Results logged to arch_diagnostic_log.csv")

    # Core Logic: Identify the Constraint using engine.py
    constraint_layer = identify_bottleneck(scores)
    plan = ARCH_LOGIC[constraint_layer]

    # UI Layout: Visualization and Analysis
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Systemic Health Map")
        # Creating DataFrame for Plotly
        plot_df = pd.DataFrame(list(scores.items()), columns=['Layer', 'Score'])
        
        fig = px.line_polar(
            plot_df, 
            r='Score', 
            theta='Layer', 
            line_close=True,
            range_r=[0, 5], 
            color_discrete_sequence=['#7F00FF']
        )
        fig.update_traces(fill='toself')
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Diagnostic Results")
        st.error(f"PRIMARY CONSTRAINT: {plan['title'].upper()}")
        
        st.markdown(f"**The Symptom:** {plan['symptom']}")
        st.markdown(f"**The Systemic Fix:** {plan['fix']}")
        
        st.info(f"**Grit Advice:** {plan['grit']}")

    st.divider()

    # The 4 Lenses: Guidance for intervention
    st.subheader("2. The Sequential Lens Check (The Decision Logic)")
    l_col1, l_col2, l_col3, l_col4 = st.columns(4)
    
    with l_col1:
        st.markdown("#### Outcome Lens")
        st.caption("Define the business metric before the learning.")
    with l_col2:
        st.markdown("#### Constraint Lens")
        st.caption("Verify if the bottleneck is actually a skill.")
    with l_col3:
        st.markdown("#### Leverage Lens")
        st.caption("Find the smallest move for the largest win.")
    with l_col4:
        st.markdown("#### Amplification Lens")
        st.caption("Clean the system before adding AI.")

if __name__ == "__main__":
    main()