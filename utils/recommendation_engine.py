import pandas as pd
import joblib
import os
from sklearn.metrics.pairwise import cosine_similarity

# Default job recommendations (fallback if dataset not found)
DEFAULT_JOBS = [
    {"job_title": "Python Developer", "skills": "Python, Flask, Django, REST APIs"},
    {"job_title": "Data Scientist", "skills": "Python, Machine Learning, Statistics, SQL"},
    {"job_title": "Data Analyst", "skills": "SQL, Python, Power BI, Excel"},
    {"job_title": "Machine Learning Engineer", "skills": "Python, Machine Learning, TensorFlow, Deep Learning"},
    {"job_title": "Full Stack Developer", "skills": "Python, JavaScript, SQL, React, Flask"},
    {"job_title": "Backend Engineer", "skills": "Python, SQL, Docker, AWS, API Design"},
    {"job_title": "AI Engineer", "skills": "Python, Machine Learning, Neural Networks, NLP"},
    {"job_title": "Data Engineer", "skills": "Python, SQL, Apache Spark, ETL, Big Data"},
]

# Try to load real data if available
jobs = None
vectorizer = None
job_vectors = None

try:
    jobs_path = "dataset/jobs.csv"
    # Check if file exists in current directory or parent directory
    if not os.path.exists(jobs_path):
        jobs_path = os.path.join("..", "dataset", "jobs.csv")
    
    if os.path.exists(jobs_path):
        jobs = pd.read_csv(jobs_path)
except Exception as e:
    print(f"Warning: Could not load jobs dataset: {e}")

try:
    vectorizer_path = "models/tfidf_vectorizer.pkl"
    if not os.path.exists(vectorizer_path):
        vectorizer_path = os.path.join("..", "models", "tfidf_vectorizer.pkl")
    
    if os.path.exists(vectorizer_path):
        vectorizer = joblib.load(vectorizer_path)
except Exception as e:
    print(f"Warning: Could not load vectorizer: {e}")

try:
    model_path = "models/recommendation_model.pkl"
    if not os.path.exists(model_path):
        model_path = os.path.join("..", "models", "recommendation_model.pkl")
    
    if os.path.exists(model_path):
        job_vectors = joblib.load(model_path)
except Exception as e:
    print(f"Warning: Could not load recommendation model: {e}")

def recommend_jobs(user_skills):
    """
    Recommend jobs based on user skills.
    Uses ML model if available, otherwise returns default recommendations.
    """
    
    # If we have the ML model and data, use it
    if vectorizer is not None and job_vectors is not None and jobs is not None:
        try:
            user_vector = vectorizer.transform([user_skills])
            similarity = cosine_similarity(user_vector, job_vectors)
            top_jobs = similarity.argsort()[0][-5:]
            
            results = []
            for i in reversed(top_jobs):
                results.append({
                    "job": jobs.iloc[i]["job_title"],
                    "skills": jobs.iloc[i]["skills"]
                })
            return results
        except Exception as e:
            print(f"Warning: ML recommendation failed: {e}")
    
    # Fallback: Return default recommendations based on skill matching
    user_skills_lower = user_skills.lower()
    matched_jobs = []
    
    for job in DEFAULT_JOBS:
        job_skills_lower = job["skills"].lower()
        # Count how many user skills are in the job requirements
        match_count = sum(1 for skill in user_skills_lower.split(",") 
                         if skill.strip() in job_skills_lower)
        if match_count > 0:
            matched_jobs.append((match_count, job))
    
    # Sort by match count and return top 5
    matched_jobs.sort(key=lambda x: x[0], reverse=True)
    results = [job for _, job in matched_jobs[:5]]
    
    # If no matches, return all defaults
    if not results:
        results = DEFAULT_JOBS[:5]
    
    return results