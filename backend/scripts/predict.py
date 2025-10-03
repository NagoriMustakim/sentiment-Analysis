import joblib

# 1. Load the trained model and vectorizer
clf = joblib.load("../models/sentiment_model.pkl")
vectorizer = joblib.load("../models/vectorizer.pkl")

# 2. Function to predict sentiment
def predict_sentiment(text: str):
    # Transform text into vector
    X = vectorizer.transform([text])
    # Predict label
    prediction = clf.predict(X)[0]
    return prediction

# 3. Test with examples
if __name__ == "__main__":
    samples = [
        "The food was absolutely amazing, I loved it!",
        "bad service and rude staff.",
        "ugly ambiance and bad smell.",
    ]
    
    for s in samples:
        print(f"Text: {s}")
        print(f"Predicted Sentiment: {predict_sentiment(s)}")
        print("-" * 50)
