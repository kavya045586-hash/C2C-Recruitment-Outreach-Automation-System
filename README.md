# C2C Recruitment Outreach Automation System

A Python-based automation tool that streamlines the recruiter outreach process for C2C (Corp-to-Corp) opportunities.

The system automates LinkedIn recruiter post discovery, recruiter email extraction, job filtering, outreach email generation, and data storage.

---

## Features

### LinkedIn Automation
- Login through a browser session
- Save session for future use
- Search recruiter posts using C2C keywords

### Smart Job Filtering
Filters recruiter posts based on:
- US-based opportunities
- Last 24 hours postings
- Presence of recruiter email

Excludes:
- Bench marketing posts
- Hotlist posts
- Candidate marketing posts
- Non-US opportunities

### Recruiter Information Extraction
Extracts:
- Recruiter Name
- Recruiter Email
- Job Title
- Required Skills
- Post URL

### Automated Email Generation
- Creates personalized outreach emails
- Builds skill-based hooks from job requirements
- Attaches candidate resume
- Prevents duplicate emails
- Supports test mode for safe verification

### Data Storage
Maintains recruiter and outreach records using CSV files:
- recruiters.csv
- email_sent_history.csv

---

## Project Workflow

```text
LinkedIn Login
      ↓
Search C2C Job Posts
      ↓
Extract Recruiter Information
      ↓
Apply Filters
      ↓
Store Recruiter Data
      ↓
Generate Personalized Email
      ↓
Send Outreach Email
```

---

## Tech Stack

- Python
- Playwright
- Gmail SMTP
- CSV Storage
- Regular Expressions
- Browser Automation

---

## Project Structure

```text
c2c_outreach/
│
├── main.py                 # Main application entry point
├── config.py               # Keywords, roles, filters
├── linkedin_login.py       # LinkedIn login and session handling
├── linkedin_scraper.py     # LinkedIn search and scraping
├── extractor.py            # Email and skill extraction
├── gmail_sender.py         # Email generation and sending
├── storage.py              # CSV storage operations
├── demo_data.py            # Demo/sample data
├── requirements.txt        # Dependencies
├── .env.example            # Environment configuration template
├── recruiters.csv          # Generated recruiter database
└── resume/
    └── resume.pdf
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/kavya045586-hash/C2C-Recruitment-Outreach-Automation-System.git
cd C2C-Recruitment-Outreach-Automation-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Playwright Browser

```bash
playwright install chromium
```

---

## Configuration

Copy:

```text
.env.example
```

to:

```text
.env
```

Update the values:

```env
GMAIL_EMAIL=your_email@gmail.com
GMAIL_APP_PASSWORD=your_app_password
```

Place your resume at:

```text
resume/resume.pdf
```

---

## Running the Project

### Demo Mode (Recommended)

Runs on sample recruiter posts.

```bash
python main.py --demo
```

### Interactive Mode

```bash
python main.py
```

---

## Demo Output

The system:

1. Loads recruiter posts
2. Filters non-US posts
3. Removes bench marketing posts
4. Extracts recruiter emails
5. Identifies required skills
6. Generates personalized outreach emails
7. Saves recruiter data

Example:

```text
Post 1 kept
Post 2 kept
Post 3 skipped (not US-based)
Post 4 skipped (bench/marketing post)
Post 5 kept
```

---

## Important Notes

- Use a Gmail App Password instead
