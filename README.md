# C2C Recruiter Outreach Automation (mini version)

Pipeline: LinkedIn login -> search C2C posts (last 24h, US) -> extract recruiter emails/skills -> filter -> Gmail outreach from a template.

## Setup (Windows/Mac/Linux, Python 3.10+)
    pip install -r requirements.txt
    playwright install chromium
    copy .env.example .env      (then fill in your values)
    put your resume at resume/resume.pdf

## Run
    python main.py              # interactive menu
    python main.py --demo       # sample posts + email preview, no LinkedIn needed

Menu: 1 login -> 2 scrape -> 4 view -> 5 preview -> 6 send (choose TEST: emails go to your own inbox).

## Files
main.py (CLI) | config.py (roles, keywords, filters) | linkedin_login.py (session.json)
linkedin_scraper.py (Playwright search + scroll) | extractor.py (emails, skills, US/bench filters)
gmail_sender.py (SMTP, hook from JD keywords, dedupe, 3s delay) | storage.py (CSV db)
recruiters.csv, email_sent_history.csv are created at runtime.

## Notes
- Use a Gmail App Password, never your normal password.
- LinkedIn's page layout changes often; if 0 posts are scraped, the selectors in linkedin_scraper.py (JS_COLLECT) need tweaking.
- Automated scraping may violate LinkedIn's Terms of Service; keep volumes low and use a test account where possible.
