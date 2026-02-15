import pandas as pd
import joblib
import os
from preprocess import combine_features

MODEL_PATH = "models/email_threat_model.pkl"
VECTORIZER_PATH = "models/vectorizer.pkl"

OUTPUT_FILE = "reports/threat_report.csv"

def compute_rule_based_score(subject, body, sender):
    suspicious_keywords = [
        "urgent", "verify", "password", "transfer", "confidential",
        "gift card", "invoice", "payment", "click", "suspended"
    ]

    score = 0
    combined = f"{subject} {body}".lower()

    for word in suspicious_keywords:
        if word in combined:
            score += 8

    if "@" in sender and ("gmail" in sender or "yahoo" in sender):
        score += 15

    if "micros0ft" in sender or "paypa1" in sender:
        score += 25

    if score > 100:
        score = 100

    return score

def detect_threats(input_csv="data/sample_emails.csv"):
    if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
        raise FileNotFoundError("Model not found. Run train_model.py first.")

    if not os.path.exists(input_csv):
        raise FileNotFoundError(f"Input file not found: {input_csv}")

    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

    df = pd.read_csv(input_csv)

    df["text"] = df.apply(lambda x: combine_features(x["sender"], x["subject"], x["body"]), axis=1)
    X = vectorizer.transform(df["text"])

    probabilities = model.predict_proba(X)

    # Probability of class 1 (threat)
    threat_prob = probabilities[:, 1] * 100

    df["ml_risk_score"] = threat_prob.round(2)

    df["rule_risk_score"] = df.apply(
        lambda x: compute_rule_based_score(x["subject"], x["body"], x["sender"]), axis=1
    )

    df["final_risk_score"] = (df["ml_risk_score"] * 0.7 + df["rule_risk_score"] * 0.3).round(2)

    df["threat_prediction"] = df["final_risk_score"].apply(lambda x: "THREAT" if x >= 60 else "SAFE")

    os.makedirs("reports", exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"✅ Threat detection completed. Report saved at: {OUTPUT_FILE}")

if __name__ == "__main__":
    detect_threats()
