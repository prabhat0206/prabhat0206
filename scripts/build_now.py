#!/usr/bin/env python3
"""Build the live "Now shipping" panel from GitHub data.

Runs in CI (.github/workflows/profile.yml) and lands on the `output` branch
as now.svg. Needs GITHUB_TOKEN.

Usage:
  python3 scripts/build_now.py out.svg              # fetch live
  python3 scripts/build_now.py out.svg data.json    # offline, from a saved GraphQL response
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from svgkit import EMBER, LINE, PAPER, W, esc, hline, panel

LOGIN = "prabhat0206"
SKIP = {LOGIN, "homebrew-tap"}  # profile repo and packaging mirrors
P = 40

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 8, ownerAffiliations: OWNER, isFork: false, orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        name
        url
        pushedAt
        isPrivate
        primaryLanguage { name }
        defaultBranchRef { target { ... on Commit { messageHeadline committedDate } } }
        releases(first: 1, orderBy: {field: CREATED_AT, direction: DESC}) { nodes { tagName publishedAt url } }
      }
    }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch() -> dict:
    if len(sys.argv) > 2:
        return json.loads(Path(sys.argv[2]).read_text())["data"]["user"]
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN missing")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-readme-builder"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        sys.exit(json.dumps(data["errors"], indent=2))
    return data["data"]["user"]


def rel(iso: str, now: datetime) -> str:
    d = now - datetime.fromisoformat(iso.replace("Z", "+00:00"))
    s = int(d.total_seconds())
    if s < 3600:
        return f"{max(s // 60, 1)} MIN AGO"
    if s < 86400:
        return f"{s // 3600} H AGO"
    if s < 86400 * 30:
        return f"{s // 86400} D AGO"
    return f"{s // (86400 * 30)} MO AGO"


def streak(days: list[dict], today: datetime) -> int:
    by_date = {d["date"]: d["contributionCount"] for d in days}
    cur = today.date()
    # today may not have contributions yet; start from yesterday if so
    if by_date.get(cur.isoformat(), 0) == 0:
        cur -= timedelta(days=1)
    n = 0
    while by_date.get(cur.isoformat(), 0) > 0:
        n += 1
        cur -= timedelta(days=1)
    return n


def clip(s: str, n: int) -> str:
    s = s.strip().splitlines()[0] if s.strip() else ""
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def fmt(n: int) -> str:
    return f"{n:,}"


def build(u: dict) -> str:
    now = datetime.now(timezone.utc)
    repos = [r for r in u["repositories"]["nodes"] if r["name"] not in SKIP and not r["isPrivate"]][:3]
    days = [d for w in u["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    cc = u["contributionsCollection"]
    total = cc["contributionCalendar"]["totalContributions"] + cc["restrictedContributionsCount"]
    # public commits + private contributions (GitHub only exposes private work as a single count)
    commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    st = streak(days, now)

    releases = [(r["name"], r["releases"]["nodes"][0]) for r in u["repositories"]["nodes"] if r["releases"]["nodes"] and not r["isPrivate"]]
    releases.sort(key=lambda x: x[1]["publishedAt"] or "", reverse=True)
    latest = f"{releases[0][0]} {releases[0][1]['tagName']}" if releases else "—"

    body = f"""
  <text class="mono" x="{P}" y="40"><tspan class="ember">●</tspan>&#160; NOW SHIPPING</text>
  <text class="mono" x="{W - P}" y="40" text-anchor="end">REFRESHED {now.strftime('%d %b %Y · %H:%M').upper()} UTC &#160;·&#160; EVERY 6H</text>
  {hline(P, W - P, 58)}
"""
    y = 100
    for r in repos:
        lang = (r["primaryLanguage"] or {}).get("name", "")
        head = clip((r["defaultBranchRef"] or {}).get("target", {}).get("messageHeadline", ""), 78)
        body += f'<text class="serif" font-size="32" x="{P - 1}" y="{y}">{esc(r["name"])}</text>'
        body += f'<text class="mono-s" x="{P + 230}" y="{y - 2}">{esc(lang.upper())}</text>'
        body += f'<text class="sans" x="{P + 230}" y="{y + 22}">{esc(head)}</text>'
        body += f'<text class="mono" x="{W - P}" y="{y - 2}" text-anchor="end">{rel(r["pushedAt"], now)}</text>'
        y += 62
        body += hline(P, W - P, y - 28)
    y += 10
    cells = [
        ("COMMITS · 12 MO", fmt(commits)),
        ("CONTRIBUTIONS · 12 MO", fmt(total)),
        ("CURRENT STREAK", f"{st} days"),
        ("LATEST RELEASE", latest),
    ]
    col = (W - 2 * P) / len(cells)
    for i, (label, value) in enumerate(cells):
        x = P + i * col
        body += f'<text class="mono-s" x="{x:.0f}" y="{y}">{label}</text>'
        body += f'<text class="sans-p" font-size="17" x="{x:.0f}" y="{y + 26}">{esc(value)}</text>'
        if i:
            body += f'<line x1="{x - 24:.0f}" y1="{y - 14}" x2="{x - 24:.0f}" y2="{y + 32}" stroke="{LINE}"/>'
    h = y + 56
    return panel(h, body, label="Now shipping: latest activity on GitHub", italic=False)


def main() -> None:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "dist/now.svg")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(fetch()))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
