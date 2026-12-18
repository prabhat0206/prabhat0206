#!/usr/bin/env python3
"""Build assets/activity.svg from live GitHub data (GraphQL).

Runs in CI (see .github/workflows/snake.yml) and writes into the `output`
branch next to the contribution snake. Needs GITHUB_TOKEN in the env.

Usage: python3 scripts/build_activity.py <out.svg>
"""
from __future__ import annotations

import base64
import html
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
LOGIN = "prabhat0206"

INK, PAPER, MUTE, FAINT, EMBER = "#0e0d0c", "#ece8e1", "#8d877e", "#5a5650", "#ff5b23"
LINE = "rgba(236,232,225,0.12)"
MONO = 'ui-monospace, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace'
SANS = 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Inter, Roboto, sans-serif'
SERIF = '"Instrument Serif", Georgia, "Times New Roman", serif'
W, H, P = 1000, 300, 40

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, orderBy: {field: STARGAZERS, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 6, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      restrictedContributionsCount
      contributionCalendar { totalContributions }
    }
  }
}
"""


def fetch() -> dict:
    # Local testing: python3 scripts/build_activity.py out.svg data.json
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


def fmt(n: int) -> str:
    return f"{n / 1000:.1f}k" if n >= 10000 else f"{n:,}"


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def build(u: dict) -> str:
    repos = u["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    cc = u["contributionsCollection"]
    contributions = cc["contributionCalendar"]["totalContributions"] + cc["restrictedContributionsCount"]
    prs = cc["totalPullRequestContributions"] + cc["totalPullRequestReviewContributions"]

    langs: dict[str, int] = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:5]
    total = sum(v for _, v in top) or 1

    reg = base64.b64encode((FONTS / "InstrumentSerif-Regular.woff2").read_bytes()).decode()

    stats = [
        (fmt(contributions), "CONTRIBUTIONS"),
        (fmt(cc["totalCommitContributions"]), "PUBLIC COMMITS"),
        (fmt(prs), "PRS + REVIEWS"),
        (fmt(stars), "STARS"),
        (fmt(u["repositories"]["totalCount"]), "REPOS"),
        (fmt(u["followers"]["totalCount"]), "FOLLOWERS"),
    ]
    col_w = (W - 2 * P) / len(stats)
    cells = ""
    for i, (num, label) in enumerate(stats):
        x = P + i * col_w
        cells += f'<text font-family=\'{SERIF}\' font-size="56" fill="{PAPER}" x="{x:.0f}" y="112">{esc(num)}</text>'
        cells += f'<text font-family=\'{MONO}\' font-size="10" letter-spacing="0.12em" fill="{MUTE}" x="{x:.0f}" y="138">{esc(label)}</text>'
        if i:
            cells += f'<line x1="{x - 18:.0f}" y1="64" x2="{x - 18:.0f}" y2="146" stroke="{LINE}"/>'

    bar_y = 206
    bar_w = W - 2 * P
    x = float(P)
    bars = labels = ""
    shades = [EMBER, "#e0551f", "#b94a24", "#803a22", "#4a2a1f"]
    for i, (name, size) in enumerate(top):
        w = bar_w * size / total
        bars += f'<rect x="{x:.1f}" y="{bar_y}" width="{max(w - 3, 1):.1f}" height="6" rx="1" fill="{shades[i]}"/>'
        pct = f"{100 * size / total:.0f}%"
        labels += f'<rect x="{P + i * 190}" y="{bar_y + 40}" width="8" height="8" rx="1" fill="{shades[i]}"/>'
        labels += f'<text font-family=\'{SANS}\' font-size="13" fill="{PAPER}" x="{P + i * 190 + 16}" y="{bar_y + 48}">{esc(name)} <tspan fill="{FAINT}" font-family=\'{MONO}\' font-size="11">{pct}</tspan></text>'
        x += w

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="GitHub activity">
  <defs>
    <style>@font-face {{ font-family: "Instrument Serif"; font-style: normal; font-weight: 400; src: url(data:font/woff2;base64,{reg}) format("woff2"); }}</style>
  </defs>
  <rect width="{W}" height="{H}" rx="14" fill="{INK}"/>
  <text font-family='{MONO}' font-size="11" letter-spacing="0.14em" fill="{MUTE}" x="{P}" y="40">LAST 12 MONTHS</text>
  <text font-family='{MONO}' font-size="11" letter-spacing="0.14em" fill="{MUTE}" x="{W - P}" y="40" text-anchor="end"><tspan fill="{EMBER}">●</tspan>&#160; LIVE · REBUILT EVERY 6H</text>
  {cells}
  <text font-family='{MONO}' font-size="11" letter-spacing="0.14em" fill="{MUTE}" x="{P}" y="{bar_y - 16}">LANGUAGES BY BYTES · OWN REPOS</text>
  {bars}
  {labels}
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="13.5" fill="none" stroke="{LINE}"/>
</svg>
"""


def main() -> None:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets/activity.svg")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(fetch()))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
