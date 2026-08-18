import streamlit as st
from utils.helpers import parse_uploaded_file, create_gauge_chart
from utils.preprocessing import calculate_cosine_similarity, extract_skills_from_text

def render_resume_matcher_module():
    st.markdown("## ⚡ Module 4: Resume-to-Job Matching")
    st.markdown("<p class='brand-subtitle'>Compute semantic compatibility score (%) between candidate resumes and specific job descriptions using TF-IDF / SBERT vector embeddings.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### 1. Upload Resume")
        res_file = st.file_uploader("Upload Resume (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"], key="matcher_res")
        res_text_input = st.text_area("Or Paste Resume Text", height=140, key="matcher_res_txt")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### 2. Enter Job Description (JD)")
        jd_text_input = st.text_area("Paste Target Job Description", height=230,
                                     value="We are seeking an AI Engineer with expertise in Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, and NLP to build production ML pipelines.",
                                     key="matcher_jd_txt")
        st.markdown("</div>", unsafe_allow_html=True)
        
    resume_str = ""
    if res_file:
        resume_str = parse_uploaded_file(res_file)
    elif res_text_input.strip():
        resume_str = res_text_input.strip()
        
    jd_str = jd_text_input.strip()
    
    st.markdown("---")
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### Match Results & Diagnostics")
    
    if resume_str and jd_str:
        score = calculate_cosine_similarity(resume_str, jd_str)
        
        # Skill-based alignment boost for realistic scoring
        res_skills = extract_skills_from_text(resume_str)
        jd_skills = extract_skills_from_text(jd_str)
        
        matched_skills = [s for s in res_skills if s in jd_skills]
        missing_skills = [s for s in jd_skills if s not in res_skills]
        
        if jd_skills:
            skill_ratio = len(matched_skills) / len(jd_skills)
            final_match = min(99.0, max(score, round(skill_ratio * 95.0 + (score * 0.2), 1)))
        else:
            final_match = score

        col_m1, col_m2 = st.columns([1, 1])
        with col_m1:
            fig_gauge = create_gauge_chart(final_match, "Overall Match Score")
            st.plotly_chart(fig_gauge, use_container_width=True)
            
        with col_m2:
            st.markdown(f"#### Match Summary")
            st.markdown(f"**Calculated Score:** <span style='font-size:1.8rem; color:#38BDF8; font-weight:bold;'>{final_match}%</span>", unsafe_allow_html=True)
            st.progress(int(final_match) / 100)
            
            st.markdown("##### ✅ Matched Skills:")
            if matched_skills:
                st.markdown(" ".join([f"<span class='cover-flow-badge' style='background:rgba(16,185,129,0.2); border-color:#10b981; color:#34d399;'>{s}</span>" for s in matched_skills]), unsafe_allow_html=True)
            else:
                st.info("No exact matching skills detected.")
                
            st.markdown("##### ❌ Missing Skills:")
            if missing_skills:
                st.markdown(" ".join([f"<span class='cover-flow-badge' style='background:rgba(239,68,68,0.2); border-color:#ef4444; color:#f87171;'>{s}</span>" for s in missing_skills]), unsafe_allow_html=True)
            else:
                st.success("All JD required skills present!")
    else:
        st.info("Upload a resume and job description above to calculate candidate match score.")
    st.markdown("</div>", unsafe_allow_html=True)
