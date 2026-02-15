import pandas as pd
import os
import random

OUTPUT_PATH = "data/sample_emails.csv"

PHISHING_SUBJECTS = [
    "Urgent: Verify your account now",
    "Security Alert: Unusual login detected",
    "Your account will be suspended",
    "Invoice Payment Required Immediately",
    "Action Required: Password reset"
]

PHISHING_BODIES = [
    "Dear user, we detected unusual activity. Click the link below to verify your account immediately.",
    "Your account is at risk. Reset your password using this secure link now.",
    "We noticed unauthorized access. Confirm your identity by clicking here.",
    "Payment pending. Download invoice from the attachment and process it urgently.",
    "Your mailbox is full. Upgrade your storage by clicking the link."
]

LEGIT_SUBJECTS = [
    "Meeting schedule update",
    "Monthly performance report",
    "Project status update",
    "HR Policy Notice",
    "Team lunch invitation"
]

LEGIT_BODIES = [
    "Hi team, please find the updated meeting schedule for next week.",
    "Attached is the monthly performance report for review.",
    "The project status has been updated. Let me know if you need any clarification.",
    "HR has updated the company policy document. Please read carefully.",
    "We are planning a team lunch on Friday. Please confirm availability."
]

CEO_FRAUD_SUBJECTS = [
    "Confidential: Need your help immediately",
    "Urgent transfer request",
    "Do not tell anyone - immediate action required"
]

CEO_FRAUD_BODIES = [
    "Hi, I need you to urgently transfer funds to this account. Do not inform anyone.",
    "This is confidential. Please purchase gift cards and send the codes immediately.",
    "I am in a meeting. Transfer money now and confirm once done."
]

def generate_email(label):
    if label == 1:
        subject = random.choice(PHISHING_SUBJECTS + CEO_FRAUD_SUBJECTS)
        body = random.choice(PHISHING_BODIES + CEO_FRAUD_BODIES)

        sender = random.choice([
            "security@micros0ft.com",
            "admin@paypa1.com",
            "ceo.office@gmail.com",
            "support@bank-alert.net"
        ])

        contains_link = 1
        contains_attachment = random.choice([0, 1])
        urgency_words = 1

    else:
        subject = random.choice(LEGIT_SUBJECTS)
        body = random.choice(LEGIT_BODIES)

        sender = random.choice([
            "hr@company.com",
            "manager@company.com",
            "teamlead@company.com",
            "finance@company.com"
        ])

        contains_link = random.choice([0, 1])
        contains_attachment = random.choice([0, 1])
        urgency_words = 0

    return {
        "sender": sender,
        "subject": subject,
        "body": body,
        "contains_link": contains_link,
        "contains_attachment": contains_attachment,
        "urgency_words": urgency_words,
        "label": label
    }

def main():
    os.makedirs("data", exist_ok=True)

    records = []
    for _ in range(300):
        records.append(generate_email(1))
    for _ in range(300):
        records.append(generate_email(0))

    df = pd.DataFrame(records)
    df = df.sample(frac=1).reset_index(drop=True)

    df.to_csv(OUTPUT_PATH, index=False)
    print(f"✅ Dataset generated at: {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
