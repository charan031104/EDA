import streamlit as st
import pandas as pd
from config import CUSTOM_CSS
from views.overview_view import render_overview_tab
from views.stats_view import render_stats_tab
from views.visualizer_view import render_visualizer_tab
from views.ai_consultant_view import render_ai_consultant_tab

def main():
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    if "data_df" not in st.session_state:
        st.session_state["data_df"] = None
        st.session_state["data_title"] = ""
    if "ai_provider" not in st.session_state:
        st.session_state["ai_provider"] = "Google Gemini"
    
    df = st.session_state["data_df"]
    dataset_title = st.session_state["data_title"]
    
    with st.sidebar:
        st.markdown("""
        <div class="sidebar-logo-box">
            <div style="font-size: 2.3rem; margin-bottom: 2px; line-height: 1;">🌌</div>
            <div style="font-size: 1.3rem; font-weight: 800; background: linear-gradient(135deg, #818cf8 0%, #c084fc 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">DataVortex AI</div>
            <div style="font-size: 0.76rem; color: #64748b; font-weight: 500;">Intelligent EDA Suite</div>
        </div>
        """, unsafe_allow_html=True)
        
        if df is not None:
            st.markdown(f"""
            <div style="background: rgba(99, 102, 241, 0.12); border: 1px solid rgba(99, 102, 241, 0.35); border-radius: 12px; padding: 10px 14px; margin-bottom: 18px;">
                <div style="font-size: 0.72rem; text-transform: uppercase; color: #a5b4fc; font-weight: 700; letter-spacing: 0.05em;">ACTIVE DATASET</div>
                <div style="font-size: 0.88rem; font-weight: 700; color: #ffffff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-top: 2px;">{dataset_title}</div>
                <div style="font-size: 0.75rem; color: #94a3b8; font-family: 'JetBrains Mono', monospace; margin-top: 2px;">{len(df):,} rows • {len(df.columns)} cols</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<div style='font-size:0.8rem; font-weight:700; color:#94a3b8; text-transform: uppercase; letter-spacing:0.08em; margin-bottom:8px;'>📑 NAVIGATION</div>", unsafe_allow_html=True)
            
            nav_tabs = [
                "📋 Data Overview & Types",
                "📈 Summary Statistics & Outliers",
                "🎯 Smart Dynamic Visualizer",
                "🤖 AI Dataset Consultant"
            ]
            
            if "active_tab" not in st.session_state or st.session_state["active_tab"] not in nav_tabs:
                st.session_state["active_tab"] = nav_tabs[0]
            
            for t in nav_tabs:
                is_sel = (st.session_state["active_tab"] == t)
                btn_kind = "primary" if is_sel else "secondary"
                if st.button(t, key=f"nav_btn_{t}", use_container_width=True, type=btn_kind):
                    st.session_state["active_tab"] = t
                    st.rerun()
            
            active_tab = st.session_state["active_tab"]
            
            st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 18px 0;'>", unsafe_allow_html=True)
            
            if st.button("🔄 Change Dataset", use_container_width=True):
                st.session_state["data_df"] = None
                st.session_state["data_title"] = ""
                st.session_state["chart_generated"] = False
                st.session_state["active_chart_config"] = None
                st.rerun()
        else:
            st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(255, 255, 255, 0.05); border-radius: 12px; padding: 10px 14px; margin-bottom: 18px;">
                <div style="font-size: 0.72rem; text-transform: uppercase; color: #64748b; font-weight: 700; letter-spacing: 0.05em;">WORKSPACE STATUS</div>
                <div style="font-size: 0.85rem; font-weight: 600; color: #94a3b8; margin-top: 2px;">🔒 Awaiting CSV Upload</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<div style='font-size:0.8rem; font-weight:700; color:#64748b; text-transform: uppercase; letter-spacing:0.08em; margin-bottom:8px;'>📑 NAVIGATION (LOCKED)</div>", unsafe_allow_html=True)
            st.markdown("""
            <div class="locked-nav-item"><span>📋 Data Overview & Types</span><span>🔒</span></div>
            <div class="locked-nav-item"><span>📈 Summary Statistics</span><span>🔒</span></div>
            <div class="locked-nav-item"><span>🎯 Dynamic Visualizer</span><span>🔒</span></div>
            <div class="locked-nav-item"><span>🤖 AI Consultant</span><span>🔒</span></div>
            """, unsafe_allow_html=True)
            
            st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 18px 0;'>", unsafe_allow_html=True)
            st.markdown("<div style='font-size: 0.78rem; color: #64748b; line-height: 1.5; padding: 0 4px;'>Upload a CSV dataset in the main area to unlock all statistical engines and visualizer tools.</div>", unsafe_allow_html=True)
            active_tab = None

        st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 18px 0;'>", unsafe_allow_html=True)
        st.markdown("<div style='font-size:0.8rem; font-weight:700; color:#94a3b8; text-transform: uppercase; letter-spacing:0.08em; margin-bottom:8px;'>🤖 AI MODEL ENGINE</div>", unsafe_allow_html=True)
        provider_options = ["Google Gemini", "OpenAI"]
        default_idx = provider_options.index(st.session_state["ai_provider"])
        ai_provider = st.selectbox("Active AI Model:", provider_options, index=default_idx, label_visibility="collapsed")
        st.session_state["ai_provider"] = ai_provider

    if df is None:
        st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
        
        up_col1, up_col2, up_col3 = st.columns([1, 2.4, 1])
        with up_col2:
            st.markdown("""
            <div class="hero-container" style="text-align: center; padding: 34px 28px; margin-bottom: 24px;">
                <div style="font-size: 2.6rem; margin-bottom: 6px;">🌌</div>
                <div class="hero-title" style="font-size: 1.95rem;">DataVortex AI</div>
                <div class="hero-subtitle" style="margin: 0 auto; font-size: 0.92rem;">Intelligent Exploratory Data Analysis & AI Insights Engine</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<div style='font-size: 1.15rem; font-weight: 700; color: #f8fafc; margin-bottom: 4px;'>📁 Upload CSV Dataset</div>", unsafe_allow_html=True)
            st.markdown("<div style='font-size: 0.86rem; color: #94a3b8; margin-bottom: 14px;'>Drag and drop or browse a CSV file from your device to start analyzing</div>", unsafe_allow_html=True)
            
            center_uploaded = st.file_uploader("Upload CSV Dataset", type=["csv"], label_visibility="collapsed")
            
            if center_uploaded is not None:
                try:
                    loaded_df = pd.read_csv(center_uploaded)
                    st.session_state["data_df"] = loaded_df
                    st.session_state["data_title"] = center_uploaded.name
                    st.session_state["chart_generated"] = False
                    st.session_state["active_chart_config"] = None
                    st.rerun()
                except Exception as e:
                    st.error(f"Error reading CSV file: {e}")
        return

    if active_tab != "🤖 AI Dataset Consultant":
        st.markdown(f"""
        <div class="hero-container">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
                <div>
                    <div class="hero-title">{dataset_title}</div>
                    <div class="hero-subtitle">Comprehensive exploratory profile, intelligent multi-variable visualization engine, and conversational AI consultant.</div>
                </div>
                <div style="background: rgba(99, 102, 241, 0.15); border: 1px solid rgba(99, 102, 241, 0.4); padding: 8px 16px; border-radius: 12px; font-family: 'JetBrains Mono', monospace; font-size: 0.85rem; color: #a5b4fc;">
                    {active_tab.split(' ', 1)[1] if ' ' in active_tab else active_tab}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
        total_rows = len(df)
        total_cols = len(df.columns)
        total_nulls = int(df.isnull().sum().sum())
        null_pct = (total_nulls / (total_rows * total_cols) * 100) if (total_rows * total_cols) > 0 else 0
        dup_rows = int(df.duplicated().sum())
        mem_mb = df.memory_usage(deep=True).sum() / (1024 * 1024)

        with kpi1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Total Records</div>
                <div class="metric-value">{total_rows:,}</div>
                <div class="metric-sub">Rows in dataset</div>
            </div>
            """, unsafe_allow_html=True)

        with kpi2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Features</div>
                <div class="metric-value">{total_cols}</div>
                <div class="metric-sub">Columns / attributes</div>
            </div>
            """, unsafe_allow_html=True)

        with kpi3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Missing Values</div>
                <div class="metric-value">{total_nulls:,}</div>
                <div class="metric-sub">{null_pct:.2f}% of total cells</div>
            </div>
            """, unsafe_allow_html=True)

        with kpi4:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Duplicates</div>
                <div class="metric-value">{dup_rows:,}</div>
                <div class="metric-sub">Identical rows found</div>
            </div>
            """, unsafe_allow_html=True)

        with kpi5:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Memory Size</div>
                <div class="metric-value">{mem_mb:.2f} MB</div>
                <div class="metric-sub">RAM footprint</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

    if active_tab == "📋 Data Overview & Types":
        render_overview_tab(df)
    elif active_tab == "📈 Summary Statistics & Outliers":
        render_stats_tab(df)
    elif active_tab == "🎯 Smart Dynamic Visualizer":
        render_visualizer_tab(df)
    elif active_tab == "🤖 AI Dataset Consultant":
        render_ai_consultant_tab(df, dataset_title, ai_provider)

if __name__ == "__main__":
    init_sidebar_state = "collapsed" if st.session_state.get("data_df") is not None else "expanded"
    st.set_page_config(
        page_title="DataVortex AI | Intelligent EDA Suite",
        page_icon="🌌",
        layout="wide",
        initial_sidebar_state=init_sidebar_state
    )
    main()
