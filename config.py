import os
from dotenv import load_dotenv

load_dotenv()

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

.js-plotly-plot .plotly .modebar {
    top: 8px !important;
    right: 12px !important;
    background: rgba(15, 23, 42, 0.85) !important;
    border-radius: 8px !important;
    padding: 4px 8px !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    backdrop-filter: blur(8px) !important;
}

.js-plotly-plot .plotly .modebar-btn path {
    fill: #94a3b8 !important;
}

.js-plotly-plot .plotly .modebar-btn:hover path {
    fill: #818cf8 !important;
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
    'displayModeBar': True,
    'displaylogo': False,
    'modeBarButtonsToRemove': ['lasso2d', 'select2d'],
    'toImageButtonOptions': {
        'format': 'png',
        'filename': 'DataVortex_Visualization',
        'height': 700,
        'width': 1200,
        'scale': 2
    }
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
