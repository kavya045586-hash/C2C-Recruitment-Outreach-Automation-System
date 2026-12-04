# C2C Recruitment Outreach Automation System

A Python-based recruitment outreach automation project designed to automate recruiter search, recruiter information extraction, job filtering, and outreach email generation for C2C opportunities.

---

## Features

### LinkedIn Search
- Login and session management
- Search recruiter posts using C2C keywords
- Automated scrolling and post collection

### Recruiter Information Extraction
Extracts:
- Recruiter Email
- Job Title
- Required Skills
- Post Information

### Smart Filtering
Filters recruiter posts based on:
- US-based opportunities
- Relevant job keywords

Removes:
- Bench marketing posts
- Non-US opportunities
- Posts without recruiter emails

### Email Template Generation
- Generates personalized recruiter outreach emails
- Uses extracted skills from job requirements
- Supports preview mode before sending

### Data Storage
Stores extracted recruiter information in CSV format.

---

## Project Workflow

```text
LinkedIn Search
      ↓
Recruiter Post Collection
      ↓
Email & Skill Extraction
      ↓
Filters Applied
      ↓
Store Recruiter Data
      ↓
Generate Outreach Email
```

---

## Tech Stack

- Python
- Playwright
- CSV Storage
- Regular Expressions
- Browser Automation

---

## Project Structure

```text
c2c_outreach/
│
├── main.py
├── config.py
├── demo_data.py
├── extractor.py
├── gmail_sender.py
├── linkedin_login.py
├── linkedin_scraper.py
├── storage.py
├── requirements.txt
├── .env.example
├── recruiters.csv
└── resume/
```

---

## Installation

```bash
pip install -r requirements.txt
playwright install chromium
```

---

## Run Project

### Demo Mode

```bash
python main.py --demo
```

### Interactive Mode

```bash
python main.py
```

---

## Demo Output

Example:

```text
Post 1 kept
Post 2 kept
Post 3 skipped (not US-based)
Post 4 skipped (bench/marketing post)
Post 5 kept
```

The system successfully:
- Filters recruiter posts
- Extracts recruiter emails
- Extracts job skills
- Stores recruiter data
- Generates outreach email templates

---

## Learning Outcomes

This project demonstrates:

- Web Automation
- Data Extraction
- Information Filtering
- Recruitment Workflow Automation
- Python Application Development

---

## Author

Kavya K N

New Horizon College of Engineering

Electronics and Communication Engineering
