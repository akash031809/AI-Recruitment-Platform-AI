import os
import joblib
import pandas as pd
import plotly.express as px
import streamlit as st
from config import VECTORIZER_PATH, CLASSIFIER_PATH
from utils.helpers import parse_uploaded_file
from utils.preprocessing import clean_text

def render_resume_classifier_module():
    st.markdown("## 🏷️ Module 2: Resume Classification")
    st.markdown("<p class='brand-subtitle'>Predict candidate domain & target job category using trained TF-IDF + Logistic Regression NLP models.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Upload or Input Resume for Categorization")
        uploaded_file = st.file_uploader("Upload Resume (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"], key="classifier_upload")
        raw_text = st.text_area("Or Paste Candidate Profile Text", height=180, key="classifier_text")
        st.markdown("</div>", unsafe_allow_html=True)
        
    text_content = ""
    if uploaded_file:
        text_content = parse_uploaded_file(uploaded_file)
    elif raw_text.strip():
        text_content = raw_text.strip()
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Classification Results")
        if text_content:
            c_text = clean_text(text_content)
            if os.path.exists(VECTORIZER_PATH) and os.path.exists(CLASSIFIER_PATH):
                vectorizer = joblib.load(VECTORIZER_PATH)
                classifier = joblib.load(CLASSIFIER_PATH)
                
                X_vec = vectorizer.transform([c_text])
                predicted_role = classifier.predict(X_vec)[0]
                probabilities = classifier.predict_proba(X_vec)[0]
                classes = classifier.classes_
                
                max_prob = max(probabilities) * 100
                
                st.markdown(f"<div class='stat-card'>"
                            f"<div class='stat-label'>Predicted Job Role</div>"
                            f"<div class='stat-value'>{predicted_role}</div>"
                            f"<div style='color: #06B6D4; font-weight: bold;'>Confidence: {max_prob:.1f}%</div>"
                            f"</div>", unsafe_allow_html=True)
                
                st.markdown("#### Probability Distribution Across Categories")
                df_prob = pd.DataFrame({
                    "Role Category": classes,
                    "Probability (%)": [p * 100 for p in probabilities]
                }).sort_values(by="Probability (%)", ascending=True)
                
                fig = px.bar(df_prob, x="Probability (%)", y="Role Category", orientation='h',
                             color="Probability (%)", color_continuous_scale="Blues",
                             text_auto='.1f')
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#F8FAFC', family='Times New Roman'),
                    height=260,
                    margin=dict(l=10, r=10, t=10, b=10)
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("ML classifier model not found. Please train models using train_models.py.")
        else:
            st.info("👈 Upload a resume or enter text to classify into job categories.")
        st.markdown("</div>", unsafe_allow_html=True)
