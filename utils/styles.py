import streamlit as st

def inject_custom_css():
    """Injects full custom CSS: Times New Roman, dark glassmorphism, 3D cover flow, sidebar."""
    css = """
    <style>
    /* ─── Google Fonts Fallback (Times New Roman is native on all OSes) ─── */
    * { box-sizing: border-box; }

    /* ─── Global Font & Background ─── */
    html, body, [class*="css"], [class*="st-"],
    div, span, p, a, h1, h2, h3, h4, h5, h6,
    label, button, input, select, textarea, th, td, li {
        font-family: 'Times New Roman', Times, Georgia, serif !important;
    }

    .stApp {
        background-color: #0F172A !important;
        color: #F8FAFC !important;
    }

    /* ─── Main Content Area ─── */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 4rem !important;
        max-width: 1200px !important;
    }

    /* ─── Sidebar ─── */
    section[data-testid="stSidebar"] {
        background-color: #0C1628 !important;
        border-right: 1px solid rgba(6,182,212,0.15) !important;
    }
    section[data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }
    /* Sidebar nav buttons */
    section[data-testid="stSidebar"] .stButton > button {
        background: transparent !important;
        border: none !important;
        border-radius: 8px !important;
        color: #CBD5E1 !important;
        text-align: left !important;
        padding: 7px 12px !important;
        font-size: 0.9rem !important;
        font-weight: normal !important;
        box-shadow: none !important;
        width: 100% !important;
        transition: background 0.2s ease, color 0.2s ease !important;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(6,182,212,0.12) !important;
        color: #38BDF8 !important;
        transform: none !important;
        box-shadow: none !important;
    }

    /* ─── Brand Header ─── */
    .brand-header {
        background: linear-gradient(135deg, rgba(37,99,235,0.15), rgba(6,182,212,0.12));
        border: 1px solid rgba(6,182,212,0.25);
        border-radius: 16px;
        padding: 22px 28px;
        margin-bottom: 24px;
        backdrop-filter: blur(12px);
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 12px;
    }
    .brand-title {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(90deg, #38BDF8, #818CF8, #06B6D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0 0 4px;
        line-height: 1.2;
    }
    .brand-subtitle {
        color: #94A3B8;
        font-size: 0.95rem;
        margin-bottom: 4px;
    }

    /* ─── Glassmorphism Cards ─── */
    .glass-card {
        background: rgba(30,41,59,0.75);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.25);
        transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    }
    .glass-card:hover {
        transform: translateY(-3px);
        border-color: rgba(6,182,212,0.4);
        box-shadow: 0 12px 40px rgba(6,182,212,0.15);
    }

    /* ─── Stat Card ─── */
    .stat-card {
        background: linear-gradient(135deg, rgba(30,41,59,0.9), rgba(15,23,42,0.9));
        border: 1px solid rgba(99,102,241,0.25);
        border-radius: 14px;
        padding: 18px 14px;
        text-align: center;
        transition: all 0.3s ease;
        margin-bottom: 8px;
    }
    .stat-card:hover {
        border-color: #06B6D4;
        box-shadow: 0 0 20px rgba(6,182,212,0.2);
    }
    .stat-value {
        font-size: 2rem;
        font-weight: bold;
        color: #38BDF8;
        margin: 6px 0;
        line-height: 1.1;
    }
    .stat-label {
        color: #94A3B8;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.8px;
    }

    /* ─── Buttons (main content area) ─── */
    .stButton > button {
        background: linear-gradient(135deg, #2563EB 0%, #6366F1 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 8px 20px !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        transition: all 0.25s ease !important;
        box-shadow: 0 4px 14px rgba(37,99,235,0.35) !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #06B6D4 0%, #2563EB 100%) !important;
        box-shadow: 0 6px 20px rgba(6,182,212,0.45) !important;
        transform: translateY(-2px) !important;
    }
    .stButton > button:active {
        transform: translateY(0px) !important;
    }

    /* ─── Cover Flow Cards ─── */
    .cover-flow-card {
        background: linear-gradient(145deg, #1E293B, #0F172A);
        border: 1px solid rgba(56,189,248,0.18);
        border-radius: 16px;
        padding: 20px;
        min-height: 200px;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        gap: 8px;
        cursor: pointer;
        transition: transform 0.35s ease, border-color 0.35s ease, box-shadow 0.35s ease;
        box-shadow: 0 8px 24px rgba(0,0,0,0.4);
        margin-bottom: 4px;
    }
    .cover-flow-card:hover {
        transform: scale(1.03) rotateY(-4deg);
        border-color: #06B6D4;
        box-shadow: 0 14px 35px rgba(6,182,212,0.35);
    }
    .cover-flow-icon {
        font-size: 2.4rem;
        line-height: 1;
    }
    .cover-flow-title {
        font-size: 1.05rem;
        font-weight: bold;
        color: #F1F5F9;
    }
    .cover-flow-desc {
        font-size: 0.82rem;
        color: #94A3B8;
        line-height: 1.5;
    }

    /* ─── Badge Pills ─── */
    .cover-flow-badge {
        display: inline-block;
        background: rgba(37,99,235,0.25);
        border: 1px solid #2563EB;
        color: #38BDF8;
        font-size: 0.7rem;
        padding: 2px 8px;
        border-radius: 20px;
        text-transform: uppercase;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 4px;
    }

    /* ─── Inputs ─── */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stNumberInput > div > div > input {
        background-color: #1E293B !important;
        color: #F1F5F9 !important;
        border: 1px solid rgba(255,255,255,0.12) !important;
        border-radius: 8px !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #06B6D4 !important;
        box-shadow: 0 0 10px rgba(6,182,212,0.25) !important;
    }
    .stSelectbox > div > div {
        background-color: #1E293B !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 8px !important;
        color: #F1F5F9 !important;
    }

    /* ─── Progress Bar ─── */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #2563EB, #06B6D4, #6366F1) !important;
        border-radius: 99px !important;
    }

    /* ─── Tabs ─── */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #1E293B !important;
        border-radius: 12px !important;
        padding: 4px !important;
        gap: 4px !important;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: #94A3B8 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #2563EB, #6366F1) !important;
        color: #FFFFFF !important;
    }

    /* ─── Dataframe / Table ─── */
    .stDataFrame, div[data-testid="stDataFrame"] {
        background-color: #1E293B !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        overflow: hidden;
    }

    /* ─── Expander ─── */
    .streamlit-expanderHeader {
        background-color: #1E293B !important;
        border-radius: 10px !important;
        color: #F1F5F9 !important;
        border: 1px solid rgba(6,182,212,0.2) !important;
    }

    /* ─── Alerts / Messages ─── */
    .stSuccess { background-color: rgba(16,185,129,0.15) !important; border-left-color: #10B981 !important; }
    .stWarning { background-color: rgba(245,158,11,0.15) !important; border-left-color: #F59E0B !important; }
    .stError   { background-color: rgba(239,68,68,0.15)  !important; border-left-color: #EF4444 !important; }
    .stInfo    { background-color: rgba(6,182,212,0.15)  !important; border-left-color: #06B6D4 !important; }

    /* ─── Slider ─── */
    .stSlider [data-testid="stSlider"] > div > div > div {
        background: linear-gradient(90deg, #2563EB, #06B6D4) !important;
    }

    /* ─── Scrollbar ─── */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #0F172A; }
    ::-webkit-scrollbar-thumb { background: #334155; border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: #06B6D4; }

    /* ─── Chat Container ─── */
    .chat-container {
        background: rgba(30,41,59,0.95);
        border: 1px solid rgba(99,102,241,0.4);
        border-radius: 14px;
        padding: 16px 20px;
        box-shadow: 0 10px 40px rgba(99,102,241,0.2);
    }

    /* ─── Footer ─── */
    footer { visibility: hidden; }
    #MainMenu { visibility: hidden; }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
