# AI-Powered Intelligent Job Recommendation and Personalized Career Guidance Portal Using Machine Learning

## 📌 Project Overview

The AI-Powered Intelligent Job Recommendation and Personalized Career Guidance Portal is a web-based application that helps users discover suitable career opportunities based on their skills, education, interests, and resume information.

The system uses Machine Learning and Natural Language Processing (NLP) techniques to analyze user profiles and recommend relevant jobs while providing personalized career guidance and skill improvement suggestions.

---

## 🎯 Objectives

* Recommend suitable jobs based on user skills and qualifications.
* Analyze resumes using NLP techniques.
* Identify skill gaps between users and job requirements.
* Provide personalized career guidance.
* Suggest courses and certifications for career growth.

---

## 🛠 Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap

### Backend

* Python
* Flask

### Machine Learning

* Scikit-Learn
* TF-IDF Vectorization
* Cosine Similarity

### NLP

* NLTK
* SpaCy

### Database

* SQLite

### Other Libraries

* Pandas
* NumPy
* Joblib
* PDFPlumber

---

## 📂 Project Structure

```text
job_recommendation_portal/
│
├── app.py
├── requirements.txt
├── database.db
│
├── models/
│   ├── recommendation_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── dataset/
│   ├── jobs.csv
│   ├── skills.csv
│   └── courses.csv
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── uploads/
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── recommendation.html
│   ├── career_guidance.html
│   └── profile.html
│
├── utils/
│   ├── resume_parser.py
│   ├── recommendation_engine.py
│   ├── skill_extractor.py
│   └── career_guidance.py
│
└── README.md
```

---

## ✨ Key Features

### User Management

* User Registration
* User Login
* Profile Management

### Resume Analysis

* Upload Resume (PDF)
* Extract Skills Automatically
* Resume Scoring

### Job Recommendation

* Skill-Based Recommendations
* Similar Job Suggestions
* Match Percentage Calculation

### Career Guidance

* Skill Gap Analysis
* Recommended Learning Paths
* Certification Suggestions

### Admin Module

* Manage Users
* Add/Delete Job Listings
* View Recommendation Reports

---

## 🔄 System Workflow

1. User registers and logs in.
2. User uploads resume or enters skills manually.
3. NLP module extracts skills from resume.
4. Recommendation engine compares skills with job dataset.
5. Machine Learning model calculates similarity score.
6. Suitable jobs are recommended.
7. Career guidance and learning resources are displayed.

---

## 🧠 Machine Learning Techniques

### TF-IDF Vectorization

Converts textual skills and job descriptions into numerical vectors.

### Cosine Similarity

Measures similarity between user skills and job requirements.

### NLP Processing

Used for:

* Resume Parsing
* Skill Extraction
* Text Cleaning
* Keyword Matching

---

## 🗄 Database Schema

### Users Table

```sql
CREATE TABLE users (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
password TEXT
);
```

### User Skills Table

```sql
CREATE TABLE user_skills (
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
skill TEXT
);
```

### Recommendations Table

```sql
CREATE TABLE recommendations (
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
job_title TEXT,
score REAL
);
```

---

## 📊 Sample Dataset

### jobs.csv

```csv
job_title,skills
Data Analyst,"Python,SQL,Excel,Power BI"
Data Scientist,"Python,Machine Learning,NLP"
Web Developer,"HTML,CSS,JavaScript,Flask"
Software Engineer,"Java,Python,DSA"
AI Engineer,"Python,Deep Learning,TensorFlow"
```

---

## ⚙ Installation Steps

### Step 1: Clone Project

```bash
git clone https://github.com/yourusername/job-recommendation-portal.git
cd job-recommendation-portal
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Download NLP Resources

```bash
python -m spacy download en_core_web_sm
```

### Step 6: Run Application

```bash
python app.py
```

---

## 🌐 Access Application

Open browser and visit:

```text
http://127.0.0.1:5000
```

---

## 📦 Requirements

```txt
Flask==3.0.3
pandas==2.2.2
numpy==1.26.4
scikit-learn==1.5.0
nltk==3.8.1
spacy==3.7.5
pdfplumber==0.11.1
joblib==1.4.2
```

---

## 🚀 Future Enhancements

* Deep Learning-Based Recommendation Engine
* LinkedIn Profile Integration
* Real-Time Job API Integration
* Interview Preparation Assistant
* AI Career Chatbot
* Resume Ranking System
* Salary Prediction Module

---

## 📈 Project Outcomes

* Improved job matching accuracy.
* Personalized career recommendations.
* Automated resume analysis.
* Enhanced user career planning.
* Practical application of Machine Learning and NLP.

---

## 👨‍💻 Developed By

MCA Final Year Project

AI-Powered Intelligent Job Recommendation and Personalized Career Guidance Portal Using Machine Learning

Technology Stack: Python, Flask, Machine Learning, NLP, SQLite, HTML, CSS, JavaScript.
