"""Shared SVG helpers for the profile README panels.

Design tokens mirror prabhatranjan.pro (app/globals.css).
"""
from __future__ import annotations

import base64
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"

INK = "#0e0d0c"
INK2 = "#161513"
INK3 = "#1f1d1a"
PAPER = "#ece8e1"
MUTE = "#8d877e"
FAINT = "#5a5650"
LINE = "rgba(236,232,225,0.12)"
EMBER = "#ff5b23"

W = 1000
RADIUS = 14

MONO = 'ui-monospace, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace'
SANS = 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Inter, Roboto, sans-serif'
SERIF = '"Instrument Serif", Georgia, "Times New Roman", serif'


def _b64(name: str) -> str:
    return base64.b64encode((FONTS / name).read_bytes()).decode()


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def style(*, italic: bool = True) -> str:
    faces = f"""
      @font-face {{ font-family: "Instrument Serif"; font-style: normal; font-weight: 400; src: url(data:font/woff2;base64,{_b64('InstrumentSerif-Regular.woff2')}) format("woff2"); }}"""
    if italic:
        faces += f"""
      @font-face {{ font-family: "Instrument Serif"; font-style: italic; font-weight: 400; src: url(data:font/woff2;base64,{_b64('InstrumentSerif-Italic.woff2')}) format("woff2"); }}"""
    return f"""<style>{faces}
      .mono {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.14em; fill: {MUTE}; }}
      .mono-s {{ font-family: {MONO}; font-size: 10.5px; letter-spacing: 0.12em; fill: {MUTE}; }}
      .sans {{ font-family: {SANS}; font-size: 15px; fill: {MUTE}; }}
      .sans-p {{ font-family: {SANS}; font-size: 15px; fill: {PAPER}; }}
      .serif {{ font-family: {SERIF}; fill: {PAPER}; letter-spacing: -0.02em; }}
      .em {{ font-style: italic; }}
      .ember {{ fill: {EMBER}; }}
      .paper {{ fill: {PAPER}; }}
      .mute {{ fill: {MUTE}; }}
      .faint {{ fill: {FAINT}; }}
    </style>"""


def hline(x1: float, x2: float, y: float, color: str = LINE) -> str:
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{color}"/>'


def panel(height: int, body: str, *, label: str, glow: bool = False, italic: bool = True, width: int = W) -> str:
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
    {style(italic=italic)}
    <clipPath id="clip"><rect width="{width}" height="{height}" rx="{RADIUS}"/></clipPath>{glow_defs}
  </defs>
  <rect width="{width}" height="{height}" rx="{RADIUS}" fill="{INK}"/>
  {glow_shape}
  {body}
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="{RADIUS - 0.5}" fill="none" stroke="{LINE}"/>
</svg>
"""
