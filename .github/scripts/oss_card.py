#!/usr/bin/env python3
"""Draw an open-source contributions card (SVG) that matches the
github-readme-streak-stats "tokyonight" card: 495x195, three columns.

Counts pull requests the user opened on repositories they don't own.

Usage: oss_card.py OUTPUT.svg
Env:   GITHUB_TOKEN    optional, raises the search API rate limit
       GH_USER         defaults to GITHUB_REPOSITORY_OWNER
       EXCLUDE_REPOS   comma-separated owner/repo list to ignore
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "sukhmansaran"
EXIT_NO_DATA = 3  # the workflow keeps the previously published card on this code
EXCLUDE = {r.strip().lower() for r in os.environ.get("EXCLUDE_REPOS", "").split(",") if r.strip()}

# tokyonight, as used by the streak card
BG, BLUE, PURPLE, TEAL, DIVIDER = "#1A1B27", "#70A5FD", "#BF91F3", "#38BDAE", "#E4E2E2"
FONT = '"Segoe UI", Ubuntu, sans-serif'


def search_prs():
    """Search can intermittently answer with zero or incomplete results under load,
    so retry, alternating between the token and anonymous access."""
    token = os.environ.get("GITHUB_TOKEN")
    attempts = [token, None, token, None] if token else [None] * 4
    for n, tok in enumerate(attempts, 1):
        try:
            items, incomplete = _search_once(tok)
        except Exception as exc:  # network error, rate limit, 5xx
            log(f"attempt {n} ({'token' if tok else 'anonymous'}): {exc}")
            items, incomplete = [], True
        else:
            log(f"attempt {n} ({'token' if tok else 'anonymous'}): "
                f"{len(items)} PRs, incomplete_results={incomplete}")
        if items and not incomplete:
            return items
        if n < len(attempts):
            time.sleep(15 * n)
    return []


def _search_once(token):
    query = f"author:{USER} is:pr -user:{USER}"
    items, page, incomplete = [], 1, False
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": query, "per_page": 100, "page": page})
        req = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json", "User-Agent": "oss-card"})
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        incomplete = incomplete or bool(data.get("incomplete_results"))
        batch = data.get("items", [])
        items += batch
        if len(batch) < 100 or len(items) >= data.get("total_count", 0):
            return items, incomplete
        page += 1


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def summarize(items):
    prs = []
    for it in items:
        repo = it["repository_url"].split("/repos/", 1)[1]
        if repo.lower() in EXCLUDE:
            continue
        prs.append({
            "repo": repo,
            "merged": bool((it.get("pull_request") or {}).get("merged_at")),
            "open": it["state"] == "open",
            "created": datetime.strptime(it["created_at"][:10], "%Y-%m-%d"),
        })
    if not prs:
        log("no external pull requests found; refusing to publish an empty card")
        raise SystemExit(EXIT_NO_DATA)
    return {
        "projects": len({p["repo"] for p in prs}),
        "total": len(prs),
        "merged": sum(p["merged"] for p in prs),
        "open": sum(p["open"] for p in prs),
        "first": min(p["created"] for p in prs),
        "latest": max(p["created"] for p in prs),
    }


def fmt(d, year=True):
    return f"{d.strftime('%b')} {d.day}, {d.year}" if year else f"{d.strftime('%b')} {d.day}"


def text(x, y, value, fill, size, weight=400, delay=0.0, anim="fadein"):
    style = (f"opacity: 0; animation: fadein 0.5s linear forwards {delay}s" if anim == "fadein"
             else "animation: pop 0.6s linear forwards")
    return (f"<text x='{x}' y='{y}' text-anchor='middle' fill='{fill}' font-family='{FONT}' "
            f"font-weight='{weight}' font-size='{size}px' style='{style}'>{escape(str(value))}</text>")


def render(s):
    merge_icon = (  # a small "merge" glyph: two branches joining
        f"<g transform='translate(247.5, 31)' style='opacity: 0; animation: fadein 0.5s linear forwards 0.6s'>"
        f"<rect x='-14' y='-12' width='28' height='24' fill='{BG}'/>"
        f"<g fill='none' stroke='{PURPLE}' stroke-width='2' stroke-linecap='round'>"
        f"<circle cx='-5' cy='-7' r='2.6'/><circle cx='-5' cy='8' r='2.6'/><circle cx='6' cy='1' r='2.6'/>"
        f"<path d='M -5 -4.4 V 5.4 M -5 -3 C -5 1 0 1 3.4 1'/></g></g>")
    return f"""<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 495 195' width='495px' height='195px'>
<style>
@keyframes fadein {{ 0% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
@keyframes pop {{ 0% {{ font-size: 3px; opacity: 0.2; }} 80% {{ font-size: 34px; opacity: 1; }} 100% {{ font-size: 28px; opacity: 1; }} }}
</style>
<title>{s['projects']} open-source projects, {s['merged']} merged PRs, {s['open']} under review</title>
<rect x='0.5' y='0.5' width='494' height='194' rx='4.5' fill='{BG}'/>
<line x1='165' y1='28' x2='165' y2='170' stroke='{DIVIDER}' stroke-width='1'/>
<line x1='330' y1='28' x2='330' y2='170' stroke='{DIVIDER}' stroke-width='1'/>
{text(82.5, 80, s['projects'], BLUE, 28, 700, 0.6)}
{text(82.5, 116, 'Open-Source Projects', BLUE, 14, 400, 0.7)}
{text(82.5, 146, 'since ' + fmt(s['first']), TEAL, 12, 400, 0.8)}
<circle cx='247.5' cy='71' r='40' fill='none' stroke='{BLUE}' stroke-width='5' style='opacity: 0; animation: fadein 0.5s linear forwards 0.4s'/>
{merge_icon}
{text(247.5, 80, s['merged'], PURPLE, 28, 700, anim='pop')}
{text(247.5, 140, 'Merged PRs', PURPLE, 14, 700, 0.9)}
{text(247.5, 166, f"of {s['total']} opened", TEAL, 12, 400, 0.9)}
{text(412.5, 80, s['open'], BLUE, 28, 700, 1.2)}
{text(412.5, 116, 'Under Review', BLUE, 14, 400, 1.3)}
{text(412.5, 146, 'latest ' + fmt(s['latest'], year=False), TEAL, 12, 400, 1.4)}
</svg>
"""


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    stats = summarize(search_prs())
    with open(sys.argv[1], "w", encoding="utf-8") as fh:
        fh.write(render(stats))
    print(json.dumps({k: (fmt(v) if isinstance(v, datetime) else v) for k, v in stats.items()}))
