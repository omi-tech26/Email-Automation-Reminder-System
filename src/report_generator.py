import pandas as pd
import os
from datetime import datetime

os.makedirs("outputs", exist_ok=True)

report_data = []


def add_report(name, email, subject, status):

    report_data.append({
        "Name": name,
        "Email": email,
        "Subject": subject,
        "Status": status,
        "Timestamp": datetime.now()
    })


def save_report():

    df = pd.DataFrame(report_data)

    df.to_csv(
        "outputs/email_report.csv",
        index=False
    )

    print("\n[REPORT GENERATED]")