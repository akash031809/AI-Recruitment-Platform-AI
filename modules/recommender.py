import os
import pandas as pd
import plotly.express as px
import streamlit as st
from config import JOBS_CSV
from utils.preprocessing import calculate_cosine_similarity

def render_job_recommender_module():
    st.markdown("## 🎯 Module 3: Job Role Recommendation")
    st.markdown("<p class='brand-subtitle'>Recommend optimal job positions based on candidate skill sets and vector similarity against open positions.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Select or Enter Candidate Skills")
        
        default_skills = ["Python", "Machine Learning", "SQL", "Deep Learning", "TensorFlow", "Pandas", "Scikit-learn"]
        user_skills_input = st.text_input("Candidate Skills (Comma Separated)", ", ".join(default_skills))
        
        selected_skills_list = [s.strip() for s in user_skills_input.split(",") if s.strip()]
        
        st.markdown("#### Selected Skill Tags:")
        badges = " ".join([f"<span class='cover-flow-badge'>{s}</span>" for s in selected_skills_list])
        st.markdown(badges, unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Recommended Job Roles")
        
        if os.path.exists(JOBS_CSV) and selected_skills_list:
            df_jobs = pd.read_csv(JOBS_CSV)
            user_skill_str = " ".join(selected_skills_list)
            
            recommendations = []
            for _, row in df_jobs.iterrows():
                job_skills_str = str(row["required_skills"])
                sim_score = calculate_cosine_similarity(user_skill_str, job_skills_str)
                # Skill match count boost
                req_list = [s.strip().lower() for s in job_skills_str.split(",")]
                matched = [s for s in selected_skills_list if s.lower() in req_list]
                boosted_score = min(100.0, sim_score + (len(matched) * 12.0))
                
                recommendations.append({
                    "Job Title": row["job_title"],
                    "Department": row["department"],
                    "Fit Score (%)": round(boosted_score, 1),
                    "Required Skills": row["required_skills"],
                    "Min Exp": f"{row['min_experience']} Yrs"
                })
                
            df_rec = pd.DataFrame(recommendations).sort_values(by="Fit Score (%)", ascending=False)
            
            fig = px.bar(df_rec.head(5), x="Fit Score (%)", y="Job Title", orientation='h',
                         color="Fit Score (%)", color_continuous_scale="Teal", text_auto='.1f')
            fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#F8FAFC', family='Times New Roman'),
                height=240,
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("#### Top Matched Roles Details")
            for idx, r in df_rec.head(3).iterrows():
                st.markdown(f"**🔹 {r['Job Title']}** ({r['Department']}) — **{r['Fit Score (%)']}% Fit**")
                st.caption(f"Required: {r['Required Skills']} | Min Exp: {r['Min Exp']}")
        else:
            st.info("Enter skills to view recommended job roles.")
        st.markdown("</div>", unsafe_allow_html=True)
