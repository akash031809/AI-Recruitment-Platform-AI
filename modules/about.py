import os
import streamlit as st

TECH_STACK_MD = """
### Core Stack
| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| Backend | FastAPI / Flask (FastAPI preferred for async + auto docs) |
| Frontend | Streamlit (rapid prototyping) / React (production UI) |
| Database | PostgreSQL (structured) + MongoDB / Elasticsearch (unstructured) |
| Vector DB | FAISS, Pinecone, or Weaviate (semantic search) |

---

### Module-by-Module Tool Breakdown

#### 1. Resume Parsing & Extraction
- **PyMuPDF / pdfplumber / python-docx** — File text extraction
- **spaCy NER** — Named Entity Recognition (names, skills, education, experience)
- **pyresparser / fine-tuned BERT NER** — Pretrained resume parsing models
- **Regex** — Email, phone number, date extraction

#### 2. Resume Classification
- **Scikit-learn** — TF-IDF + Logistic Regression / SVM (baseline)
- **Hugging Face Transformers** — BERT / DistilBERT fine-tuned (higher accuracy)
- **Datasets library** — Standardized training datasets

#### 3. Job Role Recommendation
- **Sentence-BERT (SBERT)** — Semantic embeddings for resumes and job descriptions
- **Cosine Similarity / Classifier** — Trained on labeled role datasets

#### 4. Resume-to-Job Matching
- **SBERT / OpenAI / Anthropic Embeddings** — Dense semantic similarity
- **FAISS** — Fast approximate nearest-neighbor search across large pools

#### 5. Candidate Ranking
- **LightGBM Ranker / XGBoost Ranker / RankNet** — Learning-to-Rank models
- **Weighted Scoring** — Combining skill match, experience, education

#### 6. Skill Gap Analysis
- **spaCy NER + ESCO / O*NET Taxonomy** — Skills ontology extraction
- **Set Difference Visualization** — Required vs. candidate skill gap chart

#### 7. Interview Performance Prediction
- **XGBoost / Random Forest** — Trained on historical interview data
- **librosa** — Audio feature extraction (optional, voice/tone analysis)
- **OpenCV** — Facial/behavioral analysis (optional, sensitive use case)

#### 8. Candidate Success Prediction
- **XGBoost, Random Forest, Logistic Regression** — Classification on hire outcomes
- **Feature Engineering** — Derived from historical performance records

#### 9. Salary Prediction
- **XGBoost Regressor / Random Forest Regressor** — Regression on salary data
- **Neural Network (optional)** — For complex feature interactions
- **Features** — Role, location, experience, skills, education

#### 10. Recruiter Analytics Dashboard
- **Streamlit / Dash** — Rapid dashboard builds
- **Plotly / Matplotlib / Seaborn** — Interactive chart visualizations
- **Power BI / Tableau** — No-code option for enterprise use

#### 11. AI Candidate Recommendation System
- **Hybrid Recommender** — Content-based (skills/embeddings) + Collaborative Filtering (recruiter feedback)
- **Libraries** — `surprise`, LightFM, or custom neural recommenders

---

### MLOps & Supporting Tools
| Tool | Purpose |
|---|---|
| MLflow | Experiment tracking, model versioning |
| Docker | Containerization & reproducible environments |
| Apache Airflow / Prefect | Pipeline orchestration for complex data flows |
| Git / GitHub | Version control |
| Jupyter / Colab | Experimentation & model development |

---

### Recommended Build Order
```
1. Resume Parsing         ← Foundation for all other modules
2. Resume Classification  ← Requires parsed text
3. Resume-to-Job Matching ← Core matching engine
4. Candidate Ranking      ← Uses matching + parsing outputs
5. Skill Gap Analysis     ← Uses skill extraction outputs
6. Interview Prediction   ← Requires historical labeled data
7. Success Prediction     ← Requires historical hire outcomes
8. Salary Prediction      ← Requires market/dataset
9. Dashboard / Recommender ← Aggregates all outputs last
```
"""

def render_about_project_module():
    st.markdown("## ℹ️ Module 12: About Project & Documentation")
    st.markdown("<p class='brand-subtitle'>Comprehensive technical documentation, tool breakdown, system architecture flow, project report, and presentation deck.</p>", unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4 = st.tabs(["📌 Overview & Architecture", "🛠️ Tech Stack & Tools", "📄 Project Report", "📊 Presentation Deck"])
    
    with tab1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### 📌 Project Abstract")
        st.markdown(
            "The **AI Recruitment Platform** automates and optimizes end-to-end talent acquisition pipelines by applying "
            "Natural Language Processing (NLP), Machine Learning predictive analytics, vector similarity matching, "
            "and interactive data visualizations."
        )
        st.markdown("</div>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        with col1:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("### 🛠️ Core Technology Stack")
            items = [
                ("Frontend & Interface", "Streamlit, HTML5, Custom CSS, Plotly"),
                ("Typography", "Times New Roman (Design System)"),
                ("Language", "Python 3.10+, Pandas, NumPy"),
                ("NLP", "spaCy, NLTK, SBERT, Regex, pyresparser"),
                ("ML Frameworks", "Scikit-learn, XGBoost, LightGBM, HuggingFace"),
                ("Vector Search", "FAISS, Cosine Similarity"),
                ("File Parsing", "pdfplumber, PyPDF2, python-docx"),
                ("MLOps", "MLflow, Docker, Airflow"),
                ("Persistence", "Joblib, PostgreSQL, CSV Datasets"),
            ]
            for k, v in items:
                st.markdown(f"- **{k}:** {v}")
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col2:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("### 🧬 End-to-End System Architecture Flow")
            st.markdown("""
            1. **Resume Input** (PDF / DOCX / TXT)
            2. **Parser & NLP Pipeline** ➔ Extract Name, Email, Skills, Experience
            3. **TF-IDF & SBERT Vectorizer** ➔ Domain Classification
            4. **FAISS Matching Engine** ➔ Cosine Similarity vs Job Descriptions
            5. **LightGBM Ranking Engine** ➔ Multi-factor Weighted Candidate Scoring
            6. **ESCO/O*NET Skill Gap Analyzer** ➔ Missing Competencies + Courses
            7. **XGBoost Predictive Models** ➔ Interview Pass %, High Performer %, Salary LPA
            8. **Recruiter Telemetry** ➔ Plotly Dashboard & AI Chat Assistant
            """)
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### ⚙️ Recommended Build Order")
        steps = [
            ("1", "Resume Parsing", "Foundation for all other modules"),
            ("2", "Resume Classification", "Requires parsed text output"),
            ("3", "Resume-to-Job Matching", "Core matching engine (FAISS + SBERT)"),
            ("4", "Candidate Ranking", "Uses matching + parsing outputs"),
            ("5", "Skill Gap Analysis", "Uses skill extraction outputs"),
            ("6", "Interview Prediction", "Requires historical labeled data"),
            ("7", "Success Prediction", "Requires historical hire outcomes"),
            ("8", "Salary Prediction", "Requires market / salary dataset"),
            ("9", "Dashboard & Recommender", "Aggregates all module outputs last"),
        ]
        for step, title, desc in steps:
            st.markdown(
                f"<div style='display:flex; align-items:center; gap:12px; margin:6px 0; padding:10px; "
                f"background:rgba(37,99,235,0.1); border-left:3px solid #06B6D4; border-radius:8px;'>"
                f"<span style='font-size:1.4rem; color:#38BDF8; font-weight:bold;'>{step}</span>"
                f"<div><div style='font-weight:bold; color:#F8FAFC;'>{title}</div>"
                f"<div style='font-size:0.85rem; color:#94A3B8;'>{desc}</div></div></div>",
                unsafe_allow_html=True
            )
        st.markdown("</div>", unsafe_allow_html=True)
        
    with tab2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown(TECH_STACK_MD)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with tab3:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        rep_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "project_report.md")
        if os.path.exists(rep_path):
            with open(rep_path, "r", encoding="utf-8") as f:
                report_content = f.read()
            st.markdown(report_content)
        else:
            st.info("Project report file located at docs/project_report.md")
        st.markdown("</div>", unsafe_allow_html=True)

    with tab4:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        deck_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "presentation_deck.md")
        if os.path.exists(deck_path):
            with open(deck_path, "r", encoding="utf-8") as f:
                deck_content = f.read()
            st.markdown(deck_content)
        else:
            st.info("Presentation deck located at docs/presentation_deck.md")
        st.markdown("</div>", unsafe_allow_html=True)
