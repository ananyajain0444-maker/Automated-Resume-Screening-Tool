from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(resumes, job_desc):
    documents = resumes + [job_desc]

    tfidf = TfidfVectorizer(stop_words='english')
    matrix = tfidf.fit_transform(documents)

    scores = cosine_similarity(matrix[-1], matrix[:-1])[0]
    return scores