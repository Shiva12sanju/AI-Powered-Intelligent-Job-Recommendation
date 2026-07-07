from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3
import os
import sys
from werkzeug.utils import secure_filename
from pathlib import Path

# Add utils to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Import utility functions
from utils.resume_parser import parse_resume
from utils.skill_extractor import extract_skills
from utils.career_guidance import get_guidance
from utils.recommendation_engine import recommend_jobs

# Configure template folder path
TEMPLATE_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'frontend')
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt'}

# Create upload folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__, template_folder=TEMPLATE_FOLDER)


app.secret_key = "jobportal"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

def allowed_file(filename):

    ALLOWED_EXTENSIONS = {
        "pdf",
        "doc",
        "docx",
        "txt"
    }

    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/profile")
def profile():
    user = {
        "name": "Shivaprasad",
        "email": "shivaprasad@gmail.com",
        "education": "MCA",
        "experience": "Fresher",
        "interest": "Data Science"
    }

    skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Flask"
    ]

    recommendations = [
        {
            "job": "Data Analyst",
            "skills": "Python, SQL, Power BI"
        },
        {
            "job": "Machine Learning Engineer",
            "skills": "Python, ML, TensorFlow"
        }
    ]

    return render_template(
        "profile.html",
        user=user,
        skills=skills,
        recommendations=recommendations
    )

@app.route("/resume-upload", methods=['GET', 'POST'])
def resume_upload():
    if request.method == 'POST':
        # Check if file is in request
        if 'resume_file' not in request.files:
            print("Resume Text:")
            print(resume_text)

            print("Skills:")
            print(found_skills)

            print("Guidance:")
            print(guidance)

            print("Recommendations:")
            print(recommendations)
            return jsonify({'error': 'No file part'}), 400
        
        file = request.files['resume_file']
        
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed. Use PDF, DOC, DOCX, or TXT'}), 400
        
        try:
            # Save file
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Parse resume
            resume_text = parse_resume(filepath)
            
            # Extract skills
            found_skills = extract_skills(resume_text)
            print("="*60)
            print("Resume Text:")
            print(resume_text[:1000])

            print("="*60)
            print("Extracted Skills:")
            print(found_skills)

            print("="*60)
            
            # Get career guidance
            guidance = get_guidance(found_skills)
            print(guidance)
            # Get job recommendations
            skills_string = ", ".join(found_skills)
            recommendations = recommend_jobs(skills_string)
            print(recommendations)
            
            return jsonify({
                'success': True,
                'resume_text': resume_text[:500],  # First 500 chars
                'skills': found_skills,
                'guidance': guidance,
                'recommendations': recommendations
            })
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return render_template("resume_upload.html")

@app.route("/api/analyze-skills", methods=['POST'])
def analyze_skills():
    try:
        data = request.get_json()
        skills_input = data.get('skills', '').strip()
        
        if not skills_input:
            return jsonify({'error': 'No skills provided'}), 400
        
        # Get career guidance
        guidance = get_guidance(skills_input.split(','))
        
        # Get job recommendations
        recommendations = recommend_jobs(skills_input)
        
        return jsonify({
            'success': True,
            'skills': skills_input.split(','),
            'guidance': guidance,
            'recommendations': recommendations
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route("/career-guidance")
def career_guidance():
    return render_template("career_guidance.html")

@app.route("/recommendations")
def recommendations():
    return render_template("recommendation.html")

if __name__ == "__main__":
    app.run(debug=True, host='127.0.0.1', port=5000)