import os
import pandas as pd
import streamlit as st
from config import CANDIDATES_CSV

def calculate_weighted_score(match_score: float, exp_years: float, edu_level: str, num_skills: int) -> float:
    """Calculate multi-factor weighted candidate ranking score out of 100."""
    edu_weights = {"BCA": 60, "B.Sc": 65, "BBA": 65, "B.Tech": 80, "B.E.": 80, "M.Tech": 92, "M.S.": 92, "MBA": 88, "Ph.D.": 98}
    edu_score = edu_weights.get(edu_level, 75)
    
    exp_score = min(100.0, exp_years * 15.0)
    skill_score = min(100.0, num_skills * 12.0)
    
    # Weighted composition
    final_score = (match_score * 0.40) + (exp_score * 0.25) + (edu_score * 0.20) + (skill_score * 0.15)
    return round(final_score, 1)

def render_candidate_ranking_module():
    st.markdown("## 📊 Module 5: Candidate Ranking")
    st.markdown("<p class='brand-subtitle'>Rank applicant pools dynamically using a multi-factor weighted scoring algorithm combining Match Score, Experience, Education, and Skill depth.</p>", unsafe_allow_html=True)
    
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### Candidate Leaderboard & Rankings")
    
    if os.path.exists(CANDIDATES_CSV):
        df = pd.read_csv(CANDIDATES_CSV)
        
        # Calculate Weighted Final Score
        scores = []
        for _, row in df.iterrows():
            skills_list = [s.strip() for s in str(row["skills"]).split(",") if s.strip()]
            score = calculate_weighted_score(
                match_score=float(row["match_score"]),
                exp_years=float(row["experience_years"]),
                edu_level=str(row["education"]),
                num_skills=len(skills_list)
            )
            scores.append(score)
            
        df["Weighted Final Score"] = scores
        df_ranked = df.sort_values(by="Weighted Final Score", ascending=False).reset_index(drop=True)
        df_ranked.index += 1
        df_ranked["Rank"] = df_ranked.index
        
        # Display Top 3 Cards
        st.markdown("#### 🏆 Top Ranked Applicants")
        c1, c2, c3 = st.columns(3)
        
        top3 = df_ranked.head(3)
        cols = [c1, c2, c3]
        medals = ["🥇 Rank 1", "🥈 Rank 2", "🥉 Rank 3"]
        
        for idx, (_, row) in enumerate(top3.iterrows()):
            with cols[idx]:
                st.markdown(
                    f"<div class='stat-card'>"
                    f"<div class='stat-label'>{medals[idx]}</div>"
                    f"<div style='font-size:1.3rem; font-weight:bold; color:#FFFFFF; margin:4px 0;'>{row['name']}</div>"
                    f"<div style='color:#06B6D4;'>{row['applied_role']}</div>"
                    f"<div class='stat-value'>{row['Weighted Final Score']}</div>"
                    f"<div style='font-size:0.85rem; color:#94A3B8;'>Exp: {row['experience_years']} Yrs | Match: {row['match_score']}%</div>"
                    f"</div>",
                    unsafe_allow_html=True
                )
                
        st.markdown("---")
        st.markdown("#### Full Candidate Leaderboard Table")
        
        table_df = df_ranked[["Rank", "name", "applied_role", "Weighted Final Score", "match_score", "experience_years", "education", "status"]]
        table_df.columns = ["Rank", "Candidate Name", "Applied Role", "Final Weighted Score", "Match Score (%)", "Exp (Yrs)", "Education", "Status"]
        st.dataframe(table_df, use_container_width=True)
    else:
        st.error("Candidate dataset not found.")
    st.markdown("</div>", unsafe_allow_html=True)
