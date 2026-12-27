"""Builds the neofetch-style profile card: dark_mode.svg and light_mode.svg.

Edit the INFO / CONTACT lists below to change the text. The uptime is computed each time it runs; a GitHub
Action runs it once a day.
  python generate.py
"""
import os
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
    ("Languages.Programming", "Python, C/C++, SQL, Kotlin"),
    ("Languages.Real", "English, German (basic)"),
    ("Focus", "AI Engineering, LLM pipelines, Backend"),
    ("Now", "Research Intern @ Constructor Knowledge Labs"),
    ("Also", "TA, Scientific Programming in Python"),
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


def build(colors):
    art = open(os.path.join(os.path.dirname(__file__) or ".", "ascii.txt")).read().rstrip("\n").split("\n")
    lines = [tspans([("t", f"{USER}@github "), ("t", "—" * (WIDTH - len(USER) - 8))])]
    lines.append(tspans([("t", ". "), ("k", "Status"), ("t", ":"),
                         ("d", " " + "." * (WIDTH - 31) + " "), ("ok", "● "), ("v", "Running (stable)")]))
    lines += [info_line(k, v if v is not None else uptime()) for k, v in INFO]
    lines.append(header("Contact"))
    lines += [info_line(k, v) for k, v in CONTACT]
    lines.append(tspans([("t", "—" * WIDTH)]))

    step, top = 20, 30
    height = max(len(art), len(lines)) * step + top + 10
    art_top = top + max(0, len(lines) - len(art)) * step // 2          # centre the picture next to the text
    art_svg = "\n".join(f'<tspan x="20" y="{art_top + i * step}">{escape(row)}</tspan>' for i, row in enumerate(art))
    text_top = top + max(0, len(art) - len(lines)) * step // 2        # and the text next to the picture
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
<text x="15" y="{top}" fill="{c["art"]}" class="ascii">
{art_svg}
</text>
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
