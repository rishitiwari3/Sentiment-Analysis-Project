import pandas as pd
from textblob import TextBlob

def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

def apply_sentiment():
    data = pd.read_csv("data/cleaned_data.csv")
    data["Sentiment"] = data["cleaned_review"].apply(analyze_sentiment)
    return data
