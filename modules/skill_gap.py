import streamlit as st
from utils.preprocessing import extract_skills_from_text

# Learning course mapping database
COURSE_RECOMMENDATIONS = {
    "Docker": [
        {"title": "Docker Technologies for DevOps and Developers", "platform": "Udemy", "link": "https://www.udemy.com"},
        {"title": "Docker for Developers", "platform": "Coursera", "link": "https://www.coursera.org"}
    ],
    "Kubernetes": [
        {"title": "Kubernetes Certified Application Developer (CKAD)", "platform": "Udemy", "link": "https://www.udemy.com"},
        {"title": "Architecting with Google Kubernetes Engine", "platform": "Coursera", "link": "https://www.coursera.org"}
    ],
    "AWS": [
        {"title": "AWS Certified Solutions Architect Associate", "platform": "Udemy", "link": "https://www.udemy.com"},
        {"title": "AWS Cloud Technical Essentials", "platform": "Coursera", "link": "https://www.coursera.org"},
        {"title": "Cloud Computing and AWS Systems", "platform": "NPTEL", "link": "https://nptel.ac.in"}
    ],
    "TensorFlow": [
        {"title": "Deep Learning Specialization by Andrew Ng", "platform": "Coursera", "link": "https://www.coursera.org"},
        {"title": "TensorFlow Developer Certificate Program", "platform": "Coursera", "link": "https://www.coursera.org"}
    ],
    "PyTorch": [
        {"title": "Deep Learning with PyTorch: Zero to GANs", "platform": "FreeCodeCamp", "link": "https://freecodecamp.org"},
        {"title": "PyTorch for Deep Learning Bootcamp", "platform": "Udemy", "link": "https://www.udemy.com"}
    ],
    "SQL": [
        {"title": "The Complete SQL Bootcamp for Data Science", "platform": "Udemy", "link": "https://www.udemy.com"},
        {"title": "Databases and SQL for Data Science", "platform": "Coursera", "link": "https://www.coursera.org"}
    ],
    "React": [
        {"title": "The Complete React Developer Course", "platform": "Udemy", "link": "https://www.udemy.com"}
    ]
}

def render_skill_gap_module():
    st.markdown("## 🔍 Module 6: Skill Gap Analysis")
    st.markdown("<p class='brand-subtitle'>Compare candidate skills against target role requirements, identify critical missing skills, and provide curated learning course recommendations.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Candidate Current Skills")
        res_skills_input = st.text_input("Enter Skills (Comma Separated)", "Python, Machine Learning, SQL, Deep Learning, Pandas")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Target Job Required Skills")
        jd_skills_input = st.text_input("Enter Required Skills (Comma Separated)", "Python, Machine Learning, SQL, Deep Learning, Docker, AWS, Kubernetes, TensorFlow")
        st.markdown("</div>", unsafe_allow_html=True)
        
    cand_skills = [s.strip() for s in res_skills_input.split(",") if s.strip()]
    req_skills = [s.strip() for s in jd_skills_input.split(",") if s.strip()]
    
    cand_lower = [s.lower() for s in cand_skills]
    missing_skills = [s for s in req_skills if s.lower() not in cand_lower]
    matched_skills = [s for s in req_skills if s.lower() in cand_lower]
    
    st.markdown("---")
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### Skill Gap Breakdown & Recommended Upskilling")
    
    c_m1, c_m2 = st.columns([1, 1])
    with c_m1:
        st.markdown("#### ✅ Possessed Skills")
        if matched_skills:
            st.markdown(" ".join([f"<span class='cover-flow-badge' style='background:rgba(16,185,129,0.2); border-color:#10b981; color:#34d399;'>{s}</span>" for s in matched_skills]), unsafe_allow_html=True)
        else:
            st.info("No overlap found.")
            
    with c_m2:
        st.markdown("#### ⚠️ Missing Skills")
        if missing_skills:
            st.markdown(" ".join([f"<span class='cover-flow-badge' style='background:rgba(239,68,68,0.2); border-color:#ef4444; color:#f87171;'>{s}</span>" for s in missing_skills]), unsafe_allow_html=True)
        else:
            st.success("No missing skills! Candidate satisfies all required competencies.")
            
    if missing_skills:
        st.markdown("---")
        st.markdown("#### 🎓 Recommended Learning Courses (Coursera, Udemy, NPTEL)")
        
        for skill in missing_skills:
            st.markdown(f"**📚 For Missing Skill: `{skill}`**")
            courses = COURSE_RECOMMENDATIONS.get(skill, [
                {"title": f"Complete {skill} Fundamentals & Hands-on Masterclass", "platform": "Udemy / Coursera", "link": "https://www.coursera.org"}
            ])
            for c in courses:
                st.markdown(f"- [{c['title']} ({c['platform']})]({c['link']})")
    st.markdown("</div>", unsafe_allow_html=True)
