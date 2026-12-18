#!/usr/bin/env python3
"""Build assets/hero.svg (static, committed).

Usage: python3 scripts/build_hero.py
"""
from __future__ import annotations

from svgkit import ROOT, W, hline, panel

P = 48
H = 440


def main() -> None:
    body = f"""
  <text class="mono" x="{P}" y="54">FULL STACK DEVELOPER</text>
  <text class="mono" x="{P + 300}" y="54">BACKEND &amp; DEVOPS</text>
  <text class="mono" x="{W - P}" y="54" text-anchor="end">BASED IN INDIA &#160;·&#160; <tspan class="ember">●</tspan>&#160;FOUNDING ENGINEER @ WISERSTACK</text>
  {hline(P, W - P, 72)}

  <text class="serif" font-size="108" x="{P - 4}" y="196">I build systems</text>
  <text class="serif" font-size="108" x="{P - 4}" y="294">that <tspan class="em ember">stay up</tspan>, scale,</text>
  <text class="serif" font-size="108" x="{P - 4}" y="392">and <tspan class="em">think.</tspan></text>
"""
    out = ROOT / "assets" / "hero.svg"
    out.write_text(panel(H, body, label="Prabhat Ranjan — I build systems that stay up, scale, and think.", glow=True))
    print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
