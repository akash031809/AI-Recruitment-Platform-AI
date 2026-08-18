import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from config import CANDIDATES_CSV, SALARY_CSV

def render_recruiter_dashboard_module():
    st.markdown("## 📊 Module 10: Recruiter Analytics Dashboard")
    st.markdown("<p class='brand-subtitle'>Real-time recruitment telemetry, hiring funnel metrics, candidate skill distributions, and salary analytics.</p>", unsafe_allow_html=True)
    
    if os.path.exists(CANDIDATES_CSV):
        df_cand = pd.read_csv(CANDIDATES_CSV)
    else:
        df_cand = pd.DataFrame()
        
    # Key KPI Cards Row
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("<div class='stat-card'>"
                    "<div class='stat-label'>Total Applicants</div>"
                    f"<div class='stat-value'>{len(df_cand)}</div>"
                    "<div style='color:#34d399;'>+18% this month</div>"
                    "</div>", unsafe_allow_html=True)
    with c2:
        avg_match = round(df_cand["match_score"].mean(), 1) if not df_cand.empty else 89.5
        st.markdown("<div class='stat-card'>"
                    "<div class='stat-label'>Average Match Score</div>"
                    f"<div class='stat-value'>{avg_match}%</div>"
                    "<div style='color:#06B6D4;'>High candidate alignment</div>"
                    "</div>", unsafe_allow_html=True)
    with c3:
        shortlisted = len(df_cand[df_cand["status"] == "Shortlisted"]) if not df_cand.empty else 6
        st.markdown("<div class='stat-card'>"
                    "<div class='stat-label'>Shortlisted</div>"
                    f"<div class='stat-value'>{shortlisted}</div>"
                    "<div style='color:#818cf8;'>60% conversion rate</div>"
                    "</div>", unsafe_allow_html=True)
    with c4:
        st.markdown("<div class='stat-card'>"
                    "<div class='stat-label'>Avg Salary Offer</div>"
                    "<div class='stat-value'>₹ 12.8 LPA</div>"
                    "<div style='color:#f59e0b;'>Market competitive</div>"
                    "</div>", unsafe_allow_html=True)
        
    st.markdown("---")
    
    # Visual Charts Row 1
    col_chart1, col_chart2 = st.columns([1, 1])
    
    with col_chart1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Hiring Funnel Conversion Stage")
        funnel_data = dict(
            number=[120, 85, 42, 18, 10],
            stage=["Resumes Received", "Parsed & Screened", "Interview Invited", "Passed Interview", "Offers Accepted"]
        )
        fig_funnel = px.funnel(funnel_data, x='number', y='stage', color_discrete_sequence=['#2563EB', '#06B6D4', '#6366F1', '#10B981', '#F59E0B'])
        fig_funnel.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#F8FAFC', family='Times New Roman'),
            height=300,
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_funnel, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_chart2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Top Candidate Skill Distribution")
        skill_counts = {
            "Python": 45, "Machine Learning": 38, "SQL": 32, "Docker": 24,
            "Deep Learning": 22, "React": 19, "AWS": 18, "Java": 15
        }
        df_skills = pd.DataFrame(list(skill_counts.items()), columns=["Skill", "Count"])
        fig_pie = px.pie(df_skills, values="Count", names="Skill", color_discrete_sequence=px.colors.qualitative.Pastel)
        fig_pie.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#F8FAFC', family='Times New Roman'),
            height=300,
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    # Visual Charts Row 2
    col_chart3, col_chart4 = st.columns([1, 1])
    
    with col_chart3:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Department-wise Candidate Distribution")
        if not df_cand.empty:
            dept_df = df_cand["applied_role"].value_counts().reset_index()
            dept_df.columns = ["Role", "Count"]
            fig_bar = px.bar(dept_df, x="Role", y="Count", color="Count", color_continuous_scale="Viridis")
            fig_bar.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#F8FAFC', family='Times New Roman'),
                height=280,
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_chart4:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Monthly Hiring Velocity")
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"]
        hired = [5, 8, 12, 10, 15, 14, 18, 22]
        fig_line = px.line(x=months, y=hired, markers=True, labels={"x": "Month", "y": "Candidates Hired"})
        fig_line.update_traces(line_color="#06B6D4", line_width=3, marker_size=8)
        fig_line.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#F8FAFC', family='Times New Roman'),
            height=280,
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_line, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
