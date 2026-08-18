import os
import streamlit as st
import plotly.express as px
import pandas as pd

def render_profile_module():
    st.markdown("## 👤 Recruiter Profile")
    st.markdown("<p class='brand-subtitle'>Manage your recruiter profile, hiring history, and personalized AI co-pilot settings.</p>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("<div class='glass-card' style='text-align:center;'>", unsafe_allow_html=True)
        st.markdown("""
            <div style='font-size:5rem; margin-bottom:12px;'>👤</div>
            <div style='font-size:1.5rem; font-weight:bold; color:#F8FAFC;'>Akash Sharma</div>
            <div style='color:#06B6D4; font-size:1rem;'>Senior Talent Acquisition Manager</div>
            <div style='color:#94A3B8; font-size:0.9rem; margin-top:4px;'>TechCorp Solutions | Bangalore, India</div>
            <br>
        """, unsafe_allow_html=True)
        st.markdown("<span class='cover-flow-badge' style='background:rgba(16,185,129,0.2); border-color:#10b981; color:#34d399;'>Active</span>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("#### Contact Details")
        st.markdown("📧 akash@techcorp.com")
        st.markdown("📞 +91 98765 43210")
        st.markdown("🏢 Engineering Recruitment")
        st.markdown("🗓️ Member since: Jan 2024")
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Recruitment Activity Summary")

        kpi1, kpi2, kpi3, kpi4 = st.columns(4)
        metrics = [
            ("Total Resumes Processed", "247", "+32 this month"),
            ("Candidates Shortlisted", "68", "27% shortlist rate"),
            ("Interviews Scheduled", "42", "62% conversion"),
            ("Successful Hires", "18", "43% offer acceptance"),
        ]
        for col, (label, val, sub) in zip([kpi1, kpi2, kpi3, kpi4], metrics):
            with col:
                st.markdown(
                    f"<div class='stat-card'><div class='stat-label'>{label}</div>"
                    f"<div class='stat-value'>{val}</div>"
                    f"<div style='color:#94A3B8; font-size:0.8rem;'>{sub}</div></div>",
                    unsafe_allow_html=True
                )

        st.markdown("#### My Hiring Activity (Last 6 Months)")
        months = ["Mar", "Apr", "May", "Jun", "Jul", "Aug"]
        resumes = [28, 35, 42, 38, 55, 49]
        shortlisted = [8, 10, 12, 11, 16, 11]
        df_activity = pd.DataFrame({"Month": months, "Resumes Processed": resumes, "Shortlisted": shortlisted})
        fig = px.bar(df_activity, x="Month", y=["Resumes Processed", "Shortlisted"],
                     barmode="group", color_discrete_sequence=["#2563EB", "#06B6D4"])
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                          font=dict(color='#F8FAFC', family='Times New Roman'), height=260,
                          margin=dict(l=10, r=10, t=20, b=10))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Edit Profile")
        c1, c2 = st.columns(2)
        with c1:
            st.text_input("Full Name", value="Akash Sharma")
            st.text_input("Job Title", value="Senior Talent Acquisition Manager")
            st.text_input("Email", value="akash@techcorp.com")
        with c2:
            st.text_input("Company", value="TechCorp Solutions")
            st.text_input("Location", value="Bangalore, India")
            st.text_input("Phone", value="+91 98765 43210")
        if st.button("💾 Update Profile", key="update_profile"):
            st.success("Profile updated successfully!")
        st.markdown("</div>", unsafe_allow_html=True)
