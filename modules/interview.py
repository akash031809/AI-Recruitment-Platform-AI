import os
import json
import joblib
import streamlit as st
from config import INTERVIEW_MODEL_PATH, METRICS_PATH
from utils.helpers import create_gauge_chart

def render_interview_prediction_module():
    st.markdown("## 🎙️ Module 7: Interview Performance Prediction")
    st.markdown("<p class='brand-subtitle'>Predict candidate interview pass probability (%) using trained Random Forest & XGBoost classifiers.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Candidate Interview Input Features")
        
        exp_years = st.slider("Experience (Years)", 0.0, 15.0, 4.0, 0.5)
        num_skills = st.slider("Total Relevant Skills Count", 1, 15, 7)
        comm_score = st.slider("Communication Evaluation Score (0-100)", 0, 100, 82)
        apt_score = st.slider("Technical Aptitude Score (0-100)", 0, 100, 85)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Prediction Results")
        
        if os.path.exists(INTERVIEW_MODEL_PATH):
            model = joblib.load(INTERVIEW_MODEL_PATH)
            
            # Predict Probability
            X_input = [[exp_years, num_skills, comm_score, apt_score]]
            probs = model.predict_proba(X_input)[0]
            pass_prob = round(float(probs[1] if len(probs) > 1 else probs[0]) * 100, 1)
            
            fig = create_gauge_chart(pass_prob, "Interview Pass Probability")
            st.plotly_chart(fig, use_container_width=True)
            
            if pass_prob >= 75:
                st.success("✅ **High Probability to Pass Interview!** Candidate meets technical and communication benchmarks.")
            elif pass_prob >= 50:
                st.warning("⚠️ **Moderate Pass Probability.** Secondary technical round advised.")
            else:
                st.error("❌ **Low Pass Probability.** Candidate requires additional preparation.")
        else:
            st.warning("Interview prediction model not found.")
        st.markdown("</div>", unsafe_allow_html=True)
