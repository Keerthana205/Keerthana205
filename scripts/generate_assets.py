"""Generate simplified portfolio-themed Light & Dark SVGs for Keerthana205's GitHub profile.

Palette:
  Dark:  #0d0d0d (bg), #18181a (surface), #f4f2ec (text), #8faac8 (accent), #9a9a9e (muted)
  Light: #f4f2ec (bg), #ffffff (surface), #0d0d0d (text), #4f6d8c (accent), #5a5a5e (muted)

Features:
  - Embedded Space Grotesk variable WOFF2 font (400-700 Latin)
  - Banner four-point stars + swoosh inspired by Portfolio public/intro/star.png & swoosh.png
  - Slow CSS twinkle on banner stars only (disabled for prefers-reduced-motion)
  - Featured full-width Exply card with #8faac8 border and large four-point star
  - Side-by-side 49% UniX & SkySense cards with thin blue top line and corner star
  - Minimal transparent SVG text links (Code, Download, Live) aligned beneath each card
  - Pure typography and vector decor — zero screenshots, preview images, or coloured icons
"""

from __future__ import annotations

import base64
import html
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONT_PATH = ROOT / "scripts" / "fonts" / "SpaceGrotesk-Latin.woff2"

FONT_SANS = (
    '"Space Grotesk", ui-sans-serif, -apple-system, BlinkMacSystemFont, '
    '"Segoe UI", Helvetica, Arial, sans-serif'
)
FONT_MONO = (
    'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, '
    '"Liberation Mono", monospace'
)

THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "bg": "#0d0d0d",
        "surface": "#18181a",
        "border": "#2a2a2e",
        "border_strong": "#3a3a40",
        "text": "#f4f2ec",
        "text_sec": "#9a9a9e",
        "text_muted": "#727276",
        "accent": "#8faac8",
        "accent_soft": "rgba(143, 170, 200, 0.12)",
        "accent_border": "rgba(143, 170, 200, 0.34)",
        "pill_bg": "#1f1f22",
        "grid_dot": "#2f2f34",
        "glow": "#8faac8",
        "card_highlight_border": "#8faac8",
    },
    "light": {
        "bg": "#f4f2ec",
        "surface": "#ffffff",
        "border": "#e0ddd5",
        "border_strong": "#cbc6bc",
        "text": "#0d0d0d",
        "text_sec": "#5a5a5e",
        "text_muted": "#7d7d82",
        "accent": "#4f6d8c",
        "accent_soft": "rgba(79, 109, 140, 0.10)",
        "accent_border": "rgba(79, 109, 140, 0.30)",
        "pill_bg": "#f4f2ec",
        "grid_dot": "#d5d1c7",
        "glow": "#8faac8",
        "card_highlight_border": "#8faac8",
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def build_font_style() -> str:
    if not FONT_PATH.exists():
        return ""
    b64 = base64.b64encode(FONT_PATH.read_bytes()).decode("ascii")
    return (
        "  <style>\n"
        "    @font-face {\n"
        '      font-family: "Space Grotesk";\n'
        "      font-style: normal;\n"
        "      font-weight: 400 700;\n"
        "      font-display: block;\n"
        f"      src: url(data:font/woff2;base64,{b64}) format('woff2');\n"
        "    }\n"
        "  </style>\n"
    )


FONT_STYLE_BLOCK = build_font_style()


def svg_wrap(
    width: int,
    height: int,
    body: str,
    title: str,
    include_font: bool = True,
    viewbox: str | None = None,
) -> str:
    font_block = FONT_STYLE_BLOCK if include_font else ""
    vb = viewbox if viewbox else f"0 0 {width} {height}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="{vb}" fill="none" role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"{font_block}"
        f"{body}"
        f"</svg>\n"
    )


def four_point_star(
    cx: float, cy: float, r: float, fill: str, extra_attrs: str = ""
) -> str:
    """Organic softly-rounded four-point star matching Portfolio public/intro/star.png."""
    t = r * 0.27
    p = (
        f"M {cx:.2f},{cy - r:.2f} "
        f"Q {cx + r * 0.11:.2f},{cy - t * 1.15:.2f} {cx + r:.2f},{cy:.2f} "
        f"Q {cx + r * 0.11:.2f},{cy + t * 1.15:.2f} {cx:.2f},{cy + r:.2f} "
        f"Q {cx - r * 0.11:.2f},{cy + t * 1.15:.2f} {cx - r:.2f},{cy:.2f} "
        f"Q {cx - r * 0.11:.2f},{cy - t * 1.15:.2f} {cx:.2f},{cy - r:.2f} Z"
    )
    attrs = f" {extra_attrs}" if extra_attrs else ""
    return f'<path d="{p}" fill="{fill}"{attrs}/>'


def render_hero(t: Dict[str, str], mode: str) -> str:
    w, h = 860, 224
    glow_op = "0.15" if mode == "dark" else "0.18"
    twinkle_css = """  <style>
    .star-twinkle {
      transform-box: fill-box;
      transform-origin: center;
      animation: starTwinkle var(--dur, 5.2s) ease-in-out var(--delay, 0s) infinite;
    }
    @keyframes starTwinkle {
      0%, 100% { opacity: var(--op-hi, 1); transform: scale(1); }
      50% { opacity: var(--op-lo, 0.48); transform: scale(0.88); }
    }
    @media (prefers-reduced-motion: reduce) {
      .star-twinkle { animation: none !important; opacity: var(--op-hi, 1); }
    }
  </style>
"""
    swoosh_path = (
        "M 40,104 "
        "C 92,113 218,108 338,94 "
        "C 356,92 365,94 358,97 "
        "C 242,116 106,120 44,109 "
        "C 36,107 35,103 40,104 Z"
    )
    stars = (
        four_point_star(
            776, 86, 26, t["accent"],
            'class="star-twinkle" style="--dur:5.4s;--delay:0s;--op-hi:0.95;--op-lo:0.52"'
        )
        + "\n    "
        + four_point_star(
            728, 128, 11.5, t["text"] if mode == "dark" else t["accent"],
            'class="star-twinkle" style="--dur:4.4s;--delay:1.2s;--op-hi:0.78;--op-lo:0.32"'
        )
        + "\n    "
        + four_point_star(
            814, 134, 8.5, t["accent"],
            'class="star-twinkle" style="--dur:6.2s;--delay:2.1s;--op-hi:0.85;--op-lo:0.30"'
        )
    )

    body = f"""{twinkle_css}  <defs>
    <radialGradient id="ambientGlow" cx="89%" cy="42%" r="42%">
      <stop offset="0%" stop-color="{t['glow']}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{t['glow']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dotGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['grid_dot']}" opacity="0.6"/>
    </pattern>
    <linearGradient id="topLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="65%" stop-color="{t['accent']}" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="swooshGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.92"/>
      <stop offset="70%" stop-color="{t['accent']}" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="{t['text']}" stop-opacity="0.5"/>
    </linearGradient>
    <clipPath id="cardClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="{w}" height="{h}" fill="{t['surface']}"/>
    <rect x="640" y="0" width="220" height="{h}" fill="url(#dotGrid)" opacity="0.65"/>
    <rect width="{w}" height="{h}" fill="url(#ambientGlow)"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topLine)"/>

    {stars}

    <text x="40" y="44" font-family='{FONT_MONO}' font-size="11" font-weight="500" letter-spacing="1.5" fill="{t['text_muted']}">KEERTHANA205  ·  KERALA, INDIA</text>
    <text x="40" y="88" font-family='{FONT_SANS}' font-size="40" font-weight="700" letter-spacing="-1" fill="{t['text']}">Keerthana Devan</text>
    <path d="{swoosh_path}" fill="url(#swooshGrad)"/>

    <text x="40" y="138" font-family='{FONT_SANS}' font-size="14.5" font-weight="400" fill="{t['text_sec']}">Final-year B.Tech CSE student at College of Engineering Cherthala — building</text>
    <text x="40" y="157" font-family='{FONT_SANS}' font-size="14.5" font-weight="400" fill="{t['text_sec']}">developer tools and thoughtful web applications.</text>

    <rect x="40" y="176" width="320" height="27" rx="13.5" fill="{t['accent_soft']}" stroke="{t['accent_border']}" stroke-width="1"/>
    <circle cx="55" cy="189.5" r="3.4" fill="{t['accent']}"/>
    <circle cx="55" cy="189.5" r="6.2" fill="{t['accent']}" opacity="0.22"/>
    <text x="68" y="193.5" font-family='{FONT_SANS}' font-size="11.5" font-weight="500" fill="{t['accent']}">Open to SWE internships &amp; entry-level roles</text>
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
        f'  <text x="38" y="23.5" font-family=\'{FONT_SANS}\' font-size="13" '
        f'font-weight="600" fill="{text_color}">{esc(label)}</text>\n'
    )
    return svg_wrap(width, h, body, label)


def render_section_header(t: Dict[str, str], title: str) -> str:
    w, h = 860, 34
    text_x = 24
    rule_x = int(text_x + len(title) * 8.6 + 18)
    rule_w = w - 2 - rule_x
    star = four_point_star(10, 18, 6.2, t["accent"])
    body = (
        f'  <defs>\n'
        f'    <linearGradient id="ruleFade" gradientUnits="userSpaceOnUse" x1="{rule_x}" y1="0" x2="{w - 2}" y2="0">\n'
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.82"/>\n'
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0.10"/>\n'
        f'    </linearGradient>\n'
        f'  </defs>\n'
        f'  {star}\n'
        f'  <text x="{text_x}" y="22" font-family=\'{FONT_MONO}\' font-size="11.5" font-weight="600" '
        f'letter-spacing="1.8" fill="{t["text"]}">{esc(title)}</text>\n'
        f'  <rect x="{rule_x}" y="17.4" width="{rule_w}" height="1.2" rx="0.6" fill="url(#ruleFade)"/>\n'
    )
    return svg_wrap(w, h, body, title)


def render_exply_card_body(t: Dict[str, str]) -> tuple[int, int, str]:
    """Full-width Exply card with Code ↗ and Download ↗ drawn inside the bottom."""
    w, h = 860, 218
    tx = 36
    tags = ["TypeScript", "React", "FastAPI"]
    tag_x = tx
    tag_els = []
    for tag in tags:
        tw = int(len(tag) * 7.6 + 24)
        tag_els.append(
            f'  <rect x="{tag_x}" y="128" width="{tw}" height="28" rx="7" '
            f'fill="{t["pill_bg"]}" stroke="{t["border_strong"]}" stroke-width="1"/>\n'
            f'  <text x="{tag_x + tw / 2:.1f}" y="146.5" text-anchor="middle" '
            f'font-family=\'{FONT_MONO}\' font-size="11" fill="{t["text_sec"]}">{esc(tag)}</text>\n'
        )
        tag_x += tw + 9

    features = [
        "Step-by-step explanations",
        "Progressive debugging hints",
        "Guided concept practice",
    ]
    fx = 548
    feat_els = [
        f'  <text x="{fx}" y="44" font-family=\'{FONT_MONO}\' font-size="10.5" font-weight="600" '
        f'letter-spacing="1.4" fill="{t["text_muted"]}">KEY FEATURES</text>\n'
    ]
    for i, feat in enumerate(features):
        fy = 74 + i * 33
        feat_els.append(
            f'  {four_point_star(fx + 6, fy - 4.5, 5.2, t["accent"])}\n'
            f'  <text x="{fx + 20}" y="{fy}" font-family=\'{FONT_SANS}\' font-size="15.5" '
            f'font-weight="500" fill="{t["text"]}">{esc(feat)}</text>\n'
        )

    body = (
        f'  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="14" '
        f'fill="{t["surface"]}" stroke="{t["card_highlight_border"]}" stroke-width="1.5"/>\n'
        # Left content
        f'  <text x="{tx}" y="42" font-family=\'{FONT_MONO}\' font-size="11" font-weight="600" '
        f'letter-spacing="1.4" fill="{t["accent"]}">FEATURED  ·  VS CODE EXTENSION</text>\n'
        f'  <text x="{tx}" y="82" font-family=\'{FONT_SANS}\' font-size="36" font-weight="700" '
        f'letter-spacing="-0.8" fill="{t["text"]}">Exply</text>\n'
        f'  <text x="{tx}" y="112" font-family=\'{FONT_SANS}\' font-size="15.5" font-weight="400" '
        f'fill="{t["text_sec"]}">Helps Python beginners understand code, debug &amp; practise.</text>\n'
        + "".join(tag_els)
        # Hairline divider between left info & right features
        + f'  <line x1="518" y1="24" x2="518" y2="162" stroke="{t["border"]}" stroke-width="1"/>\n'
        + "".join(feat_els)
        # Bottom footer strip inside card with Code ↗ (left half) and Download ↗ (right half)
        + f'  <line x1="24" y1="172" x2="{w - 24}" y2="172" stroke="{t["border"]}" stroke-width="1"/>\n'
        + f'  <text x="{tx}" y="200" font-family=\'{FONT_SANS}\' font-size="14" font-weight="600" '
        f'fill="{t["accent"]}">Code ↗</text>\n'
        + f'  <text x="{w - 36}" y="200" text-anchor="end" font-family=\'{FONT_SANS}\' font-size="14" font-weight="600" '
        f'fill="{t["text"]}">Download ↗</text>\n'
    )
    return w, h, body


def render_small_card_body(
    t: Dict[str, str],
    name: str,
    meta: str,
    short_line: str,
    features: List[str],
) -> tuple[int, int, str]:
    """Half-width (49%) card with Code ↗ (left half) and Live ↗ (right half) drawn inside bottom."""
    w, h = 420, 288
    star = four_point_star(w - 28, 32, 9.5, t["accent"], 'opacity="0.9"')

    feat_els = []
    for i, feat in enumerate(features):
        fy = 156 + i * 31
        feat_els.append(
            f'  {four_point_star(32, fy - 5, 5.2, t["accent"])}\n'
            f'  <text x="46" y="{fy}" font-family=\'{FONT_SANS}\' font-size="16.5" '
            f'font-weight="500" fill="{t["text"]}">{esc(feat)}</text>\n'
        )

    body = (
        f'  <defs>\n'
        f'    <clipPath id="cardClip">\n'
        f'      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14"/>\n'
        f'    </clipPath>\n'
        f'  </defs>\n'
        f'  <g clip-path="url(#cardClip)">\n'
        f'    <rect width="{w}" height="{h}" fill="{t["surface"]}"/>\n'
        f'    <rect x="0" y="0" width="{w}" height="2.5" fill="{t["accent"]}"/>\n'
        f'    {star}\n'
        f'  </g>\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" '
        f'stroke="{t["border"]}" stroke-width="1"/>\n'
        f'  <text x="26" y="40" font-family=\'{FONT_MONO}\' font-size="11" font-weight="600" '
        f'letter-spacing="1.2" fill="{t["accent"]}">{esc(meta)}</text>\n'
        f'  <text x="26" y="80" font-family=\'{FONT_SANS}\' font-size="32" font-weight="700" '
        f'letter-spacing="-0.7" fill="{t["text"]}">{esc(name)}</text>\n'
        f'  <text x="26" y="110" font-family=\'{FONT_SANS}\' font-size="17" font-weight="400" '
        f'fill="{t["text_sec"]}">{esc(short_line)}</text>\n'
        f'  <line x1="26" y1="129" x2="{w - 26}" y2="129" stroke="{t["border"]}" stroke-width="1"/>\n'
        + "".join(feat_els)
        # Bottom footer strip inside card with Code ↗ (left half) and Live ↗ (right half)
        + f'  <line x1="26" y1="240" x2="{w - 26}" y2="240" stroke="{t["border"]}" stroke-width="1"/>\n'
        + f'  <text x="26" y="270" font-family=\'{FONT_SANS}\' font-size="15.5" font-weight="600" '
        f'fill="{t["accent"]}">Code ↗</text>\n'
        + f'  <text x="{w - 26}" y="270" text-anchor="end" font-family=\'{FONT_SANS}\' font-size="15.5" font-weight="600" '
        f'fill="{t["text"]}">Live ↗</text>\n'
    )
    return w, h, body


def render_split_halves(w: int, h: int, body: str, title_left: str, title_right: str) -> tuple[str, str]:
    """Slice one complete card SVG cleanly down the exact centre into left and right viewBoxes."""
    half = w // 2
    left = svg_wrap(half, h, body, title_left, viewbox=f"0 0 {half} {h}")
    right = svg_wrap(half, h, body, title_right, viewbox=f"{half} 0 {half} {h}")
    return left, right


def render_stack(t: Dict[str, str]) -> str:
    """Open borderless 2x2 skills layout: category headings + fully rounded #8faac8 pills, no dots."""
    w, h = 860, 212
    quads = [
        ("PROGRAMMING LANGUAGES", ["C", "Java", "Python"], 0, 0),
        ("FRONTEND DEVELOPMENT", ["HTML", "CSS", "JavaScript"], 1, 0),
        ("DATABASE & BACKEND", ["SQL", "MySQL", "Firebase"], 0, 1),
        ("TOOLS & PLATFORMS", ["Git", "GitHub"], 1, 1),
    ]

    half_w = w / 2
    row_y = [22, 126]
    pill_h = 40
    pill_rx = pill_h / 2  # fully rounded pill (radius = half height)
    parts: List[str] = []

    for heading, items, col, row in quads:
        x0 = col * half_w + 4
        y0 = row_y[row]
        parts.append(
            f'  <text x="{x0:.1f}" y="{y0}" font-family=\'{FONT_MONO}\' font-size="12" '
            f'font-weight="600" letter-spacing="1.4" fill="{t["text_muted"]}">{esc(heading)}</text>\n'
        )
        px = x0
        py = y0 + 18
        for label in items:
            pw = int(len(label) * 9.5 + 38)
            parts.append(
                f'  <rect x="{px:.1f}" y="{py}" width="{pw}" height="{pill_h}" rx="{pill_rx:.0f}" '
                f'fill="{t["surface"]}" stroke="{t["card_highlight_border"]}" stroke-width="1.2"/>\n'
                f'  <text x="{px + pw / 2:.1f}" y="{py + 25.5}" text-anchor="middle" '
                f'font-family=\'{FONT_SANS}\' font-size="16" font-weight="500" '
                f'fill="{t["text"]}">{esc(label)}</text>\n'
            )
            px += pw + 12

    return svg_wrap(
        w,
        h,
        "".join(parts),
        "Tech Stack: C, Java, Python, HTML, CSS, JavaScript, SQL, MySQL, Firebase, Git, GitHub",
    )


def render_end_divider(t: Dict[str, str]) -> str:
    w, h = 860, 30
    cx, cy = w / 2, h / 2
    side_w = cx - 38
    star = four_point_star(cx, cy, 7.5, t["accent"])
    body = (
        f'  <defs>\n'
        f'    <linearGradient id="divLeft" gradientUnits="userSpaceOnUse" x1="20" y1="0" x2="{cx - 18}" y2="0">\n'
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.06"/>\n'
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0.80"/>\n'
        f'    </linearGradient>\n'
        f'    <linearGradient id="divRight" gradientUnits="userSpaceOnUse" x1="{cx + 18}" y1="0" x2="{w - 20}" y2="0">\n'
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.80"/>\n'
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0.06"/>\n'
        f'    </linearGradient>\n'
        f'  </defs>\n'
        f'  <rect x="20" y="{cy - 0.6:.1f}" width="{side_w:.1f}" height="1.2" rx="0.6" fill="url(#divLeft)"/>\n'
        f'  {star}\n'
        f'  <rect x="{cx + 18:.1f}" y="{cy - 0.6:.1f}" width="{side_w:.1f}" height="1.2" rx="0.6" fill="url(#divRight)"/>\n'
    )
    return svg_wrap(w, h, body, "Section divider")


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    generated: List[str] = []

    icons = {
        "globe": '<circle cx="8" cy="8" r="6.5"/><path d="M1.5 8h13M8 1.5c2 2.2 2 10.8 0 13M8 1.5c-2 2.2-2 10.8 0 13"/>',
        "linkedin": '<rect x="1.5" y="1.5" width="13" height="13" rx="2.5"/><path d="M5 7v4.5M5 4.8v.1M8.2 11.5V7M8.2 8.7c0-1.2.9-1.9 1.9-1.9s1.6.7 1.6 1.9v2.8"/>',
    }

    def write(name: str, content: str) -> None:
        (ASSETS / name).write_text(content, encoding="utf-8")
        generated.append(name)

    for mode, t in THEMES.items():
        write(f"hero-{mode}.svg", render_hero(t, mode))
        # Portfolio styled identically to LinkedIn (no highlight)
        write(f"btn-portfolio-{mode}.svg", render_button(t, "Portfolio", icons["globe"], 124, primary=False))
        write(f"btn-linkedin-{mode}.svg", render_button(t, "LinkedIn", icons["linkedin"], 120, primary=False))
        write(f"h-projects-{mode}.svg", render_section_header(t, "SELECTED PROJECTS"))
        write(f"h-stack-{mode}.svg", render_section_header(t, "TECH STACK"))

        # Split project cards into exact 50/50 left & right SVG halves
        ew, eh, ebody = render_exply_card_body(t)
        el, er = render_split_halves(ew, eh, ebody, "Exply — Code", "Exply — Download")
        write(f"project-exply-left-{mode}.svg", el)
        write(f"project-exply-right-{mode}.svg", er)

        uw, uh, ubody = render_small_card_body(
            t,
            "UniX",
            "E-CAMPUS · TEAM OF 4",
            "Campus platform for students.",
            ["Student marketplace", "Peer tutoring", "Lost and found"],
        )
        ul, ur = render_split_halves(uw, uh, ubody, "UniX — Code", "UniX — Live")
        write(f"project-unix-left-{mode}.svg", ul)
        write(f"project-unix-right-{mode}.svg", ur)

        sw, sh, sbody = render_small_card_body(
            t,
            "SkySense",
            "WEB APP",
            "Weather & air quality dashboard.",
            ["Outdoor activity score", "Air quality index", "5-day forecast"],
        )
        sl, sr = render_split_halves(sw, sh, sbody, "SkySense — Code", "SkySense — Live")
        write(f"project-skysense-left-{mode}.svg", sl)
        write(f"project-skysense-right-{mode}.svg", sr)

        write(f"stack-{mode}.svg", render_stack(t))
        write(f"divider-{mode}.svg", render_end_divider(t))

    # Remove unused SVG files
    keep = set(generated)
    removed = []
    for existing in ASSETS.glob("*.svg"):
        if existing.name not in keep:
            existing.unlink()
            removed.append(existing.name)

    print(f"Generated {len(generated)} SVGs; removed {len(removed)} unused files.")
    if removed:
        print("Removed:", ", ".join(sorted(removed)))


if __name__ == "__main__":
    main()
