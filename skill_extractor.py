import re


# Skills that our system knows about
SKILLS = [
    "python",
    "java",
    "c++",
    "c",
    "sql",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data analysis",
    "data science",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "nlp",
    "natural language processing",
    "aws",
    "docker",
    "git",
    "github",
    "streamlit",
    "flask",
    "django",
    "html",
    "css",
    "javascript",
    "react",
    "mongodb",
    "mysql",
    "postgresql",
    "excel",
    "power bi",
    "tableau",
    "rest api",
    "api",
    "oop",
    "object oriented programming",
    "data structures",
    "problem solving"
]


def extract_skills(text):
    """
    Find known skills inside the given text.
    """

    # Convert text to lowercase
    text = text.lower()

    found_skills = []

    for skill in SKILLS:

        # Search for the skill in the text
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def compare_skills(resume_text, job_description):
    """
    Compare skills in the resume with skills required by the job.
    """

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched_skills = []

    for skill in job_skills:
        if skill in resume_skills:
            matched_skills.append(skill)

    missing_skills = []

    for skill in job_skills:
        if skill not in resume_skills:
            missing_skills.append(skill)

    return matched_skills, missing_skills
if __name__ == "__main__":
    resume = "Python developer with experience in machine learning, SQL, pandas and Git."

    job = "We are looking for a Python developer with experience in machine learning, SQL, pandas, AWS and Docker."

    matched, missing = compare_skills(resume, job)

    print("Matched Skills:")
    print(matched)

    print("Missing Skills:")
    print(missing)
