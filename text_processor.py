import re
import nltk
from nltk.corpus import stopwords


# Download English stopwords
nltk.download("stopwords", quiet=True)


def clean_text(text):
    """
    Clean and preprocess resume text.

    Steps:
    1. Convert text to lowercase
    2. Remove email addresses
    3. Remove URLs
    4. Remove unnecessary special characters
    5. Remove extra spaces
    6. Remove common English stopwords
    7. Return cleaned text
    """

    # 1. Convert text to lowercase
    text = text.lower()

    # 2. Remove email addresses
    text = re.sub(
        r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b",
        " ",
        text
    )

    # 3. Remove URLs
    text = re.sub(
        r"https?://\S+|www\.\S+",
        " ",
        text
    )

    # 4. Protect important technical skills
    text = text.replace("c++", "cplusplus")
    text = text.replace("c#", "csharp")
    text = text.replace(".net", "dotnet")
    text = text.replace("node.js", "nodejs")
    text = text.replace("next.js", "nextjs")
    text = text.replace("react.js", "reactjs")
    text = text.replace("vue.js", "vuejs")

    # 5. Remove special characters and numbers
    text = re.sub(r"[^a-z\s]", " ", text)

    # 6. Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    # 7. Split text into individual words
    words = text.split()

    # 8. Get English stopwords
    stop_words = set(stopwords.words("english"))

    # Words that are important in resumes,
    # even though some may normally be considered stopwords
    important_words = {
        "ai",
        "ml",
        "python",
        "sql",
        "c",
        "cplusplus",
        "csharp",
        "java",
        "javascript",
        "typescript",
        "html",
        "css",
        "react",
        "reactjs",
        "nodejs",
        "nextjs",
        "dotnet",
        "aws",
        "azure",
        "gcp",
        "api",
        "apis"
    }

    # 9. Remove stopwords but keep important technical terms
    words = [
        word
        for word in words
        if word not in stop_words or word in important_words
    ]

    # 10. Join words back into a single string
    cleaned_text = " ".join(words)

    return cleaned_text