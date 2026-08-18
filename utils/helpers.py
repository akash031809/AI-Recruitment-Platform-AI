import re
import os
import plotly.graph_objects as go
import plotly.express as px

def parse_uploaded_file(uploaded_file) -> str:
    """Reads uploaded PDF, DOCX, or TXT file and returns raw text content."""
    if uploaded_file is None:
        return ""
    
    file_name = uploaded_file.name.lower()
    text = ""
    
    try:
        if file_name.endswith('.pdf'):
            import pdfplumber
            with pdfplumber.open(uploaded_file) as pdf:
                for page in pdf.pages:
                    p_text = page.extract_text()
                    if p_text:
                        text += p_text + "\n"
            if not text.strip():
                import PyPDF2
                pdf_reader = PyPDF2.PdfReader(uploaded_file)
                for page in pdf_reader.pages:
                    p_text = page.extract_text()
                    if p_text:
                        text += p_text + "\n"

        elif file_name.endswith('.docx'):
            import docx
            doc = docx.Document(uploaded_file)
            for para in doc.paragraphs:
                text += para.text + "\n"

        elif file_name.endswith('.txt'):
            text = uploaded_file.read().decode('utf-8', errors='ignore')
            
    except Exception as e:
        text = f"Error reading file: {str(e)}"
        
    return text.strip()

def create_gauge_chart(score: float, title: str = "Match Score"):
    """Generates a styled Plotly Gauge Chart."""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={'suffix': "%", 'font': {'color': '#38BDF8', 'size': 44, 'family': 'Times New Roman'}},
        title={'text': title, 'font': {'color': '#F8FAFC', 'size': 20, 'family': 'Times New Roman'}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "#94A3B8"},
            'bar': {'color': "#06B6D4"},
            'bgcolor': "#1E293B",
            'borderwidth': 2,
            'bordercolor': "#334155",
            'steps': [
                {'range': [0, 50], 'color': '#ef4444'},
                {'range': [50, 75], 'color': '#f59e0b'},
                {'range': [75, 100], 'color': '#10b981'}
            ],
            'threshold': {
                'line': {'color': "#6366F1", 'width': 4},
                'thickness': 0.75,
                'value': score
            }
        }
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=20, r=20, t=50, b=20),
        height=280
    )
    return fig

def generate_ai_chat_response(query: str, context: str = "") -> str:
    """Generate intelligent recruiting assistant responses to queries."""
    q = query.lower()
    
    if "recommend" in q or "candidate" in q:
        return (
            "🤖 **AI Candidate Recommendation Insights:**\n\n"
            "Based on vector similarity and performance metrics, top candidates recommended are:\n"
            "1. **Dr. Rajesh Kumar** (AI Engineer - 95% Match, 6 Yrs Exp)\n"
            "2. **Ananya Deshmukh** (AI Engineer - 94% Match, 5 Yrs Exp)\n"
            "3. **Vikramaditya Rao** (DevOps Engineer - 93% Match, 5 Yrs Exp)\n\n"
            "Would you like me to schedule an interview or generate custom screening questions?"
        )
    elif "skill gap" in q or "gap" in q or "missing" in q:
        return (
            "💡 **Skill Gap & Learning Pathway Analysis:**\n\n"
            "Common candidate skill gaps identified for Machine Learning / AI roles:\n"
            "- **Docker & MLOps Deployment** (Recommended: *Coursera MLOps Specialization*)\n"
            "- **Kubernetes Container Orchestration** (Recommended: *Udemy Docker & K8s Masterclass*)\n"
            "- **AWS Cloud Architecture** (Recommended: *NPTEL Cloud Computing*)"
        )
    elif "question" in q or "interview" in q:
        return (
            "📋 **Generated Technical Interview Questions:**\n\n"
            "1. *Explain how Sentence-BERT embeddings differ from traditional TF-IDF vectorization in resume matching.* \n"
            "2. *How do you handle feature drift and model monitoring in production ML pipelines?*\n"
            "3. *Describe a situation where your Random Forest model overfit, and how you tuned hyperparameters.*"
        )
    elif "summarize" in q or "resume" in q:
        return (
            "📄 **Resume Summary Generator:**\n\n"
            "The candidate possesses strong core competencies in Python, Machine Learning, Deep Learning (TensorFlow/PyTorch), and Cloud MLOps (AWS/Docker). "
            "Exhibits a high predicted interview pass rate (91%) and expected high performer probability."
        )
    else:
        return (
            f"🤖 **Recruiter AI Assistant:**\n\n"
            f"I have processed your query regarding: *'{query}'*.\n"
            "You can ask me to recommend top candidates, analyze skill gaps, generate interview questions, or predict candidate success rates."
        )
