"""Opens a visible browser, logs in to LinkedIn, saves cookies to session.json."""
from playwright.sync_api import sync_playwright
from rich.console import Console
from config import LINKEDIN_EMAIL, LINKEDIN_PASSWORD, SESSION_FILE

console = Console()


def login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        ctx = browser.new_context()
        page = ctx.new_page()
        page.goto("https://www.linkedin.com/login")
        if LINKEDIN_EMAIL and LINKEDIN_PASSWORD:
            page.fill("#username", LINKEDIN_EMAIL)
            page.fill("#password", LINKEDIN_PASSWORD)
            page.click("button[type=submit]")
        console.print("[yellow]Complete any CAPTCHA / 2FA in the browser window...[/yellow]")
        try:
            page.wait_for_selector("#global-nav, nav.global-nav", timeout=180_000)
        except Exception:
            console.print("[red]Login not detected within 3 minutes.[/red]")
            browser.close()
            return False
        ctx.storage_state(path=SESSION_FILE)
        console.print(f"[green]Login OK. Session saved to {SESSION_FILE}[/green]")
        browser.close()
        return True
