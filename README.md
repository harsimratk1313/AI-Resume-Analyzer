# 📄 AI Resume Analyzer & Job Matcher

An AI-powered web application that analyzes a resume against a job description and determines how well the candidate's profile matches the requirements of the role.

The application uses Natural Language Processing (NLP), TF-IDF text similarity, and skill matching to calculate a resume-job match score. It also identifies matched and missing skills, provides personalized insights and recommendations, and generates a downloadable PDF analysis report.

---

## 🚀 Project Overview

Finding out whether a resume is suitable for a particular job can be difficult and time-consuming.

This project provides an automated way to compare a resume with a specific job description and understand:

- How closely the resume matches the job
- Which required skills are already present
- Which skills may be missing
- How strong the textual similarity is
- What areas of the resume could be improved

The application provides these insights through an interactive Streamlit dashboard.

---

## ✨ Features

- 📄 Upload resume in PDF format
- 💼 Enter or paste a job description
- 🧹 Resume and job description text preprocessing
- 🔍 TF-IDF based text similarity analysis
- 🛠️ Automatic skill extraction
- ✅ Identify matched skills
- ❌ Identify missing skills
- 🎯 Calculate overall Resume-Job Match Score
- 📊 Display text similarity and skill match scores
- 💡 Generate resume insights
- 🚀 Provide improvement recommendations
- 📥 Download a detailed PDF analysis report
- 📑 View extracted and processed resume text

---

## 🧠 How It Works

```text
Resume PDF
    ↓
Text Extraction
    ↓
Text Preprocessing
    ↓
TF-IDF Similarity Analysis
    ↓
Skill Extraction & Comparison
    ↓
Score Calculation
    ↓
Resume Insights
    ↓
PDF Analysis Report
1. Resume Upload

The user uploads their resume as a PDF file.

2. Text Extraction

The application extracts text from the uploaded resume.

3. Text Preprocessing

The extracted resume text and job description are cleaned and processed before analysis.

4. TF-IDF Similarity

TF-IDF and cosine similarity are used to measure how closely the resume content matches the job description.

5. Skill Matching

The application identifies relevant skills in the resume and compares them with skills required in the job description.

6. Score Calculation

The text similarity and skill matching results are combined to generate the overall match score.

7. Insights & Recommendations

The application identifies strengths, missing skills, and areas where the resume could be improved.

8. PDF Report

The complete analysis can be downloaded as a PDF report.

📊 Analysis Results
Metric	Description
🎯 Overall Match	Combined resume-job compatibility score
📝 Text Similarity	Similarity between resume content and job description
🛠️ Skill Match	Match between resume skills and job requirements

The application also displays:

✅ Matched Skills
❌ Missing Skills
💡 Resume Insight
🚀 Improvement Recommendation
🛠️ Tech Stack
Programming Language
Python
Framework
Streamlit
NLP & Machine Learning
NLTK
Scikit-learn
TF-IDF Vectorization
Cosine Similarity
Text Preprocessing
PDF Processing
PyPDF
Report Generation
ReportLab
Version Control
Git
GitHub
📁 Project Structure
AI-Resume-Analyzer/
│
├── app.py
├── resume_parser.py
├── text_processor.py
├── tfidf_matcher.py
├── skill_extractor.py
├── score_calculator.py
├── requirements.txt
├── .gitignore
└── README.md
⚙️ Installation
1. Clone the Repository
git clone https://github.com/harsimratk1313/AI-Resume-Analyzer.git
2. Navigate to the Project
cd AI-Resume-Analyzer
3. Create a Virtual Environment
python -m venv venv
4. Activate the Virtual Environment

Windows PowerShell:

venv\Scripts\Activate.ps1
5. Install Dependencies
pip install -r requirements.txt
6. Run the Application
streamlit run app.py
💻 Usage
Upload your resume in PDF format.
Paste the job description.
Click 🚀 Analyze Resume.
Review the match score and skill analysis.
Check matched and missing skills.
Read the generated insight and recommendation.
Download the complete analysis using 📥 Download PDF Report.
📥 PDF Analysis Report

The generated PDF report contains:

Resume filename
Analysis date
Overall match score
Text similarity score
Skill match score
Match status
Matched skills
Missing skills
Resume insight
Recommended improvement
⚠️ Limitations
Skill matching depends on the skills recognized by the application.
TF-IDF primarily measures lexical similarity and may not fully understand semantic meaning.
A high similarity score does not guarantee that a candidate is qualified for a position.
PDF extraction quality may vary depending on resume formatting.
The application is intended as an analysis and assistance tool.
🔮 Future Improvements
🤖 LLM-powered semantic resume analysis
📌 ATS compatibility analysis
📊 Resume section-wise scoring
🎯 Job recommendations
🔗 LinkedIn profile analysis
🌐 Online deployment
📄 DOCX resume support
🧠 Transformer-based semantic similarity
📚 Personalized skill-learning recommendations
📊 Multiple job description comparison
🎓 Learning Outcomes

This project demonstrates practical implementation of:

Python programming
Natural Language Processing
Text preprocessing
TF-IDF vectorization
Cosine similarity
Skill extraction
Data-driven scoring
Streamlit development
PDF processing
PDF report generation
Git and GitHub
🎯 Project Objective

The goal of this project is to help job seekers understand how well their resume matches a specific job description and identify skills or areas that may need improvement.

👩‍💻 Author

Harsimrat Kaur

B.Tech – Artificial Intelligence & Machine Learning
CGC University Mohali

GitHub: https://github.com/harsimratk1313

⭐ Project

If you find this project useful, consider giving the repository a ⭐ on GitHub.

📜 License

This project is developed for educational and portfolio purposes.
