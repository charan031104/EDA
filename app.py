import os
import io
import sys
import smtplib
import tempfile
import traceback
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
from dotenv import load_dotenv
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as ff
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

load_dotenv()

try:
    from google import genai
    GEMINI_AVAILABLE = True
except Exception:
    GEMINI_AVAILABLE = False

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --bg-main: #070a13;
    --card-bg: rgba(17, 24, 39, 0.85);
    --card-border: rgba(99, 102, 241, 0.25);
    --primary: #6366f1;
    --primary-gradient: linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%);
    --cyan-gradient: linear-gradient(135deg, #06b6d4 0%, #3b82f6 100%);
    --emerald-gradient: linear-gradient(135deg, #10b981 0%, #059669 100%);
    --text-primary: #f8fafc;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    color: var(--text-primary);
}

@keyframes neonFlow {
    0% {
        background-position: 0% 20%, 100% 80%, 30% 90%, 80% 10%;
    }
    50% {
        background-position: 80% 90%, 20% 10%, 90% 20%, 10% 80%;
    }
    100% {
        background-position: 0% 20%, 100% 80%, 30% 90%, 80% 10%;
    }
}

.stApp {
    background-color: #070a13;
    background-image: 
        radial-gradient(circle at 15% 25%, rgba(99, 102, 241, 0.22) 0%, transparent 45%),
        radial-gradient(circle at 85% 75%, rgba(236, 72, 153, 0.18) 0%, transparent 50%),
        radial-gradient(circle at 50% 30%, rgba(6, 182, 212, 0.15) 0%, transparent 55%),
        radial-gradient(circle at 35% 85%, rgba(139, 92, 246, 0.18) 0%, transparent 50%);
    background-size: 180% 180%;
    animation: neonFlow 16s ease-in-out infinite alternate;
}

[data-testid="stSidebar"] {
    background-color: rgba(10, 14, 26, 0.94) !important;
    border-right: 1px solid rgba(99, 102, 241, 0.18) !important;
    backdrop-filter: blur(24px);
    box-shadow: 4px 0 25px rgba(0, 0, 0, 0.5);
}

[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding-top: 0.8rem !important;
}

[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
    padding-top: 0.2rem !important;
}

[data-baseweb="select"], 
[data-baseweb="select"] *, 
[data-baseweb="select"] svg, 
[data-baseweb="popover"], 
[data-baseweb="popover"] *, 
[data-baseweb="menu"], 
[data-baseweb="menu"] *, 
.stSelectbox, 
.stSelectbox *, 
.stMultiSelect, 
.stMultiSelect *, 
div[role="combobox"], 
div[role="combobox"] *,
div[role="listbox"],
div[role="listbox"] *,
button,
select,
option {
    cursor: pointer !important;
}

div[data-testid="stSidebar"] button[kind="secondary"] {
    background: rgba(17, 24, 39, 0.75) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 14px !important;
    padding: 14px 18px !important;
    color: #cbd5e1 !important;
    font-size: 0.96rem !important;
    font-weight: 600 !important;
    text-align: left !important;
    justify-content: flex-start !important;
    margin-bottom: 10px !important;
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
    cursor: pointer !important;
    width: 100% !important;
    box-shadow: none !important;
}

div[data-testid="stSidebar"] button[kind="secondary"]:hover {
    background: rgba(99, 102, 241, 0.22) !important;
    border-color: rgba(99, 102, 241, 0.6) !important;
    transform: translateX(4px) !important;
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.3) !important;
    color: #ffffff !important;
}

div[data-testid="stSidebar"] button[kind="primary"] {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.95) 0%, rgba(168, 85, 247, 0.95) 50%, rgba(236, 72, 153, 0.9) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.3) !important;
    border-radius: 14px !important;
    padding: 14px 18px !important;
    color: #ffffff !important;
    font-size: 0.96rem !important;
    font-weight: 800 !important;
    text-align: left !important;
    justify-content: flex-start !important;
    margin-bottom: 10px !important;
    box-shadow: 0 8px 25px rgba(99, 102, 241, 0.45) !important;
    transform: translateX(4px) !important;
    cursor: pointer !important;
    width: 100% !important;
}

.locked-nav-item {
    background: rgba(17, 24, 39, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.04);
    border-radius: 14px;
    padding: 14px 18px;
    margin-bottom: 10px;
    color: #475569;
    font-size: 0.96rem;
    font-weight: 600;
    display: flex;
    align-items: center;
    justify-content: space-between;
    opacity: 0.6;
    cursor: not-allowed !important;
}

.sidebar-logo-box {
    padding: 0 0 14px 0;
    text-align: center;
    margin-top: -6px;
}

.hero-container {
    background: linear-gradient(135deg, rgba(26, 35, 58, 0.75) 0%, rgba(15, 23, 42, 0.88) 100%);
    border: 1px solid rgba(99, 102, 241, 0.35);
    border-radius: 20px;
    padding: 26px 32px;
    margin-bottom: 22px;
    box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.7), 0 0 30px rgba(99, 102, 241, 0.2);
    position: relative;
    overflow: hidden;
}

.hero-container::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: var(--primary-gradient);
}

.hero-title {
    font-size: 2.1rem;
    font-weight: 800;
    background: linear-gradient(135deg, #ffffff 0%, #cbd5e1 50%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 6px;
    letter-spacing: -0.02em;
}

.hero-subtitle {
    font-size: 0.98rem;
    color: #94a3b8;
    line-height: 1.5;
    max-width: 880px;
}

.metric-card {
    background: rgba(17, 24, 39, 0.8);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 18px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}

.metric-card:hover {
    transform: translateY(-3px);
    border-color: rgba(99, 102, 241, 0.5);
    box-shadow: 0 12px 24px -10px rgba(99, 102, 241, 0.3);
}

.metric-label {
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-secondary);
    font-weight: 600;
    margin-bottom: 4px;
}

.metric-value {
    font-size: 1.75rem;
    font-weight: 800;
    color: #ffffff;
    font-family: 'JetBrains Mono', monospace;
}

.metric-sub {
    font-size: 0.75rem;
    color: var(--text-muted);
    margin-top: 3px;
}

.badge-num {
    background: rgba(6, 182, 212, 0.15);
    color: #38bdf8;
    border: 1px solid rgba(6, 182, 212, 0.3);
    padding: 2px 8px;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 600;
    font-family: 'JetBrains Mono', monospace;
}

.badge-cat {
    background: rgba(168, 85, 247, 0.15);
    color: #c084fc;
    border: 1px solid rgba(168, 85, 247, 0.3);
    padding: 2px 8px;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 600;
    font-family: 'JetBrains Mono', monospace;
}

.badge-date {
    background: rgba(16, 185, 129, 0.15);
    color: #34d399;
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 2px 8px;
    border-radius: 6px;
    font-size: 0.72rem;
    font-weight: 600;
    font-family: 'JetBrains Mono', monospace;
}

.stButton>button {
    border-radius: 10px;
    font-weight: 600;
    padding: 8px 20px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.85) 0%, rgba(168, 85, 247, 0.85) 100%);
    color: white;
    transition: all 0.25s ease;
    cursor: pointer !important;
}

.stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(99, 102, 241, 0.4);
    border-color: rgba(255, 255, 255, 0.3);
}

.stDownloadButton>button {
    border-radius: 10px;
    font-weight: 600;
    padding: 8px 20px;
    border: 1px solid rgba(16, 185, 129, 0.3);
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.85) 0%, rgba(5, 150, 105, 0.85) 100%);
    color: white;
    transition: all 0.25s ease;
    cursor: pointer !important;
}

.stDownloadButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(16, 185, 129, 0.4);
}

div[data-testid="stChatMessage"] {
    background: rgba(17, 24, 39, 0.7);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 16px;
    padding: 14px 18px;
    margin-bottom: 12px;
}

[data-testid="stFileUploader"] {
    background: linear-gradient(135deg, rgba(20, 27, 45, 0.75) 0%, rgba(13, 19, 33, 0.9) 100%) !important;
    border: 1.5px dashed rgba(99, 102, 241, 0.45) !important;
    border-radius: 18px !important;
    padding: 18px 22px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4) !important;
}

[data-testid="stFileUploader"]:hover {
    border-color: rgba(168, 85, 247, 0.75) !important;
    box-shadow: 0 12px 35px rgba(99, 102, 241, 0.25) !important;
}
</style>
"""

COLOR_PALETTES = {
    "Cyber Neon": ["#6366f1", "#06b6d4", "#ec4899", "#10b981", "#f59e0b", "#8b5cf6"],
    "Emerald Glow": ["#10b981", "#06b6d4", "#3b82f6", "#6366f1", "#14b8a6", "#84cc16"],
    "Sunset Ruby": ["#f43f5e", "#fb923c", "#facc15", "#ec4899", "#8b5cf6", "#3b82f6"],
    "Deep Ocean": ["#0284c7", "#06b6d4", "#0d9488", "#3b82f6", "#6366f1", "#4f46e5"],
    "Midnight Violet": ["#8b5cf6", "#a855f7", "#d946ef", "#ec4899", "#6366f1", "#38bdf8"],
    "Amber Fire": ["#f59e0b", "#f97316", "#ef4444", "#e11d48", "#d97706", "#b45309"]
}

PLOTLY_CONFIG = {
    'displayModeBar': False,
    'displaylogo': False,
    'staticPlot': False
}

def get_smtp_credentials():
    server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    port = int(os.getenv("SMTP_PORT", 587))
    sender_email = os.getenv("SMTP_SENDER_EMAIL", "gson73835@gmail.com")
    password = os.getenv("SMTP_PASSWORD", "vjar aspn pptd tkrx")
    return server, port, sender_email, password

def apply_plotly_theme(fig, palette_name="Cyber Neon"):
    colors_list = COLOR_PALETTES.get(palette_name, COLOR_PALETTES["Cyber Neon"])
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(11, 15, 25, 0.95)",
        plot_bgcolor="rgba(17, 24, 39, 0.5)",
        font=dict(family="Plus Jakarta Sans, sans-serif", color="#f8fafc", size=12),
        colorway=colors_list,
        margin=dict(l=40, r=40, t=50, b=40),
        legend=dict(
            bgcolor="rgba(17, 24, 39, 0.7)",
            bordercolor="rgba(255, 255, 255, 0.1)",
            borderwidth=1,
            font=dict(color="#cbd5e1")
        ),
        xaxis=dict(
            gridcolor="rgba(255, 255, 255, 0.07)",
            zerolinecolor="rgba(255, 255, 255, 0.15)",
            tickfont=dict(color="#94a3b8"),
            title_font=dict(color="#f8fafc", size=13),
            fixedrange=True
        ),
        yaxis=dict(
            gridcolor="rgba(255, 255, 255, 0.07)",
            zerolinecolor="rgba(255, 255, 255, 0.15)",
            tickfont=dict(color="#94a3b8"),
            title_font=dict(color="#f8fafc", size=13),
            fixedrange=True
        )
    )
    return fig

def get_col_type(series):
    if pd.api.types.is_datetime64_any_dtype(series):
        return "Datetime"
    if pd.api.types.is_numeric_dtype(series):
        if series.nunique() <= 5 and series.dtype in ['int64', 'int32', 'int16', 'int8']:
            return "Categorical"
        return "Numeric"
    return "Categorical"

def create_pdf_report(fig, df, selected_cols, chart_name, title_text):
    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        textColor=colors.HexColor('#1e1b4b'),
        spaceAfter=4
    )
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=12
    )
    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        textColor=colors.HexColor('#312e81'),
        spaceBefore=8,
        spaceAfter=6
    )
    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        textColor=colors.HexColor('#334155'),
        spaceAfter=4
    )
    
    story = []
    story.append(Paragraph("DataVortex AI • Analytics Report", title_style))
    story.append(Paragraph(f"Generated on {datetime.now().strftime('%B %d, %Y at %H:%M:%S')} | Target: {chart_name}", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#6366f1'), spaceAfter=12))
    
    meta_data = [
        [
            Paragraph("<b>Total Records:</b> " + str(len(df)), body_style),
            Paragraph("<b>Selected Variables:</b> " + ", ".join(selected_cols), body_style),
            Paragraph("<b>Visualization:</b> " + chart_name, body_style)
        ]
    ]
    meta_table = Table(meta_data, colWidths=[170, 210, 160])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('PADDING', (0,0), (-1,-1), 6),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#e2e8f0')),
        ('ROUNDEDCORNERS', [4, 4, 4, 4]),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 10))
    
    img_bytes = fig.to_image(format="png", width=750, height=380, scale=2)
    img_buf = io.BytesIO(img_bytes)
    story.append(RLImage(img_buf, width=7.2*inch, height=3.65*inch))
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("Selected Features Statistical Profile", h2_style))
    
    sub_df = df[selected_cols]
    desc_df = sub_df.describe(include='all').fillna('-')
    desc_df.reset_index(inplace=True)
    desc_df.rename(columns={'index': 'Metric'}, inplace=True)
    
    table_headers = [Paragraph(f"<b>{c}</b>", body_style) for c in desc_df.columns]
    table_rows = [table_headers]
    for _, r in desc_df.head(8).iterrows():
        row_cells = []
        for val in r:
            formatted_val = f"{val:.3f}" if isinstance(val, (int, float)) and not isinstance(val, bool) else str(val)[:22]
            row_cells.append(Paragraph(formatted_val, body_style))
        table_rows.append(row_cells)
    
    col_w = (7.2 * inch) / max(len(desc_df.columns), 1)
    stat_table = Table(table_rows, colWidths=[col_w] * len(desc_df.columns))
    stat_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#ede9fe')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')])
    ]))
    story.append(stat_table)
    
    doc.build(story)
    buf.seek(0)
    return buf.getvalue()

def send_email_with_attachments(recipient_email, subject, body_text, attachments):
    smtp_server, smtp_port, sender_email, sender_pass = get_smtp_credentials()
    
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject
    
    msg.attach(MIMEText(body_text, 'plain'))
    
    for filename, filedata, mime_type in attachments:
        maintype, subtype = mime_type.split('/', 1)
        part = MIMEBase(maintype, subtype)
        part.set_payload(filedata)
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename="{filename}"')
        msg.attach(part)
    
    if int(smtp_port) == 465:
        server = smtplib.SMTP_SSL(smtp_server, int(smtp_port), timeout=15)
    else:
        server = smtplib.SMTP(smtp_server, int(smtp_port), timeout=15)
        server.starttls()
    
    server.login(sender_email, sender_pass)
    server.send_message(msg)
    server.quit()
    return True

def generate_ai_response(prompt, df, model_provider):
    api_key = os.getenv("GEMINI_API_KEY", os.getenv("GOOGLE_API_KEY", "")) if model_provider == "Google Gemini" else os.getenv("OPENAI_API_KEY", "")
    
    shape_info = f"{df.shape[0]} rows and {df.shape[1]} columns"
    cols_info = ", ".join([f"{col} ({df[col].dtype})" for col in df.columns[:30]])
    null_info = df.isnull().sum().to_dict()
    null_str = ", ".join([f"{k}: {v}" for k, v in null_info.items() if v > 0]) or "None"
    
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if num_cols:
        summary_stats = df[num_cols[:10]].describe().to_string()
        if len(num_cols) >= 2:
            corr_m = df[num_cols[:8]].corr()
            corr_pairs = []
            for i in range(len(corr_m.columns)):
                for j in range(i+1, len(corr_m.columns)):
                    corr_pairs.append(f"{corr_m.columns[i]} & {corr_m.columns[j]}: {corr_m.iloc[i,j]:.2f}")
            corr_str = "; ".join(corr_pairs[:6])
        else:
            corr_str = "Single numerical column."
    else:
        summary_stats = "No numerical columns."
        corr_str = "N/A"
    
    sample_preview = df.head(5).to_string()
    
    system_prompt = f"""You are an elite Senior Data Scientist and Lead Exploratory Data Analysis consultant.
Analyze the following dataset context thoroughly and provide actionable, rigorous, well-formatted insights:

DATASET PROFILE:
- Dimensions: {shape_info}
- Features & Data Types: {cols_info}
- Missing Values: {null_str}
- Top Correlations: {corr_str}
- Numerical Overview:
{summary_stats}
- Sample Records:
{sample_preview}

Provide answers with structured bullet points, clear metrics, highlight anomalies, distributions, potential causal relationships, and recommendations. Format with clean Markdown."""

    if model_provider == "Google Gemini":
        if not api_key:
            return "Please set the GEMINI_API_KEY environment variable in your backend .env configuration file."
        try:
            client = genai.Client(api_key=api_key)
            full_prompt = f"{system_prompt}\n\nUser Question: {prompt}"
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=full_prompt
            )
            return response.text
        except Exception as e:
            try:
                import google.generativeai as legacy_genai
                legacy_genai.configure(api_key=api_key)
                m = legacy_genai.GenerativeModel('gemini-1.5-flash')
                res = m.generate_content(f"{system_prompt}\n\nUser Question: {prompt}")
                return res.text
            except Exception as e2:
                return f"Gemini API Error: {str(e2)}"

    elif model_provider == "OpenAI":
        if not api_key:
            return "Please set the OPENAI_API_KEY environment variable in your backend .env configuration file."
        try:
            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"OpenAI API Error: {str(e)}"
    
    return "Unsupported AI Provider."

def main():
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    if "data_df" not in st.session_state:
        st.session_state["data_df"] = None
        st.session_state["data_title"] = ""
    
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
            
            st.markdown("<div style='font-size:0.8rem; font-weight:700; color:#94a3b8; text-transform: uppercase; letter-spacing:0.08em; margin-bottom:8px;'>🤖 AI MODEL ENGINE</div>", unsafe_allow_html=True)
            ai_provider = st.selectbox("Active AI Model:", ["Google Gemini", "OpenAI"], label_visibility="collapsed")
            
            st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 18px 0;'>", unsafe_allow_html=True)
            
            st.markdown("<div style='font-size:0.8rem; font-weight:700; color:#94a3b8; text-transform: uppercase; letter-spacing:0.08em; margin-bottom:8px;'>🎨 THEME COLORWAY</div>", unsafe_allow_html=True)
            selected_palette = st.selectbox("Chart Palette:", list(COLOR_PALETTES.keys()), index=0, label_visibility="collapsed")
            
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
        st.markdown("<div style='font-size: 1.15rem; font-weight: 700; margin-bottom: 12px;'>🔍 Dataset Explorer & Feature Schema</div>", unsafe_allow_html=True)
        
        col_schema_list = []
        for c in df.columns:
            ctype = get_col_type(df[c])
            null_c = int(df[c].isnull().sum())
            null_p = (null_c / len(df)) * 100
            nunique = int(df[c].nunique())
            col_schema_list.append({
                "Column Name": c,
                "Detected Type": ctype,
                "Data Type": str(df[c].dtype),
                "Null Count": null_c,
                "Null %": f"{null_p:.1f}%",
                "Unique Values": nunique,
                "Sample Value": str(df[c].dropna().iloc[0]) if len(df[c].dropna()) > 0 else "None"
            })
        
        schema_df = pd.DataFrame(col_schema_list)
        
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
            pie_fig = apply_plotly_theme(pie_fig, selected_palette)
            pie_fig.update_layout(height=260, margin=dict(l=10, r=10, t=10, b=10))
            st.plotly_chart(pie_fig, config=PLOTLY_CONFIG)
        
        with col_right:
            st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>Column Metadata Table</div>", unsafe_allow_html=True)
            st.dataframe(schema_df, height=260)
        
        st.markdown("<div style='font-size: 1.05rem; font-weight: 700; margin: 18px 0 8px 0;'>📄 Interactive Data Table (First 100 Records)</div>", unsafe_allow_html=True)
        st.dataframe(df.head(100), height=350)

    elif active_tab == "📈 Summary Statistics & Outliers":
        st.markdown("<div style='font-size: 1.15rem; font-weight: 700; margin-bottom: 12px;'>📊 Comprehensive Statistical Profiling</div>", unsafe_allow_html=True)
        
        num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        if num_cols:
            st.markdown("<div style='font-size: 0.95rem; font-weight: 700; color: #38bdf8; margin-bottom: 8px;'>🔢 Numerical Features Statistics (with Skewness, Kurtosis & IQR)</div>", unsafe_allow_html=True)
            
            stat_records = []
            for col in num_cols:
                s = df[col].dropna()
                if len(s) > 0:
                    q25 = s.quantile(0.25)
                    q75 = s.quantile(0.75)
                    iqr = q75 - q25
                    lower_fence = q25 - 1.5 * iqr
                    upper_fence = q75 + 1.5 * iqr
                    outliers_count = int(((s < lower_fence) | (s > upper_fence)).sum())
                    outlier_pct = (outliers_count / len(s)) * 100
                    
                    stat_records.append({
                        "Feature": col,
                        "Count": len(s),
                        "Mean": round(float(s.mean()), 3),
                        "Std Dev": round(float(s.std()), 3),
                        "Min": round(float(s.min()), 3),
                        "25% (Q1)": round(float(q25), 3),
                        "Median (Q2)": round(float(s.median()), 3),
                        "75% (Q3)": round(float(q75), 3),
                        "Max": round(float(s.max()), 3),
                        "IQR": round(float(iqr), 3),
                        "Skewness": round(float(s.skew()), 3) if len(s) > 2 else 0,
                        "Kurtosis": round(float(s.kurt()), 3) if len(s) > 3 else 0,
                        "Outliers (IQR)": f"{outliers_count} ({outlier_pct:.1f}%)"
                    })
            
            num_stat_df = pd.DataFrame(stat_records)
            st.dataframe(num_stat_df)
        else:
            st.info("No numerical features detected in the dataset.")

    elif active_tab == "🎯 Smart Dynamic Visualizer":
        st.markdown("<div style='font-size: 1.15rem; font-weight: 700; margin-bottom: 6px;'>🎯 Intelligent Rule-Based Visualization Studio</div>", unsafe_allow_html=True)
        st.markdown("<div style='color: #94a3b8; font-size: 0.88rem; margin-bottom: 18px;'>Select 1, 2, or 3 variables and click 'Create Visualization' to render. Incompatible chart options are automatically disabled.</div>", unsafe_allow_html=True)
        
        col_sel_left, col_sel_right = st.columns([1.1, 2])
        
        with col_sel_left:
            st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>1. Variable Selection (1, 2, or 3 Columns)</div>", unsafe_allow_html=True)
            
            all_columns = df.columns.tolist()
            default_selected = all_columns[:min(2, len(all_columns))]
            selected_variables = st.multiselect(
                "Select Columns to Plot:",
                options=all_columns,
                default=default_selected,
                max_selections=3,
                help="Choose 1, 2, or 3 columns to analyze"
            )
            
            num_sel = len(selected_variables)
            
            if num_sel == 0:
                st.warning("Please select at least 1 column.")
                selected_chart = None
            else:
                sel_types = [get_col_type(df[col]) for col in selected_variables]
                type_summary = []
                for col, t in zip(selected_variables, sel_types):
                    badge_class = "badge-num" if t == "Numeric" else ("badge-cat" if t == "Categorical" else "badge-date")
                    type_summary.append(f"<span style='color: #cbd5e1; font-weight:600;'>{col}</span>: <span class='{badge_class}'>{t}</span>")
                
                st.markdown("<div style='margin-top: 10px; font-size: 0.85rem; line-height: 1.8;'>" + "<br>".join(type_summary) + "</div>", unsafe_allow_html=True)
                
                numeric_count = sel_types.count("Numeric")
                cat_count = sel_types.count("Categorical")
                date_count = sel_types.count("Datetime")
                
                CHART_RULES = [
                    {
                        "name": "Histogram",
                        "req_cols": 1,
                        "condition": numeric_count == 1 and num_sel == 1,
                        "desc": "Single continuous variable distribution with frequency bins."
                    },
                    {
                        "name": "Density Curve",
                        "req_cols": 1,
                        "condition": numeric_count == 1 and num_sel == 1,
                        "desc": "Smooth Gaussian kernel density estimate curve."
                    },
                    {
                        "name": "Box Plot",
                        "req_cols": 1,
                        "condition": numeric_count == 1 and num_sel == 1,
                        "desc": "Five-number summary showing median, quartiles & outliers."
                    },
                    {
                        "name": "Violin Plot",
                        "req_cols": 1,
                        "condition": numeric_count == 1 and num_sel == 1,
                        "desc": "Combines box plot with continuous probability density."
                    },
                    {
                        "name": "Cumulative (ECDF)",
                        "req_cols": 1,
                        "condition": numeric_count == 1 and num_sel == 1,
                        "desc": "Empirical cumulative distribution function."
                    },
                    {
                        "name": "Bar Chart",
                        "req_cols": 1,
                        "condition": (cat_count == 1 or numeric_count == 1) and num_sel == 1,
                        "desc": "Frequency counts across categories or discrete classes."
                    },
                    {
                        "name": "Pie Chart",
                        "req_cols": 1,
                        "condition": (cat_count == 1 or (numeric_count == 1 and df[selected_variables[0]].nunique() <= 15)) and num_sel == 1,
                        "desc": "Proportional composition chart for categories."
                    },
                    {
                        "name": "Scatter Plot",
                        "req_cols": 2,
                        "condition": numeric_count == 2 and num_sel == 2,
                        "desc": "Bivariate correlation and relationship between two continuous variables."
                    },
                    {
                        "name": "Line Chart",
                        "req_cols": 2,
                        "condition": (numeric_count == 2 or (date_count == 1 and numeric_count == 1)) and num_sel == 2,
                        "desc": "Sequential / temporal trend of continuous metrics."
                    },
                    {
                        "name": "Area Chart",
                        "req_cols": 2,
                        "condition": (numeric_count == 2 or (date_count == 1 and numeric_count == 1)) and num_sel == 2,
                        "desc": "Filled area showing cumulative or temporal volume."
                    },
                    {
                        "name": "2D Density Heatmap",
                        "req_cols": 2,
                        "condition": numeric_count == 2 and num_sel == 2,
                        "desc": "Bivariate probability density isolines."
                    },
                    {
                        "name": "Box Plot by Category",
                        "req_cols": 2,
                        "condition": (numeric_count == 1 and cat_count == 1) and num_sel == 2,
                        "desc": "Distribution of a continuous variable split across discrete categories."
                    },
                    {
                        "name": "Violin Plot by Category",
                        "req_cols": 2,
                        "condition": (numeric_count == 1 and cat_count == 1) and num_sel == 2,
                        "desc": "Multi-modal density profiles segmented by category."
                    },
                    {
                        "name": "Strip Plot",
                        "req_cols": 2,
                        "condition": (numeric_count == 1 and cat_count == 1) and num_sel == 2,
                        "desc": "Jittered individual data point clusters by category."
                    },
                    {
                        "name": "Category Bar (Aggregated)",
                        "req_cols": 2,
                        "condition": (numeric_count == 1 and cat_count == 1) and num_sel == 2,
                        "desc": "Mean, Sum, or Median metric aggregated per category."
                    },
                    {
                        "name": "Contingency Heatmap",
                        "req_cols": 2,
                        "condition": cat_count == 2 and num_sel == 2,
                        "desc": "Bivariate frequency matrix between two categorical variables."
                    },
                    {
                        "name": "Grouped Bar Chart",
                        "req_cols": 2,
                        "condition": cat_count == 2 and num_sel == 2,
                        "desc": "Sub-category breakdowns stacked or grouped side-by-side."
                    },
                    {
                        "name": "Sunburst Chart",
                        "req_cols": 2,
                        "condition": (cat_count >= 2) and (num_sel == 2 or num_sel == 3),
                        "desc": "Concentric radial hierarchy displaying structural breakdowns."
                    },
                    {
                        "name": "3D Scatter Plot",
                        "req_cols": 3,
                        "condition": numeric_count == 3 and num_sel == 3,
                        "desc": "Interactive 3D volumetric space across three continuous variables."
                    },
                    {
                        "name": "Bubble Chart",
                        "req_cols": 3,
                        "condition": numeric_count == 3 and num_sel == 3,
                        "desc": "2D scatter plot where 3rd continuous variable scales marker size."
                    },
                    {
                        "name": "Color Scatter Plot",
                        "req_cols": 3,
                        "condition": (numeric_count == 2 and cat_count == 1) and num_sel == 3,
                        "desc": "2D continuous scatter plot segmented by categorical color palette."
                    },
                    {
                        "name": "Color Scatter Plot (Continuous)",
                        "req_cols": 3,
                        "condition": numeric_count == 3 and num_sel == 3,
                        "desc": "2D scatter plot where 3rd continuous variable determines point color."
                    },
                    {
                        "name": "Faceted Scatter Plot",
                        "req_cols": 3,
                        "condition": (numeric_count == 2 and cat_count == 1) and num_sel == 3,
                        "desc": "Side-by-side subplots for each unique class."
                    },
                    {
                        "name": "Treemap",
                        "req_cols": 3,
                        "condition": ((cat_count == 2 and numeric_count == 1) or cat_count == 3) and num_sel == 3,
                        "desc": "Nested rectangular tiles proportional to categorical frequency or continuous metrics."
                    },
                    {
                        "name": "Parallel Categories",
                        "req_cols": 3,
                        "condition": cat_count >= 2 and num_sel == 3,
                        "desc": "Multi-dimensional categorical flow diagram."
                    },
                    {
                        "name": "2-Category Bar (Aggregated)",
                        "req_cols": 3,
                        "condition": (cat_count == 2 and numeric_count == 1) and num_sel == 3,
                        "desc": "Continuous metric aggregated across primary and secondary categories."
                    }
                ]
                
                compatible_charts = [rule["name"] for rule in CHART_RULES if rule["condition"]]
                incompatible_charts = [rule["name"] for rule in CHART_RULES if not rule["condition"]]
                
                st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 12px 0;'>", unsafe_allow_html=True)
                st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>2. Select Visualization Format</div>", unsafe_allow_html=True)
                
                if compatible_charts:
                    selected_chart = st.selectbox(
                        "Compatible Visualizations (Dynamically Enabled):",
                        options=compatible_charts,
                        help="Only charts mathematically and logically valid for your selected variables are available."
                    )
                else:
                    st.error("No standard chart available for this specific combination of variables.")
                    selected_chart = None
                
                with st.expander(f"⚠️ Disabled Options ({len(incompatible_charts)})", expanded=False):
                    st.caption("The following chart types cannot be rendered because your selected columns do not match the required mathematical dimensions:")
                    for ic in incompatible_charts:
                        st.markdown(f"<div style='font-size: 0.8rem; color: #94a3b8; margin-bottom: 3px;'>🚫 <span style='text-decoration: line-through;'>{ic}</span></div>", unsafe_allow_html=True)
                
                st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 12px 0;'>", unsafe_allow_html=True)
                st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>3. Plot Customizations</div>", unsafe_allow_html=True)
                
                chart_custom_title = st.text_input("Chart Title:", value=f"{selected_chart} of {', '.join(selected_variables)}" if selected_chart else "")
                chart_height = st.slider("Chart Height (px):", min_value=350, max_value=750, value=500, step=50)
                
                show_trendline = False
                agg_method = "mean"
                if selected_chart == "Scatter Plot":
                    show_trendline = st.checkbox("Include Ordinary Least Squares (OLS) Trendline", value=True)
                elif "Aggregated" in (selected_chart or ""):
                    agg_method = st.selectbox("Aggregation Metric:", ["mean", "sum", "median", "count"])
                
                st.markdown("<div style='margin-top: 14px;'></div>", unsafe_allow_html=True)
                btn_create = st.button("✨ Create Visualization", type="primary")
                if btn_create:
                    st.session_state["chart_generated"] = True
                    st.session_state["active_chart_config"] = {
                        "variables": selected_variables,
                        "chart_type": selected_chart,
                        "title": chart_custom_title,
                        "height": chart_height,
                        "trendline": show_trendline,
                        "agg": agg_method
                    }
        
        with col_sel_right:
            if not st.session_state.get("chart_generated", False) or not st.session_state.get("active_chart_config"):
                st.markdown("""
                <div style="background: rgba(17, 24, 39, 0.75); border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 14px; text-align: center; padding: 60px 20px;">
                    <div style="font-size: 2.8rem; margin-bottom: 12px;">📊</div>
                    <div style="font-size: 1.25rem; font-weight: 700; color: #f8fafc; margin-bottom: 8px;">Ready to Visualize</div>
                    <div style="font-size: 0.92rem; color: #94a3b8; max-width: 460px; margin: 0 auto 20px auto; line-height: 1.5;">
                        Select your desired 1, 2, or 3 variables and visualization format on the left, then click <b>'Create Visualization'</b> to render the graph.
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                active_cfg = st.session_state.get("active_chart_config", {})
                col_list = active_cfg.get("variables", selected_variables)
                cur_chart = active_cfg.get("chart_type", selected_chart)
                cur_title = active_cfg.get("title", chart_custom_title)
                cur_height = active_cfg.get("height", chart_height)
                cur_trend = active_cfg.get("trendline", False)
                cur_agg = active_cfg.get("agg", "mean")
                
                fig = None
                
                try:
                    if cur_chart == "Histogram":
                        fig = px.histogram(
                            df,
                            x=col_list[0],
                            marginal="box",
                            title=cur_title,
                            opacity=0.85
                        )
                    elif cur_chart == "Density Curve":
                        fig = ff.create_distplot(
                            [df[col_list[0]].dropna().values],
                            group_labels=[col_list[0]],
                            show_hist=True,
                            show_rug=False
                        )
                        fig.update_layout(title_text=cur_title)
                    elif cur_chart == "Box Plot":
                        fig = px.box(
                            df,
                            y=col_list[0],
                            points="all",
                            title=cur_title
                        )
                    elif cur_chart == "Violin Plot":
                        fig = px.violin(
                            df,
                            y=col_list[0],
                            box=True,
                            points="all",
                            title=cur_title
                        )
                    elif cur_chart == "Cumulative (ECDF)":
                        fig = px.ecdf(
                            df,
                            x=col_list[0],
                            title=cur_title
                        )
                    elif cur_chart == "Bar Chart":
                        val_counts = df[col_list[0]].value_counts().reset_index()
                        val_counts.columns = [col_list[0], "Frequency"]
                        fig = px.bar(
                            val_counts,
                            x=col_list[0],
                            y="Frequency",
                            text="Frequency",
                            title=cur_title,
                            color="Frequency",
                            color_continuous_scale="Viridis"
                        )
                    elif cur_chart == "Pie Chart":
                        val_counts = df[col_list[0]].value_counts().reset_index().head(12)
                        val_counts.columns = [col_list[0], "Count"]
                        fig = px.pie(
                            val_counts,
                            names=col_list[0],
                            values="Count",
                            hole=0.45,
                            title=cur_title
                        )
                    elif cur_chart == "Scatter Plot":
                        trend_arg = "ols" if cur_trend else None
                        fig = px.scatter(
                            df,
                            x=col_list[0],
                            y=col_list[1],
                            trendline=trend_arg,
                            title=cur_title,
                            opacity=0.85
                        )
                        fig.update_traces(marker=dict(size=9, line=dict(width=0.8, color='rgba(255,255,255,0.7)')))
                    elif cur_chart == "Line Chart":
                        sort_df = df.sort_values(by=col_list[0])
                        fig = px.line(
                            sort_df,
                            x=col_list[0],
                            y=col_list[1],
                            title=cur_title
                        )
                    elif cur_chart == "Area Chart":
                        sort_df = df.sort_values(by=col_list[0])
                        fig = px.area(
                            sort_df,
                            x=col_list[0],
                            y=col_list[1],
                            title=cur_title
                        )
                    elif cur_chart == "2D Density Heatmap":
                        fig = px.density_contour(
                            df,
                            x=col_list[0],
                            y=col_list[1],
                            title=cur_title
                        )
                        fig.update_traces(contours_coloring="fill", contours_showlabels=True)
                    elif cur_chart == "Box Plot by Category":
                        cat_c = col_list[0] if get_col_type(df[col_list[0]]) == "Categorical" else col_list[1]
                        num_c = col_list[1] if cat_c == col_list[0] else col_list[0]
                        fig = px.box(
                            df,
                            x=cat_c,
                            y=num_c,
                            color=cat_c,
                            points="outliers",
                            title=cur_title
                        )
                    elif cur_chart == "Violin Plot by Category":
                        cat_c = col_list[0] if get_col_type(df[col_list[0]]) == "Categorical" else col_list[1]
                        num_c = col_list[1] if cat_c == col_list[0] else col_list[0]
                        fig = px.violin(
                            df,
                            x=cat_c,
                            y=num_c,
                            color=cat_c,
                            box=True,
                            points="all",
                            title=cur_title
                        )
                    elif cur_chart == "Strip Plot":
                        cat_c = col_list[0] if get_col_type(df[col_list[0]]) == "Categorical" else col_list[1]
                        num_c = col_list[1] if cat_c == col_list[0] else col_list[0]
                        fig = px.strip(
                            df,
                            x=cat_c,
                            y=num_c,
                            color=cat_c,
                            title=cur_title
                        )
                    elif cur_chart == "Category Bar (Aggregated)":
                        cat_c = col_list[0] if get_col_type(df[col_list[0]]) == "Categorical" else col_list[1]
                        num_c = col_list[1] if cat_c == col_list[0] else col_list[0]
                        agg_df = df.groupby(cat_c)[num_c].agg(cur_agg).reset_index()
                        fig = px.bar(
                            agg_df,
                            x=cat_c,
                            y=num_c,
                            color=num_c,
                            text_auto='.2f',
                            title=f"{cur_title} ({cur_agg.upper()})"
                        )
                    elif cur_chart == "Contingency Heatmap":
                        ct = pd.crosstab(df[col_list[0]], df[col_list[1]])
                        fig = px.imshow(
                            ct,
                            text_auto=True,
                            aspect="auto",
                            color_continuous_scale="Viridis",
                            title=cur_title
                        )
                    elif cur_chart == "Grouped Bar Chart":
                        ct_long = df.groupby([col_list[0], col_list[1]]).size().reset_index(name='Count')
                        fig = px.bar(
                            ct_long,
                            x=col_list[0],
                            y='Count',
                            color=col_list[1],
                            barmode='group',
                            title=cur_title
                        )
                    elif cur_chart == "Sunburst Chart":
                        cat_items = [c for c in col_list if get_col_type(df[c]) == "Categorical"]
                        if not cat_items:
                            cat_items = col_list
                        fig = px.sunburst(
                            df,
                            path=cat_items,
                            title=cur_title
                        )
                    elif cur_chart == "3D Scatter Plot":
                        fig = px.scatter_3d(
                            df,
                            x=col_list[0],
                            y=col_list[1],
                            z=col_list[2],
                            color=col_list[2],
                            opacity=0.85,
                            title=cur_title
                        )
                        fig.update_traces(marker=dict(size=5, line=dict(width=0.5, color='rgba(255,255,255,0.5)')))
                    elif cur_chart == "Bubble Chart":
                        size_vals = np.abs(df[col_list[2]].fillna(df[col_list[2]].median()))
                        fig = px.scatter(
                            df,
                            x=col_list[0],
                            y=col_list[1],
                            size=size_vals,
                            color=col_list[2],
                            title=cur_title,
                            opacity=0.85
                        )
                        fig.update_traces(marker=dict(line=dict(width=0.8, color='rgba(255,255,255,0.7)')))
                    elif cur_chart == "Color Scatter Plot":
                        cat_c = [c for c in col_list if get_col_type(df[c]) == "Categorical"][0]
                        num_cs = [c for c in col_list if c != cat_c]
                        df_plot = df.copy()
                        df_plot[cat_c] = df_plot[cat_c].astype(str)
                        fig = px.scatter(
                            df_plot,
                            x=num_cs[0],
                            y=num_cs[1],
                            color=cat_c,
                            title=cur_title,
                            opacity=0.85
                        )
                        fig.update_traces(marker=dict(size=9, line=dict(width=0.8, color='rgba(255,255,255,0.7)')))
                    elif cur_chart == "Color Scatter Plot (Continuous)":
                        fig = px.scatter(
                            df,
                            x=col_list[0],
                            y=col_list[1],
                            color=col_list[2],
                            title=cur_title,
                            opacity=0.85
                        )
                        fig.update_traces(marker=dict(size=9, line=dict(width=0.8, color='rgba(255,255,255,0.7)')))
                    elif cur_chart == "Faceted Scatter Plot":
                        cat_c = [c for c in col_list if get_col_type(df[c]) == "Categorical"][0]
                        num_cs = [c for c in col_list if c != cat_c]
                        df_plot = df.copy()
                        df_plot[cat_c] = df_plot[cat_c].astype(str)
                        fig = px.scatter(
                            df_plot,
                            x=num_cs[0],
                            y=num_cs[1],
                            facet_col=cat_c,
                            color=cat_c,
                            title=cur_title
                        )
                        fig.update_traces(marker=dict(size=9, line=dict(width=0.8, color='rgba(255,255,255,0.7)')))
                    elif cur_chart == "Treemap":
                        cat_items = [c for c in col_list if get_col_type(df[c]) == "Categorical"]
                        num_items = [c for c in col_list if get_col_type(df[c]) == "Numeric"]
                        val_arg = num_items[0] if num_items else None
                        fig = px.treemap(
                            df,
                            path=cat_items if cat_items else col_list,
                            values=val_arg,
                            title=cur_title
                        )
                    elif cur_chart == "Parallel Categories":
                        fig = px.parallel_categories(
                            df[col_list],
                            title=cur_title
                        )
                    elif cur_chart == "2-Category Bar (Aggregated)":
                        num_c = [c for c in col_list if get_col_type(df[c]) == "Numeric"][0]
                        cat_cs = [c for c in col_list if c != num_c]
                        agg_df = df.groupby(cat_cs)[num_c].agg(cur_agg).reset_index()
                        fig = px.bar(
                            agg_df,
                            x=cat_cs[0],
                            y=num_c,
                            color=cat_cs[1],
                            barmode='group',
                            title=f"{cur_title} ({cur_agg.upper()})"
                        )

                    if fig:
                        fig = apply_plotly_theme(fig, selected_palette)
                        fig.update_layout(height=cur_height)
                        st.plotly_chart(fig, config=PLOTLY_CONFIG)
                        
                        st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 18px 0;'>", unsafe_allow_html=True)
                        st.markdown("<div style='font-size: 1.05rem; font-weight: 700; margin-bottom: 12px;'>💾 Export & Email Dispatch Center</div>", unsafe_allow_html=True)
                        
                        exp_c1, exp_c2, exp_c3 = st.columns(3)
                        
                        with exp_c1:
                            try:
                                png_bytes = fig.to_image(format="png", width=1200, height=700, scale=2)
                                st.download_button(
                                    label="📥 Download PNG Image",
                                    data=png_bytes,
                                    file_name=f"DataVortex_{cur_chart.replace(' ', '_')}.png",
                                    mime="image/png"
                                )
                            except Exception as e:
                                st.error(f"PNG Generation Notice: {e}")
                        
                        with exp_c2:
                            try:
                                pdf_bytes = create_pdf_report(fig, df, col_list, cur_chart, cur_title)
                                st.download_button(
                                    label="📄 Download PDF Report",
                                    data=pdf_bytes,
                                    file_name=f"DataVortex_Report_{cur_chart.replace(' ', '_')}.pdf",
                                    mime="application/pdf"
                                )
                            except Exception as e:
                                st.error(f"PDF Generation Error: {e}")
                        
                        with exp_c3:
                            open_mail_modal = st.button("✉️ Email Visualization / Report")
                        
                        if open_mail_modal or st.session_state.get("show_mail_box", False):
                            st.session_state["show_mail_box"] = True
                            st.markdown("<div style='background: rgba(17, 24, 39, 0.75); border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 14px; padding: 18px; margin-top: 15px;'>", unsafe_allow_html=True)
                            st.markdown("<div style='font-weight: 700; color: #a5b4fc; margin-bottom: 10px;'>📧 Dispatch Visualization via SMTP Email</div>", unsafe_allow_html=True)
                            
                            m_col1, m_col2 = st.columns(2)
                            with m_col1:
                                target_recipient = st.text_input("Recipient Email Address:", placeholder="client@example.com")
                                mail_subject = st.text_input("Email Subject:", value=f"DataVortex EDA Report: {cur_title}")
                            with m_col2:
                                attach_choice = st.selectbox("Attachment Payload:", ["Both PNG & PDF Report", "PDF Report Only", "PNG Image Only"])
                            
                            mail_body_auto = f"Hello,\n\nPlease find attached the analytical report and visualization for '{cur_title}' generated by DataVortex AI.\n\nBest regards,\nData Analytics Team"
                            
                            btn_send_mail = st.button("Send Email", type="primary")
                            
                            if btn_send_mail:
                                if not target_recipient or "@" not in target_recipient:
                                    st.error("Please provide a valid Recipient Email Address.")
                                else:
                                    with st.spinner("Connecting to SMTP server and transmitting payload..."):
                                        try:
                                            attachments_list = []
                                            png_payload = fig.to_image(format="png", width=1200, height=700, scale=2)
                                            pdf_payload = create_pdf_report(fig, df, col_list, cur_chart, cur_title)
                                            
                                            if attach_choice in ["Both PNG & PDF Report", "PNG Image Only"]:
                                                attachments_list.append((f"Visualization_{cur_chart.replace(' ', '_')}.png", png_payload, "image/png"))
                                            if attach_choice in ["Both PNG & PDF Report", "PDF Report Only"]:
                                                attachments_list.append((f"Report_{cur_chart.replace(' ', '_')}.pdf", pdf_payload, "application/pdf"))
                                                
                                            send_email_with_attachments(
                                                recipient_email=target_recipient,
                                                subject=mail_subject,
                                                body_text=mail_body_auto,
                                                attachments=attachments_list
                                            )
                                            st.success(f"Email successfully dispatched to {target_recipient} with {len(attachments_list)} attachment(s)!")
                                        except Exception as mail_err:
                                            st.error(f"SMTP Transmission Failed: {str(mail_err)}")
                            st.markdown("</div>", unsafe_allow_html=True)
                except Exception as viz_err:
                    st.error(f"Visualization Rendering Exception: {viz_err}")

    elif active_tab == "🤖 AI Dataset Consultant":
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

if __name__ == "__main__":
    st.set_page_config(
        page_title="DataVortex AI | Intelligent EDA Suite",
        page_icon="🌌",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    main()
