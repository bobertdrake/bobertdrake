#!/usr/bin/env python3
"""Generate the SVG panels used by the profile README.

    python3 scripts/build_panels.py

Writes assets/<panel>-dark.svg and assets/<panel>-light.svg. Standard library
only. The output is deterministic: running it twice gives identical files.

GitHub shows README images through <img>, so the panels use no JavaScript, no
external fonts and no external images. Animation is CSS only and stops under
prefers-reduced-motion.
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
W = 840
FONT = '"DejaVu Sans Mono","Noto Sans Mono",Menlo,Consolas,"Liberation Mono",monospace'

THEMES = {
    "dark": {
        "bezel": "#070a08", "screen": "#0d1410", "line": "#1f3329",
        "ink": "#7dffb3", "dim": "#4c8468", "faint": "#2a4a3a",
        "accent": "#ffb454", "alert": "#ff5c57", "brand": "#7dffb3", "scan": "#000000", "scan_o": "0.18",
    },
    "light": {
        "bezel": "#d9d5c7", "screen": "#f1eee4", "line": "#bdb8a8",
        "ink": "#1d1d1b", "dim": "#6f6c61", "faint": "#aeaa9c",
        "accent": "#8a4f00", "alert": "#b3261e", "brand": "#2c6e49", "scan": "#000000", "scan_o": "0.035",
    },
}

# Faces are DeDe's own (src/dede/tray/text.py in the DeDe repository).
FACE = {
    "watching": "(⌐■‿■)",
    "blink": "(⌐-‿-)",
    "suspicious": "(⌐ಠ_ಠ)",
    "attack": "(⌐■益■)",
    "caught": "(⌐■_■)☞ (◕‿‿◕)",
    "clear": "(⌐■‿■)ゞ",
    "report": "(⌐■_■)✎",
    "plain": "(⌐■_■)",
}

# 5x7 pixel letters for the name banner.
GLYPHS = {
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
}

# FalconryLab's raptor mark, converted to ASCII by matching glyph shapes.
FALCON = r'''
   3,                  p
    @@_                @@
    %@@@_           g  W@@_
3g_  3@@@@_         @@_^@@@g
 %@@, ^W@@@@g_       W@@@@@@@,
  *@@@@_^W@@@@@,   *@@M@@@@@@@@,
    M@@@@@,M@@@@@@__*M@@@@@@@@@@@,
  W@__^W@@@@@@@@@@@@@w_^M@@@@@@@@@L
   *@@@@w_M@@@@@@@@@@@@@, N@@@@@@@K
     ^M@@@@@@@@@@@@@@@@@@W @@@@@@@L
     w___*WW@@@@@@@@@@@@@@L @@@@@@
      ^M@@@@@@@@@@@@@@@@@@@L^@@@@@
         ^*MM@@@@@@@@@@@@@@@@ MMMW
           %@@@M@@@@@@@@@@@@@@g@@@@@@@@g_
             M@@@@@@@@@@@@@@@@@@M@@@@@@MM@c
               *W@@@@@@@@@@@@@@@@@@@@@@@@@@@
                   ^^@@@@@@@@@@@@@@@M*^   ^P
                  _@@@@@@@@@@@@@@W^
             __g@@@@@@@@@@@@@@WM^
       ___g@@@@@@@@@@@@@@@@@^_g@L
   g@@@@@MM@@@@@@@@M   @@@@@ N@@@___
       g@@MM%@WM@M^    ^W@@@L  * _@MW@$
           '             9M*M@_  *L  *
                            w@W@@Wp
                            *   N
'''.strip("\n").split("\n")


def t(x, y, s, cls="ink", size=14, anchor="start", extra=""):
    return (f'<text x="{x:g}" y="{y:g}" class="{cls}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def grid(x, y, rows, size, cls="ink", reveal=0.0):
    """Draw text rows with every character at an exact cell position.

    Each run of characters is one <text> with a list of x positions, so the
    art lines up whatever monospace font the viewer has. With reveal set, rows
    appear one after another, that many seconds apart.
    """
    cw, lh, out = size * 0.6, size * 1.2, []
    for r, row in enumerate(rows):
        runs, c = [], 0
        while c < len(row):
            if row[c] == " ":
                c += 1
                continue
            e = c
            while e < len(row) and row[e] != " ":
                e += 1
            xs = " ".join(f"{x + i * cw:.1f}" for i in range(c, e))
            runs.append(f'<text x="{xs}" y="{y + r * lh:.1f}" class="{cls}" '
                        f'font-size="{size}">{escape(row[c:e])}</text>')
            c = e
        style = f' class="row" style="animation-delay:{r * reveal:.2f}s"' if reveal else ""
        out.append(f"<g{style}>" + "".join(runs) + "</g>")
    return "\n".join(out)


def pixel_text(word, x, y, px, cls):
    out, cx = [], x
    for ch in word:
        if ch == " ":
            cx += 4 * px
            continue
        for r, row in enumerate(GLYPHS[ch]):
            for c, bit in enumerate(row):
                if bit == "1":
                    out.append(f'<rect x="{cx + c * px}" y="{y + r * px}" '
                               f'width="{px - 1}" height="{px - 1}" class="{cls}"/>')
        cx += 6 * px
    return "\n".join(out)


def pixel_width(word, px):
    return sum(4 * px if ch == " " else 6 * px for ch in word) - px


def frame(theme, h, title, body, css=""):
    c = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img">
<title>{escape(title)}</title>
<style>
text{{font-family:{FONT};white-space:pre}}
.ink{{fill:{c['ink']}}}.dim{{fill:{c['dim']}}}.faint{{fill:{c['faint']}}}
.brand{{fill:{c['brand']}}}.accent{{fill:{c['accent']}}}.alert{{fill:{c['alert']}}}
.b{{font-weight:700}}
.rule{{stroke:{c['line']};stroke-width:1.5;fill:none}}
.box{{stroke:{c['dim']};stroke-width:1.5;fill:none}}
.cursor{{animation:cur 1.1s steps(1) infinite}}
@keyframes cur{{50%{{opacity:0}}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="{c['scan']}" opacity="{c['scan_o']}"/></pattern></defs>
<rect width="{W}" height="{h}" rx="18" fill="{c['bezel']}"/>
<rect x="10" y="10" width="{W - 20}" height="{h - 20}" rx="10" fill="{c['screen']}" stroke="{c['line']}" stroke-width="1.5"/>
{body}
<rect x="10" y="10" width="{W - 20}" height="{h - 20}" rx="10" fill="url(#scan)" pointer-events="none"/>
</svg>
"""


def hero(theme):
    moods = [
        ("watching", "ink", "watching"),
        ("suspicious", "accent", "hm"),
        ("attack", "alert", "deauth flood"),
        ("caught", "ink", "gotcha"),
        ("clear", "ink", "all clear"),
    ]
    n, step = len(moods), 4
    total = n * step
    css = f"""
.mood{{opacity:0;animation:mood {total}s linear infinite}}
@keyframes mood{{0%{{opacity:0}}1%{{opacity:1}}{100 / n - 1:g}%{{opacity:1}}{100 / n:g}%{{opacity:0}}100%{{opacity:0}}}}
.open{{animation:open {step}s steps(1) infinite}}.shut{{opacity:0;animation:shut {step}s steps(1) infinite}}
@keyframes open{{46%{{opacity:0}}50%{{opacity:1}}}}
@keyframes shut{{46%{{opacity:1}}50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.m0{{opacity:1}}}}
"""
    name = "ROBERT DRAKE"
    px = 8
    nx = (W - pixel_width(name, px)) // 2
    body = [
        t(34, 42, "CH *", "ink b"), t(104, 42, "APS 14", "ink"),
        t(W - 34, 42, "UP 00:13:37", "ink", anchor="end"),
        f'<path class="rule" d="M26 56H{W - 26}"/>',
        pixel_text(name, nx + 3, 91, px, "faint"),
        pixel_text(name, nx, 88, px, "ink"),
    ]
    for i, (key, cls, line) in enumerate(moods):
        g = [f'<g class="mood m{i}" style="animation-delay:{i * step}s">']
        if key == "watching":
            g.append(t(W / 2, 268, FACE["watching"], cls + " open", 68, "middle"))
            g.append(t(W / 2, 268, FACE["blink"], cls + " shut", 68, "middle"))
        else:
            g.append(t(W / 2, 268, FACE[key], cls, 56 if key == "caught" else 68, "middle"))
        g.append(t(W / 2, 318, line, cls, 16, "middle"))
        g.append("</g>")
        body.append("\n".join(g))
    body += [
        f'<path class="rule" d="M26 344H{W - 26}"/>',
        t(34, 372, "DeDe v0.2.0", "ink"),
        t(W - 34, 372, "AUTO", "ink", anchor="end"),
    ]
    return frame(theme, 400, "Robert Drake. A pwnagotchi-style screen whose face cycles through "
                 "watching, suspicious, attack, caught and all clear.", "\n".join(body), css)


def dede(theme):
    css = """
.step{opacity:.32;animation:step 12s linear infinite}
@keyframes step{0%{opacity:.32}1%{opacity:1}24%{opacity:1}25%{opacity:.32}100%{opacity:.32}}
.ping{transform-box:fill-box;transform-origin:center;animation:ping 2s ease-out infinite}
@keyframes ping{0%{transform:scale(.3);opacity:1}100%{transform:scale(1.6);opacity:0}}
@media (prefers-reduced-motion:reduce){.step{opacity:1}.ping{opacity:.5}}
"""
    cols = [
        ("WHAT IS ATTACKED", "targets", [
            ("network", "your access point"),
            ("devices", "the ones kicked off"),
            ("addresses", "forged"),
        ]),
        ("WHAT IS KNOWN", "the attacker", [
            ("signal", "louder than the AP"),
            ("shape", "how its frames look"),
            ("name", "if it announces one"),
        ]),
        ("WHERE IT IS", "3+ sensors", []),
    ]
    bw, gap, x0, y0, bh = 248, 18, 30, 74, 150
    body = [
        t(34, 42, FACE["plain"] + " DeDe: Deauth Detector", "ink b", 16),
        f'<path class="rule" d="M26 56H{W - 26}"/>',
    ]
    for i, (head, sub, rows) in enumerate(cols):
        x = x0 + i * (bw + gap)
        body.append(f'<rect class="box" x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="4"/>')
        body.append(t(x + 14, y0 + 26, head, "accent b", 14))
        body.append(t(x + bw - 14, y0 + 26, sub, "dim", 12, "end"))
        body.append(f'<path class="rule" d="M{x + 10} {y0 + 38}H{x + bw - 10}"/>')
        for r, (k, v) in enumerate(rows):
            body.append(t(x + 14, y0 + 66 + r * 28, k, "dim", 13))
            body.append(t(x + 92, y0 + 66 + r * 28, v, "ink", 13))
    mx, my = x0 + 2 * (bw + gap), y0 + 38
    for sx, sy, label in [(34, 26, "s1"), (204, 40, "s2"), (96, 92, "s3")]:
        body.append(f'<rect x="{mx + sx}" y="{my + sy}" width="8" height="8" class="ink"/>')
        body.append(t(mx + sx + 13, my + sy + 9, label, "dim", 12))
    ex, ey = mx + 132, my + 54
    body.append(f'<circle class="ping" cx="{ex}" cy="{ey}" r="20" fill="none" '
                f'stroke="{THEMES[theme]["alert"]}" stroke-width="2"/>')
    body.append(t(ex, ey + 6, "✕", "alert b", 18, "middle"))
    body.append(t(ex + 16, ey + 24, "estimate", "alert", 12))

    sy = 286
    body.append(f'<path class="rule" d="M26 {y0 + bh + 22}H{W - 26}"/>')
    steps = [("watching", "ink", "watching"), ("suspicious", "accent", "suspicious"),
             ("attack", "alert", "attack"), ("report", "ink", "report written")]
    sw = (W - 60) / 4
    for i, (key, cls, label) in enumerate(steps):
        cx = 30 + sw * i + sw / 2
        body.append(f'<g class="step" style="animation-delay:{i * 3}s">'
                    + t(cx, sy + 18, FACE[key], cls, 30, "middle")
                    + t(cx, sy + 48, label, cls, 13, "middle") + "</g>")
        if i < 3:
            body.append(t(30 + sw * (i + 1), sy + 14, "→", "dim", 20, "middle"))
    return frame(theme, 362, "DeDe keeps three things apart: what is attacked, what is known about "
                 "the attacker, and where the attacker is.", "\n".join(body), css)


def origin(theme):
    css = """
.row{animation:row .5s both}
@keyframes row{from{opacity:0}to{opacity:1}}
"""
    body = [grid(48, 52, FALCON, 11, "brand", reveal=0.06)]
    x, y = 392, 96
    body += [
        t(x, y, "FALCONRYLAB", "ink b", 24),
        t(x, y + 28, "field app and library for falconers", "dim", 14),
        f'<path class="rule" d="M{x} {y + 50}H{W - 34}"/>',
    ]
    rows = [
        ("tracks", "weight, feeding, training, hunts"),
        ("app", "SwiftUI, SwiftData, offline first"),
        ("server", "Vapor, PostgreSQL, Redis, AWS"),
        ("library", "100+ free articles"),
        ("team", "one person"),
    ]
    for i, (k, v) in enumerate(rows):
        body.append(t(x, y + 84 + i * 30, k, "dim", 14))
        body.append(t(x + 92, y + 84 + i * 30, v, "ink", 14))
    y2 = y + 84 + len(rows) * 30
    body += [
        f'<path class="rule" d="M{x} {y2 - 6}H{W - 34}"/>',
        t(x, y2 + 26, "next", "dim", 14),
        t(x + 92, y2 + 26, "DeDe " + FACE["plain"], "accent b", 14),
    ]
    return frame(theme, 400, "FalconryLab's falcon mark drawn in ASCII, beside a summary of "
                 "FalconryLab: a field app and library for falconers, built by one person.",
                 "\n".join(body), css)


def footer(theme):
    body = [
        t(W / 2, 62, FACE["clear"], "ink", 40, "middle"),
        t(W / 2, 100, "The birds don't wait. Neither does the code.", "dim", 14, "middle"),
        f'<rect x="{W / 2 + 180}" y="88" width="8" height="14" class="dim cursor"/>',
    ]
    return frame(theme, 124, "A saluting face. The birds don't wait. Neither does the code.",
                 "\n".join(body))


def main():
    OUT.mkdir(exist_ok=True)
    for name, fn in [("hero", hero), ("dede", dede), ("origin", origin), ("footer", footer)]:
        for theme in THEMES:
            path = OUT / f"{name}-{theme}.svg"
            path.write_text(fn(theme), encoding="utf-8")
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
