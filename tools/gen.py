#!/usr/bin/env python3
"""Generates assets/hero.svg (rotating dotted globe + orbit). Run: python3 tools/gen.py"""
import math
import os
import random

random.seed(11)
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

W, H = 900, 360
CX, CY, R = W / 2, 150, 92
SPIN = 24  # seconds per rotation
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def meridians():
    out = []
    n, samples = 9, 48
    for i in range(n):
        phase = i * math.pi / n
        rx = [abs(R * math.sin(phase + 2 * math.pi * k / samples)) for k in range(samples + 1)]
        # meridians facing the viewer are brighter
        op = [0.18 + 0.6 * max(0.0, math.cos(phase + 2 * math.pi * k / samples)) for k in range(samples + 1)]
        out.append(
            f'<ellipse cx="{CX}" cy="{CY}" rx="{rx[0]:.1f}" ry="{R}" class="dot">'
            f'<animate attributeName="rx" values="{";".join(f"{v:.1f}" for v in rx)}" dur="{SPIN}s" repeatCount="indefinite"/>'
            f'<animate attributeName="stroke-opacity" values="{";".join(f"{v:.2f}" for v in op)}" dur="{SPIN}s" repeatCount="indefinite"/>'
            f"</ellipse>"
        )
    return "".join(out)


def parallels():
    out = []
    for lat in (-60, -30, 0, 30, 60):
        a = math.radians(lat)
        y = CY - R * math.sin(a)
        rx = R * math.cos(a)
        out.append(f'<ellipse cx="{CX}" cy="{y:.1f}" rx="{rx:.1f}" ry="{rx * 0.16:.1f}" class="dot" stroke-opacity=".45"/>')
    return "".join(out)


def stars():
    out = []
    for _ in range(90):
        x, y = random.uniform(0, W), random.uniform(0, H)
        if math.hypot(x - CX, y - CY) < R + 40:
            continue
        if 280 < y < 345 and abs(x - CX) < 280:
            continue
        r = random.choice((0.6, 0.8, 1.0, 1.3))
        d = random.uniform(2.5, 7)
        out.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity=".5">'
            f'<animate attributeName="opacity" values=".08;.8;.08" dur="{d:.1f}s" begin="-{random.uniform(0, d):.1f}s" repeatCount="indefinite"/></circle>'
        )
    return "".join(out)


def hero():
    orx, ory, tilt = R * 1.85, R * 0.34, -14
    orbit = f"M {CX - orx} {CY} a {orx} {ory} 0 1 0 {2 * orx} 0 a {orx} {ory} 0 1 0 {-2 * orx} 0"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="sammyyakk">
<defs>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset=".55" stop-color="#9fb4ff" stop-opacity=".10"/><stop offset="1" stop-color="#9fb4ff" stop-opacity="0"/></radialGradient>
<radialGradient id="body" cx=".38" cy=".35" r=".75"><stop offset="0" stop-color="#1b2030"/><stop offset="1" stop-color="#05060a"/></radialGradient>
<clipPath id="near"><rect x="0" y="{CY}" width="{W}" height="{H}"/></clipPath>
<style>
.dot{{fill:none;stroke:#e6edf3;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:0 6}}
.name{{font-family:{SANS};font-weight:300;font-size:30px;letter-spacing:16px;fill:#f0f3f6}}
.sub{{font-family:{MONO};font-size:11.5px;letter-spacing:4px;fill:#7d8590}}
.fade{{animation:in 2.4s ease-out both}}
@keyframes in{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
</style>
</defs>
<rect width="{W}" height="{H}" fill="#000" rx="16"/>
{stars()}
<circle cx="{CX}" cy="{CY}" r="{R * 1.6}" fill="url(#halo)"/>
<g transform="rotate({tilt} {CX} {CY})">
  <path d="{orbit}" fill="none" stroke="#ffffff" stroke-opacity=".14" stroke-dasharray="1 5" stroke-linecap="round"/>
</g>
<g transform="rotate({tilt} {CX} {CY})">
  <circle r="12" fill="#9fb4ff" opacity=".18"><animateMotion dur="11s" repeatCount="indefinite" path="{orbit}"/></circle>
  <circle r="4" fill="#fff"><animateMotion dur="11s" repeatCount="indefinite" path="{orbit}"/></circle>
</g>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#body)"/>
<g>{parallels()}{meridians()}</g>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="#e6edf3" stroke-opacity=".25"/>
<g transform="rotate({tilt} {CX} {CY})" clip-path="url(#near)">
  <circle r="12" fill="#9fb4ff" opacity=".18"><animateMotion dur="11s" repeatCount="indefinite" path="{orbit}"/></circle>
  <circle r="4" fill="#fff"><animateMotion dur="11s" repeatCount="indefinite" path="{orbit}"/></circle>
</g>
<g class="fade">
<text x="{CX + 8}" y="300" text-anchor="middle" class="name">sammyyakk</text>
<text x="{CX}" y="330" text-anchor="middle" class="sub">ML SYSTEMS · AGENTS · BIO-COMPUTE · PRODUCT</text>
</g>
</svg>'''


with open(os.path.join(OUT, "hero.svg"), "w") as f:
    f.write(hero())
print("wrote hero.svg")
