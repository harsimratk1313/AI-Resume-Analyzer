from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(resume_text, job_description):
    # Create the TF-IDF vectorizer
    vectorizer = TfidfVectorizer()

    # Convert resume and job description into numerical vectors
    tfidf_matrix = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    # Calculate cosine similarity
    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    # Convert the similarity value into a percentage
    match_score = similarity[0][0] * 100

    return round(match_score, 2)

if __name__ == "__main__":
    resume = "Python machine learning SQL pandas"
    
    job = "Python machine learning SQL pandas Docker AWS"

    score = calculate_similarity(resume, job)

    print("Match Score:", score, "%")