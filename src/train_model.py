import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

from preprocess import combine_features

DATA_PATH = "data/sample_emails.csv"

MODEL_PATH = "models/email_threat_model.pkl"
VECTORIZER_PATH = "models/vectorizer.pkl"

def train_model():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}. Run generate_dataset.py first.")

    df = pd.read_csv(DATA_PATH)

    df["text"] = df.apply(lambda x: combine_features(x["sender"], x["subject"], x["body"]), axis=1)

    X_text = df["text"]
    y = df["label"]

    vectorizer = TfidfVectorizer(max_features=5000)
    X = vectorizer.fit_transform(X_text)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    print("\n✅ Model Training Completed")
    print("Accuracy:", accuracy_score(y_test, preds))
    print("\nClassification Report:\n", classification_report(y_test, preds))

    os.makedirs("models", exist_ok=True)

    joblib.dump(model, MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)

    print(f"\n✅ Model saved at: {MODEL_PATH}")
    print(f"✅ Vectorizer saved at: {VECTORIZER_PATH}")

if __name__ == "__main__":
    train_model()
