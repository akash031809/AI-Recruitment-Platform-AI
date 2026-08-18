import os
import joblib
import pandas as pd
import streamlit as st
from config import SALARY_MODEL_PATH, ROLE_ENCODER_PATH

def render_salary_prediction_module():
    st.markdown("## 💰 Module 9: Salary Prediction")
    st.markdown("<p class='brand-subtitle'>Estimate competitive market salary compensation (₹ LPA) using trained Random Forest & XGBoost Regressor models.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Candidate & Position Profile Inputs")
        
        job_role = st.selectbox("Target Job Role", [
            "AI Engineer", "Machine Learning Engineer", "Data Scientist",
            "Software Engineer", "Web Developer", "DevOps Engineer",
            "HR Specialist", "Frontend Developer", "Data Engineer", "Cybersecurity Analyst"
        ])
        
        exp_years = st.slider("Years of Experience", 0.0, 15.0, 3.5, 0.5)
        
        education = st.selectbox("Highest Education Qualification", [
            "B.Tech", "M.Tech", "B.E.", "B.Sc", "M.S.", "BCA", "MBA", "Ph.D."
        ])
        
        num_skills = st.slider("Verified Skill Count", 1, 15, 7)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Predicted Salary Estimate")
        
        if os.path.exists(SALARY_MODEL_PATH) and os.path.exists(ROLE_ENCODER_PATH):
            sal_model = joblib.load(SALARY_MODEL_PATH)
            role_encoder = joblib.load(ROLE_ENCODER_PATH)
            
            # Encode role & education
            try:
                role_encoded = role_encoder.transform([job_role])[0]
            except:
                role_encoded = 0
                
            edu_map = {"BCA": 1, "B.Sc": 1, "BBA": 1, "B.Tech": 2, "B.E.": 2, "M.Tech": 3, "M.S.": 3, "MBA": 3, "Ph.D.": 4}
            edu_encoded = edu_map.get(education, 2)
            
            X_input = [[role_encoded, exp_years, edu_encoded, num_skills]]
            predicted_lpa = round(float(sal_model.predict(X_input)[0]), 2)
            
            st.markdown(
                f"<div class='stat-card' style='padding:30px; margin-top:20px;'>"
                f"<div class='stat-label'>Estimated Annual Compensation</div>"
                f"<div class='stat-value' style='font-size:3rem; color:#38BDF8;'>₹ {predicted_lpa} LPA</div>"
                f"<div style='color:#06B6D4; font-size:1.1rem; margin-top:8px;'>Range: ₹ {round(predicted_lpa * 0.9, 1)} LPA - ₹ {round(predicted_lpa * 1.15, 1)} LPA</div>"
                f"</div>",
                unsafe_allow_html=True
            )
            
            st.markdown("---")
            st.markdown("#### Key Factors Influencing Salary:")
            st.markdown(f"- **Role Seniority Multiplier:** High demand for `{job_role}`")
            st.markdown(f"- **Experience Weight:** {exp_years} Years experience")
            st.markdown(f"- **Degree Value:** {education}")
            st.markdown(f"- **Skill Depth:** {num_skills} Key Technical Competencies")
        else:
            st.warning("Salary model files not found.")
        st.markdown("</div>", unsafe_allow_html=True)
