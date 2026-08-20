import streamlit as st
import pandas as pd
import plotly.express as px
from modules.data_engine import extract_feature_schema
from config import apply_plotly_theme, PLOTLY_CONFIG

def render_overview_tab(df):
    st.markdown("<div style='font-size: 1.15rem; font-weight: 700; margin-bottom: 12px;'>🔍 Dataset Explorer & Feature Schema</div>", unsafe_allow_html=True)
    
    schema_df = extract_feature_schema(df)
    
    col_left, col_right = st.columns([1, 2])
    with col_left:
        st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>Feature Type Breakdown</div>", unsafe_allow_html=True)
        type_counts = schema_df["Detected Type"].value_counts().reset_index()
        type_counts.columns = ["Type", "Count"]
        pie_fig = px.pie(
            type_counts,
            names="Type",
            values="Count",
            hole=0.55,
            color="Type",
            color_discrete_map={"Numeric": "#06b6d4", "Categorical": "#a855f7", "Datetime": "#10b981"}
        )
        pie_fig = apply_plotly_theme(pie_fig)
        pie_fig.update_layout(height=260, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(pie_fig, config=PLOTLY_CONFIG)
    
    with col_right:
        st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>Column Metadata Table</div>", unsafe_allow_html=True)
        st.dataframe(schema_df, height=260)
    
    st.markdown("<div style='font-size: 1.05rem; font-weight: 700; margin: 18px 0 8px 0;'>📄 Interactive Data Table (First 100 Records)</div>", unsafe_allow_html=True)
    st.dataframe(df.head(100), height=350)
