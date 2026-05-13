````markdown
# 📧 Email Automation & Reminder System

<div align="center">

### 🚀 Automated Communication Workflow Platform

A modern full-stack automation platform for scheduling reminders, managing contacts, automating emails, generating reports, and monitoring communication workflows using **Python, FastAPI, Streamlit, SQLite, and Plotly**.

---

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)
![Status](https://img.shields.io/badge/Status-Production--Ready-success)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

</div>

---

# 🌟 Project Overview

Managing repetitive emails manually is time-consuming and inefficient for businesses, HR teams, trainers, operations teams, and startups.

This project automates:
- 📧 Email reminders
- ⏰ Scheduling workflows
- 📊 Analytics tracking
- 📋 Contact management
- 📈 Reporting systems
- 🔔 Notification automation

The system combines:
- **FastAPI Backend**
- **Streamlit Dashboard**
- **SQLite Database**
- **SMTP Email Automation**
- **Interactive Analytics**

into a professional SaaS-style automation platform.

---

# 🏭 Industry Use Cases

| Use Case | Industry |
|---|---|
| Interview Reminders | HR & Recruitment |
| Webinar Notifications | Training & Education |
| Payment Follow-ups | Finance & Sales |
| Meeting Alerts | Operations |
| Assignment Deadlines | Education |
| Client Follow-ups | Business Development |

---

# ✨ Core Features

## 📧 Email Automation
- SMTP email sending
- Personalized email templates
- Reminder scheduling
- Automated workflows

## 📊 Analytics Dashboard
- KPI cards
- Email delivery analytics
- Interactive charts
- Real-time monitoring

## ⚡ Backend APIs
- FastAPI integration
- Swagger API documentation
- Contact management APIs
- System status APIs

## 📋 Contact Management
- Add/Delete contacts
- Search and filtering
- CSV import support

## 📈 Reports & Logs
- CSV report generation
- Success/failure tracking
- System logs
- Real-time activity monitoring

---

# 🖥️ Dashboard Preview

## 🔥 Main Dashboard

![Dashboard](images/dashboard.png)

---

## 📊 Analytics Dashboard

![Analytics](images/Analytics.png)

---

## 📋 Contact Management

![Contacts](images/contact_management.png)

---

## ⚡ FastAPI Swagger Documentation

![Swagger](images/Swagger.png)

---

# 🏗️ System Architecture

```text
CSV / Database
        ↓
Reminder Scheduler
        ↓
Template Engine
        ↓
SMTP Email Sender
        ↓
Logging & Reports
        ↓
FastAPI Backend APIs
        ↓
Streamlit Dashboard
````

---

# ⚙️ Tech Stack

## 🚀 Frontend

* Streamlit

## ⚡ Backend

* FastAPI

## 🗄️ Database

* SQLite

## 📊 Data & Visualization

* Pandas
* Plotly

## 📧 Email Services

* SMTP
* EmailMessage

## 🛠️ Additional Libraries

* SQLAlchemy
* Uvicorn
* Schedule
* Python-Dotenv

---

# 📁 Project Structure

```bash
Email-Automation-Reminder-System/
│
├── api/
│   └── api.py
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   ├── contacts.csv
│   └── reminders.csv
│
├── db/
│   ├── database.py
│   ├── email_automation.db
│   └── schema.sql
│
├── logs/
│   └── automation.log
│
├── outputs/
│   └── email_report.csv
│
├── templates/
│   └── email_template.txt
│
├── images/
│   ├── dashboard.png
│   ├── analytics.png
│   ├── logs.png
│   ├── swagger.png
│   └── contact_management.png
│
├── src/
│   ├── email_sender.py
│   ├── scheduler.py
│   ├── logger.py
│   ├── report_generator.py
│   └── utils.py
│
├── requirements.txt
├── README.md
├── .env.example
└── main.py
```

---

# 🚀 Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Email-Automation-Reminder-System.git
cd Email-Automation-Reminder-System
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create `.env`

```env
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_app_password
```

⚠️ Use Gmail App Password instead of normal password.

---

# ▶️ Running the Project

## 🚀 Run FastAPI Backend

```bash
python -m uvicorn api.api:app --reload
```

### Backend URL

```bash
http://127.0.0.1:8000
```

### Swagger Docs

```bash
http://127.0.0.1:8000/docs
```

---

## 🖥️ Run Streamlit Dashboard

```bash
python -m streamlit run dashboard/dashboard.py
```

### Dashboard URL

```bash
http://localhost:8501
```

---

# 📊 Dashboard Modules

| Module    | Features                     |
| --------- | ---------------------------- |
| Dashboard | KPI cards, charts, analytics |
| Contacts  | Contact management           |
| Reports   | CSV reports                  |
| Logs      | System monitoring            |
| Analytics | Performance tracking         |

---

# 🔒 Security Features

* Environment variable protection
* `.gitignore` credential safety
* SMTP App Password support
* Modular architecture
* Error handling & logging

---

# 📈 Future Enhancements

* 🔐 User Authentication
* ☁️ Cloud Deployment
* 📱 WhatsApp/SMS Integration
* 🤖 AI-generated Email Templates
* 📧 Bulk Campaign Management
* 🐳 Docker Deployment
* 📊 Advanced Analytics

---

# 📚 Learning Outcomes

This project demonstrates:

* Full Stack Python Development
* Backend API Development
* Dashboard Engineering
* SMTP Automation
* Scheduling Systems
* Data Visualization
* Logging & Monitoring
* SQLite Database Management
* Real-Time Analytics

---

# 👨‍💻 Author

## Om Ingale

Computer Engineering Student
Python • Automation • Backend Development • Cloud Enthusiast

---

# ⭐ If You Like This Project

Give this repository a ⭐ on GitHub!

---

```
```
