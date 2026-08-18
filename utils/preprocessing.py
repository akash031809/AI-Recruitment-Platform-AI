import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Standard Master Skill Set for Extraction & Matching
MASTER_SKILLS = [
    "python", "java", "c++", "c#", "r", "sql", "html", "css", "javascript", "typescript",
    "react", "angular", "vue", "node.js", "express", "django", "flask", "fastapi",
    "machine learning", "deep learning", "nlp", "computer vision", "tensorflow", "pytorch",
    "scikit-learn", "xgboost", "pandas", "numpy", "matplotlib", "seaborn", "plotly",
    "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "ci/cd", "git", "linux",
    "tableau", "power bi", "excel", "spark", "hadoop", "airflow", "snowflake", "etl",
    "recruitment", "sourcing", "talent acquisition", "hr analytics", "communication",
    "agile", "scrum", "rest api", "graphql", "mongodb", "postgresql", "mysql"
]

def clean_text(text: str) -> str:
    """Clean and normalize raw text."""
    if not text:
        return ""
    text = re.sub(r'http\S+\s*', ' ', text)  # remove URLs
    text = re.sub(r'RT|cc', ' ', text)  # remove RT and cc
    text = re.sub(r'#\S+', '', text)  # remove hashtags
    text = re.sub(r'@\S+', '  ', text)  # remove mentions
    text = re.sub(r'[^\w\s\+\#\.\-]', ' ', text)  # keep letters, digits, +, #, ., -
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_skills_from_text(text: str) -> list:
    """Extract known technical/soft skills from cleaned text using regex matching."""
    text_lower = text.lower()
    found_skills = []
    for skill in MASTER_SKILLS:
        # Match as whole word/phrase
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill.title() if skill not in ["python", "sql", "aws", "gcp", "html", "css", "nlp", "etl", "ci/cd"] else skill.upper())
    return sorted(list(set(found_skills)))

def calculate_cosine_similarity(text1: str, text2: str) -> float:
    """Calculate TF-IDF Cosine Similarity percentage between two text strings."""
    c_text1 = clean_text(text1)
    c_text2 = clean_text(text2)
    if not c_text1 or not c_text2:
        return 0.0
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf = vectorizer.fit_transform([c_text1, c_text2])
    sim = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    return round(float(sim * 100), 2)
