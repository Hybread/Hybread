#!/usr/bin/env python3
"""Draws the profile card and its buttons. Edit the values below, then run it."""
import base64
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

NAME = "Koh Tom Han"
ROLE = "Security Researcher"

# Newest first. Only list a CVE once its advisory is public.
CVES = [
    ("CVE-2026-133403", "Lenovo Smart Connect"),
    ("CVE-2026-89062", "Lenovo Energy Management"),
]

# Label, its width at size 30 (keeps it centred), and its icon
BUTTONS = {
    "website": ("Website", 110, '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>'),
    "cynx": ("CYNX", 78, '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18"/>'),
    "writeups": ("Write-ups", 135, '<path d="M6 21V4M6 4h12l-3 4.5L18 13H6"/>'),
    "linkedin": ("LinkedIn", 115, '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0116 0"/>'),
}

ASSETS = Path(__file__).parent / "assets"
MALAYSIA = timezone(timedelta(hours=8))

BG, TILE, ART, LINE = "#0f0e0e", "#1c1a1a", "#2a2321", "#4a3a2e"
TEXT, DIM, TOAST, INK = "#f5f1ec", "#b3a99f", "#f0a24b", "#1b1310"

STYLE = f"""<style>
text {{ font-family: "Segoe UI", system-ui, -apple-system, Roboto, "Noto Sans", Arial, sans-serif; fill: {TEXT}; }}
.b {{ font-weight: 700; }} .s {{ font-weight: 600; }} .dim {{ fill: {DIM}; }} .toast {{ fill: {TOAST}; }}
.i {{ fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }}
.p {{ transform-box: fill-box; transform-origin: left; transform: scaleX(.38); animation: play 200s linear -76s infinite; }}
@keyframes play {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
@media (prefers-reduced-motion: reduce) {{ .p {{ animation: none; }} }}
</style>"""


def text(x, y, size, value, cls=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}">{escape(value)}</text>'


def icon(x, y, size, paths, color=TEXT):
    return f'<g class="i" stroke="{color}" transform="translate({x} {y}) scale({size / 24:.3f})">{paths}</g>'


def player(x, y, w, h, art):
    """The now-playing tile."""
    bread = base64.b64encode((ASSETS / "bread.png").read_bytes()).decode()
    left, bar, mid = x + 30, y + h - 122, x + w // 2
    tx, ty = left + art + 26, y + 74 + art // 2
    return f"""
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="url(#glow)"/>
<circle cx="{left + 6}" cy="{y + 39}" r="6" fill="{TOAST}"/>{text(left + 22, y + 46, 21, "Now playing", "s")}
<rect x="{left}" y="{y + 74}" width="{art}" height="{art}" rx="18" fill="{ART}"/>
<image x="{left + 12}" y="{y + 86}" width="{art - 24}" height="{art - 24}" href="data:image/png;base64,{bread}"/>
{text(tx, ty - 2, 36, NAME, "b")}{text(tx, ty + 34, 24, ROLE, "dim")}
<rect x="{left}" y="{bar}" width="{w - 60}" height="6" rx="3" fill="{LINE}"/>
<rect x="{left}" y="{bar}" width="{w - 60}" height="6" rx="3" fill="{TOAST}" class="p"/>
<circle cx="{mid}" cy="{y + h - 60}" r="34" fill="{TOAST}"/>
<path d="M{mid - 6} {y + h - 70}v20M{mid + 6} {y + h - 70}v20" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
{icon(mid - 134, y + h - 80, 40, '<path d="M19 5L9 12l10 7zM5 5v14"/>')}
{icon(mid + 94, y + h - 80, 40, '<path d="M5 5l10 7-10 7zM19 5v14"/>')}"""


def cves(x, y, w, h):
    """The CVE tile. Shows the newest three."""
    out = [
        f'\n<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{TILE}"/>',
        text(x + 30, y + 46, 21, "Published CVEs", "s"),
    ]
    for n, (cve, product) in enumerate(CVES[:3]):
        top = y + 112 + n * 94
        out += [text(x + 30, top, 32, cve, "b toast"), text(x + 30, top + 33, 23, product, "dim")]
    return "\n".join(out)


def card(phone, now):
    if phone:
        w, h = 600, 812
        tiles = player(20, 86, 560, 384, 170) + cves(20, 486, 560, 306)
    else:
        w, h = 1120, 476
        tiles = player(20, 86, 560, 370, 160) + cves(596, 86, 504, 370)
    label = f"{NAME}, {ROLE}. Published CVEs: " + ", ".join(f"{c} ({p})" for c, p in CVES)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
{STYLE}
<defs><radialGradient id="glow" cx=".2" cy=".42" r=".95"><stop offset="0" stop-color="#7a4f2d"/><stop offset=".5" stop-color="#3a2618"/><stop offset="1" stop-color="{TILE}"/></radialGradient></defs>
<rect width="{w}" height="{h}" rx="30" fill="{BG}"/>
<text x="{w - 34}" y="56" font-size="27" text-anchor="end"><tspan class="b toast">{now:%A}</tspan><tspan class="dim" dx="14">{now.day} {now:%B %Y}</tspan></text>{tiles}
</svg>
"""


def button(label, width, paths):
    left = (250 - 50 - width) / 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="250" height="92" viewBox="0 0 250 92" role="img" aria-label="{label}">
{STYLE}
<rect width="250" height="92" rx="24" fill="{TILE}"/>
{icon(left, 28, 36, paths, TOAST)}
<text x="{left + 50}" y="57" font-size="30" class="s" textLength="{width}">{label}</text>
</svg>
"""


def main():
    now = datetime.now(MALAYSIA)
    files = {"card.svg": card(False, now), "card-phone.svg": card(True, now)}
    files.update({f"{key}.svg": button(*value) for key, value in BUTTONS.items()})
    for name, svg in files.items():
        (ASSETS / name).write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
