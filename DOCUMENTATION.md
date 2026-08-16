# 🌌 DataVortex AI — Complete Technical & User Documentation

---

## 📖 Executive Overview

**DataVortex AI** is an enterprise-grade, intelligent Exploratory Data Analysis (EDA) and Automated Data Visualization suite built using **Streamlit**, **Pandas**, **Plotly**, **ReportLab**, and Large Language Models (**Google Gemini** / **OpenAI**). 

The platform enables users to effortlessly upload structured CSV datasets, automatically inspect statistical profiles, dynamically generate mathematically valid visualizations across 1 to 3 features, export executive PDF reports, dispatch visualizations directly via email, and converse with an AI Dataset Consultant.

---

## 🛠️ Technology Stack & Dependencies

| Layer / Subsystem | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend UI Framework** | Streamlit `^1.30+` | Interactive single-page web app container & layout engine |
| **Data Manipulation** | Pandas `^2.0+` & NumPy `^1.24+` | Dataset parsing, schema detection, IQR outlier computation, skewness, and aggregation |
| **Dynamic Visualizer** | Plotly Express & Plotly Graph Objects | High-performance interactive 2D/3D charts with custom colorways |
| **Statistical Trendlines** | Statsmodels `^0.14+` | Ordinary Least Squares (OLS) regression trendlines for scatter plots |
| **Static Image Rendering** | Plotly Kaleido `^0.2+` | Server-side vector & raster image generation (PNG export) |
| **PDF Generation Engine** | ReportLab `^4.0+` | Executive PDF analytical report generation with embedded figures and tables |
| **AI Intelligence Engine** | Google GenAI SDK (`google-genai`) & OpenAI API (`openai`) | Natural language dataset consulting and analytical Q&A |
| **Configuration Secrets** | Python-Dotenv | Secure backend environment variable management (`.env`) |
| **Email Transport** | Python `smtplib` & `email.mime` | Direct SMTP dispatch for PNG images and PDF analytical reports |

---

## 🎨 UI/UX Design System & Architectural Rules

1. **Ambient Flowing Neon Background**:
   - Styled with a custom `@keyframes neonFlow` CSS animation featuring multi-layered radial gradients (`rgba(99, 102, 241, 0.22)`, `rgba(236, 72, 153, 0.18)`, `rgba(6, 182, 212, 0.15)`) that softly flow and pulse behind containers.
2. **Elevated Sidebar Header**:
   - The brand title and logo (`🌌 DataVortex AI`) sit at the top wall of the sidebar with reduced padding.
3. **Interactive Navigation Cards (Radio Dots Removed)**:
   - Radio buttons are hidden (`display: none !important;`).
   - Navigation options are styled as large full-width interactive cards with hover translate (`+6px`), glowing borders, and vibrant active gradients (`#6366f1` → `#a855f7` → `#ec4899`).
4. **Locked Sidebar Prior to Upload**:
   - When no file is loaded, sidebar navigation tabs show a dimmed locked state (`🔒 WORKSPACE STATUS: Awaiting CSV Upload`).
5. **Pointer Cursor Enforced**:
   - All selectboxes, dropdown arrows, menu options, and buttons strictly display `cursor: pointer !important;`.
6. **Backend Credentials Security**:
   - All SMTP credentials (`gson73835@gmail.com` and App Passwords) and API keys are stored securely in backend environment files (`.env`). No secret fields are exposed on the frontend UI.
7. **Zero Comments Policy**:
   - Zero inline or block comments (`#`) exist within the core application code (`app.py`), verified via Python tokenize AST.

---

## ⚙️ Installation & Configuration Guide

### 1. System Requirements
- Python 3.9, 3.10, 3.11, or 3.12
- Pip package manager

### 2. Environment Setup

Clone or download the project directory:
```bash
cd c:\Users\CHERRY\Downloads\EDA_IT
```

Install all necessary dependencies:
```bash
pip install -r requirements.txt
```

### 3. Backend `.env` Secrets File Setup

Create a `.env` file in the project root directory with the following structure:

```ini
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_SENDER_EMAIL=gson73835@gmail.com
SMTP_PASSWORD=vjar aspn pptd tkrx

# AI Provider Keys (At least one required for AI Dataset Consultant)
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Running the Application

Launch the Streamlit web application:
```bash
streamlit run app.py
```

The application will start locally at **`http://localhost:8501`**.

---

## 🚀 Detailed Feature Walkthrough & Manual

### 1. Initial State & Upload Screen
- **Centered CSV Dropzone**: Before a dataset is uploaded, the app presents a clean centered drag-and-drop container (`Upload CSV Dataset`).
- **Sidebar Status**: The side panel displays `🔒 Awaiting CSV Upload` with disabled navigation cards.
- **Initialization**: Once a CSV file is dropped or selected, the dataset is parsed into memory, basic metrics are computed, and the side panel unlocks all 4 main tabs.

---

### 2. Tab 1: 📋 Data Overview & Types
Provides an immediate health assessment and metadata overview of the uploaded CSV:
- **Top Metric Cards**:
  - **Total Records**: Row count of the dataset.
  - **Features**: Total column count.
  - **Missing Values**: Total null cells and percentage of overall matrix cells.
  - **Duplicates**: Number of identical duplicate rows.
  - **Memory Size**: Total RAM footprint in Megabytes (MB).
- **Feature Type Breakdown Donut Chart**:
  - Interactive Plotly chart showing counts of `Numeric`, `Categorical`, and `Datetime` columns.
- **Column Metadata Table**:
  - Detailed grid listing Column Name, Detected Logical Type, Native Pandas Data Type, Null Count, Null %, Unique Value Count, and Sample First Record.
- **Interactive Data Table**:
  - Scrollable view of the first 100 records of the dataset.

---

### 3. Tab 2: 📈 Summary Statistics & Outliers
Performs deep statistical analysis on numerical variables in the dataset:
- **Calculated Statistical Metrics**:
  - **Count**: Non-null observation count.
  - **Mean & Std Dev**: Central tendency and variance.
  - **Min, 25% (Q1), Median (Q2), 75% (Q3), Max**: Five-number statistical summary.
  - **IQR (Interquartile Range)**: Difference between Q3 and Q1 ($IQR = Q3 - Q1$).
  - **Skewness**: Measure of distribution asymmetry ($>0$: right-skewed, $<0$: left-skewed).
  - **Kurtosis**: Measure of tail heaviness / peakedness.
  - **Outliers (IQR Method)**: Identifies observations outside Tukey's Fences ($[Q1 - 1.5 \times IQR, Q3 + 1.5 \times IQR]$), displaying exact outlier count and percentage.

---

### 4. Tab 3: 🎯 Smart Dynamic Visualizer
An intelligent, rule-based visualization engine that guarantees mathematical validity for every rendered chart.

#### Variable Selection & Validation Architecture
- Allows selecting **1, 2, or 3 variables**.
- Dynamically evaluates variable types (`Numeric`, `Categorical`, `Datetime`) and compares them against mathematical chart rules.
- **Compatible Charts**: Shows only chart options valid for the selected combination.
- **Disabled Options**: Moves invalid chart types into a collapsed expander with clear mathematical explanations.
- **On-Demand Rendering**: Visualizations are created only when the user clicks **"✨ Create Visualization"**.
- **Clean Interactive Plotly Canvas**: Clutter-free display with zoom, pan, and reset axis toolbar buttons disabled (`displayModeBar: False`, `fixedrange: True`).

#### Supported Visualization Matrix (25+ Chart Types)

| Chart Type | Required Features | Column Type Rule | Analytical Purpose |
| :--- | :---: | :--- | :--- |
| **Histogram** | 1 | 1 Numeric | Distribution frequency bins with marginal box plot |
| **Density Curve** | 1 | 1 Numeric | Smooth Gaussian Kernel Density Estimation (KDE) |
| **Box Plot** | 1 | 1 Numeric | Five-number summary, median line, and outlier dots |
| **Violin Plot** | 1 | 1 Numeric | Combined box plot with continuous probability density |
| **Cumulative (ECDF)** | 1 | 1 Numeric | Empirical cumulative distribution function |
| **Bar Chart** | 1 | 1 Categorical / Numeric | Frequency count across categories or discrete values |
| **Pie Chart** | 1 | 1 Categorical (<= 15 unique) | Proportional composition slice breakdown |
| **Scatter Plot** | 2 | 2 Numeric | Bivariate continuous correlation (optional OLS trendline) |
| **Line Chart** | 2 | 2 Numeric OR 1 Datetime + 1 Numeric | Sequential or time-series trend analysis |
| **Area Chart** | 2 | 2 Numeric OR 1 Datetime + 1 Numeric | Volume trend accumulation over continuous scale |
| **2D Density Heatmap** | 2 | 2 Numeric | Bivariate density isolines and contour heatmaps |
| **Box Plot by Category** | 2 | 1 Numeric + 1 Categorical | Numerical distribution segmented per category |
| **Violin Plot by Category** | 2 | 1 Numeric + 1 Categorical | Multi-modal density profile comparison across groups |
| **Strip Plot** | 2 | 1 Numeric + 1 Categorical | Jittered individual data point clusters per category |
| **Category Bar (Agg)** | 2 | 1 Numeric + 1 Categorical | Aggregated mean, sum, or median per category |
| **Contingency Heatmap** | 2 | 2 Categorical | Bivariate cross-tabulation frequency matrix |
| **Grouped Bar Chart** | 2 | 2 Categorical | Sub-category side-by-side count comparison |
| **Sunburst Chart** | 2 - 3 | 2+ Categorical | Concentric radial hierarchy breakdown |
| **3D Scatter Plot** | 3 | 3 Numeric | Interactive 3D spatial relationship across 3 continuous variables |
| **Bubble Chart** | 3 | 3 Numeric | 2D scatter plot where 3rd variable scales marker size |
| **Color Scatter Plot** | 3 | 2 Numeric + 1 Categorical | Continuous scatter plot colored by discrete classes |
| **Faceted Scatter Plot** | 3 | 2 Numeric + 1 Categorical | Side-by-side subplots for each unique class |
| **Treemap** | 3 | 2 Categorical + 1 Numeric | Nested rectangular tiles scaled by count or aggregate metric |
| **Parallel Categories** | 3 | 2+ Categorical | Multi-dimensional categorical flow diagram |
| **2-Category Bar (Agg)** | 3 | 1 Numeric + 2 Categorical | Aggregated continuous metric grouped across two category levels |

#### Export & Email Transport Subsystem
- **📥 Download PNG Image**: High-resolution 1200x700 PNG image generated via Plotly Kaleido.
- **📄 Download PDF Report**: Generates a multi-page executive PDF using ReportLab containing:
  - Document header & timestamp
  - Dataset metadata summary card
  - High-res vector chart render
  - Feature statistical summary table
- **✉️ Direct Email Dispatch**:
  - Sends emails using backend SMTP credentials (`gson73835@gmail.com`).
  - User specifies **Recipient Email Address**, **Subject**, and **Payload Type** (*Both PNG & PDF*, *PDF Only*, or *PNG Only*).
  - Body text is automatically composed in the backend.

---

### 5. Tab 4: 🤖 AI Dataset Consultant
Integrated LLM chatbot designed for data science advisory:
- **Supported Providers**: Google Gemini (`gemini-2.5-flash` / `gemini-1.5-flash`) and OpenAI (`gpt-4o-mini`).
- **Context Injection Architecture**:
  Every query sent to the AI automatically includes an indexed summary of the current dataset:
  - Total records and feature list with data types
  - Missing value counts per column
  - Summary statistics for numerical variables
  - Top correlation pairs
  - Sample first 5 records
- **⚡ Quick Analysis Prompts**:
  - 📊 **Executive Summary**: Provides a high-level summary of dataset structure and relevance.
  - 🔍 **Find Outliers & Anomalies**: Highlights skewness, anomalies, and quality concerns.
  - 📈 **Key Trends & Insights**: Details major statistical relationships and correlations.
  - 💡 **Strategic Recommendations**: Suggests actionable next steps and ML model recommendations.

---

## 🔒 Security & Code Compliance Checklist

- [x] **Zero Comments**: Maintained 0 `#` comment lines across all Python files, verified with `tokenize.tokenize()`.
- [x] **Backend Credentials Storage**: Passwords and API keys stored in `.env`; zero secrets on UI.
- [x] **Hand Pointer Cursor**: Enforced `cursor: pointer !important;` for all dropdowns, selectboxes, and buttons.
- [x] **Clean Interface**: No empty wrapper boxes, no unnecessary chart toolbar clutter.
- [x] **Emoji Clean**: No `🚀` emoji used anywhere in the codebase.

---

## 📝 License & Maintenance

Developed for advanced Exploratory Data Analysis. Maintained under standard software guidelines.
