import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os


# 1. Load the splits
train_df = pd.read_csv("../splits/train.csv")
val_df = pd.read_csv("../splits/val.csv")
test_df = pd.read_csv("../splits/test.csv")

# 2. Vectorize text using TF-IDF
vectorizer = TfidfVectorizer(max_features=1000)  # keep it small for now
X_train = vectorizer.fit_transform(train_df["clean_text"])
X_val = vectorizer.transform(val_df["clean_text"])
X_test = vectorizer.transform(test_df["clean_text"])

y_train = train_df["label_from_stars"]
y_val = val_df["label_from_stars"]
y_test = test_df["label_from_stars"]

# 3. Train classifier
clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)

# 4. Evaluate on validation
val_preds = clf.predict(X_val)
print("Validation Accuracy:", accuracy_score(y_val, val_preds))
print(classification_report(y_val, val_preds))

# 5. Evaluate on test
test_preds = clf.predict(X_test)
print("Test Accuracy:", accuracy_score(y_test, test_preds))
print(classification_report(y_test, test_preds))

# 6. Save model and vectorizer
os.makedirs("../models", exist_ok=True)

joblib.dump(clf, "../models/sentiment_model.pkl")
joblib.dump(vectorizer, "../models/vectorizer.pkl")
print("✅ Model and vectorizer saved!")
