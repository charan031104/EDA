import streamlit as st
from modules.ai_engine import generate_ai_response

def render_ai_consultant_tab(df, dataset_title, ai_provider):
    st.markdown("<div style='font-size: 1.15rem; font-weight: 700; margin-bottom: 6px;'>🤖 AI Dataset Intelligence & Advisory Chatbot</div>", unsafe_allow_html=True)
    st.markdown("<div style='color: #94a3b8; font-size: 0.88rem; margin-bottom: 18px;'>Ask deep analytical questions, discover hidden patterns, investigate skewness, or request tailored business hypotheses.</div>", unsafe_allow_html=True)
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant", "content": f"Hello! I am your AI Data Science Consultant. I have loaded and indexed **{dataset_title}** ({len(df):,} records, {len(df.columns)} features). How can I assist your exploratory analysis today?"}
        ]
    
    st.markdown("<div style='font-size: 0.85rem; font-weight: 600; color: #94a3b8; margin-bottom: 8px;'>⚡ Quick Analysis Prompts:</div>", unsafe_allow_html=True)
    q_col1, q_col2, q_col3, q_col4 = st.columns(4)
    quick_prompt = None
    with q_col1:
        if st.button("📊 Executive Summary"):
            quick_prompt = "Provide a comprehensive executive summary of this dataset, its structure, key statistical tendencies, and primary business relevance."
    with q_col2:
        if st.button("🔍 Find Outliers & Anomalies"):
            quick_prompt = "Identify potential anomalies, high skewness, extreme outliers, or data quality concerns in this dataset."
    with q_col3:
        if st.button("📈 Key Trends & Insights"):
            quick_prompt = "What are the most significant statistical relationships and trends in this dataset?"
    with q_col4:
        if st.button("💡 Strategic Recommendations"):
            quick_prompt = "What top 3 data-driven actions or follow-up machine learning models would you recommend based on this exploratory data profile?"

    for msg in st.session_state.chat_history:
        avatar = "🤖" if msg["role"] == "assistant" else "👤"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])
    
    user_input = st.chat_input("Ask a question about your uploaded dataset...")
    active_prompt = user_input or quick_prompt
    
    if active_prompt:
        st.session_state.chat_history.append({"role": "user", "content": active_prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(active_prompt)
            
        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("AI is analyzing dataset statistics and generating insights..."):
                response_text = generate_ai_response(
                    prompt=active_prompt,
                    df=df,
                    model_provider=ai_provider
                )
                st.markdown(response_text)
                st.session_state.chat_history.append({"role": "assistant", "content": response_text})
