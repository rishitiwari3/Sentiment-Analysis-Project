import matplotlib.pyplot as plt
import seaborn as sns

def plot_sentiment(data):
    plt.figure(figsize=(6,4))
    sns.countplot(x="Sentiment", data=data)
    plt.title("Sentiment Distribution")
    plt.show()
