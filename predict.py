"""
predict.py
Load trained model and predict sentiment for a given tweet text.
"""
import joblib
import re
import nltk
from nltk.corpus import stopwords
from textblob import TextBlob

# Download NLTK stopwords if not already present
nltk.download('stopwords')

# Preprocessing function (same as training)
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"@[A-Za-z0-9_]+", "", text)
    text = re.sub(r"#[A-Za-z0-9_]+", "", text)
    text = re.sub(r"[^a-zA-Z ]", "", text)
    words = text.split()
    stop_words = set(stopwords.words('english'))
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

# Load model and vectorizer
model = joblib.load('sentiment_model.joblib')
vectorizer = joblib.load('vectorizer.joblib')

def predict_sentiment(text):
    processed = preprocess_text(text)
    vect = vectorizer.transform([processed])
    pred = model.predict(vect)[0]
    return pred

# Example usage
if __name__ == "__main__":
    tweet = input("Enter tweet text: ")
    print("Predicted sentiment:", predict_sentiment(tweet))
