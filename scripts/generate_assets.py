"""Generate theme-matched Light & Dark SVGs for Keerthana205's GitHub profile.

Uses a brighter GitHub Slate-Blue dark theme and a crisp cool-blue light theme
with rich GitHub Blue accents (#58a6ff / #0969da), tight vertical rhythm, and
a seamless unified Projects card where each row links to its own repository.
Zero external fonts or remote image dependencies — 100% self-contained SVGs.
"""

from __future__ import annotations

import html
import json
import os
import urllib.request
from pathlib import Path
from typing import Dict, List, Tuple

USERNAME = "Keerthana205"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_SANS = (
    'ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", '
    'Helvetica, Arial, sans-serif'
)
FONT_MONO = (
    'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, '
    '"Liberation Mono", monospace'
)

THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "bg": "#151c28",
        "surface": "#1c2433",
        "surface2": "#232e42",
        "border": "#33455e",
        "border_strong": "#446084",
        "text": "#f0f6fc",
        "text_sec": "#a3b5cc",
        "text_muted": "#7a90ab",
        "accent": "#58a6ff",
        "accent_bright": "#79c0ff",
        "accent_soft": "rgba(88, 166, 255, 0.16)",
        "accent_border": "rgba(88, 166, 255, 0.45)",
        "accent2": "#6cb6ff",
        "green": "#56d364",
        "green_soft": "rgba(86, 211, 100, 0.14)",
        "green_border": "rgba(86, 211, 100, 0.36)",
        "pill_bg": "#243044",
        "pill_border": "#394e6b",
        "grid_dot": "#446084",
        "glow_a": "#388bfd",
        "glow_b": "#58a6ff",
        "bar_bg": "#263347",
    },
    "light": {
        "bg": "#f6f9fe",
        "surface": "#edf3fc",
        "surface2": "#e2ecfa",
        "border": "#c2d4ec",
        "border_strong": "#96b4dc",
        "text": "#1b2430",
        "text_sec": "#4a5d75",
        "text_muted": "#6c819b",
        "accent": "#0969da",
        "accent_bright": "#1a7f37",
        "accent_soft": "rgba(9, 105, 218, 0.10)",
        "accent_border": "rgba(9, 105, 218, 0.34)",
        "accent2": "#218bff",
        "green": "#1a7f37",
        "green_soft": "rgba(26, 127, 55, 0.10)",
        "green_border": "rgba(26, 127, 55, 0.30)",
        "pill_bg": "#ffffff",
        "pill_border": "#c2d4ec",
        "grid_dot": "#96b4dc",
        "glow_a": "#0969da",
        "glow_b": "#54aeff",
        "bar_bg": "#d8e5f6",
    },
}

LANG_COLORS: Dict[str, str] = {
    "Python": "#3572A5",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "HTML": "#e34c26",
    "CSS": "#663399",
    "Java": "#b07219",
    "C": "#6e7681",
    "SQL": "#e38c00",
    "PLpgSQL": "#336790",
}

FALLBACK_STATS = {
    "public_repos": 5,
    "created_year": "2024",
    "languages": [
        ("HTML", 559376),
        ("JavaScript", 547321),
        ("CSS", 311166),
        ("Python", 289587),
        ("TypeScript", 261294),
        ("PLpgSQL", 8318),
    ],
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def fetch_github_stats() -> Dict:
    """Fetch public profile and language byte totals from GitHub API."""
    if os.environ.get("SKIP_GITHUB_API") == "1":
        return FALLBACK_STATS

    headers = {"User-Agent": f"{USERNAME}-profile-generator"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    def get_json(url: str):
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=12) as resp:
            return json.loads(resp.read().decode("utf-8"))

    try:
        user = get_json(f"https://api.github.com/users/{USERNAME}")
        repos = get_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100")
        totals: Dict[str, int] = {}
        for repo in repos:
            if repo.get("fork"):
                continue
            lang_url = repo.get("languages_url")
            if not lang_url:
                continue
            try:
                langs = get_json(lang_url)
                for name, count in langs.items():
                    totals[name] = totals.get(name, 0) + int(count)
            except Exception:
                continue

        if not totals:
            return FALLBACK_STATS

        sorted_langs = sorted(totals.items(), key=lambda x: x[1], reverse=True)
        return {
            "public_repos": int(user.get("public_repos", FALLBACK_STATS["public_repos"])),
            "created_year": str(user.get("created_at", "2024"))[:4],
            "languages": sorted_langs,
        }
    except Exception:
        return FALLBACK_STATS


def svg_wrap(width: int, height: int, body: str, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none" role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"{body}"
        f"</svg>\n"
    )


def render_hero(t: Dict[str, str], mode: str) -> str:
    w, h = 860, 204
    glow_a = "0.24" if mode == "dark" else "0.14"
    glow_b = "0.14" if mode == "dark" else "0.09"
    body = f"""  <defs>
    <radialGradient id="glowA" cx="85%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{t['glow_a']}" stop-opacity="{glow_a}"/>
      <stop offset="100%" stop-color="{t['glow_a']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowB" cx="15%" cy="95%" r="42%">
      <stop offset="0%" stop-color="{t['glow_b']}" stop-opacity="{glow_b}"/>
      <stop offset="100%" stop-color="{t['glow_b']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dotGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.1" fill="{t['grid_dot']}" opacity="0.55"/>
    </pattern>
    <linearGradient id="accentLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="55%" stop-color="{t['accent2']}"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0.1"/>
    </linearGradient>
    <clipPath id="cardClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="{w}" height="{h}" fill="{t['surface']}"/>
    <rect x="460" y="0" width="400" height="{h}" fill="url(#dotGrid)" opacity="0.7"/>
    <rect width="{w}" height="{h}" fill="url(#glowA)"/>
    <rect width="{w}" height="{h}" fill="url(#glowB)"/>
    <rect x="0" y="0" width="{w}" height="3" fill="url(#accentLine)"/>

    <!-- Left Content -->
    <text x="36" y="42" font-family='{FONT_MONO}' font-size="11" font-weight="600" letter-spacing="1.4" fill="{t['accent']}">KEERTHANA205  ·  KERALA, INDIA</text>

    <text x="36" y="84" font-family='{FONT_SANS}' font-size="36" font-weight="700" letter-spacing="-0.8" fill="{t['text']}">Keerthana Devan</text>

    <text x="36" y="114" font-family='{FONT_SANS}' font-size="14.5" fill="{t['text_sec']}">Final-year B.Tech CSE student at College of Engineering Cherthala.</text>
    <text x="36" y="135" font-family='{FONT_SANS}' font-size="14.5" fill="{t['text_sec']}">I build practical developer tools and thoughtful web applications.</text>

    <!-- Status Pill -->
    <rect x="36" y="154" width="346" height="28" rx="14" fill="{t['green_soft']}" stroke="{t['green_border']}" stroke-width="1"/>
    <circle cx="52" cy="168" r="3.8" fill="{t['green']}"/>
    <circle cx="52" cy="168" r="6.8" fill="{t['green']}" opacity="0.22"/>
    <text x="65" y="172" font-family='{FONT_SANS}' font-size="11.8" font-weight="600" fill="{t['green']}">Open to SWE internships &amp; entry-level roles</text>

    <!-- Right Editorial Mini Code Card -->
    <g transform="translate(556, 30)">
      <rect width="270" height="142" rx="10" fill="{t['bg']}" stroke="{t['accent_border']}" stroke-width="1"/>
      <line x1="0" y1="28" x2="270" y2="28" stroke="{t['border']}" stroke-width="1"/>
      <circle cx="15" cy="14" r="3.2" fill="{t['accent']}" opacity="0.7"/>
      <circle cx="27" cy="14" r="3.2" fill="{t['accent']}" opacity="0.4"/>
      <circle cx="39" cy="14" r="3.2" fill="{t['text_muted']}" opacity="0.45"/>
      <text x="55" y="18" font-family='{FONT_MONO}' font-size="10.5" fill="{t['text_muted']}">profile.ts</text>

      <text x="16" y="52" font-family='{FONT_MONO}' font-size="11.5" fill="{t['accent']}">const</text>
      <text x="56" y="52" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text']}">dev = {{</text>

      <text x="28" y="73" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_sec']}">focus:</text>
      <text x="78" y="73" font-family='{FONT_MONO}' font-size="11.5" fill="{t['accent2']}">"Web &amp; DevTools"</text>
      <text x="191" y="73" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_muted']}">,</text>

      <text x="28" y="94" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_sec']}">stack:</text>
      <text x="78" y="94" font-family='{FONT_MONO}' font-size="11.5" fill="{t['accent2']}">"Python, JS, SQL"</text>
      <text x="198" y="94" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_muted']}">,</text>

      <text x="28" y="115" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_sec']}">shipped:</text>
      <text x="92" y="115" font-family='{FONT_MONO}' font-size="11.5" fill="{t['green']}">["Exply", "UniX"]</text>

      <text x="16" y="133" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text']}">}};</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" stroke="{t['border_strong']}" stroke-width="1"/>
"""
    return svg_wrap(w, h, body, "Keerthana Devan — Final-year B.Tech CSE student")


def render_button(
    t: Dict[str, str], label: str, icon_svg: str, width: int, primary: bool = False
) -> str:
    h = 34
    fill = t["accent_soft"] if primary else t["surface"]
    stroke = t["accent"] if primary else t["border"]
    text_color = t["accent"] if primary else t["text"]
    icon_color = t["accent"]
    body = (
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{h - 1}" rx="9" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1"/>\n'
        f'  <g transform="translate(14, 9)" stroke="{icon_color}" stroke-width="1.5" '
        f'stroke-linecap="round" stroke-linejoin="round" fill="none">\n'
        f"    {icon_svg}\n"
        f"  </g>\n"
        f'  <text x="36" y="21.5" font-family=\'{FONT_SANS}\' font-size="12" '
        f'font-weight="600" fill="{text_color}">{esc(label)}</text>\n'
    )
    return svg_wrap(width, h, body, label)


def render_mini_pill(t: Dict[str, str], label: str, width: int) -> str:
    h = 26
    body = (
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{h - 1}" rx="7" '
        f'fill="{t["accent_soft"]}" stroke="{t["accent_border"]}" stroke-width="1"/>\n'
        f'  <text x="{width / 2:.1f}" y="17" text-anchor="middle" '
        f'font-family=\'{FONT_MONO}\' font-size="10.8" font-weight="500" '
        f'fill="{t["accent"]}">{esc(label)} ↗</text>\n'
    )
    return svg_wrap(width, h, body, label)


def render_section_header(t: Dict[str, str], index: str, title: str) -> str:
    w, h = 860, 28
    rule_x = min(int(72 + len(title) * 8.4), 320)
    body = (
        f'  <defs>\n'
        f'    <linearGradient id="ruleFade" x1="0" y1="0" x2="1" y2="0">\n'
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.7"/>\n'
        f'      <stop offset="100%" stop-color="{t["border"]}" stop-opacity="0.2"/>\n'
        f'    </linearGradient>\n'
        f'  </defs>\n'
        f'  <text x="4" y="19" font-family=\'{FONT_MONO}\' font-size="11" font-weight="700" '
        f'letter-spacing="1.2" fill="{t["accent"]}">{esc(index)}</text>\n'
        f'  <text x="29" y="19" font-family=\'{FONT_MONO}\' font-size="11" font-weight="600" '
        f'letter-spacing="1.6" fill="{t["text_sec"]}">/  {esc(title)}</text>\n'
        f'  <line x1="{rule_x}" y1="15" x2="{w - 2}" y2="15" stroke="url(#ruleFade)" stroke-width="1"/>\n'
    )
    return svg_wrap(w, h, body, f"{index} / {title}")


def render_project_row(
    t: Dict[str, str],
    name: str,
    category: str,
    description: str,
    tags: List[str],
    icon_color: str,
    icon_svg: str,
    position: str,  # "top" | "mid" | "bottom"
) -> str:
    """Render one seamless row slice of the unified Projects card."""
    w, h = 860, 96
    r = 12

    # Outer shape path so top/mid/bottom stack flush as ONE single card
    if position == "top":
        fill_path = f"M {r},0 H {w - r} Q {w},0 {w},{r} V {h} H 0 V {r} Q 0,0 {r},0 Z"
        border_path = f"M 0.5,{h} V {r} Q 0.5,0.5 {r},0.5 H {w - r} Q {w - 0.5},0.5 {w - 0.5},{r} V {h}"
        divider = f'  <line x1="26" y1="{h - 0.5}" x2="{w - 26}" y2="{h - 0.5}" stroke="{t["border"]}" stroke-width="1"/>\n'
    elif position == "bottom":
        fill_path = f"M 0,0 H {w} V {h - r} Q {w},{h} {w - r},{h} H {r} Q 0,{h} 0,{h - r} Z"
        border_path = f"M 0.5,0 V {h - r} Q 0.5,{h - 0.5} {r},{h - 0.5} H {w - r} Q {w - 0.5},{h - 0.5} {w - 0.5},{h - r} V 0"
        divider = ""
    else:
        fill_path = f"M 0,0 H {w} V {h} H 0 Z"
        border_path = f"M 0.5,0 V {h} M {w - 0.5},0 V {h}"
        divider = f'  <line x1="26" y1="{h - 0.5}" x2="{w - 26}" y2="{h - 0.5}" stroke="{t["border"]}" stroke-width="1"/>\n'

    tag_x = 86
    tag_elements = []
    for tag in tags:
        tw = int(len(tag) * 6.5 + 18)
        tag_elements.append(
            f'  <rect x="{tag_x}" y="62" width="{tw}" height="20" rx="5" '
            f'fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>\n'
            f'  <text x="{tag_x + tw / 2:.1f}" y="75.5" text-anchor="middle" '
            f'font-family=\'{FONT_MONO}\' font-size="10" fill="{t["text_sec"]}">{esc(tag)}</text>\n'
        )
        tag_x += tw + 7

    cta_w = 122
    cta_x = w - cta_w - 26

    body = (
        f'  <path d="{fill_path}" fill="{t["surface"]}"/>\n'
        f'  <path d="{border_path}" stroke="{t["border_strong"]}" stroke-width="1" fill="none"/>\n'
        + divider
        # Left Icon Tile
        + f'  <rect x="24" y="25" width="44" height="44" rx="10" '
        f'fill="{t["accent_soft"]}" stroke="{t["accent_border"]}" stroke-width="1"/>\n'
        f'  <g transform="translate(34, 35)" stroke="{icon_color}" stroke-width="1.7" '
        f'stroke-linecap="round" stroke-linejoin="round" fill="none">\n'
        f"    {icon_svg}\n"
        f"  </g>\n"
        # Title + Category
        f'  <text x="86" y="33" font-family=\'{FONT_SANS}\' font-size="16.5" '
        f'font-weight="700" fill="{t["text"]}">{esc(name)}</text>\n'
        f'  <text x="{86 + len(name) * 10.4 + 10:.1f}" y="32" font-family=\'{FONT_MONO}\' '
        f'font-size="10.5" fill="{t["accent"]}">·  {esc(category)}</text>\n'
        # Description
        f'  <text x="86" y="52" font-family=\'{FONT_SANS}\' font-size="13" '
        f'fill="{t["text_sec"]}">{esc(description)}</text>\n'
        # Tags
        + "".join(tag_elements)
        # Right CTA Pill
        + f'  <rect x="{cta_x}" y="32" width="{cta_w}" height="32" rx="8" '
        f'fill="{t["accent_soft"]}" stroke="{t["accent_border"]}" stroke-width="1"/>\n'
        f'  <text x="{cta_x + cta_w / 2:.1f}" y="52" text-anchor="middle" '
        f'font-family=\'{FONT_SANS}\' font-size="11.5" font-weight="600" '
        f'fill="{t["accent"]}">View Repo ↗</text>\n'
    )
    return svg_wrap(w, h, body, f"{name} — {description}")


def render_stack(t: Dict[str, str]) -> str:
    w, h = 860, 166
    columns = [
        (
            "LANGUAGES",
            [("Python", "#3572A5"), ("Java", "#b07219"), ("C", "#6e7681"), ("JavaScript", "#f1e05a"), ("SQL", "#e38c00")],
        ),
        (
            "WEB & FRONTEND",
            [("HTML5", "#e34c26"), ("CSS3", "#663399"), ("TypeScript", "#3178c6"), ("Responsive UI", t["accent"])],
        ),
        (
            "DATA & WORKFLOW",
            [("Firebase", "#ffca28"), ("MySQL", "#00758f"), ("Git", "#f05032"), ("GitHub", t["accent"]), ("VS Code", "#007acc")],
        ),
    ]

    col_w = w / 3
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
        f'fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1"/>\n',
        f'  <line x1="{col_w:.1f}" y1="18" x2="{col_w:.1f}" y2="{h - 18}" stroke="{t["border"]}" stroke-width="1"/>\n',
        f'  <line x1="{col_w * 2:.1f}" y1="18" x2="{col_w * 2:.1f}" y2="{h - 18}" stroke="{t["border"]}" stroke-width="1"/>\n',
    ]

    for i, (heading, items) in enumerate(columns):
        x0 = i * col_w + 24
        parts.append(
            f'  <text x="{x0:.1f}" y="34" font-family=\'{FONT_MONO}\' font-size="10.5" '
            f'font-weight="600" letter-spacing="1.4" fill="{t["accent"]}">{esc(heading)}</text>\n'
        )
        px, py = x0, 50
        max_x = (i + 1) * col_w - 20
        for label, dot in items:
            pw = int(len(label) * 6.7 + 32)
            if px + pw > max_x and px != x0:
                px = x0
                py += 34
            parts.append(
                f'  <rect x="{px:.1f}" y="{py}" width="{pw}" height="27" rx="7" '
                f'fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>\n'
                f'  <circle cx="{px + 12:.1f}" cy="{py + 13.5}" r="3.6" fill="{dot}"/>\n'
                f'  <text x="{px + 22:.1f}" y="{py + 18}" font-family=\'{FONT_SANS}\' '
                f'font-size="11.5" font-weight="500" fill="{t["text"]}">{esc(label)}</text>\n'
            )
            px += pw + 7

    return svg_wrap(w, h, "".join(parts), "Tech Stack")


def render_stats(t: Dict[str, str], stats: Dict) -> str:
    w, h = 860, 170
    langs: List[Tuple[str, int]] = stats["languages"]
    total_bytes = sum(v for _, v in langs) or 1
    mb_str = f"{total_bytes / (1024 * 1024):.2f} MB"
    top_langs = langs[:6]

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
        f'fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1"/>\n',
        f'  <line x1="376" y1="20" x2="376" y2="{h - 20}" stroke="{t["border"]}" stroke-width="1"/>\n',
    ]

    metrics = [
        ("PUBLIC REPOS", str(stats["public_repos"]), 24, 22),
        ("ACTIVE SINCE", str(stats["created_year"]), 194, 22),
        ("CODEBASE SIZE", mb_str, 24, 92),
        ("PRIMARY FOCUS", "Web & Tools", 194, 92),
    ]
    for label, val, mx, my in metrics:
        parts.append(
            f'  <rect x="{mx}" y="{my}" width="158" height="56" rx="9" '
            f'fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
            f'  <text x="{mx + 14}" y="{my + 20}" font-family=\'{FONT_MONO}\' '
            f'font-size="9.5" font-weight="600" letter-spacing="1" fill="{t["accent"]}">{esc(label)}</text>\n'
            f'  <text x="{mx + 14}" y="{my + 43}" font-family=\'{FONT_SANS}\' '
            f'font-size="17" font-weight="700" fill="{t["text"]}">{esc(val)}</text>\n'
        )

    rx = 404
    bar_w = w - rx - 28
    parts.append(
        f'  <text x="{rx}" y="35" font-family=\'{FONT_MONO}\' font-size="10.5" '
        f'font-weight="600" letter-spacing="1.4" fill="{t["accent"]}">MOST USED LANGUAGES</text>\n'
        f'  <clipPath id="barClip"><rect x="{rx}" y="50" width="{bar_w}" height="10" rx="5"/></clipPath>\n'
        f'  <rect x="{rx}" y="50" width="{bar_w}" height="10" rx="5" fill="{t["bar_bg"]}"/>\n'
        f'  <g clip-path="url(#barClip)">\n'
    )

    bx = float(rx)
    for idx, (lang, count) in enumerate(top_langs):
        seg_w = (count / total_bytes) * bar_w
        if idx == len(top_langs) - 1:
            seg_w = max(0.0, (rx + bar_w) - bx)
        color = LANG_COLORS.get(lang, t["accent"])
        parts.append(f'    <rect x="{bx:.2f}" y="50" width="{seg_w:.2f}" height="10" fill="{color}"/>\n')
        bx += seg_w
    parts.append("  </g>\n")

    for i, (lang, count) in enumerate(top_langs):
        col = i % 2
        row = i // 2
        lx = rx + col * 218
        ly = 86 + row * 28
        pct = (count / total_bytes) * 100
        color = LANG_COLORS.get(lang, t["accent"])
        parts.append(
            f'  <circle cx="{lx + 5}" cy="{ly - 4}" r="4.2" fill="{color}"/>\n'
            f'  <text x="{lx + 16}" y="{ly}" font-family=\'{FONT_SANS}\' font-size="12" '
            f'font-weight="500" fill="{t["text"]}">{esc(lang)}</text>\n'
            f'  <text x="{lx + 190}" y="{ly}" text-anchor="end" font-family=\'{FONT_MONO}\' '
            f'font-size="11" fill="{t["text_sec"]}">{pct:.1f}%</text>\n'
        )

    return svg_wrap(w, h, "".join(parts), "GitHub Overview & Language Breakdown")


def render_footer(t: Dict[str, str]) -> str:
    w, h = 860, 60
    body = (
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
        f'fill="{t["surface"]}" stroke="{t["accent_border"]}" stroke-width="1"/>\n'
        f'  <text x="26" y="27" font-family=\'{FONT_SANS}\' font-size="13.5" '
        f'font-weight="600" fill="{t["text"]}">Let\'s build something useful together.</text>\n'
        f'  <text x="26" y="45" font-family=\'{FONT_SANS}\' font-size="11.5" '
        f'fill="{t["text_muted"]}">Keerthana Devan  ·  B.Tech CSE  ·  College of Engineering Cherthala</text>\n'
        f'  <text x="{w - 26}" y="35" text-anchor="end" font-family=\'{FONT_MONO}\' '
        f'font-size="12" font-weight="600" fill="{t["accent"]}">keerthana-devan.vercel.app ↗</text>\n'
    )
    return svg_wrap(w, h, body, "Footer — Keerthana Devan")


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    stats = fetch_github_stats()

    icons = {
        "globe": '<circle cx="8" cy="8" r="6.5"/><path d="M1.5 8h13M8 1.5c2 2.2 2 10.8 0 13M8 1.5c-2 2.2-2 10.8 0 13"/>',
        "linkedin": '<rect x="1.5" y="1.5" width="13" height="13" rx="2.5"/><path d="M5 7v4.5M5 4.8v.1M8.2 11.5V7M8.2 8.7c0-1.2.9-1.9 1.9-1.9s1.6.7 1.6 1.9v2.8"/>',
        "download": '<path d="M8 2v8M4.5 6.8 8 10.3l3.5-3.5M2.5 13h11"/>',
        "repos": '<path d="M3 2.5h10v11H3zM5.5 5.5h5M5.5 8h5M5.5 10.5h3"/>',
        "exply": '<path d="M7 6 2 12l5 6M17 6l5 6-5 6M14 4l-4 16"/>',
        "unix": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M10.5 7.2 6.5 15.8M13.5 7.2l4 8.6M7.5 18h9"/>',
        "skysense": '<path d="M6.5 18h10.2a3.8 3.8 0 0 0 .4-7.6A5.2 5.2 0 0 0 7 9.1 4 4 0 0 0 6.5 18Z"/>',
    }

    for mode, t in THEMES.items():
        (ASSETS / f"hero-{mode}.svg").write_text(render_hero(t, mode), encoding="utf-8")

        (ASSETS / f"btn-portfolio-{mode}.svg").write_text(
            render_button(t, "Portfolio", icons["globe"], 118, primary=True), encoding="utf-8"
        )
        (ASSETS / f"btn-linkedin-{mode}.svg").write_text(
            render_button(t, "LinkedIn", icons["linkedin"], 114), encoding="utf-8"
        )
        (ASSETS / f"btn-exply-{mode}.svg").write_text(
            render_button(t, "Exply Release", icons["download"], 142), encoding="utf-8"
        )
        (ASSETS / f"btn-repos-{mode}.svg").write_text(
            render_button(t, "Repositories", icons["repos"], 136), encoding="utf-8"
        )

        # Compact quick-link pills under the unified Projects card
        (ASSETS / f"pill-exply-{mode}.svg").write_text(
            render_mini_pill(t, "Exply Download", 136), encoding="utf-8"
        )
        (ASSETS / f"pill-unix-{mode}.svg").write_text(
            render_mini_pill(t, "UniX Live Demo", 134), encoding="utf-8"
        )
        (ASSETS / f"pill-skysense-{mode}.svg").write_text(
            render_mini_pill(t, "SkySense Live", 128), encoding="utf-8"
        )

        # Section headers
        (ASSETS / f"h-projects-{mode}.svg").write_text(
            render_section_header(t, "01", "SELECTED PROJECTS"), encoding="utf-8"
        )
        (ASSETS / f"h-stack-{mode}.svg").write_text(
            render_section_header(t, "02", "TECH STACK"), encoding="utf-8"
        )
        (ASSETS / f"h-overview-{mode}.svg").write_text(
            render_section_header(t, "03", "GITHUB OVERVIEW"), encoding="utf-8"
        )
        (ASSETS / f"h-activity-{mode}.svg").write_text(
            render_section_header(t, "04", "CONTRIBUTION ACTIVITY"), encoding="utf-8"
        )

        # Unified Projects card (3 flush stacked rows)
        (ASSETS / f"project-exply-{mode}.svg").write_text(
            render_project_row(
                t,
                "Exply",
                "VS Code Extension",
                "Helps Python beginners understand code, debug with progressive hints & practise.",
                ["Python", "TypeScript", "VS Code API"],
                t["accent"],
                icons["exply"],
                "top",
            ),
            encoding="utf-8",
        )
        (ASSETS / f"project-unix-{mode}.svg").write_text(
            render_project_row(
                t,
                "UniX",
                "E-Campus Platform · Team of 4",
                "Student hub for tutoring, skill sharing, marketplace, and real-time communication.",
                ["HTML / CSS", "JavaScript", "Firebase"],
                t["accent"],
                icons["unix"],
                "mid",
            ),
            encoding="utf-8",
        )
        (ASSETS / f"project-skysense-{mode}.svg").write_text(
            render_project_row(
                t,
                "SkySense",
                "Weather & AQI Dashboard",
                "Responsive real-time weather, 5-day forecasts, activity scoring & dynamic themes.",
                ["JavaScript", "REST API", "Responsive UI"],
                t["accent"],
                icons["skysense"],
                "bottom",
            ),
            encoding="utf-8",
        )

        (ASSETS / f"stack-{mode}.svg").write_text(render_stack(t), encoding="utf-8")
        (ASSETS / f"stats-{mode}.svg").write_text(render_stats(t, stats), encoding="utf-8")
        (ASSETS / f"footer-{mode}.svg").write_text(render_footer(t), encoding="utf-8")

    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG assets in {ASSETS}")


if __name__ == "__main__":
    main()
