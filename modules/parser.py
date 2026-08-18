import re
import streamlit as st
from utils.helpers import parse_uploaded_file
from utils.preprocessing import extract_skills_from_text, clean_text

def extract_name(text: str) -> str:
    """Extract candidate name from text headers."""
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    if lines:
        first_line = lines[0]
        if len(first_line.split()) <= 4 and not re.search(r'@|http|phone|resume|cv', first_line, re.IGNORECASE):
            return first_line.title()
    return "Candidate Name"

def extract_email(text: str) -> str:
    """Extract email address using regex."""
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    match = re.search(email_pattern, text)
    return match.group(0) if match else "Not Found"

def extract_phone(text: str) -> str:
    """Extract phone number using regex."""
    matches = re.finditer(r'(\+?\d{1,3}[\s\-\.]?)?\(?\d{2,5}\)?[\s\-\.]?\d{3,5}[\s\-\.]?\d{3,5}', text)
    for m in matches:
        digits = re.sub(r'\D', '', m.group(0))
        if 10 <= len(digits) <= 13:
            return m.group(0).strip()
    return "Not Found"

def extract_education(text: str) -> list:
    """Extract education degree highlights."""
    text_lower = text.lower()
    degrees = []
    edu_keywords = ["b.tech", "m.tech", "b.e.", "b.sc", "m.sc", "bca", "mca", "ph.d.", "mba", "bba", "bachelor", "master", "degree"]
    for line in text.split('\n'):
        if any(deg in line.lower() for deg in edu_keywords):
            cleaned_line = line.strip()
            if len(cleaned_line) < 100:
                degrees.append(cleaned_line)
    return degrees if degrees else ["Bachelor of Technology / Relevant Degree"]

def extract_experience_years(text: str) -> float:
    """Estimate years of experience from text."""
    exp_pattern = r'(\d+[\+]?)\s*(?:years?|yrs?)\s*(?:of)?\s*(?:experience|exp)'
    match = re.search(exp_pattern, text, re.IGNORECASE)
    if match:
        try:
            return float(re.sub(r'\+', '', match.group(1)))
        except:
            pass
    # Count experience section markers or dates
    date_years = re.findall(r'\b(20\d{2}|19\d{2})\b', text)
    if len(date_years) >= 2:
        years = [int(y) for y in date_years]
        diff = max(years) - min(years)
        if 0 < diff <= 30:
            return float(diff)
    return 3.0

def render_resume_parser_module():
    st.markdown("## 📄 Module 1: Resume Parsing")
    st.markdown("<p class='brand-subtitle'>Extract structured candidate profiles (Name, Contact, Skills, Education, Experience) from PDF, DOCX, or TXT resumes.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Upload Resume File")
        uploaded_file = st.file_uploader("Drag & Drop or Browse (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"])
        
        st.markdown("---")
        st.markdown("#### Or Paste Resume Text Directly")
        pasted_text = st.text_area("Resume Raw Text", height=200, placeholder="Paste resume plain text here...")
        st.markdown("</div>", unsafe_allow_html=True)
        
    resume_text = ""
    if uploaded_file:
        resume_text = parse_uploaded_file(uploaded_file)
    elif pasted_text.strip():
        resume_text = pasted_text.strip()
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Extracted Profile Summary")
        if resume_text:
            name = extract_name(resume_text)
            email = extract_email(resume_text)
            phone = extract_phone(resume_text)
            skills = extract_skills_from_text(resume_text)
            education = extract_education(resume_text)
            exp_years = extract_experience_years(resume_text)
            
            st.success(f"Successfully Parsed Resume!")
            st.markdown(f"**👤 Name:** {name}")
            st.markdown(f"**📧 Email:** {email}")
            st.markdown(f"**📞 Phone:** {phone}")
            st.markdown(f"**⏳ Estimated Experience:** {exp_years} Years")
            
            st.markdown("#### 🎓 Education")
            for edu in education[:3]:
                st.markdown(f"- {edu}")
                
            st.markdown("#### 🛠️ Extracted Skills")
            if skills:
                skill_badges = " ".join([f"<span class='cover-flow-badge'>{s}</span>" for s in skills])
                st.markdown(skill_badges, unsafe_allow_html=True)
            else:
                st.info("No specific master skills identified in text.")
        else:
            st.info("👈 Upload a resume or paste text to see automated extraction results.")
        st.markdown("</div>", unsafe_allow_html=True)
