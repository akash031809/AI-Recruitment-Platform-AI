import os
import pandas as pd
import streamlit as st
from config import CANDIDATES_CSV
from utils.preprocessing import calculate_cosine_similarity

def render_ai_recommendation_module():
    st.markdown("## 🤖 Module 11: AI Candidate Recommendation")
    st.markdown("<p class='brand-subtitle'>Recommend the **Top 10 Candidates** from the applicant pool based on target resume similarity, skill overlaps, and experience weighting.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Target Ideal Profile / Query")
        target_role = st.selectbox("Select Target Position", [
            "AI Engineer", "Data Scientist", "Software Engineer", "Web Developer",
            "DevOps Engineer", "HR Specialist", "Frontend Developer", "Data Engineer"
        ])
        
        target_skills_input = st.text_input("Target Skills", "Python, Machine Learning, TensorFlow, Deep Learning, SQL, PyTorch, Docker")
        min_exp = st.slider("Minimum Required Experience (Yrs)", 0, 10, 3)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Recommendation Engine Configuration")
        st.markdown("- **Algorithm:** Sentence Transformers + Cosine Vector Similarity")
        st.markdown("- **Vector Space:** Semantic Skills + Profile Embeddings")
        st.markdown("- **Top Match Limit:** Top 10 High Fit Candidates")
        st.markdown("</div>", unsafe_allow_html=True)
        
    st.markdown("---")
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### Recommended Top 10 Candidates")
    
    if os.path.exists(CANDIDATES_CSV):
        df = pd.read_csv(CANDIDATES_CSV)
        
        recs = []
        for _, row in df.iterrows():
            cand_skills_str = str(row["skills"])
            exp = float(row["experience_years"])
            
            sim = calculate_cosine_similarity(target_skills_input, cand_skills_str)
            role_bonus = 15.0 if row["applied_role"].lower() == target_role.lower() else 0.0
            exp_bonus = min(15.0, exp * 2.5) if exp >= min_exp else 0.0
            
            final_fit = min(99.0, sim + role_bonus + exp_bonus)
            
            recs.append({
                "Candidate ID": row["candidate_id"],
                "Name": row["name"],
                "Applied Role": row["applied_role"],
                "Exp (Yrs)": exp,
                "Education": row["education"],
                "Fit Score (%)": round(final_fit, 1),
                "Skills": row["skills"],
                "Status": row["status"]
            })
            
        df_recs = pd.DataFrame(recs).sort_values(by="Fit Score (%)", ascending=False).reset_index(drop=True)
        df_recs.index += 1
        df_recs["Rank"] = df_recs.index
        
        table_df = df_recs.head(10)[["Rank", "Name", "Applied Role", "Fit Score (%)", "Exp (Yrs)", "Education", "Skills", "Status"]]
        st.dataframe(table_df, use_container_width=True)
    else:
        st.error("Candidate dataset not found.")
    st.markdown("</div>", unsafe_allow_html=True)
