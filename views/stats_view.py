import streamlit as st
import pandas as pd
from modules.data_engine import compute_summary_stats

def render_stats_tab(df):
    st.markdown("<div style='font-size: 1.15rem; font-weight: 700; margin-bottom: 12px;'>📊 Comprehensive Statistical Profiling</div>", unsafe_allow_html=True)
    
    num_stat_df = compute_summary_stats(df)
    
    if not num_stat_df.empty:
        st.markdown("<div style='font-size: 0.95rem; font-weight: 700; color: #38bdf8; margin-bottom: 8px;'>🔢 Numerical Features Statistics (with Skewness, Kurtosis & IQR)</div>", unsafe_allow_html=True)
        st.dataframe(num_stat_df)
    else:
        st.info("No numerical features detected in the dataset.")
