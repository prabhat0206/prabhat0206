#!/usr/bin/env python3
"""Generate the SVG panels used by README.md.

Design tokens mirror prabhatranjan.pro (app/globals.css): ink, paper, mute,
faint, line, ember, Instrument Serif headlines, mono uppercase labels.

Usage: python3 scripts/build_assets.py
"""
from __future__ import annotations

import base64
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONTS = OUT / "fonts"

# ---- tokens -------------------------------------------------------------
INK = "#0e0d0c"
INK2 = "#161513"
INK3 = "#1f1d1a"
PAPER = "#ece8e1"
MUTE = "#8d877e"
FAINT = "#5a5650"
LINE = "rgba(236,232,225,0.12)"
EMBER = "#ff5b23"

W = 1000  # design width; README scales it to container width
RADIUS = 14

MONO = 'ui-monospace, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace'
SANS = 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Inter, Roboto, sans-serif'
SERIF = '"Instrument Serif", Georgia, "Times New Roman", serif'


def b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode()


REG = b64(FONTS / "InstrumentSerif-Regular.woff2")
ITA = b64(FONTS / "InstrumentSerif-Italic.woff2")


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def style(serif: bool) -> str:
    faces = ""
    if serif:
        faces = f"""
      @font-face {{ font-family: "Instrument Serif"; font-style: normal; font-weight: 400; src: url(data:font/woff2;base64,{REG}) format("woff2"); }}
      @font-face {{ font-family: "Instrument Serif"; font-style: italic; font-weight: 400; src: url(data:font/woff2;base64,{ITA}) format("woff2"); }}"""
    return f"""<style>{faces}
      .mono {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.14em; fill: {MUTE}; }}
      .mono-s {{ font-family: {MONO}; font-size: 10.5px; letter-spacing: 0.12em; fill: {MUTE}; }}
      .mono-xs {{ font-family: {MONO}; font-size: 11px; fill: {MUTE}; }}
      .sans {{ font-family: {SANS}; font-size: 15px; fill: {MUTE}; }}
      .sans-p {{ font-family: {SANS}; font-size: 15px; fill: {PAPER}; }}
      .sans-sm {{ font-family: {SANS}; font-size: 13px; fill: {MUTE}; }}
      .sans-b {{ font-family: {SANS}; font-size: 17px; font-weight: 500; fill: {PAPER}; }}
      .serif {{ font-family: {SERIF}; fill: {PAPER}; letter-spacing: -0.02em; }}
      .em {{ font-style: italic; }}
      .ember {{ fill: {EMBER}; }}
      .paper {{ fill: {PAPER}; }}
      .mute {{ fill: {MUTE}; }}
      .faint {{ fill: {FAINT}; }}
    </style>"""


def panel(width: int, height: int, body: str, *, serif: bool = True, label: str, glow: bool = False, radius: int = RADIUS) -> str:
    glow_defs = glow_shape = ""
    if glow:
        glow_defs = f"""
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{EMBER}" stop-opacity="0.26"/>
      <stop offset="0.45" stop-color="{EMBER}" stop-opacity="0.08"/>
      <stop offset="1" stop-color="{EMBER}" stop-opacity="0"/>
    </radialGradient>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>"""
        glow_shape = f'<circle cx="{width - 120}" cy="40" r="300" fill="url(#glow)" filter="url(#soft)" clip-path="url(#clip)"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{esc(label)}">
  <defs>
    {style(serif)}
    <clipPath id="clip"><rect width="{width}" height="{height}" rx="{radius}"/></clipPath>{glow_defs}
  </defs>
  <rect width="{width}" height="{height}" rx="{radius}" fill="{INK}"/>
  {glow_shape}
  {body}
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="{radius - 0.5}" fill="none" stroke="{LINE}"/>
</svg>
"""


def write(name: str, svg: str) -> None:
    (OUT / name).write_text(svg)
    print(f"  {name:28s} {len(svg) // 1024:4d} KB")


def hline(x1: float, x2: float, y: float, color: str = LINE) -> str:
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{color}"/>'


# ---- hero ---------------------------------------------------------------
def hero() -> None:
    P = 48
    h = 470
    body = f"""
  <text class="mono" x="{P}" y="54">FULL STACK DEVELOPER</text>
  <text class="mono" x="{P + 300}" y="54">BACKEND &amp; DEVOPS</text>
  <text class="mono" x="{W - P}" y="54" text-anchor="end">BASED IN INDIA &#160;·&#160; <tspan class="ember">●</tspan>&#160;FOUNDING ENGINEER @ WISERSTACK</text>
  {hline(P, W - P, 72)}

  <text class="serif" font-size="108" x="{P - 4}" y="196">I build systems</text>
  <text class="serif" font-size="108" x="{P - 4}" y="294">that <tspan class="em ember">stay up</tspan>, scale,</text>
  <text class="serif" font-size="108" x="{P - 4}" y="392">and <tspan class="em">think.</tspan></text>

  <text class="sans" x="{P}" y="436">Full-stack mastery with deep specialization in Backend, DevOps and AI agents.</text>
  <text class="mono" x="{W - P}" y="436" text-anchor="end">SCROLL ↓</text>
"""
    write("hero.svg", panel(W, h, body, label="Prabhat Ranjan — I build systems that stay up, scale, and think.", glow=True))


# ---- pill buttons -------------------------------------------------------
def pill(name: str, text: str, *, solid: bool, char_w: float = 7.6) -> None:
    h = 44
    pad = 24
    tw = int(len(text) * char_w)
    w = tw + pad * 2
    if solid:
        bg, fg, stroke = PAPER, INK, "none"
    else:
        bg, fg, stroke = INK, PAPER, LINE
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(text)}">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{h / 2 - 0.5}" fill="{bg}" stroke="{stroke}"/>
  <text x="{w / 2}" y="{h / 2 + 5}" text-anchor="middle" font-family='{SANS}' font-size="14" font-weight="500" fill="{fg}">{esc(text)}</text>
</svg>
"""
    write(name, svg)


# ---- marquee ------------------------------------------------------------
def marquee() -> None:
    items = [
        "LangGraph / Agents", "Rust", "Python / Django", "Node.js / Express", "Golang",
        "Agentic Development", "PostgreSQL", "Tauri", "Linux / Bash", "Docker",
    ]
    h = 96
    # approximate serif italic width at 40px: ~0.40em per char
    seg = ""
    x = 0.0
    for it in items:
        seg += f'<text class="serif em" font-size="40" x="{x:.0f}" y="60" fill="{PAPER}" fill-opacity="0.9">{esc(it)}</text>'
        x += len(it) * 16.5 + 36
        seg += f'<text x="{x:.0f}" y="58" font-size="26" fill="{EMBER}">✳</text>'
        x += 64
    total = x
    dur = total / 55  # px per second
    body = f"""
  <defs>
    <linearGradient id="fade" x1="0" x2="1">
      <stop offset="0" stop-color="white" stop-opacity="0"/>
      <stop offset="0.1" stop-color="white" stop-opacity="1"/>
      <stop offset="0.9" stop-color="white" stop-opacity="1"/>
      <stop offset="1" stop-color="white" stop-opacity="0"/>
    </linearGradient>
    <mask id="m"><rect width="{W}" height="{h}" fill="url(#fade)"/></mask>
  </defs>
  <g mask="url(#m)">
    <g>
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-{total:.0f} 0" dur="{dur:.1f}s" repeatCount="indefinite"/>
      {seg}
      <g transform="translate({total:.0f} 0)">{seg}</g>
      <g transform="translate({total * 2:.0f} 0)">{seg}</g>
    </g>
  </g>
  {hline(0, W, 0.5)}
  {hline(0, W, h - 0.5)}
"""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{esc(', '.join(items))}">
  <defs>{style(True)}</defs>
  <rect width="{W}" height="{h}" fill="{INK}"/>
  {body}
</svg>
"""
    write("marquee.svg", svg)


# ---- section labels -----------------------------------------------------
def section(name: str, index: str, title: str, aside: str) -> None:
    h = 44
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{esc(title)}">
  <defs>{style(False)}</defs>
  <text class="mono" x="0" y="22"><tspan class="ember">({index})</tspan>&#160;&#160;&#160;{esc(title.upper())}</text>
  <text class="mono" x="{W}" y="22" text-anchor="end">{esc(aside.upper())}</text>
  {hline(0, W, h - 0.5)}
</svg>
"""
    write(name, svg)


# ---- project cards ------------------------------------------------------
def project(name: str, idx: str, featured: bool, title: str, lines: list[str], tags: list[str], metric: str | None = None) -> None:
    P = 40
    top = 44
    h = 194 + 24 * len(lines)
    y = top
    label = f'<text class="mono" x="{P}" y="{y}">{idx}'
    if featured:
        label += f'&#160;&#160;·&#160;&#160;<tspan class="ember">FEATURED</tspan>'
    label += "</text>"
    arrow = f'<text class="sans" x="{W - P}" y="{y + 4}" text-anchor="end" font-size="26">↗</text>'
    metric_t = f'<text class="mono" x="{W - P - 40}" y="{y}" text-anchor="end">{esc(metric)}</text>' if metric else ""
    y += 62
    ttl = f'<text class="serif" font-size="58" x="{P - 2}" y="{y}">{esc(title)}</text>'
    y += 38
    blurb = "".join(f'<text class="sans" x="{P}" y="{y + i * 24}">{esc(l)}</text>' for i, l in enumerate(lines))
    y += 24 * len(lines) + 14
    tag = f'<text class="mono-s" x="{P}" y="{y}">{esc("   ·   ".join(t.upper() for t in tags))}</text>'
    body = f"{label}{metric_t}{arrow}{ttl}{blurb}{tag}"
    write(name, panel(W, h, body, label=title))


# ---- capabilities -------------------------------------------------------
def capabilities() -> None:
    P = 40
    cols = [
        ("Backend", "APIs, data models and agent runtimes", "that hold up under real traffic.",
         [("LangGraph / Agents", 100), ("Rust", 95), ("Python / Django", 95), ("Node.js / Express", 95),
          ("Golang", 90), ("PostgreSQL", 90), ("Redis", 85), ("MongoDB", 85)]),
        ("DevOps", "Infrastructure, pipelines and", "observability, so shipping is boring.",
         [("Linux / Bash", 90), ("Docker", 90), ("AWS", 90), ("Nginx", 85), ("Google Cloud", 70)]),
        ("Frontend", "Interfaces that are fast, typed", "and pleasant to maintain.",
         [("Tailwind CSS", 90), ("TypeScript", 85), ("React / Next.js", 85), ("React Native", 80)]),
        ("Tools & Craft", "The kit I reach for every day,", "and the practices that tie it together.",
         [("Git", 95), ("Agentic Development", 95), ("Tauri", 80), ("MCP Servers", 85)]),
    ]
    gap = 32
    cw = (W - 2 * P - gap * 3) / 4
    head_y = 92
    body = f"""
  <text class="serif" font-size="46" x="{P - 2}" y="{head_y}">T-shaped: <tspan class="em mute">broad</tspan> across the stack, <tspan class="em ember">deep</tspan> where it matters.</text>
"""
    y0 = head_y + 64
    max_rows = max(len(c[3]) for c in cols)
    row_h = 34
    for i, (title, b1, b2, items) in enumerate(cols):
        x = P + i * (cw + gap)
        body += f'{hline(x, x + cw, y0, "rgba(236,232,225,0.7)")}'
        body += f'<text class="sans-b" x="{x}" y="{y0 + 30}">{esc(title)}</text>'
        body += f'<text class="mono-xs" x="{x + cw}" y="{y0 + 30}" text-anchor="end">{len(items):02d}</text>'
        body += f'<text class="sans-sm" x="{x}" y="{y0 + 58}">{esc(b1)}</text>'
        body += f'<text class="sans-sm" x="{x}" y="{y0 + 76}">{esc(b2)}</text>'
        ly = y0 + 108
        for j, (skill, pct) in enumerate(items):
            yy = ly + j * row_h
            body += f'<text class="sans-p" font-size="14" x="{x}" y="{yy}">{esc(skill)}</text>'
            body += f'<text class="mono-xs" x="{x + cw}" y="{yy}" text-anchor="end">{pct}</text>'
            body += hline(x, x + cw, yy + 12)
            body += f'<line x1="{x}" y1="{yy + 12}" x2="{x + cw * pct / 100:.1f}" y2="{yy + 12}" stroke="{EMBER}" stroke-opacity="0.9"/>'
    h = int(y0 + 108 + max_rows * row_h + 20)
    write("capabilities.svg", panel(W, h, body, label="Capabilities"))


# ---- experience ---------------------------------------------------------
def experience() -> None:
    P = 40
    rows = [
        ("JAN 2023 — PRESENT", "Founding Engineer", "Wiserstack",
         ["Leading core product architecture and end-to-end delivery with the founding team.",
          "Production computer-vision and LLM pipelines: face extraction and dedup services in Rust and Python,",
          "Gemini-backed data-entry agents, Tauri desktop tooling, and the Go / Node APIs around them."],
         ["Rust", "Golang", "Python", "TypeScript", "Next.js", "Tauri"]),
        ("OCT 2022", "Full Stack Developer", "Dobby Ads · Remote", [], []),
        ("DEC 2021 — SEP 2022", "Backend Developer", "Proffus · Remote", [], []),
    ]
    y = 36
    body = ""
    for i, (date, role, company, lines, tags) in enumerate(rows):
        body += hline(P, W - P, y)
        yy = y + 42
        body += f'<text class="mono" x="{P}" y="{yy}">{esc(date)}</text>'
        body += f'<text class="serif" font-size="40" x="{P + 238}" y="{yy + 8}">{esc(role)}</text>'
        body += f'<text class="sans" x="{W - P}" y="{yy}" text-anchor="end">{esc(company)}</text>'
        yy += 36
        for l in lines:
            body += f'<text class="sans" x="{P + 240}" y="{yy}">{esc(l)}</text>'
            yy += 24
        if tags:
            yy += 6
            body += f'<text class="mono-s" x="{P + 240}" y="{yy}">{esc("   ·   ".join(t.upper() for t in tags))}</text>'
            yy += 10
        y = yy + 22
    h = y + 8
    write("experience.svg", panel(W, h, body, label="Experience"))


# ---- contact ------------------------------------------------------------
def contact() -> None:
    P = 48
    h = 250
    body = f"""
  <text class="mono" x="{P}" y="52">(05)&#160;&#160;&#160;CONTACT</text>
  <text class="serif" font-size="68" x="{P - 2}" y="130">Let's build something <tspan class="em ember">reliable.</tspan></text>
  <text class="sans" x="{P}" y="176">Have a system that needs to scale, a pipeline that needs taming, or an agent idea? Send a note. I read everything.</text>
  <text class="mono" x="{P}" y="214">ENCODEDPROGRAMMER@GMAIL.COM</text>
  <text class="mono" x="{W - P}" y="214" text-anchor="end">RANCHI, INDIA &#160;·&#160; UTC+5:30</text>
"""
    write("contact.svg", panel(W, h, body, label="Contact", glow=True))


# ---- footer -------------------------------------------------------------
def footer() -> None:
    h = 36
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="Footer">
  <defs>{style(False)}</defs>
  {hline(0, W, 0.5)}
  <text class="mono-s" x="0" y="26">© 2026 PRABHAT RANJAN</text>
  <text class="mono-s" x="{W}" y="26" text-anchor="end">AUTOMATE EVERYTHING &#160;·&#160; OPTIMIZE EVERYWHERE &#160;·&#160; NEVER STOP LEARNING</text>
</svg>
"""
    write("footer.svg", svg)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    print("assets/")
    hero()
    pill("btn-portfolio.svg", "Visit portfolio  ↗", solid=True)
    pill("btn-ask.svg", "Ask my AI anything  ↗", solid=False)
    pill("btn-linkedin.svg", "LinkedIn  ↗", solid=False)
    pill("btn-x.svg", "X  ↗", solid=False)
    pill("btn-message.svg", "Send a message  ↗", solid=True)
    pill("btn-email.svg", "Email  ↗", solid=False)
    pill("btn-github.svg", "GitHub  ↗", solid=False)
    marquee()
    section("s01.svg", "01", "Selected work", "05 projects")
    section("s02.svg", "02", "Capabilities", "21 tools")
    section("s03.svg", "03", "Experience", "3 roles")
    section("s04.svg", "04", "Activity", "live from GitHub")
    project("p01.svg", "01", True, "HyperDeck",
            ["Native Rust rewrite of the PhoneBox macOS desktop agent. Wire-compatible across 167 HTTP, SSE,",
             "WebSocket and ADB routes, swapping .NET and subprocess forks for native macOS FFI. ~21 MB footprint,",
             "zero steady-state forks, under 1% idle CPU. Approve Claude / Codex / Cursor sessions from your phone."],
            ["Rust", "tokio", "axum", "macOS FFI", "Tauri", "Homebrew"], metric="167 ROUTES · 21 MB · <1% CPU")
    project("p02.svg", "02", True, "Heimdall",
            ["Autonomous AI guardian for GitHub pull requests. LangGraph agents analyze code, manage Discord",
             "discussions and automate handovers. Stateful context, multi-turn reasoning."],
            ["LangGraph", "LangChain", "TypeScript", "Discord.js"], metric="AGENTIC AI")
    project("p03.svg", "03", True, "scrfd",
            ["High-performance Rust library for face detection on ONNX Runtime. Sync and async workflows,",
             "bounding boxes and facial keypoints. Published on crates.io as rusty_scrfd."],
            ["Rust", "ONNX Runtime", "OpenCV", "Computer Vision"], metric="CRATES.IO · RUSTY_SCRFD")
    project("p04.svg", "04", False, "RustWatchman",
            ["log-compatible Rust logger that streams to Amazon CloudWatch through the AWS SDK."],
            ["Rust", "AWS SDK", "CloudWatch"])
    project("p05.svg", "05", False, "prabhatranjan.pro",
            ["My portfolio, with an agent wired to my real projects, skills and history.",
             "It answers with live data, not a script."],
            ["Next.js", "LangGraph", "Gemini", "MongoDB"], metric="ASK MY AI")
    capabilities()
    experience()
    contact()
    footer()


if __name__ == "__main__":
    main()
