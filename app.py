import os
import streamlit as st

# ── Page config MUST be first ────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Recruitment Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://github.com",
        "Report a bug": "https://github.com",
        "About": "# AI Recruitment Platform v3.0\nBuilt with Python, Streamlit & Scikit-learn"
    }
)

# ── Imports ───────────────────────────────────────────────────────────────────
from utils.styles import inject_custom_css
from utils.helpers import generate_ai_chat_response

from modules.parser           import render_resume_parser_module
from modules.classifier       import render_resume_classifier_module
from modules.recommender      import render_job_recommender_module
from modules.matcher          import render_resume_matcher_module
from modules.ranking          import render_candidate_ranking_module
from modules.skill_gap        import render_skill_gap_module
from modules.interview        import render_interview_prediction_module
from modules.success          import render_success_prediction_module
from modules.salary           import render_salary_prediction_module
from modules.dashboard        import render_recruiter_dashboard_module
from modules.ai_recommendation import render_ai_recommendation_module
from modules.about            import render_about_project_module
from modules.settings         import render_settings_module
from modules.profile          import render_profile_module

# ── Inject custom CSS (Times New Roman + dark glassmorphism) ──────────────────
inject_custom_css()

# ── Session state ─────────────────────────────────────────────────────────────
if "current_module" not in st.session_state:
    st.session_state.current_module = "Home"
if "chat_open" not in st.session_state:
    st.session_state.chat_open = False
if "notifications" not in st.session_state:
    st.session_state.notifications = [
        "🟢 New candidate Dr. Rajesh Kumar (95% match) shortlisted for AI Engineer role.",
        "📬 Candidate Ananya Deshmukh completed technical assessment — Score: 91%.",
        "💰 Salary model retrained successfully with latest market data.",
        "🔔 Interview scheduled for Vikramaditya Rao on Aug 10, 2026 at 11:00 AM.",
    ]

# ── All navigation modules ────────────────────────────────────────────────────
NAV_ITEMS = [
    ("🏠", "Home"),
    ("📄", "Resume Parser"),
    ("🏷️", "Resume Classifier"),
    ("🎯", "Job Recommendation"),
    ("⚡", "Resume Matching"),
    ("📊", "Candidate Ranking"),
    ("🔍", "Skill Gap Analysis"),
    ("🎙️", "Interview Prediction"),
    ("📈", "Success Prediction"),
    ("💰", "Salary Prediction"),
    ("📉", "Recruiter Dashboard"),
    ("🤖", "AI Recommendation"),
    ("ℹ️", "About Project"),
    ("👤", "Profile"),
    ("⚙️", "Settings"),
]

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    # Logo + Branding
    st.markdown("""
        <div style='text-align:center; padding:12px 0 8px;'>
            <div style='font-size:3rem;'>🤖</div>
            <div style='font-size:1.25rem; font-weight:bold;
                        background:linear-gradient(90deg,#38BDF8,#06B6D4);
                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;'>
                AI Recruitment
            </div>
            <div style='color:#94A3B8; font-size:0.78rem; letter-spacing:1px;'>
                NEXT-GEN TALENT PLATFORM
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Notification bell
    n_count = len(st.session_state.notifications)
    with st.expander(f"🔔 Notifications  ({n_count})", expanded=False):
        for note in st.session_state.notifications:
            st.markdown(
                f"<div style='background:rgba(37,99,235,0.1); border-left:3px solid #06B6D4; "
                f"padding:8px 10px; border-radius:6px; margin:4px 0; font-size:0.85rem;'>{note}</div>",
                unsafe_allow_html=True
            )
        if st.button("✔ Clear All", key="clear_notifs"):
            st.session_state.notifications = []
            st.rerun()

    st.markdown("---")
    st.markdown("<div style='color:#94A3B8; font-size:0.75rem; text-transform:uppercase; letter-spacing:1px; padding-left:4px;'>Navigation</div>", unsafe_allow_html=True)

    for icon, label in NAV_ITEMS:
        is_active = st.session_state.current_module == label
        btn_style = (
            "background:linear-gradient(90deg, rgba(37,99,235,0.3), rgba(6,182,212,0.2)); "
            "border-left:3px solid #06B6D4;"
        ) if is_active else ""
        st.markdown(
            f"<div style='{btn_style} padding:6px 10px; border-radius:8px; margin:2px 0;'></div>",
            unsafe_allow_html=True
        )
        if st.button(f"{icon}  {label}", key=f"nav_{label}", use_container_width=True):
            st.session_state.current_module = label
            st.rerun()

    st.markdown("---")
    # Quick info footer
    st.markdown("""
        <div style='font-size:0.75rem; color:#475569; text-align:center; padding:4px 0;'>
            <div>v3.0 Production Ready</div>
            <div style='margin-top:2px;'>Font: <b style='color:#94A3B8;'>Times New Roman</b></div>
            <div style='margin-top:2px;'>Python 3.13 · Streamlit · Scikit-learn</div>
        </div>
    """, unsafe_allow_html=True)

# ── Header Bar ────────────────────────────────────────────────────────────────
st.markdown("""
    <div class='brand-header'>
        <div>
            <h1 class='brand-title'>AI Recruitment Platform</h1>
            <div class='brand-subtitle'>
                Automated Resume Parsing · Semantic Matching · Predictive ML Analytics · AI Candidate Recommendations
            </div>
            <div style='margin-top:10px; display:flex; flex-wrap:wrap; gap:6px;'>
                <span class='cover-flow-badge'>spaCy NER</span>
                <span class='cover-flow-badge'>SBERT Embeddings</span>
                <span class='cover-flow-badge'>FAISS Vector Search</span>
                <span class='cover-flow-badge'>XGBoost</span>
                <span class='cover-flow-badge'>LightGBM Ranker</span>
                <span class='cover-flow-badge'>Scikit-learn</span>
                <span class='cover-flow-badge'>MLflow</span>
                <span class='cover-flow-badge'>FastAPI</span>
                <span class='cover-flow-badge'>Plotly</span>
            </div>
        </div>
        <div style='text-align:right;'>
            <span class='cover-flow-badge' style='font-size:0.85rem; background:rgba(16,185,129,0.2); border-color:#10b981; color:#34d399;'>
                v3.0 Production Ready
            </span>
            <div style='color:#94A3B8; font-size:0.8rem; margin-top:6px;'>Akash Sharma · Recruiter</div>
        </div>
    </div>
""", unsafe_allow_html=True)

# ── Cover Flow Home ───────────────────────────────────────────────────────────
def render_cover_flow_landing():
    st.markdown("### 🚀 Platform Modules — Interactive Cover Flow")
    st.markdown(
        "<p class='brand-subtitle'>Click any module card below to launch its AI recruitment engine. "
        "Each module is powered by a specific ML/NLP algorithm.</p>",
        unsafe_allow_html=True
    )

    # Stats bar at the top
    s1, s2, s3, s4 = st.columns(4)
    for col, (val, lbl, color) in zip(
        [s1, s2, s3, s4],
        [
            ("247", "Resumes Processed", "#38BDF8"),
            ("91%", "Avg Match Score",   "#06B6D4"),
            ("18",  "Successful Hires",  "#34d399"),
            ("₹12.8L", "Avg Salary Offered", "#818cf8"),
        ]
    ):
        with col:
            st.markdown(
                f"<div class='stat-card'>"
                f"<div class='stat-value' style='color:{color};'>{val}</div>"
                f"<div class='stat-label'>{lbl}</div></div>",
                unsafe_allow_html=True
            )

    st.markdown("---")

    cards_data = [
        ("📄", "1. Resume Parsing",       "spaCy NER",        "Extract skills, education & experience using spaCy NER + pdfplumber/python-docx.",  "Resume Parser"),
        ("🏷️", "2. Resume Classification","TF-IDF + BERT",    "Classify resumes into AI/ML/Web/HR domains using TF-IDF + Logistic Regression.",    "Resume Classifier"),
        ("🎯", "3. Job Recommendation",   "SBERT",            "Recommend roles via Sentence-BERT embeddings & cosine similarity.",                  "Job Recommendation"),
        ("⚡", "4. Resume-to-Job Match",  "FAISS + SBERT",    "Semantic match score (%) using SBERT + FAISS nearest-neighbor vector search.",       "Resume Matching"),
        ("📊", "5. Candidate Ranking",    "LightGBM Ranker",  "LightGBM Ranker / XGBoost with multi-factor weighted scoring formula.",              "Candidate Ranking"),
        ("🔍", "6. Skill Gap Analysis",   "ESCO Taxonomy",    "ESCO/O*NET skill taxonomy + set-difference visualization & course links.",           "Skill Gap Analysis"),
        ("🎙️", "7. Interview Prediction","XGBoost",          "XGBoost / Random Forest predicting interview pass probability (%).",                  "Interview Prediction"),
        ("📈", "8. Success Prediction",   "Random Forest",    "High-performer classification using feature-engineered historical hire data.",        "Success Prediction"),
        ("💰", "9. Salary Prediction",    "XGBoost Regressor","XGBoost Regressor estimating market compensation in ₹ LPA.",                         "Salary Prediction"),
        ("📉", "10. Recruiter Dashboard", "Plotly Analytics", "Interactive Plotly telemetry: hiring funnel, skill distribution, monthly velocity.",  "Recruiter Dashboard"),
        ("🤖", "11. AI Recommendation",  "FAISS + Hybrid",   "Hybrid recommender: FAISS vector search + collaborative filtering.",                  "AI Recommendation"),
        ("ℹ️", "12. About & Tech Stack",  "MLOps + Docs",     "Full tech breakdown, build order, MLflow/Docker MLOps, and project report.",          "About Project"),
    ]

    cols = st.columns(3)
    for idx, (icon, title, tag, desc, module) in enumerate(cards_data):
        with cols[idx % 3]:
            st.markdown(f"""
                <div class='cover-flow-card'>
                    <span class='cover-flow-badge'>{tag}</span>
                    <div class='cover-flow-icon'>{icon}</div>
                    <div class='cover-flow-title'>{title}</div>
                    <div class='cover-flow-desc'>{desc}</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button(f"Launch →  {title.split('. ',1)[-1]}", key=f"cf_{idx}", use_container_width=True):
                st.session_state.current_module = module
                st.rerun()

# ── Main Router ───────────────────────────────────────────────────────────────
MODULE = st.session_state.current_module

ROUTER = {
    "Home":                   render_cover_flow_landing,
    "Resume Parser":          render_resume_parser_module,
    "Resume Classifier":      render_resume_classifier_module,
    "Job Recommendation":     render_job_recommender_module,
    "Resume Matching":        render_resume_matcher_module,
    "Candidate Ranking":      render_candidate_ranking_module,
    "Skill Gap Analysis":     render_skill_gap_module,
    "Interview Prediction":   render_interview_prediction_module,
    "Success Prediction":     render_success_prediction_module,
    "Salary Prediction":      render_salary_prediction_module,
    "Recruiter Dashboard":    render_recruiter_dashboard_module,
    "AI Recommendation":      render_ai_recommendation_module,
    "About Project":          render_about_project_module,
    "Profile":                render_profile_module,
    "Settings":               render_settings_module,
}

render_fn = ROUTER.get(MODULE, render_cover_flow_landing)
render_fn()

# ── Floating AI Assistant ─────────────────────────────────────────────────────
st.markdown("---")
with st.expander("💬  AI Recruitment Co-Pilot  —  Ask me anything", expanded=False):
    st.markdown("<div class='chat-container'>", unsafe_allow_html=True)
    st.markdown("#### 🤖 Recruitment AI Assistant")
    st.caption("Powered by rule-based NLP engine · Upgrade to OpenAI/Gemini in Settings for full GPT responses")

    q1, q2, q3, q4 = st.columns(4)
    quick_query = ""
    with q1:
        if st.button("🏆 Recommend Top Candidates", key="qp1"):
            quick_query = "Recommend top candidates"
    with q2:
        if st.button("🔍 Explain Skill Gap", key="qp2"):
            quick_query = "Explain skill gap analysis"
    with q3:
        if st.button("📋 Generate Interview Qs", key="qp3"):
            quick_query = "Generate interview questions for AI Engineer"
    with q4:
        if st.button("📄 Summarize Resume", key="qp4"):
            quick_query = "Summarize candidate resume"

    user_input = st.text_input(
        "Ask the AI assistant...",
        value=quick_query,
        placeholder="e.g.  Who is the best candidate for ML Engineer role?",
        key="ai_chat_input"
    )

    if user_input and user_input.strip():
        with st.spinner("Thinking..."):
            ai_resp = generate_ai_chat_response(user_input)
        st.markdown(ai_resp)

    st.markdown("</div>", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
    <div style='text-align:center; padding:24px 0 8px; color:#475569; font-size:0.8rem;'>
        <div>© 2026 AI Recruitment Platform · Built with Python 3.13, Streamlit, Scikit-learn, XGBoost, Plotly</div>
        <div style='margin-top:4px;'>Font: <b>Times New Roman</b> · Theme: Dark Glassmorphism · Version 3.0</div>
    </div>
""", unsafe_allow_html=True)
