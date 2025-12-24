from src.data_preprocessing import preprocess_data
from src.sentiment_model import apply_sentiment
from src.visualization import plot_sentiment

print("Starting Sentiment Analysis Project")

preprocess_data()
final_data = apply_sentiment()

print(final_data.head())

plot_sentiment(final_data)

print("Project Completed Successfully")
