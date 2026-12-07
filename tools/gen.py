#!/usr/bin/env python3
"""Generates the animated SVGs in assets/. Run: python3 tools/gen.py"""
import os
import random

random.seed(7)
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

BG = "#05070a"
PANEL = "#0b1016"
GREEN = "#00ff9c"
DIM = "#0e4d34"
MUTED = "#5c6f80"
RED = "#ff2e4d"
CYAN = "#00e5ff"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

FONT = {
    "S": ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
    "A": [" █████╗ ", "██╔══██╗", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"],
    "M": ["███╗   ███╗", "████╗ ████║", "██╔████╔██║", "██║╚██╔╝██║", "██║ ╚═╝ ██║", "╚═╝     ╚═╝"],
    "Y": ["██╗   ██╗", "╚██╗ ██╔╝", " ╚████╔╝ ", "  ╚██╔╝  ", "   ██║   ", "   ╚═╝   "],
    "K": ["██╗  ██╗", "██║ ██╔╝", "█████╔╝ ", "██╔═██╗ ", "██║  ██╗", "╚═╝  ╚═╝"],
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def banner(word, x0, y0, cw, ch):
    """Render ANSI-shadow block letters as rects/lines, so no font can misalign them."""
    rows = [""] * 6
    for c in word:
        for i in range(6):
            rows[i] += FONT[c][i]
    blocks, lines = [], []
    for r, row in enumerate(rows):
        for c, g in enumerate(row):
            x, y = x0 + c * cw, y0 + r * ch
            mx, my = x + cw / 2, y + ch / 2
            if g == "█":
                blocks.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw + .4:.1f}" height="{ch + .4:.1f}"/>')
                continue
            seg = {
                "═": [(x, my, x + cw, my)],
                "║": [(mx, y, mx, y + ch)],
                "╗": [(x, my, mx, my), (mx, my, mx, y + ch)],
                "╔": [(mx, my, x + cw, my), (mx, my, mx, y + ch)],
                "╝": [(x, my, mx, my), (mx, my, mx, y)],
                "╚": [(mx, my, x + cw, my), (mx, my, mx, y)],
            }.get(g, [])
            for a, b, c2, d in seg:
                lines.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c2:.1f}" y2="{d:.1f}"/>')
    width = len(rows[0]) * cw
    return "".join(blocks), "".join(lines), width


def hero():
    W, H = 900, 430
    cw, ch = 9.2, 13
    word = "SAMMYYAKK"
    probe_w = sum(len(FONT[c][0]) for c in word) * cw
    x0 = (W - probe_w) / 2
    blocks, lines, bw = banner(word, x0, 70, cw, ch)

    log = [
        ("$", "ssh guest@sammyyakk --mode=stealth", GREEN),
        ("[ok]", "handshake accepted . clearance: visitor", MUTED),
        ("[ok]", "mounting /dev/compilers /dev/genomes /dev/agents", MUTED),
        ("[ok]", "loading weights ......................... 100%", MUTED),
        ("[!!]", "project manifests: CLASSIFIED", RED),
        ("$", "echo $STATUS", GREEN),
        (">", "building things I can't talk about yet.", "#e6edf3"),
    ]
    cycle = 16
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="sammyyakk">
<defs>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset=".5" stop-color="{GREEN}" stop-opacity=".09"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient>
<pattern id="lines" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
<radialGradient id="glow" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="{GREEN}" stop-opacity=".10"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
<style>
.t{{font-family:{MONO};font-size:14px}}
.blk{{fill:{GREEN}}} .ln{{stroke:{DIM};stroke-width:1.6;fill:none}}
.gr{{fill:{RED};opacity:0;mix-blend-mode:screen;animation:gr {cycle/2}s steps(1) infinite}}
.gc{{fill:{CYAN};opacity:0;mix-blend-mode:screen;animation:gc {cycle/2}s steps(1) infinite}}
.main{{animation:jit {cycle/2}s steps(1) infinite}}
@keyframes gr{{0%,61%,64%,88%,90%,100%{{opacity:0;transform:translate(0,0)}}62%{{opacity:.85;transform:translate(-6px,1px)}}63%{{opacity:.7;transform:translate(4px,-2px)}}89%{{opacity:.8;transform:translate(-3px,0)}}}}
@keyframes gc{{0%,61%,64%,88%,90%,100%{{opacity:0;transform:translate(0,0)}}62%{{opacity:.85;transform:translate(6px,-1px)}}63%{{opacity:.7;transform:translate(-4px,2px)}}89%{{opacity:.8;transform:translate(3px,0)}}}}
@keyframes jit{{0%,61%,64%,88%,90%,100%{{transform:translate(0,0);opacity:1}}62%{{transform:translate(2px,0);opacity:.6}}63%{{transform:translate(-2px,0);opacity:.9}}89%{{transform:translate(1px,0);opacity:.4}}}}
.scan{{animation:scan 6s linear infinite}}
@keyframes scan{{from{{transform:translateY(-120px)}}to{{transform:translateY({H}px)}}}}
.cur{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.dot{{animation:pulse 2s ease-in-out infinite}}
@keyframes pulse{{50%{{opacity:.25}}}}
</style>
</defs>
<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#glow)"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="#14301f"/>
<circle cx="24" cy="22" r="6" fill="#ff5f56"/><circle cx="44" cy="22" r="6" fill="#ffbd2e"/><circle cx="64" cy="22" r="6" fill="#27c93f"/>
<text x="{W / 2}" y="27" text-anchor="middle" class="t" fill="{MUTED}" font-size="12">guest@void — ssh — 90×24</text>
<g class="dot"><circle cx="{W - 96}" cy="22" r="4" fill="{RED}"/></g>
<text x="{W - 86}" y="26" class="t" fill="{RED}" font-size="11" letter-spacing="2">LIVE</text>
<line x1="0" y1="42" x2="{W}" y2="42" stroke="#101a14"/>
<g class="gr">{blocks}</g><g class="gc">{blocks}</g>
<g class="main"><g class="ln">{lines}</g><g class="blk">{blocks}</g></g>
<text x="{W / 2}" y="170" text-anchor="middle" class="t" fill="{MUTED}" font-size="11" letter-spacing="3">COMPILERS · LOW-LEVEL VIRTUALIZATION · ML SYSTEMS · BIO-COMPUTE</text>
''']
    # boot log: each line revealed with a SMIL clip, whole sequence loops on one clock
    parts.append(f'<rect width="0" height="0"><animate id="clk" attributeName="x" from="0" to="1" dur="{cycle}s" begin="0s;clk.end"/></rect>')
    y = 210
    t = 0.6
    for i, (tag, text, col) in enumerate(log):
        full = len(tag + " " + text) * 8.7 + 20
        dur = max(0.35, len(text) * 0.028) if tag == "$" or tag == ">" else 0.25
        parts.append(f'''<clipPath id="c{i}"><rect x="40" y="{y - 16}" height="22" width="0">
<animate attributeName="width" values="0;0;{full:.0f};{full:.0f}" keyTimes="0;{t / cycle:.4f};{(t + dur) / cycle:.4f};1" dur="{cycle}s" begin="clk.begin" fill="freeze"/></rect></clipPath>
<g clip-path="url(#c{i})"><text x="48" y="{y}" class="t"><tspan fill="{RED if tag == '[!!]' else (GREEN if tag in ('$', '>') else '#2fbf71')}">{esc(tag)}</tspan> <tspan fill="{col}">{esc(text)}</tspan></text></g>''')
        t += dur + (0.9 if tag in ("$", "[!!]") else 0.35)
        y += 26
    end = t
    parts.append(f'''<rect x="{48 + len(log[-1][0] + ' ' + log[-1][1]) * 8.43 + 6:.0f}" y="{y - 39}" width="9" height="16" fill="{GREEN}" opacity="0"><animate attributeName="opacity" values="0;0;1;0;1;0;1;0;1;0;1;0" keyTimes="0;{end / cycle:.3f};{(end + .5) / cycle:.3f};{(end + 1) / cycle:.3f};{(end + 1.5) / cycle:.3f};{(end + 2) / cycle:.3f};{(end + 2.5) / cycle:.3f};{(end + 3) / cycle:.3f};{(end + 3.5) / cycle:.3f};{(end + 4) / cycle:.3f};{(end + 4.5) / cycle:.3f};1" dur="{cycle}s" begin="clk.begin" calcMode="discrete"/></rect>
<g class="scan"><rect x="0" y="0" width="{W}" height="120" fill="url(#scan)"/></g>
<rect width="{W}" height="{H}" rx="14" fill="url(#lines)"/>
</svg>''')
    return "\n".join(parts)


def ops():
    W = 900
    rows = [
        ("01", "PHANTOM", "embedded · power telemetry", "C++", 0.82, "ACTIVE"),
        ("02", "GNNOME", "graph nets × genomics", "PY", 0.67, "ACTIVE"),
        ("03", "ORACLE", "agentic observability", "PY", 0.74, "ACTIVE"),
        ("04", "AASHA", "public-health infra", "TS", 0.91, "DEPLOYED"),
        ("05", "UNVEIL", "████████████████", "PY", 0.45, "STEALTH"),
        ("06", "████████", "compiler passes / LLVM IR", "C++", 0.38, "CLASSIFIED"),
        ("07", "████████", "low-level virtualization", "C", 0.21, "CLASSIFIED"),
    ]
    H = 120 + len(rows) * 44 + 64
    glyphs = "ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#$%&@*+=?"
    status_col = {"ACTIVE": GREEN, "DEPLOYED": CYAN, "STEALTH": "#ffbd2e", "CLASSIFIED": RED}
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="active operations">
<defs><style>
.t{{font-family:{MONO};font-size:14px}}
.h{{font-size:11px;letter-spacing:3px;fill:{MUTED}}}
.cur{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
.red{{animation:redact 7s ease-in-out infinite}}
@keyframes redact{{0%,70%,100%{{opacity:1}}75%,90%{{opacity:.15}}}}
.stamp{{animation:stamp 9s ease-out infinite;transform-origin:780px 52px}}
@keyframes stamp{{0%,8%{{opacity:0;transform:scale(2.2) rotate(-8deg)}}12%,92%{{opacity:.9;transform:scale(1) rotate(-8deg)}}100%{{opacity:0;transform:scale(1) rotate(-8deg)}}}}
.pulse{{animation:pulse 1.6s ease-in-out infinite}} @keyframes pulse{{50%{{opacity:.3}}}}
</style></defs>
<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="#14301f"/>
<text x="32" y="44" class="t" fill="{GREEN}" font-size="16" font-weight="700">~/operations</text>
<text x="32" y="66" class="t" fill="{MUTED}" font-size="12">$ ls -la --redacted  ·  {len(rows)} entries  ·  details on a need-to-know basis</text>
<g class="stamp"><rect x="690" y="30" width="180" height="44" rx="4" fill="none" stroke="{RED}" stroke-width="3"/>
<text x="780" y="60" text-anchor="middle" class="t" fill="{RED}" font-size="20" font-weight="800" letter-spacing="4">TOP SECRET</text></g>
<text x="32" y="106" class="t h">OP</text><text x="78" y="106" class="t h">CODENAME</text><text x="210" y="106" class="t h">SECTOR</text>
<text x="490" y="106" class="t h">LANG</text><text x="556" y="106" class="t h">PROGRESS</text><text x="760" y="106" class="t h">STATUS</text>
<line x1="32" y1="116" x2="{W - 32}" y2="116" stroke="#14301f"/>
''']
    for i, (op, name, sector, lang, prog, status) in enumerate(rows):
        y = 150 + i * 44
        d0 = i * 0.45
        out.append(f'<text x="32" y="{y}" class="t" fill="{MUTED}">{op}</text>')
        # decrypt effect: scrambled frames, then the real codename; loops every 8s
        if "█" not in name:
            frames = ["".join(random.choice(glyphs) for _ in name) for _ in range(5)] + [name]
            n = len(frames)
            for k, f in enumerate(frames):
                a, b = (d0 + k * 0.12) / 8, (d0 + (k + 1) * 0.12) / 8
                if k == n - 1:
                    vals, kt = "0;0;1;1;0", f"0;{a:.4f};{a + .0001:.4f};0.96;1"
                else:
                    vals, kt = "0;0;1;0;0", f"0;{a:.4f};{a + .0001:.4f};{b:.4f};1"
                out.append(f'<text x="78" y="{y}" class="t" fill="{GREEN if k == n - 1 else DIM}" font-weight="700" opacity="0">{esc(f)}<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" dur="8s" repeatCount="indefinite" calcMode="discrete"/></text>')
        else:
            out.append(f'<rect class="red" x="78" y="{y - 13}" width="96" height="17" fill="#1a1f26"/><text x="78" y="{y}" class="t" fill="{RED}" opacity=".0">██</text>')
        if "█" in sector:
            out.append(f'<rect class="red" x="210" y="{y - 13}" width="200" height="17" fill="#1a1f26"/>')
        else:
            out.append(f'<text x="210" y="{y}" class="t" fill="#c9d4df">{esc(sector)}</text>')
        out.append(f'<text x="490" y="{y}" class="t" fill="{CYAN}">{lang}</text>')
        bw = 170
        out.append(f'<rect x="556" y="{y - 10}" width="{bw}" height="8" rx="4" fill="#0f1a14"/>'
                   f'<rect x="556" y="{y - 10}" width="0" height="8" rx="4" fill="{status_col[status]}">'
                   f'<animate attributeName="width" values="0;{bw * prog:.0f};{bw * prog:.0f}" keyTimes="0;.25;1" dur="8s" begin="{d0:.2f}s" repeatCount="indefinite"/></rect>')
        c = status_col[status]
        out.append(f'<circle class="pulse" cx="764" cy="{y - 5}" r="4" fill="{c}" style="animation-delay:{i * .2:.1f}s"/>'
                   f'<text x="776" y="{y}" class="t" fill="{c}" font-size="12" letter-spacing="1">{status}</text>')
        out.append(f'<line x1="32" y1="{y + 16}" x2="{W - 32}" y2="{y + 16}" stroke="#0d1612"/>')
    out.append(f'<text x="32" y="{H - 22}" class="t" fill="{MUTED}" font-size="12">$ cat op-06/README.md  →  <tspan fill="{RED}">permission denied</tspan><tspan class="cur" fill="{GREEN}"> █</tspan></text></svg>')
    return "\n".join(out)


def footer():
    W, H = 900, 200
    chars = "01アイウエオカキクケコサシスセソタチツテト<>/{}[]$#λΣΔ"
    cols = []
    for x in range(8, W, 18):
        n = random.randint(10, 18)
        txt = "".join(f'<tspan x="{x}" dy="18">{esc(random.choice(chars))}</tspan>' for _ in range(n))
        dur = random.uniform(4, 11)
        delay = -random.uniform(0, dur)
        op = random.uniform(.25, .8)
        cols.append(f'<text class="t" fill="{GREEN}" opacity="{op:.2f}" style="animation:fall {dur:.1f}s linear {delay:.1f}s infinite">{txt}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="end of transmission">
<defs>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}" stop-opacity="1"/><stop offset=".35" stop-color="{BG}" stop-opacity=".2"/><stop offset=".65" stop-color="{BG}" stop-opacity=".2"/><stop offset="1" stop-color="{BG}" stop-opacity="1"/></linearGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath>
<style>
.t{{font-family:{MONO};font-size:14px}}
@keyframes fall{{from{{transform:translateY(-330px)}}to{{transform:translateY({H + 10}px)}}}}
.cur{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
</style></defs>
<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{BG}"/>{"".join(cols)}<rect width="{W}" height="{H}" fill="url(#fade)"/>
<rect x="{W / 2 - 250}" y="{H / 2 - 30}" width="500" height="60" rx="8" fill="{BG}" stroke="#14301f"/>
<text x="{W / 2}" y="{H / 2 - 4}" text-anchor="middle" class="t" fill="{GREEN}" font-size="15" font-weight="700" letter-spacing="3">// END OF TRANSMISSION</text>
<text x="{W / 2}" y="{H / 2 + 18}" text-anchor="middle" class="t" fill="{MUTED}" font-size="12">you found the signal. now reach out.<tspan class="cur" fill="{GREEN}"> █</tspan></text>
</g></svg>'''


for name, fn in (("hero.svg", hero), ("ops.svg", ops), ("footer.svg", footer)):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(fn())
    print("wrote", name)
