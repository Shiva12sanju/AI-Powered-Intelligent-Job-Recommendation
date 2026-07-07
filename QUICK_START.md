# ⚡ Quick Start Guide

## 🚀 Get Running in 2 Minutes

### 1. Install & Run (30 seconds)
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### 2. Open Browser
```
http://127.0.0.1:5000/
```

### 3. Try These Features

#### Test 1: Upload Resume
1. Click **"📤 Upload Resume"**
2. Upload any resume file (PDF/DOC/DOCX/TXT)
3. See extracted skills and recommendations

#### Test 2: Skills Analysis
1. Go to **Dashboard**
2. Enter: `Python, SQL, Machine Learning`
3. Click **Analyze**
4. See job recommendations

#### Test 3: Career Guidance
1. Go to **Career Guidance**
2. Enter: `Python, Flask`
3. Click **Get Guidance**
4. View your personalized roadmap

---

## 🎯 What You Can Do

| Feature | Location | Purpose |
|---------|----------|---------|
| **Resume Upload** | Home → Upload Resume | Extract skills from resume |
| **Skills Analysis** | Dashboard | Get recommendations for skills |
| **Career Guidance** | Career Guidance | View development roadmap |
| **Job Recommendations** | Results pages | See suitable jobs |
| **Profile** | Profile page | View all your information |

---

## 🔗 All Available Pages

- **Home**: http://127.0.0.1:5000/
- **Dashboard**: http://127.0.0.1:5000/dashboard
- **Upload Resume**: http://127.0.0.1:5000/resume-upload
- **Career Guidance**: http://127.0.0.1:5000/career-guidance
- **Profile**: http://127.0.0.1:5000/profile

---

## ✨ Key Features

✅ **Resume Parser** - Analyze your resume in seconds
✅ **Skill Extractor** - Automatic skill identification
✅ **Career Guidance** - Personalized development roadmap
✅ **Job Recommender** - AI-powered job suggestions
✅ **Interactive UI** - Modern, responsive design
✅ **Instant Analysis** - No waiting, real-time results

---

## 🧪 Test Integration

Verify everything works:
```bash
cd backend
python test_integration.py
```

Should see: `✅ ALL TESTS PASSED!`

---

## 📝 Example Input

### Resume Analysis
- Upload a resume with your skills
- System extracts: Python, SQL, Flask
- Gets recommendations for: Data Analyst, Backend Developer

### Skills Input
- Enter: `Python, JavaScript, React`
- Get recommendations for: Full Stack Developer, Frontend Engineer

### Career Guidance
- Enter: `Python, Machine Learning`
- Receive: Learn Deep Learning, Learn TensorFlow

---

## 🎯 Tips

💡 Use comma-separated skills: `Python, SQL, Machine Learning`
💡 Upload real resumes to see better extraction
💡 Visit all pages to understand features
💡 Customize skills list in utils/skill_extractor.py

---

## ⚠️ Common Issues

| Problem | Fix |
|---------|-----|
| Dependencies missing | `pip install -r requirements.txt` |
| Port 5000 in use | Edit port in app.py |
| File upload fails | Check file format (PDF/DOC/DOCX/TXT) |
| No recommendations | Ensure skills are in recognized list |

---

## 📞 Need Help?

1. Check `INTEGRATION_COMPLETE.md` for detailed docs
2. Check `INTEGRATION_GUIDE.md` for troubleshooting
3. Run tests: `python test_integration.py`
4. Check Flask console for error messages

---

**You're all set!** 🎉 Start exploring the portal!
