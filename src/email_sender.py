import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv
from src.logger import log_success, log_failure

# Load environment variables
load_dotenv()

SMTP_EMAIL = os.getenv("SMTP_EMAIL")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")


def send_email(to_email, subject, body, dry_run=False):

    # DRY RUN MODE
    if dry_run:
        print("\n==============================")
        print("[DRY RUN MODE]")
        print(f"To      : {to_email}")
        print(f"Subject : {subject}")
        print("Body:")
        print(body)
        print("==============================\n")
        return "DRY RUN SUCCESS"

    try:
        msg = EmailMessage()

        msg["Subject"] = subject
        msg["From"] = SMTP_EMAIL
        msg["To"] = to_email

        msg.set_content(body)

        # Gmail SMTP Server
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SMTP_EMAIL, SMTP_PASSWORD)
            smtp.send_message(msg)

        print(f"[SUCCESS] Email sent to {to_email}")
        return "SUCCESS"

    except Exception as e:
        print(f"[FAILED] Could not send email to {to_email}")
        print("Error:", e)
        return "FAILED"