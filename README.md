# 🌌 DataVortex AI — Streamlit Exploratory Data Analysis & AI Intelligence Suite

DataVortex AI is a next-generation Exploratory Data Analysis (EDA) web application built using **Streamlit**, **Pandas**, **Plotly**, **ReportLab**, **Google Gemini**, and **OpenAI**.

---

## 🌟 Key Features

- 🌌 **Ambient Flowing Neon Theme**: Premium dark-mode interface with animated neon gradient lighting.
- 📋 **Automated Feature Schema Profiling**: Instant dataset dimension checks, column data-type detection (`Numeric`, `Categorical`, `Datetime`), missing value counts, and interactive preview tables.
- 📈 **Deep Statistical Profiling**: Five-number summary, mean, standard deviation, skewness, kurtosis, and IQR outlier detection ($Q1 - 1.5 \times IQR$, $Q3 + 1.5 \times IQR$).
- 🎯 **Rule-Based Dynamic Visualizer**: Intelligently evaluates 1, 2, or 3 selected columns against data types and enables only mathematically valid visualizations across 25+ chart types.
- 💾 **Executive Exports & Email Dispatch**: High-res PNG rendering, ReportLab PDF report builder, and 1-click SMTP email transmission.
- 🤖 **AI Dataset Consultant**: Conversational LLM chatbot (Google Gemini & OpenAI) automatically indexed with dataset schemas, correlation pairs, and statistical metrics.
- 🔒 **Enterprise Backend Security**: SMTP credentials and API keys stored securely in `.env` with 0 secret fields on the UI.

---

## ⚡ Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Secrets (`.env`)
Create a `.env` file in the root directory:
```ini
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_SENDER_EMAIL=gson73835@gmail.com
SMTP_PASSWORD=vjar aspn pptd tkrx
GEMINI_API_KEY=your_gemini_key_here
OPENAI_API_KEY=your_openai_key_here
```

### 3. Run Application
```bash
streamlit run app.py
```
Open **`http://localhost:8501`** in your browser.

---

## 📖 Complete Documentation

For comprehensive technical specifications, mathematical chart rules, PDF generation specs, and full manual, see **[DOCUMENTATION.md](file:///c:/Users/CHERRY/Downloads/EDA_IT/DOCUMENTATION.md)**.
