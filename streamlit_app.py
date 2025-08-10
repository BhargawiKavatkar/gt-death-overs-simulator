import streamlit as st
import pandas as pd
from src import metrics, simulate, summary

# Load data (cached for performance)
@st.cache_data
def load_data():
    df = pd.read_csv("data/processed/gt_death_overs.csv")
    return df

df = load_data()

st.title("GT Death Overs Tactical Simulator")

# List of unique bowlers for selection
all_bowlers = metrics.get_bowlers_list(df)

st.sidebar.header("Select exactly 4 bowlers for overs 17 to 20")
selected_bowlers = st.sidebar.multiselect(
    "Choose four bowlers",
    options=all_bowlers,
    default=all_bowlers[:4]
)

# Enforce 4 bowlers exactly
if len(selected_bowlers) != 4:
    st.sidebar.warning("Please select exactly 4 bowlers to simulate.")
    st.stop()

if st.button("Run Simulation"):
    # Run the simulation
    projected_runs, projected_wickets = simulate.simulate_scenario(df, selected_bowlers)
    
    st.subheader("Simulation Results")
    st.write(f"Projected Runs Conceded: **{projected_runs:.2f}**")
    st.write(f"Projected Wickets Taken: **{projected_wickets:.2f}**")
    
    # Optional baseline runs to compare (can update later)
    baseline_runs = 24.0  # example placeholder
    
    # Generate summary text
    summary_text = summary.generate_summary(selected_bowlers, projected_runs, baseline_runs)
    st.subheader("Executive Summary")
    st.write(summary_text)
    
    # Display expected runs per bowler bar chart
    expected_runs_list = []
    for bowler in selected_bowlers:
        er = metrics.expected_runs_per_over(df, bowler)
        expected_runs_list.append(er if er else 0)

    st.subheader("Expected Runs per Over by Bowler")
    runs_df = pd.DataFrame({
        'Bowler': selected_bowlers,
        'Expected Runs per Over': expected_runs_list
    })
    st.bar_chart(runs_df.set_index('Bowler'))
