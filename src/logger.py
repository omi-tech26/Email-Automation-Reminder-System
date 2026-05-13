import logging
import os

# Create logs directory automatically
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_success(email):
    logging.info(f"SUCCESS - Email sent to {email}")

def log_failure(email, error):
    logging.error(f"FAILED - {email} - {error}")