"""Generate theme-matched Light & Dark SVGs for Keerthana205's GitHub profile.

Uses live GitHub API data when available (falls back cleanly to snapshot data
so offline runs and CI rate-limit spikes never produce broken assets).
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
        "bg": "#0d1117",
        "surface": "#161b22",
        "surface2": "#1c2128",
        "border": "#30363d",
        "border_strong": "#3d444d",
        "text": "#e6edf3",
        "text_sec": "#8b949e",
        "text_muted": "#6e7681",
        "accent": "#58a6ff",
        "accent_soft": "rgba(88, 166, 255, 0.12)",
        "accent_border": "rgba(88, 166, 255, 0.35)",
        "accent2": "#a371f7",
        "green": "#3fb950",
        "green_soft": "rgba(63, 185, 80, 0.12)",
        "green_border": "rgba(63, 185, 80, 0.32)",
        "pill_bg": "#21262d",
        "pill_border": "#363b42",
        "grid_dot": "#30363d",
        "glow_a": "#1f6feb",
        "glow_b": "#8957e5",
        "bar_bg": "#21262d",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f6f8fa",
        "surface2": "#eaeef2",
        "border": "#d0d7de",
        "border_strong": "#afb8c1",
        "text": "#1f2328",
        "text_sec": "#59636e",
        "text_muted": "#818b98",
        "accent": "#0969da",
        "accent_soft": "rgba(9, 105, 218, 0.08)",
        "accent_border": "rgba(9, 105, 218, 0.28)",
        "accent2": "#8250df",
        "green": "#1a7f37",
        "green_soft": "rgba(26, 127, 55, 0.09)",
        "green_border": "rgba(26, 127, 55, 0.28)",
        "pill_bg": "#f6f8fa",
        "pill_border": "#d0d7de",
        "grid_dot": "#d0d7de",
        "glow_a": "#0969da",
        "glow_b": "#8250df",
        "bar_bg": "#eaeef2",
    },
}

LANG_COLORS: Dict[str, str] = {
    "Python": "#3572A5",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "HTML": "#e34c26",
    "CSS": "#663399",
    "Java": "#b07219",
    "C": "#555555",
    "SQL": "#e38c00",
    "PLpgSQL": "#336790",
    "Firebase": "#ffca28",
    "MySQL": "#00758f",
    "Git": "#f05032",
    "GitHub": "#8b949e",
    "VS Code": "#007acc",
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
    w, h = 860, 240
    glow_opacity = "0.14" if mode == "dark" else "0.07"
    glow_b_opacity = "0.10" if mode == "dark" else "0.05"
    body = f"""  <defs>
    <radialGradient id="glowA" cx="84%" cy="22%" r="45%">
      <stop offset="0%" stop-color="{t['glow_a']}" stop-opacity="{glow_opacity}"/>
      <stop offset="100%" stop-color="{t['glow_a']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowB" cx="72%" cy="88%" r="40%">
      <stop offset="0%" stop-color="{t['glow_b']}" stop-opacity="{glow_b_opacity}"/>
      <stop offset="100%" stop-color="{t['glow_b']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['grid_dot']}" opacity="0.5"/>
    </pattern>
    <linearGradient id="accentLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="60%" stop-color="{t['accent2']}"/>
      <stop offset="100%" stop-color="{t['accent2']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="cardClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="{w}" height="{h}" fill="{t['surface']}"/>
    <rect x="460" y="0" width="400" height="{h}" fill="url(#dotGrid)" opacity="0.65"/>
    <rect width="{w}" height="{h}" fill="url(#glowA)"/>
    <rect width="{w}" height="{h}" fill="url(#glowB)"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#accentLine)" opacity="0.85"/>

    <!-- Left Content -->
    <text x="42" y="54" font-family='{FONT_MONO}' font-size="11.5" font-weight="500" letter-spacing="1.4" fill="{t['text_muted']}">KEERTHANA205  ·  KERALA, INDIA</text>

    <text x="42" y="102" font-family='{FONT_SANS}' font-size="38" font-weight="700" letter-spacing="-0.8" fill="{t['text']}">Keerthana Devan</text>

    <text x="42" y="136" font-family='{FONT_SANS}' font-size="15" font-weight="400" fill="{t['text_sec']}">Final-year B.Tech CSE student at College of Engineering Cherthala.</text>
    <text x="42" y="159" font-family='{FONT_SANS}' font-size="15" font-weight="400" fill="{t['text_sec']}">I build practical developer tools and thoughtful web applications.</text>

    <!-- Status Pill -->
    <rect x="42" y="182" width="356" height="30" rx="15" fill="{t['green_soft']}" stroke="{t['green_border']}" stroke-width="1"/>
    <circle cx="58" cy="197" r="4" fill="{t['green']}"/>
    <circle cx="58" cy="197" r="7" fill="{t['green']}" opacity="0.22"/>
    <text x="72" y="201" font-family='{FONT_SANS}' font-size="12" font-weight="500" fill="{t['green']}">Open to SWE internships &amp; entry-level roles</text>

    <!-- Right Editorial Mini Code Card -->
    <g transform="translate(548, 46)">
      <rect width="270" height="148" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
      <line x1="0" y1="30" x2="270" y2="30" stroke="{t['border']}" stroke-width="1"/>
      <circle cx="16" cy="15" r="3.5" fill="{t['text_muted']}" opacity="0.55"/>
      <circle cx="28" cy="15" r="3.5" fill="{t['text_muted']}" opacity="0.55"/>
      <circle cx="40" cy="15" r="3.5" fill="{t['text_muted']}" opacity="0.55"/>
      <text x="58" y="19" font-family='{FONT_MONO}' font-size="10.5" fill="{t['text_muted']}">profile.ts</text>

      <text x="18" y="56" font-family='{FONT_MONO}' font-size="11.5" fill="{t['accent2']}">const</text>
      <text x="58" y="56" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text']}">dev = {{</text>

      <text x="30" y="78" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_sec']}">focus:</text>
      <text x="80" y="78" font-family='{FONT_MONO}' font-size="11.5" fill="{t['accent']}">"Web &amp; DevTools"</text>
      <text x="193" y="78" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_muted']}">,</text>

      <text x="30" y="99" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_sec']}">stack:</text>
      <text x="80" y="99" font-family='{FONT_MONO}' font-size="11.5" fill="{t['accent']}">"Python, JS, SQL"</text>
      <text x="200" y="99" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_muted']}">,</text>

      <text x="30" y="120" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text_sec']}">shipped:</text>
      <text x="94" y="120" font-family='{FONT_MONO}' font-size="11.5" fill="{t['green']}">["Exply", "UniX"]</text>

      <text x="18" y="138" font-family='{FONT_MONO}' font-size="11.5" fill="{t['text']}">}};</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" stroke="{t['border']}" stroke-width="1"/>
"""
    return svg_wrap(w, h, body, "Keerthana Devan — Final-year B.Tech CSE student")


def render_button(
    t: Dict[str, str], label: str, icon_svg: str, width: int, primary: bool = False
) -> str:
    h = 38
    fill = t["accent_soft"] if primary else t["surface"]
    stroke = t["accent_border"] if primary else t["border"]
    text_color = t["accent"] if primary else t["text"]
    body = (
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{h - 1}" rx="10" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1"/>\n'
        f'  <g transform="translate(15, 11)" stroke="{text_color}" stroke-width="1.5" '
        f'stroke-linecap="round" stroke-linejoin="round" fill="none">\n'
        f"    {icon_svg}\n"
        f"  </g>\n"
        f'  <text x="38" y="23.5" font-family=\'{FONT_SANS}\' font-size="12.5" '
        f'font-weight="600" fill="{text_color}">{esc(label)}</text>\n'
    )
    return svg_wrap(width, h, body, label)


def render_mini_pill(t: Dict[str, str], label: str, width: int) -> str:
    h = 26
    body = (
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{h - 1}" rx="7" '
        f'fill="{t["pill_bg"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
        f'  <text x="{width / 2:.1f}" y="17" text-anchor="middle" '
        f'font-family=\'{FONT_MONO}\' font-size="11" font-weight="500" '
        f'fill="{t["text_sec"]}">{esc(label)} ↗</text>\n'
    )
    return svg_wrap(width, h, body, label)


def render_section_header(t: Dict[str, str], index: str, title: str) -> str:
    w, h = 860, 40
    # Compute rule start cleanly after title text
    text_est = 70 + len(title) * 8.2
    rule_x = min(int(text_est), 320)
    body = (
        f'  <defs>\n'
        f'    <linearGradient id="ruleFade" x1="0" y1="0" x2="1" y2="0">\n'
        f'      <stop offset="0%" stop-color="{t["border_strong"]}"/>\n'
        f'      <stop offset="100%" stop-color="{t["border"]}" stop-opacity="0.15"/>\n'
        f'    </linearGradient>\n'
        f'  </defs>\n'
        f'  <text x="4" y="25" font-family=\'{FONT_MONO}\' font-size="11.5" font-weight="600" '
        f'letter-spacing="1.2" fill="{t["accent"]}">{esc(index)}</text>\n'
        f'  <text x="30" y="25" font-family=\'{FONT_MONO}\' font-size="11.5" font-weight="600" '
        f'letter-spacing="1.8" fill="{t["text_sec"]}">/  {esc(title)}</text>\n'
        f'  <line x1="{rule_x}" y1="21" x2="{w - 2}" y2="21" stroke="url(#ruleFade)" stroke-width="1"/>\n'
    )
    return svg_wrap(w, h, body, f"{index} / {title}")


def render_project_card_left(
    t: Dict[str, str],
    name: str,
    category: str,
    description: str,
    tags: List[str],
    icon_color: str,
    icon_svg: str,
) -> str:
    """Left 78% of the project card (links to GitHub repository)."""
    w, h = 670, 126
    r = 12
    tag_x = 96
    tag_elements = []
    for tag in tags:
        tw = int(len(tag) * 6.9 + 20)
        tag_elements.append(
            f'  <rect x="{tag_x}" y="82" width="{tw}" height="22" rx="6" '
            f'fill="{t["pill_bg"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
            f'  <text x="{tag_x + tw / 2:.1f}" y="97" text-anchor="middle" '
            f'font-family=\'{FONT_MONO}\' font-size="10.5" fill="{t["text_sec"]}">{esc(tag)}</text>\n'
        )
        tag_x += tw + 8

    # Rounded left corners, flush square right edge
    fill_path = f"M {r},0 H {w} V {h} H {r} Q 0,{h} 0,{h - r} V {r} Q 0,0 {r},0 Z"
    border_path = f"M {w},0.5 H {r} Q 0.5,0.5 0.5,{r} V {h - r} Q 0.5,{h - 0.5} {r},{h - 0.5} H {w}"

    body = (
        f'  <path d="{fill_path}" fill="{t["surface"]}"/>\n'
        f'  <path d="{border_path}" stroke="{t["border"]}" stroke-width="1" fill="none"/>\n'
        # Left Icon Tile
        f'  <rect x="26" y="34" width="48" height="48" rx="12" '
        f'fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
        f'  <g transform="translate(38, 46)" stroke="{icon_color}" stroke-width="1.7" '
        f'stroke-linecap="round" stroke-linejoin="round" fill="none">\n'
        f"    {icon_svg}\n"
        f"  </g>\n"
        # Title + Category
        f'  <text x="96" y="42" font-family=\'{FONT_SANS}\' font-size="18.5" '
        f'font-weight="700" letter-spacing="-0.2" fill="{t["text"]}">{esc(name)}</text>\n'
        f'  <text x="{96 + len(name) * 11.4 + 14:.1f}" y="41" font-family=\'{FONT_MONO}\' '
        f'font-size="11" fill="{t["text_muted"]}">·  {esc(category)}</text>\n'
        # Description
        f'  <text x="96" y="67" font-family=\'{FONT_SANS}\' font-size="13.5" '
        f'fill="{t["text_sec"]}">{esc(description)}</text>\n'
        # Tags
        + "".join(tag_elements)
        # Subtle Repo hint on right edge of left slice
        + f'  <text x="{w - 20}" y="97" text-anchor="end" font-family=\'{FONT_MONO}\' '
        f'font-size="10.5" fill="{t["accent"]}">Source Code ↗</text>\n'
    )
    return svg_wrap(w, h, body, f"{name} — {description} (View Repository)")


def render_project_card_right(
    t: Dict[str, str],
    name: str,
    action_label: str,
) -> str:
    """Right 22% of the project card (links directly to Live Preview or Download)."""
    w, h = 190, 126
    r = 12
    # Flush square left edge, rounded right corners
    fill_path = f"M 0,0 H {w - r} Q {w},0 {w},{r} V {h - r} Q {w},{h} {w - r},{h} H 0 Z"
    border_path = f"M 0,0.5 H {w - r} Q {w - 0.5},0.5 {w - 0.5},{r} V {h - r} Q {w - 0.5},{h - 0.5} {w - r},{h - 0.5} H 0"

    btn_w = 144
    btn_x = (w - btn_w) / 2
    body = (
        f'  <path d="{fill_path}" fill="{t["surface"]}"/>\n'
        f'  <path d="{border_path}" stroke="{t["border"]}" stroke-width="1" fill="none"/>\n'
        # Subtle internal divider inside the card
        f'  <line x1="0.5" y1="22" x2="0.5" y2="{h - 22}" stroke="{t["border"]}" stroke-width="1"/>\n'
        # Crisp clickable button INSIDE the card
        f'  <rect x="{btn_x:.1f}" y="46" width="{btn_w}" height="34" rx="9" '
        f'fill="{t["bg"]}" stroke="{t["border_strong"]}" stroke-width="1"/>\n'
        f'  <text x="{w / 2:.1f}" y="67" text-anchor="middle" '
        f'font-family=\'{FONT_SANS}\' font-size="12" font-weight="600" '
        f'fill="{t["text"]}">{esc(action_label)} ↗</text>\n'
    )
    return svg_wrap(w, h, body, f"{name} — {action_label}")


def render_stack(t: Dict[str, str]) -> str:
    w, h = 860, 206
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
            [("Firebase", "#ffca28"), ("MySQL", "#00758f"), ("Git", "#f05032"), ("GitHub", t["text_sec"]), ("VS Code", "#007acc")],
        ),
    ]

    col_w = w / 3
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
        f'fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>\n',
        f'  <line x1="{col_w:.1f}" y1="22" x2="{col_w:.1f}" y2="{h - 22}" stroke="{t["border"]}" stroke-width="1"/>\n',
        f'  <line x1="{col_w * 2:.1f}" y1="22" x2="{col_w * 2:.1f}" y2="{h - 22}" stroke="{t["border"]}" stroke-width="1"/>\n',
    ]

    for i, (heading, items) in enumerate(columns):
        x0 = i * col_w + 26
        parts.append(
            f'  <text x="{x0:.1f}" y="42" font-family=\'{FONT_MONO}\' font-size="11" '
            f'font-weight="600" letter-spacing="1.4" fill="{t["text_muted"]}">{esc(heading)}</text>\n'
        )
        # Render wrapped clean pills in 2 columns per section
        px, py = x0, 62
        max_x = (i + 1) * col_w - 22
        for label, dot in items:
            pw = int(len(label) * 6.9 + 34)
            if px + pw > max_x and px != x0:
                px = x0
                py += 38
            parts.append(
                f'  <rect x="{px:.1f}" y="{py}" width="{pw}" height="30" rx="8" '
                f'fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
                f'  <circle cx="{px + 13:.1f}" cy="{py + 15}" r="3.8" fill="{dot}"/>\n'
                f'  <text x="{px + 24:.1f}" y="{py + 19.5}" font-family=\'{FONT_SANS}\' '
                f'font-size="12" font-weight="500" fill="{t["text"]}">{esc(label)}</text>\n'
            )
            px += pw + 8

    return svg_wrap(w, h, "".join(parts), "Tech Stack: Python, Java, C, JavaScript, SQL, HTML5, CSS3, TypeScript, Firebase, MySQL, Git")


def render_stats(t: Dict[str, str], stats: Dict) -> str:
    w, h = 860, 198
    langs: List[Tuple[str, int]] = stats["languages"]
    total_bytes = sum(v for _, v in langs) or 1
    mb_str = f"{total_bytes / (1024 * 1024):.2f} MB"
    top_langs = langs[:6]

    parts = [
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
        f'fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>\n',
        f'  <line x1="382" y1="24" x2="382" y2="{h - 24}" stroke="{t["border"]}" stroke-width="1"/>\n',
    ]

    # Left 2x2 Key Metrics
    metrics = [
        ("PUBLIC REPOS", str(stats["public_repos"]), 28, 28),
        ("ACTIVE SINCE", str(stats["created_year"]), 198, 28),
        ("CODEBASE SIZE", mb_str, 28, 108),
        ("PRIMARY FOCUS", "Web & Tools", 198, 108),
    ]
    for label, val, mx, my in metrics:
        parts.append(
            f'  <rect x="{mx}" y="{my}" width="156" height="62" rx="9" '
            f'fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
            f'  <text x="{mx + 14}" y="{my + 22}" font-family=\'{FONT_MONO}\' '
            f'font-size="9.5" font-weight="600" letter-spacing="1" fill="{t["text_muted"]}">{esc(label)}</text>\n'
            f'  <text x="{mx + 14}" y="{my + 47}" font-family=\'{FONT_SANS}\' '
            f'font-size="18" font-weight="700" fill="{t["text"]}">{esc(val)}</text>\n'
        )

    # Right Language Breakdown
    rx = 412
    bar_w = w - rx - 30
    parts.append(
        f'  <text x="{rx}" y="42" font-family=\'{FONT_MONO}\' font-size="11" '
        f'font-weight="600" letter-spacing="1.4" fill="{t["text_muted"]}">MOST USED LANGUAGES</text>\n'
        f'  <clipPath id="barClip"><rect x="{rx}" y="58" width="{bar_w}" height="10" rx="5"/></clipPath>\n'
        f'  <rect x="{rx}" y="58" width="{bar_w}" height="10" rx="5" fill="{t["bar_bg"]}"/>\n'
        f'  <g clip-path="url(#barClip)">\n'
    )

    bx = float(rx)
    for idx, (lang, count) in enumerate(top_langs):
        seg_w = (count / total_bytes) * bar_w
        if idx == len(top_langs) - 1:
            seg_w = max(0.0, (rx + bar_w) - bx)
        color = LANG_COLORS.get(lang, t["accent"])
        parts.append(
            f'    <rect x="{bx:.2f}" y="58" width="{seg_w:.2f}" height="10" fill="{color}"/>\n'
        )
        bx += seg_w
    parts.append("  </g>\n")

    # 2-column Legend
    for i, (lang, count) in enumerate(top_langs):
        col = i % 2
        row = i // 2
        lx = rx + col * 214
        ly = 98 + row * 30
        pct = (count / total_bytes) * 100
        color = LANG_COLORS.get(lang, t["accent"])
        parts.append(
            f'  <circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}"/>\n'
            f'  <text x="{lx + 18}" y="{ly}" font-family=\'{FONT_SANS}\' font-size="12.5" '
            f'font-weight="500" fill="{t["text"]}">{esc(lang)}</text>\n'
            f'  <text x="{lx + 188}" y="{ly}" text-anchor="end" font-family=\'{FONT_MONO}\' '
            f'font-size="11.5" fill="{t["text_sec"]}">{pct:.1f}%</text>\n'
        )

    return svg_wrap(w, h, "".join(parts), "GitHub Overview & Language Breakdown")


def render_highlights(t: Dict[str, str]) -> str:
    w, h = 860, 128
    items = [
        ("EDUCATION", "B.Tech CSE · Final Year", "College of Engineering Cherthala", "Kerala, India", 28),
        ("WHAT I BUILD", "Web Apps & DevTools", "Shipped Exply (VS Code ext.) &", "UniX (team of 4 campus hub)", 306),
        ("AVAILABILITY", "Open to Opportunities", "SWE Internship or Entry-Level", "Software Developer roles", 584),
    ]
    parts = [
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
        f'fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
    ]
    for label, heading, line1, line2, ix in items:
        parts.append(
            f'  <rect x="{ix}" y="22" width="248" height="84" rx="9" '
            f'fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
            f'  <text x="{ix + 14}" y="42" font-family=\'{FONT_MONO}\' font-size="9.5" '
            f'font-weight="600" letter-spacing="1" fill="{t["text_muted"]}">{esc(label)}</text>\n'
            f'  <text x="{ix + 14}" y="62" font-family=\'{FONT_SANS}\' font-size="13.5" '
            f'font-weight="700" fill="{t["text"]}">{esc(heading)}</text>\n'
            f'  <text x="{ix + 14}" y="80" font-family=\'{FONT_SANS}\' font-size="11.5" '
            f'fill="{t["text_sec"]}">{esc(line1)}</text>\n'
            f'  <text x="{ix + 14}" y="95" font-family=\'{FONT_SANS}\' font-size="11.5" '
            f'fill="{t["text_sec"]}">{esc(line2)}</text>\n'
        )
    return svg_wrap(w, h, "".join(parts), "Education & Highlights")


def render_footer(t: Dict[str, str]) -> str:
    w, h = 860, 74
    body = (
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
        f'fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>\n'
        f'  <text x="28" y="33" font-family=\'{FONT_SANS}\' font-size="14" '
        f'font-weight="600" fill="{t["text"]}">Let\'s build something useful together.</text>\n'
        f'  <text x="28" y="53" font-family=\'{FONT_SANS}\' font-size="12" '
        f'fill="{t["text_muted"]}">Keerthana Devan  ·  B.Tech CSE  ·  College of Engineering Cherthala</text>\n'
        f'  <text x="{w - 28}" y="42" text-anchor="end" font-family=\'{FONT_MONO}\' '
        f'font-size="12" fill="{t["accent"]}">keerthana-devan.vercel.app ↗</text>\n'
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

        # Quick action buttons
        (ASSETS / f"btn-portfolio-{mode}.svg").write_text(
            render_button(t, "Portfolio", icons["globe"], 124, primary=True), encoding="utf-8"
        )
        (ASSETS / f"btn-linkedin-{mode}.svg").write_text(
            render_button(t, "LinkedIn", icons["linkedin"], 118), encoding="utf-8"
        )
        (ASSETS / f"btn-exply-{mode}.svg").write_text(
            render_button(t, "Exply Release", icons["download"], 148), encoding="utf-8"
        )
        (ASSETS / f"btn-repos-{mode}.svg").write_text(
            render_button(t, "Repositories", icons["repos"], 140), encoding="utf-8"
        )

        # Mini project secondary pills
        (ASSETS / f"pill-download-{mode}.svg").write_text(
            render_mini_pill(t, "Download Latest", 136), encoding="utf-8"
        )
        (ASSETS / f"pill-live-{mode}.svg").write_text(
            render_mini_pill(t, "Live Preview", 118), encoding="utf-8"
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
        (ASSETS / f"h-highlights-{mode}.svg").write_text(
            render_section_header(t, "04", "EDUCATION & HIGHLIGHTS"), encoding="utf-8"
        )

        # Project cards (flush left repo slice + right live/download button slice)
        (ASSETS / f"project-exply-main-{mode}.svg").write_text(
            render_project_card_left(
                t,
                "Exply",
                "VS Code Extension",
                "Helps Python beginners understand code, debug & practise.",
                ["Python", "TypeScript", "VS Code API"],
                t["accent"],
                icons["exply"],
            ),
            encoding="utf-8",
        )
        (ASSETS / f"project-exply-action-{mode}.svg").write_text(
            render_project_card_right(t, "Exply", "Download Latest"),
            encoding="utf-8",
        )
        (ASSETS / f"project-unix-main-{mode}.svg").write_text(
            render_project_card_left(
                t,
                "UniX",
                "E-Campus Platform · Team of 4",
                "Student hub for tutoring, skill sharing & marketplace.",
                ["HTML / CSS", "JavaScript", "Firebase"],
                t["accent2"],
                icons["unix"],
            ),
            encoding="utf-8",
        )
        (ASSETS / f"project-unix-action-{mode}.svg").write_text(
            render_project_card_right(t, "UniX", "Live Preview"),
            encoding="utf-8",
        )
        (ASSETS / f"project-skysense-main-{mode}.svg").write_text(
            render_project_card_left(
                t,
                "SkySense",
                "Weather & AQI Dashboard",
                "Real-time weather, 5-day forecasts & dynamic themes.",
                ["JavaScript", "REST API", "Responsive UI"],
                t["green"],
                icons["skysense"],
            ),
            encoding="utf-8",
        )
        (ASSETS / f"project-skysense-action-{mode}.svg").write_text(
            render_project_card_right(t, "SkySense", "Live Preview"),
            encoding="utf-8",
        )

        # Stack, Stats, Footer
        (ASSETS / f"stack-{mode}.svg").write_text(render_stack(t), encoding="utf-8")
        (ASSETS / f"stats-{mode}.svg").write_text(render_stats(t, stats), encoding="utf-8")
        (ASSETS / f"highlights-{mode}.svg").write_text(render_highlights(t), encoding="utf-8")
        (ASSETS / f"footer-{mode}.svg").write_text(render_footer(t), encoding="utf-8")

    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG assets in {ASSETS}")


if __name__ == "__main__":
    main()
