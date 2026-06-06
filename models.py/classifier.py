from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

training_text = [
    "AI and machine learning",
    "Football match today",
    "Politics and elections",
    "Computer science project"
]

labels = [
    "Technology",
    "Sports",
    "Politics",
    "Technology"
]

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(
    training_text
)

model = MultinomialNB()

model.fit(X, labels)

def classify_text(text):

    text_vector = vectorizer.transform(
        [text]
    )

    prediction = model.predict(
        text_vector
    )

    return prediction[0]