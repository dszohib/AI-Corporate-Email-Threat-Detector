import pandas as pd
import os

REPORT_PATH = "reports/threat_report.csv"

def generate_summary():
    if not os.path.exists(REPORT_PATH):
        raise FileNotFoundError("Report not found. Run detect_threats.py first.")

    df = pd.read_csv(REPORT_PATH)

    total_emails = len(df)
    threats = df[df["threat_prediction"] == "THREAT"]
    safe = df[df["threat_prediction"] == "SAFE"]

    print("\n=============================")
    print("📌 EMAIL THREAT REPORT SUMMARY")
    print("=============================")
    print(f"Total Emails Scanned: {total_emails}")
    print(f"Threat Emails Found: {len(threats)}")
    print(f"Safe Emails Found: {len(safe)}")

    if len(threats) > 0:
        print("\n🔥 Top 5 Most Dangerous Emails:")
        top_threats = threats.sort_values(by="final_risk_score", ascending=False).head(5)

        for i, row in top_threats.iterrows():
            print("\n-----------------------------")
            print("Sender:", row["sender"])
            print("Subject:", row["subject"])
            print("Final Risk Score:", row["final_risk_score"])
            print("Prediction:", row["threat_prediction"])

    print("\n✅ Summary report generated successfully.")

if __name__ == "__main__":
    generate_summary()
