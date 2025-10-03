import pandas as pd
import re
import os
from sklearn.model_selection import train_test_split

# 1. Load dataset.json
df = pd.read_json("../data/dataset.json")
print("Loaded dataset with rows:", len(df))

# 2. Clean text
def clean_text(s):
    s = s.lower()
    s = re.sub(r'[\r\n]+', ' ', s)   # newlines → space
    s = re.sub(r'[^a-z\s]', ' ', s)  # remove punctuation & numbers
    s = re.sub(r'\s+', ' ', s).strip()
    return s

df["clean_text"] = df["text"].apply(clean_text)

# 3. Optional: derive label from stars
def map_label(stars):
    if stars <= 2:
        return "Negative"
    elif stars == 3:
        return "Neutral"
    else:
        return "Positive"

df["label_from_stars"] = df["stars"].apply(map_label)

# 4. Split into train/val/test (70/15/15 stratified)
train_df, temp_df = train_test_split(
    df, test_size=0.30, stratify=df["label_from_stars"], random_state=42
)
val_df, test_df = train_test_split(
    temp_df, test_size=0.50, stratify=temp_df["label_from_stars"], random_state=42
)

print("Train size:", len(train_df))
print("Validation size:", len(val_df))
print("Test size:", len(test_df))

# 5. Save splits
os.makedirs("../splits", exist_ok=True)

train_df.to_csv("../splits/train.csv", index=False)
val_df.to_csv("../splits/val.csv", index=False)
test_df.to_csv("../splits/test.csv", index=False)

print("✅ Saved train/val/test sets into splits/ folder")
