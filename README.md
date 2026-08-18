# AI Recruitment Platform

An enterprise-grade, machine learning-powered **AI Recruitment Platform** designed to automate and enhance end-to-end talent acquisition processes. The platform performs automated resume parsing, job role classification, semantic resume-to-job matching, candidate ranking, skill gap analysis with course recommendations, interview performance prediction, candidate success forecasting, salary estimation in ₹ LPA, recruiter analytics telemetry, and AI candidate recommendations.

---

## 🌟 Key Features & Modules

1. **3D Cover Flow Homepage:** Interactive visual card slider featuring all 13 project modules with smooth glassmorphism styling and Times New Roman typography.
2. **Module 1: Resume Parsing:** Parses PDF, DOCX, and TXT files to extract Name, Email, Phone, Skills, Education, and Experience.
3. **Module 2: Resume Classification:** Predicts candidate category (AI Engineer, Data Scientist, Web Developer, Software Engineer, HR, DevOps) using TF-IDF + Logistic Regression / Random Forest.
4. **Module 3: Job Role Recommendation:** Evaluates candidate skill sets and recommends top matching job roles with fit percentages.
5. **Module 4: Resume-to-Job Matching:** Calculates semantic TF-IDF and SBERT cosine similarity scores (%) between resumes and job descriptions.
6. **Module 5: Candidate Ranking:** Ranks applicant pools using a multi-factor weighted scoring algorithm (Match Score, Experience, Education, Skills).
7. **Module 6: Skill Gap Analysis:** Compares candidate skills against job requirements, highlights missing competencies, and recommends online courses (Coursera, Udemy, NPTEL).
8. **Module 7: Interview Performance Prediction:** Predicts candidate interview pass probability (%) using trained Random Forest classifiers and interactive gauge charts.
9. **Module 8: Candidate Success Prediction:** Classifies candidates into high performers and estimates 2-year retention rates.
10. **Module 9: Salary Prediction:** Predicts market compensation in ₹ LPA based on experience, education, skills, and target role using Random Forest Regressor models.
11. **Module 10: Recruiter Dashboard:** Displays real-time telemetry, hiring funnels, skill distributions, monthly hiring velocity, and applicant metrics using Plotly.
12. **Module 11: AI Candidate Recommendation:** Vector embedding recommendation engine recommending the Top 10 candidates from applicant pools.
13. **Floating AI Assistant:** Interactive AI chat assistant available across all pages to answer recruitment queries and generate interview questions.

---

## 🛠️ Technology Stack

- **Frontend & Interface:** Streamlit, HTML5, Custom Glassmorphism CSS, Plotly
- **Typography:** Times New Roman
- **Programming Language:** Python 3.10 / 3.11 / 3.13
- **Machine Learning & NLP:** Scikit-learn, XGBoost, Pandas, NumPy, NLTK, spaCy, RapidFuzz, Joblib
- **Document Extractors:** `pdfplumber`, `PyPDF2`, `python-docx`

---

## 📁 Project Structure

```
AI-Recruitment-Platform/
│
├── app.py                     # Main Streamlit Application Entry Point
├── requirements.txt           # Python Dependencies
├── README.md                  # Project Documentation
│
├── datasets/                  # Datasets & Sample Files
│   ├── jobs.csv               # Open Job Positions Dataset
│   ├── salary.csv             # Salary Prediction Training Dataset
│   ├── employee.csv           # Employee Performance & Interview Dataset
│   ├── candidates.csv         # Candidate Leaderboard Database
│   └── sample_resumes/        # Sample Resumes for Testing
│
├── models/                    # Trained Machine Learning Pickles
│   ├── train_models.py        # Automated Script to Train & Save Models
│   ├── resume_classifier.pkl  # TF-IDF Classifier
│   ├── salary_model.pkl       # Random Forest Regressor for Salary
│   ├── interview_model.pkl    # Interview Performance Classifier
│   ├── success_model.pkl      # Candidate Success Classifier
│   ├── role_encoder.pkl       # Label Encoder for Roles
│   └── vectorizer.pkl         # TF-IDF Vectorizer
│
├── modules/                   # Individual Feature Modules
│   ├── parser.py              # Resume Parser Module
│   ├── classifier.py          # Domain Classifier Module
│   ├── recommender.py         # Job Role Recommendation Module
│   ├── matcher.py              # Resume-to-Job Matching Module
│   ├── ranking.py              # Candidate Ranking Leaderboard
│   ├── skill_gap.py           # Skill Gap & Course Recommender
│   ├── interview.py           # Interview Pass Predictor
│   ├── success.py             # High Performer Predictor
│   ├── salary.py              # Salary Estimator (LPA)
│   ├── dashboard.py           # Recruiter Analytics Telemetry
│   ├── ai_recommendation.py   # AI Top 10 Candidate Recommender
│   └── about.py               # Technical System Documentation
│
└── utils/                     # Custom Utility Scripts
    ├── styles.py              # Custom CSS Theme & 3D Cover Flow Styling
    ├── preprocessing.py       # Text Cleaning & Cosine Similarity Engine
    └── helpers.py             # File Readers & Plotly Gauge Generators
```

---

## 🚀 Setup & Execution Instructions

### 1. Prerequisites
Ensure Python 3.10+ is installed on your system.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Train Machine Learning Models
Generate all `.pkl` models by executing:
```bash
python models/train_models.py
```

### 4. Run the Streamlit Application
```bash
streamlit run app.py
```

---

## 🎯 Verification & Testing
- Open `http://localhost:8501` in your browser.
- Browse the **3D Cover Flow homepage** and launch any module card.
- Test resume parsing by uploading sample resumes from `datasets/sample_resumes/sample_ai_engineer.txt`.
- Inspect candidate predictions, salary estimations (₹ LPA), and recruiter dashboard telemetry.
- Query the **Floating AI Candidate Assistant** at the bottom of the page.
