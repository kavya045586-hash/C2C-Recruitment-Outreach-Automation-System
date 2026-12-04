"""Playwright scraper: LinkedIn content search, last 24h, US geo-filter."""
import os
import random
import time
from urllib.parse import urlencode, quote
from playwright.sync_api import sync_playwright
from rich.console import Console
from config import EXCLUDE_TERMS, US_GEO_URN, SESSION_FILE
from extractor import process_post

console = Console()

JS_COLLECT = """
() => {
  const sel = 'div[data-urn*="urn:li:activity"], div[data-view-name="feed-full-update"], div.feed-shared-update-v2, li.reusable-search__result-container';
  const seen = new Set(); const out = [];
  for (const n of document.querySelectorAll(sel)) {
    const text = (n.innerText || '').trim();
    if (text.length < 40) continue;
    const key = text.slice(0, 200);
    if (seen.has(key)) continue; seen.add(key);
    let urn = n.getAttribute('data-urn') || '';
    if (!urn) { const u = n.querySelector('[data-urn*="urn:li:activity"]'); if (u) urn = u.getAttribute('data-urn'); }
    const prof = n.querySelector('a[href*="/in/"]');
    const name = prof ? (prof.innerText || '').split('\\n')[0].trim() : '';
    const mailtos = Array.from(n.querySelectorAll('a[href^="mailto:"]')).map(a => a.getAttribute('href'));
    out.push({text, urn, name, mailtos});
  }
  return out;
}
"""

JS_EXPAND = """
() => {
  document.querySelectorAll('button').forEach(b => {
    const t = (b.innerText || '').trim().toLowerCase();
    if (t === '…more' || t === '...more' || t === 'see more' || t.endsWith('more') && t.length < 9) { try { b.click(); } catch(e) {} }
  });
}
"""


def build_search_url(query):
    excl = " ".join(f"NOT {t}" for t in EXCLUDE_TERMS)
    keywords = f'{query} {excl}'
    params = {
        "keywords": keywords,
        "datePosted": '"past-24h"',
        "sortBy": '"date_posted"',
        "geoUrn": f'["{US_GEO_URN}"]',
        "origin": "FACETED_SEARCH",
    }
    return "https://www.linkedin.com/search/results/content/?" + urlencode(params, quote_via=quote)


def scrape(role_cfg, scrolls=6, headless=True):
    """Returns (records, stats). Requires session.json from linkedin_login."""
    if not os.path.exists(SESSION_FILE):
        console.print("[red]No session.json. Run the login option first.[/red]")
        return [], {}
    records, stats, seen_emails = [], {"scraped": 0, "kept": 0}, set()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        ctx = browser.new_context(storage_state=SESSION_FILE, viewport={"width": 1366, "height": 900})
        page = ctx.new_page()
        for q in role_cfg["queries"]:
            url = build_search_url(q)
            console.print(f"[cyan]Searching:[/cyan] {q}")
            console.print(f"[dim]Opening search URL...[/dim]")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(4)
            if "login" in page.url or "authwall" in page.url or "checkpoint" in page.url:
                console.print("[red]Session expired. Re-run the login option.[/red]")
                break
            console.print("[dim]Scrolling to load posts...[/dim]")
            for _ in range(scrolls):
                page.mouse.wheel(0, 2500)
                time.sleep(random.uniform(1.5, 2.5))
                page.evaluate(JS_EXPAND)
            posts = page.evaluate(JS_COLLECT)
            console.print(f"[green]Posts scraped:[/green] {len(posts)}")
            for i, post in enumerate(posts, 1):
                stats["scraped"] += 1
                urn = post.get("urn", "")
                post["url"] = f"https://www.linkedin.com/feed/update/{urn}/" if urn else ""
                rec, why = process_post(post, role_cfg["name"])
                if not rec or rec["recruiter_email"] in seen_emails:
                    console.print(f"  Post {i}/{len(posts)} skipped ({why if not rec else 'duplicate'})")
                    continue
                seen_emails.add(rec["recruiter_email"])
                records.append(rec)
                stats["kept"] += 1
                console.print(f"  Post {i}/{len(posts)} [green]kept[/green] {rec['recruiter_email']}")
        browser.close()
    return records, stats
