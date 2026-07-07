import re

SKILLS = [

    "Python",
    "Java",
    "C",
    "C++",
    "C#",
    "SQL",
    "MySQL",
    "MongoDB",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Node.js",
    "Flask",
    "Django",
    "FastAPI",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "AWS",
    "Docker",
    "Git",
    "Linux",
    "Power BI",
    "Excel"

]

def extract_skills(text):

    found = []

    text = text.lower()

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, text):

            found.append(skill)

    return sorted(list(set(found)))