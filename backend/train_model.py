import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer

jobs = pd.read_csv("dataset/jobs.csv")

vectorizer = TfidfVectorizer()

job_vectors = vectorizer.fit_transform(jobs["skills"])

joblib.dump(vectorizer,"models/tfidf_vectorizer.pkl")
joblib.dump(job_vectors,"models/recommendation_model.pkl")

print("Model Trained Successfully")