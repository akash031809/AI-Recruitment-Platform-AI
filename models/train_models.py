import os
import sys
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, r2_score

# Add parent directory to path for config import
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from config import (
        VECTORIZER_PATH, CLASSIFIER_PATH, SALARY_MODEL_PATH, ROLE_ENCODER_PATH,
        INTERVIEW_MODEL_PATH, SUCCESS_MODEL_PATH, METRICS_PATH, SALARY_CSV, EMPLOYEE_CSV
    )
except ImportError:
    models_dir = os.path.dirname(os.path.abspath(__file__))
    VECTORIZER_PATH = os.path.join(models_dir, "vectorizer.pkl")
    CLASSIFIER_PATH = os.path.join(models_dir, "resume_classifier.pkl")
    SALARY_MODEL_PATH = os.path.join(models_dir, "salary_model.pkl")
    ROLE_ENCODER_PATH = os.path.join(models_dir, "role_encoder.pkl")
    INTERVIEW_MODEL_PATH = os.path.join(models_dir, "interview_model.pkl")
    SUCCESS_MODEL_PATH = os.path.join(models_dir, "success_model.pkl")
    METRICS_PATH = os.path.join(models_dir, "model_metrics.json")
    SALARY_CSV = os.path.join(os.path.dirname(models_dir), "datasets", "salary.csv")
    EMPLOYEE_CSV = os.path.join(os.path.dirname(models_dir), "datasets", "employee.csv")

def train_and_save_models():
    metrics = {}

    print("Training Resume Classifier Model...")
    resumes_data = [
        ("Python Machine Learning Deep Learning TensorFlow PyTorch NLP SQL AI Neural Networks", "AI Engineer"),
        ("Python Scikit-learn XGBoost MLOps Model Deployment Statistics ML Pipeline Docker", "Machine Learning Engineer"),
        ("Python R SQL Machine Learning Data Analysis Pandas Numpy Statistics Visualization Tableau", "Data Scientist"),
        ("HTML CSS JavaScript React Node.js Express MongoDB Web Development Frontend Fullstack", "Web Developer"),
        ("Java Spring Boot Microservices SQL REST API Backend Systems Software Engineering Git", "Software Engineer"),
        ("AWS Docker Kubernetes CI/CD Linux Terraform Cloud Infrastructure DevOps Automation Bash", "DevOps Engineer"),
        ("Recruitment Sourcing Candidate Screening Talent Acquisition HR Analytics Employee Relations", "HR Specialist"),
        ("React TypeScript CSS Redux Next.js Frontend UI UX Web Components Design", "Frontend Developer"),
        ("Python SQL Spark Airflow Snowflake ETL Data Warehouse Big Data Hadoop Data Engineering", "Data Engineer"),
        ("Cybersecurity Network Defense Penetration Testing Vulnerability Assessment Linux SIEM Firewalls", "Cybersecurity Analyst"),
    ] * 10

    texts, labels = zip(*resumes_data)
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1)
    X_text = vectorizer.fit_transform(texts)

    classifier = LogisticRegression(C=10.0, max_iter=500)
    classifier.fit(X_text, labels)

    preds_cls = classifier.predict(X_text)
    cls_acc = round(float(accuracy_score(labels, preds_cls)) * 100, 1)
    metrics["resume_classifier_accuracy"] = cls_acc
    print(f"Resume Classifier Accuracy: {cls_acc}%")

    joblib.dump(vectorizer, VECTORIZER_PATH)
    joblib.dump(classifier, CLASSIFIER_PATH)
    print(f"Saved vectorizer.pkl and resume_classifier.pkl")

    # 2. Train Salary Model
    print("Training Salary Prediction Model...")
    if os.path.exists(SALARY_CSV):
        df_sal = pd.read_csv(SALARY_CSV)
    else:
        df_sal = pd.DataFrame({
            "job_role": ["AI Engineer", "Data Scientist", "Software Engineer", "Web Developer", "DevOps Engineer", "HR Specialist"],
            "experience_years": [1, 3, 5, 2, 4, 3],
            "education_level": ["B.Tech", "M.Tech", "B.Tech", "BCA", "B.Tech", "MBA"],
            "num_skills": [5, 8, 7, 4, 6, 5],
            "salary_lpa": [7.5, 14.0, 15.0, 6.0, 12.5, 7.0]
        })

    role_encoder = LabelEncoder()
    df_sal["role_encoded"] = role_encoder.fit_transform(df_sal["job_role"])

    edu_map = {"BCA": 1, "B.Sc": 1, "BBA": 1, "B.Tech": 2, "B.E.": 2, "M.Tech": 3, "M.S.": 3, "MBA": 3, "Ph.D.": 4}
    df_sal["edu_encoded"] = df_sal["education_level"].map(lambda x: edu_map.get(str(x), 2))

    X_sal = df_sal[["role_encoded", "experience_years", "edu_encoded", "num_skills"]]
    y_sal = df_sal["salary_lpa"]

    sal_model = RandomForestRegressor(n_estimators=100, random_state=42)
    sal_model.fit(X_sal, y_sal)

    preds_sal = sal_model.predict(X_sal)
    r2 = round(float(r2_score(y_sal, preds_sal)), 3)
    metrics["salary_model_r2"] = r2
    print(f"Salary Model R² Score: {r2}")

    joblib.dump(sal_model, SALARY_MODEL_PATH)
    joblib.dump(role_encoder, ROLE_ENCODER_PATH)
    print("Saved salary_model.pkl and role_encoder.pkl")

    # 3. Train Interview Performance Model
    print("Training Interview Performance Model...")
    if os.path.exists(EMPLOYEE_CSV):
        df_emp = pd.read_csv(EMPLOYEE_CSV)
    else:
        df_emp = pd.DataFrame({
            "experience_years": [4, 2, 5, 1, 6],
            "skills_count": [8, 6, 9, 4, 10],
            "communication_score": [88, 75, 92, 65, 85],
            "aptitude_score": [85, 70, 90, 60, 88],
            "passed_interview": [1, 1, 1, 0, 1],
            "high_performer": [1, 0, 1, 0, 1]
        })

    X_int = df_emp[["experience_years", "skills_count", "communication_score", "aptitude_score"]]
    y_int = df_emp["passed_interview"]

    interview_model = RandomForestClassifier(n_estimators=100, random_state=42)
    interview_model.fit(X_int, y_int)

    preds_int = interview_model.predict(X_int)
    int_acc = round(float(accuracy_score(y_int, preds_int)) * 100, 1)
    metrics["interview_model_accuracy"] = int_acc
    print(f"Interview Model Accuracy: {int_acc}%")

    joblib.dump(interview_model, INTERVIEW_MODEL_PATH)
    print("Saved interview_model.pkl")

    # 4. Train Candidate Success Model
    print("Training Candidate Success Prediction Model...")
    X_succ = df_emp[["experience_years", "skills_count", "communication_score", "aptitude_score"]]
    y_succ = df_emp["high_performer"]

    success_model = RandomForestClassifier(n_estimators=100, random_state=42)
    success_model.fit(X_succ, y_succ)

    preds_succ = success_model.predict(X_succ)
    succ_acc = round(float(accuracy_score(y_succ, preds_succ)) * 100, 1)
    metrics["success_model_accuracy"] = succ_acc
    print(f"Candidate Success Model Accuracy: {succ_acc}%")

    joblib.dump(success_model, SUCCESS_MODEL_PATH)
    print("Saved success_model.pkl")

    # Save metrics JSON
    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    print(f"Saved model evaluation metrics to {METRICS_PATH}")

    print("All ML models trained and saved successfully!")
    return metrics

if __name__ == "__main__":
    train_and_save_models()

