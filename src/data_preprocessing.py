import pandas as pd
import re
import nltk
from nltk.corpus import stopwords

nltk.download('stopwords')

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    words = text.split()
    words = [word for word in words if word not in stopwords.words('english')]
    return " ".join(words)

def preprocess_data():
    data = pd.read_csv("data/amazon_reviews.csv")
    data["cleaned_review"] = data["review"].apply(clean_text)
    data.to_csv("data/cleaned_data.csv", index=False)
    print("Data preprocessing completed")

if __name__ == "__main__":
    preprocess_data()
