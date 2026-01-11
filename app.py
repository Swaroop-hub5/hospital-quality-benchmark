import streamlit as st
import pandas as pd
from modules.data_generator import generate_hospital_data
from modules.ranking_engine import StatistaRanker

# Page Configuration
st.set_page_config(page_title="Healthcare Benchmark Demo", layout="wide")

# Title & Context
st.title("🏥 Global Hospital Quality Benchmark 2025")
st.markdown("""
**Prototype for Statista Healthcare:**
This tool demonstrates a **Dynamic Composite Scoring Algorithm**. 
It normalizes inverse-correlated metrics (e.g., Wait Times vs. Satisfaction) 
to generate a unified **'Quality Index'**.
""")

# Sidebar: Client Controls
st.sidebar.header("⚙️ Methodology Configuration")
st.sidebar.write("Adjust weights to change ranking criteria:")

w_sat = st.sidebar.slider("Weight: Patient Satisfaction", 0.0, 1.0, 0.5)
w_readmit = st.sidebar.slider("Weight: Readmission Rate", 0.0, 1.0, 0.3)
w_wait = st.sidebar.slider("Weight: ER Wait Time", 0.0, 1.0, 0.2)

# Ensure weights sum to 1 (Optional validation)
total_weight = w_sat + w_readmit + w_wait
if total_weight > 0:
    w_sat /= total_weight
    w_readmit /= total_weight
    w_wait /= total_weight

st.sidebar.info(f"Normalized Weights Applied:\n\nSat: {w_sat:.2f} | Readmit: {w_readmit:.2f} | Wait: {w_wait:.2f}")

# Main Execution
try:
    # 1. Load Data
    raw_df = generate_hospital_data(n_hospitals=100)
    
    # 2. Run Ranking Engine
    ranker = StatistaRanker(raw_df)
    ranked_df = ranker.calculate_rankings(w_wait, w_sat, w_readmit)
    
    # 3. Top Level KPIs
    col1, col2, col3 = st.columns(3)
    top_hospital = ranked_df.iloc[0]
    
    col1.metric("Top Ranked Facility", top_hospital['Hospital_ID'])
    col2.metric("Top Facility Score", top_hospital['Global_Quality_Index'])
    col3.metric("Top Facility Region", top_hospital['Region'])
    
    # 4. Visualization & Table
    st.subheader("🏆 Top 10 Hospitals Ranking")
    st.dataframe(ranked_df.head(10).style.background_gradient(subset=['Global_Quality_Index'], cmap="Greens"))
    
    st.subheader("📊 Score Distribution by Region")
    st.bar_chart(ranked_df.groupby('Region')['Global_Quality_Index'].mean())
    
except Exception as e:
    st.error(f"An error occurred in the pipeline: {e}")