from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import uvicorn
import os
import json
# Load model and vectorizer
model = joblib.load("../models/sentiment_model.pkl")
vectorizer = joblib.load("../models/vectorizer.pkl")

FEEDBACK_FILE = os.path.join("../data", "feedback.json")
os.makedirs("../data", exist_ok=True)

# FastAPI app
app = FastAPI(title="Sentiment Analysis API")
origins = [
    "http://localhost:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Request body schema
class ReviewRequest(BaseModel):
    text: str

# Endpoint: Root
@app.get("/")
def root():
    return {"message": "Welcome to Sentiment Analysis API"}

# Endpoint: Predict sentiment
@app.post("/predict")
def predict_sentiment(review: ReviewRequest):
    # Transform text
    X = vectorizer.transform([review.text])
    # Predict
    prediction = model.predict(X)[0]

    # Create feedback entry
    feedback_entry = {
        "text": review.text,
        "predicted_sentiment": prediction
    }

    # Load existing feedback file or create new
    if os.path.exists(FEEDBACK_FILE) and os.path.getsize(FEEDBACK_FILE) > 0:
        try:
            with open(FEEDBACK_FILE, "r", encoding="utf-8") as f:
                feedback_data = json.load(f)
        except json.JSONDecodeError:
            # Reset file if corrupted
            feedback_data = []
    else:
        feedback_data = []


    # Append new entry
    feedback_data.append(feedback_entry)

    # Save back to file
    with open(FEEDBACK_FILE, "w", encoding="utf-8") as f:
        json.dump(feedback_data, f, indent=2)

    return {"sentiment": prediction}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
