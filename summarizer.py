import heapq
from nltk.tokenize import sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer

def summarize_text(text, num_sentences=5):

    sentences = sent_tokenize(text)

    if len(sentences) <= num_sentences:
        return text

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(sentences)

    scores = tfidf_matrix.sum(axis=1)

    sentence_scores = {}

    for i in range(len(sentences)):
        sentence_scores[sentences[i]] = scores[i, 0]

    best_sentences = heapq.nlargest(
        num_sentences,
        sentence_scores,
        key=sentence_scores.get
    )

    return " ".join(best_sentences)