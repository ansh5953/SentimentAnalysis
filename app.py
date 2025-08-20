"""
app.py
Flask API for Twitter Sentiment Analysis
"""
from flask import Flask, request, jsonify, render_template
import joblib
import re
import nltk
from nltk.corpus import stopwords
from textblob import TextBlob

nltk.download('stopwords')

app = Flask(__name__)

# Load model and vectorizer
model = joblib.load('sentiment_model.joblib')
vectorizer = joblib.load('vectorizer.joblib')

# Preprocessing function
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

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    text = data.get('text', '')
    processed = preprocess_text(text)
    vect = vectorizer.transform([processed])
    pred = model.predict(vect)[0]

    # Improved thresholds for TextBlob polarity
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity >= 0.3:
        tb_sentiment = 'very positive'
    elif polarity > 0.1:
        tb_sentiment = 'positive'
    elif polarity <= -0.3:
        tb_sentiment = 'very negative'
    elif polarity < -0.1:
        tb_sentiment = 'negative'
    else:
        tb_sentiment = 'neutral'

    # Combine model and TextBlob sentiment for final output
    if tb_sentiment == 'neutral':
        sentiment = pred  # Use model if TextBlob is unsure
    else:
        sentiment = tb_sentiment

    return jsonify({'sentiment': sentiment, 'model_sentiment': pred, 'polarity': polarity})

def home():
    return render_template('index.html')

# Home route
@app.route('/')
def home():
    return render_template('index.html')


# Sentiment Analysis route
@app.route('/sentiment')
def sentiment():
    return render_template('sentiment.html')

# About route
@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == "__main__":
    app.run(debug=True)
