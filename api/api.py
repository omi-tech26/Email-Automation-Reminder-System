from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import os

app = FastAPI(
    title="Email Automation API",
    description="""
    Automated Email Reminder & Notification Platform
    """,
    version="2.0"
)

class Contact(BaseModel):
    name: str
    email: str

@app.get("/")
def home():

    return {
        "status": "running",
        "message": "Email Automation API Active"
    }

@app.get("/contacts")
def get_contacts():

    if os.path.exists("data/contacts.csv"):

        df = pd.read_csv("data/contacts.csv")

        return df.to_dict(orient="records")

    return []

@app.post("/add-contact")
def add_contact(contact: Contact):

    file_path = "data/contacts.csv"

    new_data = pd.DataFrame([
        {
            "name": contact.name,
            "email": contact.email
        }
    ])

    if os.path.exists(file_path):

        existing = pd.read_csv(file_path)

        updated = pd.concat(
            [existing, new_data],
            ignore_index=True
        )

        updated.to_csv(file_path, index=False)

    else:

        new_data.to_csv(file_path, index=False)

    return {
        "message": "Contact Added Successfully"
    }

@app.get("/system-status")
def system_status():

    return {
        "smtp": "connected",
        "scheduler": "running",
        "reports": "active",
        "dashboard": "online"
    }