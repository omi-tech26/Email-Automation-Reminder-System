import schedule
import time
import pandas as pd
from src.email_sender import send_email
from src.report_generator import add_report, save_report

def load_reminders(dry_run=False):

    reminders = pd.read_csv("data/reminders.csv")

    for index, row in reminders.iterrows():

        name = row["name"]
        email = row["email"]
        subject = row["subject"]
        reminder_time = row["time"]

        body = f"""
Hello {name},

This is your scheduled reminder for:
{subject}

Regards,
Automation Team
"""

        schedule.every().day.at(reminder_time).do(
            send_email,
            to_email=email,
            subject=subject,
            body=body,
            dry_run=dry_run
        )

        print(f"[SCHEDULED] {name} at {reminder_time}")


def run_scheduler(dry_run=False):

    load_reminders(dry_run)

    print("\nScheduler Started...\n")

    while True:
        schedule.run_pending()
        time.sleep(1)