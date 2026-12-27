"""Builds the neofetch-style profile card: dark_mode.svg and light_mode.svg.

Edit the INFO / CONTACT lists below to change the text. The uptime is computed each time it runs; a GitHub
Action runs it once a day.
  python generate.py
"""
import os
import random
from datetime import date
from html import escape

USER = "konark2006"
SINCE = date(2023, 4, 25)        # "uptime" counts from here (the day this GitHub account was created)

INFO = [
    ("OS", "macOS, Apple Silicon"),
    ("Uptime", None),                                   # filled in below
    ("Host", "Constructor University, Bremen (DE)"),
    ("Kernel", "B.Sc. Computer Science, 2024–2027"),
    ("IDE", "VS Code, Cursor, PyCharm, Claude Code"),
    ("Languages.Programming", "Python, C/C++, SQL, TypeScript"),
    ("Languages.Real", "English, German (basic)"),
    ("Focus", "AI Engineering, LLM pipelines, Backend"),
    ("Experience", "AI Engineer Intern, Constructor KL"),
    ("Also", "SDE Intern @ Bluestock, Python TA"),
]
CONTACT = [
    ("Email", "itsmekonark@gmail.com"),
    ("LinkedIn", "in/konark2006"),
    ("Telegram", "@konark2006"),
]

WIDTH = 58                       # characters per info line (key + dots + value)
THEMES = {
    "dark_mode.svg":  {"bg": "#161b22", "text": "#c9d1d9", "key": "#ffa657", "value": "#a5d6ff", "dots": "#616e7f",
                       "ok": "#3fb950", "add": "#3fb950", "art": "#8fd14f"},
    "light_mode.svg": {"bg": "#f6f8fa", "text": "#24292f", "key": "#953800", "value": "#0a3069", "dots": "#c2cfde",
                       "ok": "#1a7f37", "add": "#1a7f37", "art": "#2f7d1f"},
}


def uptime(today=None):
    """Years, months and days since SINCE, like a person's age."""
    today = today or date.today()
    months = (today.year - SINCE.year) * 12 + today.month - SINCE.month - (today.day < SINCE.day)
    year, month = SINCE.year + (SINCE.month - 1 + months) // 12, (SINCE.month - 1 + months) % 12 + 1
    anchor = date(year, month, min(SINCE.day, 28))
    plural = lambda n, w: f"{n} {w}{'' if n == 1 else 's'}"
    return f"{plural(months // 12, 'year')}, {plural(months % 12, 'month')}, {plural((today - anchor).days, 'day')}"


def tspans(parts):
    """parts: list of (css class, text) -> one line of <tspan>s."""
    return "".join(f'<tspan class="{c}">{escape(t)}</tspan>' for c, t in parts)


def info_line(key, value):
    dots = max(2, WIDTH - len(key) - len(value) - 6)
    return tspans([("t", ". "), ("k", key), ("t", ":"), ("d", " " + "." * dots + " "), ("v", value)])


def header(title):
    return tspans([("t", f"- {title} " + "—" * max(4, WIDTH - len(title) - 3))])


def blink(rng, low, slow=False):
    """An SVG <animate> that dims an element and lights it again, at its own pace."""
    dur = rng.uniform(2.5, 5) if slow else rng.uniform(0.9, 2.8)
    return (f'<animate attributeName="opacity" values="1;{low};1" dur="{dur:.1f}s" begin="{rng.uniform(0, 3):.1f}s" '
            f'repeatCount="indefinite"/>')


def flash(rng, color):
    """A window that briefly flashes bright white, then goes back to its colour."""
    dur = rng.uniform(2.5, 6)
    return (f'<animate attributeName="fill" values="{color};{color};#ffffff;{color}" keyTimes="0;0.8;0.88;1" '
            f'dur="{dur:.1f}s" begin="{rng.uniform(0, 4):.1f}s" repeatCount="indefinite"/>')


def skyline(x0, y0, w, h):
    """A night-time city: buildings whose lit windows look like commit squares. Same seed = same city every day."""
    rng = random.Random(2006)
    sky, ground = "#0d1117", y0 + h - 14
    out = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="{sky}"/>']
    for _ in range(40):                                              # stars
        sx, sy = x0 + rng.uniform(8, w - 8), y0 + rng.uniform(8, h * 0.45)
        out.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{rng.choice([0.6, 0.8, 1.1])}" fill="#c9d1d9">'
                   f'{blink(rng, 0.1, slow=True)}</circle>')
    for _ in range(12):                                              # sparkles
        sx, sy, r = x0 + rng.uniform(20, w - 20), y0 + rng.uniform(12, h * 0.4), rng.uniform(3.5, 6.5)
        out.append(f'<path d="M{sx:.1f} {sy - r:.1f}L{sx + .9:.1f} {sy - .9:.1f}L{sx + r:.1f} {sy:.1f}L{sx + .9:.1f} '
                   f'{sy + .9:.1f}L{sx:.1f} {sy + r:.1f}L{sx - .9:.1f} {sy + .9:.1f}L{sx - r:.1f} {sy:.1f}L{sx - .9:.1f} '
                   f'{sy - .9:.1f}Z" fill="#ffffff">{blink(rng, 0.0, slow=True)}</path>')
    windows = ["#39d353", "#26a641", "#39d353", "#f778ba", "#e3b341", "#58a6ff", "#bc8cff", "#ff7b72", "#56d4dd"]
    for layer, (shade, lit_p, scale) in enumerate([("#161b22", 0.18, 0.75), ("#21262d", 0.5, 1.0)]):
        x = x0 + 6 - (layer * 9)
        while x < x0 + w - 6:
            bw = rng.choice([22, 28, 34, 40, 46])
            bw = min(bw, x0 + w - 6 - x)
            if bw < 14:
                break
            centre = 1 - abs((x - x0) / w - 0.62) * 1.1                 # taller towards the right, like a downtown
            bh = max(30, min(h * 0.78, h * scale * rng.uniform(0.25, 0.75) * (0.55 + centre)))
            top = ground - bh
            out.append(f'<rect x="{x:.1f}" y="{top:.1f}" width="{bw}" height="{bh:.1f}" fill="{shade}"/>')
            if layer:
                out.append(f'<rect x="{x:.1f}" y="{top:.1f}" width="{bw}" height="2" fill="#8957e5"/>')  # rooftop
                if rng.random() < 0.25:                              # antenna
                    out.append(f'<rect x="{x + bw / 2 - .5:.1f}" y="{top - 14:.1f}" width="1" height="14" fill="#8957e5"/>')
            for wy in range(int(top) + 8, int(ground) - 6, 9):        # windows on a grid
                for wx in range(int(x) + 5, int(x + bw) - 7, 8):
                    if rng.random() < lit_p:
                        color, roll = rng.choice(windows), rng.random()
                        if layer and roll < 0.12:
                            anim = flash(rng, color)                 # bright white flash
                        elif roll < (0.6 if layer else 0.3):
                            anim = blink(rng, 0.0)                   # goes fully dark and back
                        else:
                            anim = ""
                        rect = (f'<rect x="{wx}" y="{wy}" width="4" height="4" rx="1" fill="{color}" '
                                f'opacity="{0.55 if not layer else 1}"')
                        out.append(f'{rect}>{anim}</rect>' if anim else rect + "/>")
            x += bw + rng.choice([0, 2, 4, 8])
    out.append(f'<rect x="{x0}" y="{ground:.1f}" width="{w}" height="2" fill="#8957e5" opacity="0.8"/>')  # street
    out.append(f'<rect x="{x0}" y="{ground + 2:.1f}" width="{w}" height="12" fill="#56d4dd" opacity="0.12"/>')
    return "\n".join(out)


def build(colors):
    lines = [tspans([("t", f"{USER}@github "), ("t", "—" * (WIDTH - len(USER) - 8))])]
    lines.append(tspans([("t", ". "), ("k", "Status"), ("t", ":"),
                         ("d", " " + "." * (WIDTH - 31) + " "), ("ok", "● "), ("v", "Running (stable)")]))
    lines += [info_line(k, v if v is not None else uptime()) for k, v in INFO]
    lines.append(header("Contact"))
    lines += [info_line(k, v) for k, v in CONTACT]
    lines.append(tspans([("t", "—" * WIDTH)]))

    step, top = 20, 30
    height = max(len(lines) * step + top + 20, 400)
    text_top = top + (height - 20 - top - len(lines) * step) // 2 + 10   # centre the text vertically
    text_svg = "\n".join(f'<tspan x="470" y="{text_top + i * step}">{line}</tspan>' for i, line in enumerate(lines))
    c = colors
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" font-family="ConsolasFallback,Consolas,'Courier New',monospace" width="1030px" height="{height}px" font-size="16px">
<style>
@font-face {{ src: local('Consolas'), local('Consolas Bold'); font-family: 'ConsolasFallback'; font-display: swap; -webkit-size-adjust: 109%; size-adjust: 109%; }}
.t {{fill: {c["text"]};}} .k {{fill: {c["key"]};}} .v {{fill: {c["value"]};}} .d {{fill: {c["dots"]};}} .ok {{fill: {c["ok"]};}}
text, tspan {{white-space: pre;}}

</style>
<rect width="1030px" height="{height}px" fill="{c["bg"]}" rx="15"/>
{skyline(15, 15, 430, height - 30)}
<text x="470" y="{top}" fill="{c["text"]}">
{text_svg}
</text>
</svg>
'''


if __name__ == "__main__":
    for name, colors in THEMES.items():
        with open(os.path.join(os.path.dirname(__file__) or ".", name), "w") as f:
            f.write(build(colors))
    print("written:", ", ".join(THEMES))
