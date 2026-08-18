# ============================================================
# AI Recruitment Platform — Global Configuration
# config.py
# ============================================================
import os

# Base directory paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASETS_DIR = os.path.join(BASE_DIR, "datasets")
MODELS_DIR = os.path.join(BASE_DIR, "models")
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")
DOCS_DIR = os.path.join(BASE_DIR, "docs")

# Ensure directories exist
for _dir in [DATASETS_DIR, MODELS_DIR, UPLOADS_DIR, DOCS_DIR]:
    os.makedirs(_dir, exist_ok=True)

# Dataset paths
JOBS_CSV = os.path.join(DATASETS_DIR, "jobs.csv")
SALARY_CSV = os.path.join(DATASETS_DIR, "salary.csv")
EMPLOYEE_CSV = os.path.join(DATASETS_DIR, "employee.csv")
CANDIDATES_CSV = os.path.join(DATASETS_DIR, "candidates.csv")

# Model paths
VECTORIZER_PATH = os.path.join(MODELS_DIR, "vectorizer.pkl")
CLASSIFIER_PATH = os.path.join(MODELS_DIR, "resume_classifier.pkl")
SALARY_MODEL_PATH = os.path.join(MODELS_DIR, "salary_model.pkl")
ROLE_ENCODER_PATH = os.path.join(MODELS_DIR, "role_encoder.pkl")
INTERVIEW_MODEL_PATH = os.path.join(MODELS_DIR, "interview_model.pkl")
SUCCESS_MODEL_PATH = os.path.join(MODELS_DIR, "success_model.pkl")
METRICS_PATH = os.path.join(MODELS_DIR, "model_metrics.json")

# App Configuration
APP_TITLE = "AI Recruitment Platform"
APP_VERSION = "3.0"
APP_ICON = "🤖"

# Color Palette
COLOR_PRIMARY = "#2563EB"
COLOR_SECONDARY = "#06B6D4"
COLOR_ACCENT = "#6366F1"
COLOR_BG = "#0F172A"
COLOR_CARD = "#1E293B"
COLOR_SUCCESS = "#10B981"
COLOR_WARNING = "#F59E0B"
COLOR_ERROR = "#EF4444"

# Domain Categories for Classification
RESUME_CATEGORIES = [
    "AI Engineer",
    "Machine Learning Engineer",
    "Data Scientist",
    "Software Engineer",
    "Web Developer",
    "DevOps Engineer",
    "HR Specialist",
    "Frontend Developer",
    "Data Engineer",
    "Cybersecurity Analyst"
]

# Education Level Encoding
EDUCATION_LEVELS = {
    "High School / Diploma": 0,
    "BCA": 1,
    "B.Sc": 1,
    "BBA": 1,
    "B.Tech": 2,
    "B.E.": 2,
    "M.Tech": 3,
    "M.S.": 3,
    "MBA": 3,
    "Ph.D.": 4
}

# Ranking Weights
RANKING_WEIGHTS = {
    "match_score": 0.40,
    "experience": 0.25,
    "education": 0.20,
    "skills": 0.15
}
