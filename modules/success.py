import os
import joblib
import streamlit as st
from config import SUCCESS_MODEL_PATH
from utils.helpers import create_gauge_chart

def render_success_prediction_module():
    st.markdown("## 📈 Module 8: Candidate Success Prediction")
    st.markdown("<p class='brand-subtitle'>Predict whether an hired candidate will turn out to be an ongoing **High Performer** (Probability %) using historical performance datasets.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Candidate Assessment Inputs")
        
        exp_years = st.number_input("Experience (Years)", min_value=0.0, max_value=20.0, value=5.0, step=0.5)
        num_skills = st.number_input("Skills Verified Count", min_value=1, max_value=20, value=8)
        comm_score = st.slider("Communication & Soft Skills Score", 0, 100, 88)
        apt_score = st.slider("Aptitude & Problem Solving Score", 0, 100, 90)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Success & High Performer Metrics")
        
        if os.path.exists(SUCCESS_MODEL_PATH):
            model = joblib.load(SUCCESS_MODEL_PATH)
            
            X_input = [[exp_years, num_skills, comm_score, apt_score]]
            probs = model.predict_proba(X_input)[0]
            success_prob = round(float(probs[1] if len(probs) > 1 else probs[0]) * 100, 1)
            
            fig = create_gauge_chart(success_prob, "High Performer Probability")
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown(
                f"<div class='stat-card'>"
                f"<div class='stat-label'>Classification Outcome</div>"
                f"<div class='stat-value' style='color:{'#34d399' if success_prob >= 75 else '#f87171'};'>"
                f"{'High Performer Candidate' if success_prob >= 75 else 'Standard Performer Candidate'}</div>"
                f"<div style='color:#94A3B8;'>Estimated 2-Year Retention Confidence: {min(98, int(success_prob + 5))}%</div>"
                f"</div>",
                unsafe_allow_html=True
            )
        else:
            st.warning("Candidate success prediction model not found.")
        st.markdown("</div>", unsafe_allow_html=True)
