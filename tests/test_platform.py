import os
import sys
import json
import joblib
import unittest
import pandas as pd

# Add root directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    JOBS_CSV, SALARY_CSV, CANDIDATES_CSV, EMPLOYEE_CSV,
    VECTORIZER_PATH, CLASSIFIER_PATH, SALARY_MODEL_PATH, ROLE_ENCODER_PATH,
    INTERVIEW_MODEL_PATH, SUCCESS_MODEL_PATH, METRICS_PATH
)
from utils.preprocessing import clean_text, extract_skills_from_text, calculate_cosine_similarity
from modules.parser import (
    extract_name, extract_email, extract_phone, extract_education, extract_experience_years
)
from modules.ranking import calculate_weighted_score
from models.train_models import train_and_save_models

class TestResumeParser(unittest.TestCase):
    def setUp(self):
        self.sample_text = """
        Alex Mercer
        Email: alex.mercer@example.com
        Phone: +91 98765 43210
        Experience: 5 years of experience in AI and Machine Learning.
        Education: Master of Technology (M.Tech) in Computer Science & AI
        Skills: Python, TensorFlow, PyTorch, SQL, Docker
        """

    def test_extract_name(self):
        name = extract_name(self.sample_text)
        self.assertEqual(name, "Alex Mercer")

    def test_extract_email(self):
        email = extract_email(self.sample_text)
        self.assertEqual(email, "alex.mercer@example.com")

    def test_extract_phone(self):
        phone = extract_phone(self.sample_text)
        self.assertTrue("98765" in phone)

    def test_extract_education(self):
        edu = extract_education(self.sample_text)
        self.assertTrue(any("M.Tech" in e for e in edu))

    def test_extract_experience_years(self):
        exp = extract_experience_years(self.sample_text)
        self.assertEqual(exp, 5.0)

class TestTextPreprocessing(unittest.TestCase):
    def test_clean_text(self):
        raw = "Check out https://example.com #AI @candidate test text!!!"
        cleaned = clean_text(raw)
        self.assertNotIn("http", cleaned)
        self.assertNotIn("#", cleaned)
        self.assertIn("test text", cleaned)

    def test_extract_skills(self):
        text = "I have expertise in Python, SQL, Docker, Machine Learning, and AWS."
        skills = extract_skills_from_text(text)
        self.assertIn("PYTHON", skills)
        self.assertIn("SQL", skills)
        self.assertIn("AWS", skills)
        self.assertIn("Docker", skills)

    def test_calculate_cosine_similarity(self):
        text1 = "Python Machine Learning Deep Learning TensorFlow"
        text2 = "Python Deep Learning TensorFlow PyTorch"
        score = calculate_cosine_similarity(text1, text2)
        self.assertGreater(score, 50.0)

class TestCandidateRanking(unittest.TestCase):
    def test_weighted_score_calculation(self):
        score = calculate_weighted_score(
            match_score=90.0,
            exp_years=4.0,
            edu_level="M.Tech",
            num_skills=8
        )
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 100.0)
        self.assertEqual(score, 83.8)

class TestDatasetsIntegrity(unittest.TestCase):
    def test_jobs_csv(self):
        self.assertTrue(os.path.exists(JOBS_CSV))
        df = pd.read_csv(JOBS_CSV)
        self.assertIn("job_title", df.columns)
        self.assertGreater(len(df), 0)

    def test_salary_csv(self):
        self.assertTrue(os.path.exists(SALARY_CSV))
        df = pd.read_csv(SALARY_CSV)
        self.assertIn("salary_lpa", df.columns)
        self.assertGreater(len(df), 0)

    def test_candidates_csv(self):
        self.assertTrue(os.path.exists(CANDIDATES_CSV))
        df = pd.read_csv(CANDIDATES_CSV)
        self.assertIn("candidate_id", df.columns)
        self.assertGreater(len(df), 0)

    def test_employee_csv(self):
        self.assertTrue(os.path.exists(EMPLOYEE_CSV))
        df = pd.read_csv(EMPLOYEE_CSV)
        self.assertIn("passed_interview", df.columns)
        self.assertGreater(len(df), 0)

class TestMLModelTrainingAndInference(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        train_and_save_models()

    def test_resume_classifier_inference(self):
        self.assertTrue(os.path.exists(VECTORIZER_PATH))
        self.assertTrue(os.path.exists(CLASSIFIER_PATH))

        vectorizer = joblib.load(VECTORIZER_PATH)
        classifier = joblib.load(CLASSIFIER_PATH)

        sample_text = "Python Machine Learning TensorFlow PyTorch Deep Learning NLP"
        vec = vectorizer.transform([clean_text(sample_text)])
        pred = classifier.predict(vec)[0]
        self.assertIn(pred, ["AI Engineer", "Machine Learning Engineer", "Data Scientist"])

    def test_salary_model_inference(self):
        self.assertTrue(os.path.exists(SALARY_MODEL_PATH))
        self.assertTrue(os.path.exists(ROLE_ENCODER_PATH))

        sal_model = joblib.load(SALARY_MODEL_PATH)
        role_encoder = joblib.load(ROLE_ENCODER_PATH)

        role_idx = role_encoder.transform(["AI Engineer"])[0]
        # Features: role_encoded, exp_years, edu_encoded, num_skills
        sample_input = [[role_idx, 3.5, 2, 7]]
        pred_salary = float(sal_model.predict(sample_input)[0])
        self.assertGreater(pred_salary, 5.0)

    def test_interview_model_inference(self):
        self.assertTrue(os.path.exists(INTERVIEW_MODEL_PATH))
        model = joblib.load(INTERVIEW_MODEL_PATH)
        # Features: exp_years, num_skills, comm_score, apt_score
        sample_input = [[4.0, 7, 85, 88]]
        prob = model.predict_proba(sample_input)[0]
        self.assertEqual(len(prob), 2)

    def test_success_model_inference(self):
        self.assertTrue(os.path.exists(SUCCESS_MODEL_PATH))
        model = joblib.load(SUCCESS_MODEL_PATH)
        sample_input = [[5.0, 8, 88, 90]]
        prob = model.predict_proba(sample_input)[0]
        self.assertEqual(len(prob), 2)

    def test_metrics_json_exists(self):
        self.assertTrue(os.path.exists(METRICS_PATH))
        with open(METRICS_PATH, "r", encoding="utf-8") as f:
            metrics = json.load(f)
        self.assertIn("resume_classifier_accuracy", metrics)
        self.assertIn("salary_model_r2", metrics)

if __name__ == "__main__":
    unittest.main()
