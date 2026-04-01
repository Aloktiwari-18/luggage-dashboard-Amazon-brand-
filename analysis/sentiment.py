from textblob import TextBlob
import pandas as pd

def run_sentiment():
    df = pd.read_csv("data/raw/reviews.csv")

    sentiments = []

    for review in df["review"]:
        polarity = TextBlob(review).sentiment.polarity
        sentiments.append(polarity)

    df["sentiment"] = sentiments
    df.to_csv("data/processed/sentiment_data.csv", index=False)

if __name__ == "__main__":
    run_sentiment()