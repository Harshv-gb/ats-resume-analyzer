from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

# Common HR/Job Description filler words to ignore
JD_FILLER_WORDS = {
    "looking", "join", "strong", "experience", "required", "plus", "big",
    "work", "working", "build", "building", "collaborate", "team", "role",
    "candidate", "ideal", "skills", "ability", "using", "use", "knowledge",
    "good", "great", "excellent", "preferred", "responsibilities", "requirements",
    "company", "position", "opportunity", "apply", "years", "year", "including",
    "help", "ensure", "support", "new", "make", "need", "must", "able", "well"
}

CUSTOM_STOP_WORDS = list(ENGLISH_STOP_WORDS.union(JD_FILLER_WORDS))

def analyze_match(resume_text: str, jd_text: str) -> dict:
    """Computes a hybrid ATS score while filtering out HR/JD filler words."""
    vectorizer = CountVectorizer(stop_words=CUSTOM_STOP_WORDS)
    matrix = vectorizer.fit_transform([resume_text, jd_text])

    feature_names = vectorizer.get_feature_names_out()
    resume_counts = matrix[0].toarray().flatten()
    jd_counts = matrix[1].toarray().flatten()

    # 1. Extract meaningful keywords from the Job Description
    jd_keywords = [
        feature_names[i] for i in range(len(feature_names)) if jd_counts[i] > 0
    ]

    matched_keywords = [
        word for word in jd_keywords
        if resume_counts[vectorizer.vocabulary_[word]] > 0
    ]
    missing_keywords = [
        word for word in jd_keywords
        if resume_counts[vectorizer.vocabulary_[word]] == 0
    ]

    # 2. Keyword Coverage Score (% of real JD keywords found in resume)
    keyword_score = (len(matched_keywords) / len(jd_keywords)) * 100 if jd_keywords else 0

    # 3. Cosine Similarity Score
    cos_sim = cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100

    # 4. Hybrid ATS Score (70% Keyword Coverage + 30% Cosine Similarity)
    final_score = round((0.7 * keyword_score) + (0.3 * cos_sim), 1)

    return {
        "score": min(final_score, 100.0),
        "matched": matched_keywords[:15],
        "missing": missing_keywords[:15],
    }