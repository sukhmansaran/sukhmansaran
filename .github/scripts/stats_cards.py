#!/usr/bin/env python3
"""Draw the GitHub stats and top-languages cards (SVG) for the profile README,
in the same tokyonight style and 495x195 size as the other cards.

Replaces the public github-readme-stats service, which went offline.

Usage: stats_cards.py STATS.svg LANGS.svg
Env:   GITHUB_TOKEN  optional, raises API rate limits
       GH_USER       defaults to GITHUB_REPOSITORY_OWNER
       HIDE_LANGS    comma-separated languages to leave out (default: Jupyter Notebook)
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import date, timedelta
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "sukhmansaran"
HIDE = {h.strip().lower() for h in os.environ.get("HIDE_LANGS", "Jupyter Notebook").split(",") if h.strip()}
EXIT_NO_DATA = 3

BG, TITLE, TEXT, ICON, MUTED = "#1A1B27", "#70A5FD", "#38BDAE", "#BF91F3", "#A9B1D6"
FONT = '"Segoe UI", Ubuntu, sans-serif'
W, H = 495, 195
LANG_COLORS = {
    "Python": "#3572A5", "TypeScript": "#3178C6", "JavaScript": "#F1E05A", "CSS": "#663399",
    "HTML": "#E34C26", "Shell": "#89E051", "PowerShell": "#012456", "Java": "#B07219",
    "Jupyter Notebook": "#DA5B0B", "Dockerfile": "#384D54", "C++": "#F34B7D", "Makefile": "#427819",
    "Mako": "#7E858D", "Dart": "#00B4AB", "Kotlin": "#A97BFF", "Swift": "#F05138",
}


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def api(path, params=None, accept="application/vnd.github+json"):
    url = "https://api.github.com" + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    token = os.environ.get("GITHUB_TOKEN")
    last = None
    for attempt in range(4):
        req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "stats-cards"})
        if token and attempt % 2 == 0:  # alternate token / anonymous, as search can be flaky
            req.add_header("Authorization", f"Bearer {token}")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except Exception as exc:
            last = exc
            log(f"{path}: attempt {attempt + 1} failed: {exc}")
            time.sleep(10 * (attempt + 1))
    raise last


def search_count(endpoint, q):
    return api(f"/search/{endpoint}", {"q": q, "per_page": 1}).get("total_count", 0)


def search_repos(endpoint, q, key):
    repos, page = set(), 1
    while page <= 10:
        data = api(f"/search/{endpoint}", {"q": q, "per_page": 100, "page": page})
        items = data.get("items", [])
        for it in items:
            repos.add(key(it))
        if len(items) < 100:
            break
        page += 1
    return repos


def collect():
    repos, page = [], 1
    while True:
        batch = api(f"/users/{USER}/repos", {"per_page": 100, "page": page, "type": "owner"})
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    own = [r for r in repos if not r.get("fork")]
    if not own:
        raise ValueError("no repositories returned")

    stars = sum(r.get("stargazers_count", 0) for r in own)
    langs = {}
    for r in own:
        for name, size in api(f"/repos/{r['full_name']}/languages").items():
            langs[name] = langs.get(name, 0) + size

    since = (date.today() - timedelta(days=365)).isoformat()
    commits = search_count("commits", f"author:{USER} author-date:>={since}")
    prs = search_count("issues", f"author:{USER} type:pr")
    issues = search_count("issues", f"author:{USER} type:issue")
    contributed = search_repos("commits", f"author:{USER} author-date:>={since}",
                               lambda it: it["repository"]["full_name"])
    contributed |= search_repos("issues", f"author:{USER} type:pr created:>={since}",
                                lambda it: it["repository_url"].split("/repos/", 1)[1])
    name = (api(f"/users/{USER}").get("name") or USER).strip()
    # like GitHub's own "contributed to": other people's repositories only
    contributed = {r for r in contributed if r.split("/", 1)[0].lower() != USER.lower()}
    return {"name": name, "stars": stars, "commits": commits, "prs": prs, "issues": issues,
            "contributed": len(contributed), "langs": langs}


def kfmt(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def frame(title, body, label):
    return f"""<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' role='img'>
<title>{escape(label)}</title>
<style>
@keyframes fadein {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
@keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
@keyframes ring {{ from {{ stroke-dashoffset: 251.3; }} }}
.row {{ opacity: 0; animation: fadein 0.4s ease-out forwards; }}
text {{ font-family: {FONT}; }}
</style>
<rect x='0.5' y='0.5' width='{W - 1}' height='{H - 1}' rx='4.5' fill='{BG}'/>
<text x='25' y='35' fill='{TITLE}' font-size='18' font-weight='600'>{escape(title)}</text>
{body}
</svg>
"""


# small 16px icons, drawn as strokes
ICONS = {
    "star": "M8 1.8l1.9 3.9 4.3.6-3.1 3 .7 4.3L8 11.6l-3.8 2 .7-4.3-3.1-3 4.3-.6z",
    "commit": "M1 8h4.2M10.8 8H15M8 5.2a2.8 2.8 0 1 0 0 5.6a2.8 2.8 0 1 0 0-5.6z",
    "pr": "M4 2.5v11M4 2.5a1.5 1.5 0 1 0 0 .01M12 13.5V6.5c0-1.7-1.3-3-3-3H7M8.5 2 7 3.5 8.5 5M12 13.5a1.5 1.5 0 1 0 0 .01",
    "issue": "M8 1.5a6.5 6.5 0 1 0 0 13a6.5 6.5 0 1 0 0-13zM8 7.2a.8.8 0 1 0 0 1.6a.8.8 0 1 0 0-1.6z",
    "repo": "M3 2.5h8.5v10H4.5A1.5 1.5 0 0 1 3 11zM3 11a1.5 1.5 0 0 1 1.5-1.5h7",
}


def stats_svg(s):
    rows = [("star", "Total Stars Earned", s["stars"]),
            ("commit", "Total Commits (last year)", s["commits"]),
            ("pr", "Total PRs", s["prs"]),
            ("issue", "Total Issues", s["issues"]),
            ("repo", "Contributed to (last year)", s["contributed"])]
    out = []
    for i, (icon, label, val) in enumerate(rows):
        y = 62 + i * 25
        out.append(
            f"<g class='row' style='animation-delay:{0.15 * (i + 1):.2f}s' transform='translate(25,{y})'>"
            f"<path d='{ICONS[icon]}' fill='none' stroke='{ICON}' stroke-width='1.4' "
            f"stroke-linejoin='round' stroke-linecap='round' transform='translate(0,-12)'/>"
            f"<text x='25' y='0' fill='{TEXT}' font-size='14' font-weight='600'>{label}:</text>"
            f"<text x='235' y='0' fill='{TEXT}' font-size='14' font-weight='700'>{kfmt(val)}</text></g>")
    total = s["commits"] + s["prs"] + s["issues"]
    out.append(
        f"<g transform='translate(415,105)'>"
        f"<circle r='40' fill='none' stroke='{TITLE}' stroke-opacity='0.2' stroke-width='6'/>"
        f"<circle r='40' fill='none' stroke='{TITLE}' stroke-width='6' stroke-linecap='round' "
        f"stroke-dasharray='251.3' stroke-dashoffset='62.8' transform='rotate(-90)' "
        f"style='animation: ring 1s ease-out forwards'/>"
        f"<text y='6' text-anchor='middle' fill='{ICON}' font-size='22' font-weight='800'>{kfmt(total)}</text>"
        f"<text y='24' text-anchor='middle' fill='{MUTED}' font-size='10'>contributions</text></g>")
    return frame(f"{s.get('name') or USER}'s GitHub Stats", "\n".join(out),
                 f"{s['stars']} stars, {s['commits']} commits last year, {s['prs']} PRs, "
                 f"{s['issues']} issues, contributed to {s['contributed']} repos")


def langs_svg(langs):
    items = [(k, v) for k, v in langs.items() if k.lower() not in HIDE and v > 0]
    items.sort(key=lambda kv: kv[1], reverse=True)
    items = items[:8]
    total = sum(v for _, v in items) or 1
    bar_w, x = W - 50, 25.0
    segs = []
    for name, v in items:
        w = bar_w * v / total
        segs.append(f"<rect x='{x:.2f}' y='0' width='{max(w, 0.5):.2f}' height='8' "
                    f"fill='{LANG_COLORS.get(name, '#858585')}'/>")
        x += w
    body = [f"<clipPath id='bar'><rect x='25' y='0' width='{bar_w}' height='8' rx='4'/></clipPath>",
            f"<g transform='translate(0,52)'><g clip-path='url(#bar)' "
            f"style='transform-origin:25px 0; animation: grow 0.8s ease-out'>{''.join(segs)}</g></g>"]
    for i, (name, v) in enumerate(items):
        col, row = i % 2, i // 2
        gx, gy = 25 + col * 230, 90 + row * 25
        body.append(
            f"<g class='row' style='animation-delay:{0.1 * (i + 1):.2f}s' transform='translate({gx},{gy})'>"
            f"<circle cx='5' cy='-4' r='5' fill='{LANG_COLORS.get(name, '#858585')}'/>"
            f"<text x='16' y='0' fill='{TEXT}' font-size='12'>{escape(name)} "
            f"{100 * v / total:.2f}%</text></g>")
    return frame("Most Used Languages", "\n".join(body),
                 ", ".join(f"{n} {100 * v / total:.1f}%" for n, v in items))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    try:
        s = collect()
    except Exception as exc:
        log(f"could not collect stats: {exc}")
        raise SystemExit(EXIT_NO_DATA)
    if not s["langs"]:
        log("no language data; refusing to publish an empty card")
        raise SystemExit(EXIT_NO_DATA)
    with open(sys.argv[1], "w", encoding="utf-8") as fh:
        fh.write(stats_svg(s))
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(langs_svg(s["langs"]))
    print(json.dumps({k: v for k, v in s.items() if k != "langs"}))
