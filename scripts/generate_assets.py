"""Generate open-canvas, box-free Light & Dark SVGs for Keerthana205's GitHub profile.

Uses the exact portfolio palette (#0d0d0d, #18181a, #f4f2ec, #8faac8, #9a9a9e),
embedded Space Grotesk (400-700 variable Latin WOFF2), portfolio four-point stars
and swoosh (with slow twinkle on banner stars only, respecting prefers-reduced-motion),
and uncategorized fully rounded skill pills — with ZERO heavy card boxes.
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
        "text": "#f4f2ec",
        "text_sec": "#9a9a9e",
        "text_muted": "#727276",
        "accent": "#8faac8",
        "accent_soft": "rgba(143, 170, 200, 0.12)",
        "accent_border": "rgba(143, 170, 200, 0.55)",
        "rule": "#2a2a2e",
    },
    "light": {
        "bg": "#f4f2ec",
        "surface": "#ffffff",
        "border": "#d5d1c7",
        "text": "#0d0d0d",
        "text_sec": "#5a5a5e",
        "text_muted": "#7d7d82",
        "accent": "#4f6d8c",
        "accent_soft": "rgba(79, 109, 140, 0.08)",
        "accent_border": "rgba(79, 109, 140, 0.50)",
        "rule": "#dedad0",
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


def svg_wrap(width: int, height: int, body: str, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none" role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"{FONT_STYLE_BLOCK}"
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


def render_header(t: Dict[str, str], mode: str) -> str:
    """Open-canvas editorial intro (NO box!): name, swoosh, twinkling stars, short bio."""
    w, h = 860, 140
    twinkle_css = """  <style>
    .star-twinkle {
      transform-box: fill-box;
      transform-origin: center;
      animation: starTwinkle var(--dur, 5.2s) ease-in-out var(--delay, 0s) infinite;
    }
    @keyframes starTwinkle {
      0%, 100% { opacity: var(--op-hi, 1); transform: scale(1); }
      50% { opacity: var(--op-lo, 0.45); transform: scale(0.88); }
    }
    @media (prefers-reduced-motion: reduce) {
      .star-twinkle { animation: none !important; opacity: var(--op-hi, 1); }
    }
  </style>
"""
    swoosh_path = (
        "M 4,68 "
        "C 66,79 210,74 354,58 "
        "C 374,56 384,58 376,62 "
        "C 242,82 86,86 8,73 "
        "C 0,71 -1,67 4,68 Z"
    )
    stars = (
        four_point_star(
            786, 52, 26, t["accent"],
            'class="star-twinkle" style="--dur:5.4s;--delay:0s;--op-hi:0.95;--op-lo:0.50"'
        )
        + "\n  "
        + four_point_star(
            738, 92, 11.5, t["text"] if mode == "dark" else t["accent"],
            'class="star-twinkle" style="--dur:4.4s;--delay:1.1s;--op-hi:0.80;--op-lo:0.32"'
        )
        + "\n  "
        + four_point_star(
            822, 98, 8, t["accent"],
            'class="star-twinkle" style="--dur:6.2s;--delay:2.0s;--op-hi:0.86;--op-lo:0.30"'
        )
    )
    glow_op = "0.14" if mode == "dark" else "0.16"
    body = f"""{twinkle_css}  <defs>
    <radialGradient id="starGlow" gradientUnits="userSpaceOnUse" cx="782" cy="64" r="76">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="swooshGrad" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="380" y2="0">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.95"/>
      <stop offset="68%" stop-color="{t['accent']}" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="{t['text']}" stop-opacity="0.48"/>
    </linearGradient>
  </defs>

  <rect width="{w}" height="{h}" fill="url(#starGlow)"/>
  {stars}

  <text x="4" y="50" font-family='{FONT_SANS}' font-size="44" font-weight="700" letter-spacing="-1.2" fill="{t['text']}">Keerthana Devan</text>
  <path d="{swoosh_path}" fill="url(#swooshGrad)"/>

  <text x="4" y="106" font-family='{FONT_SANS}' font-size="16" font-weight="400" fill="{t['text_sec']}">Final-year B.Tech CSE student — looking for a software development</text>
  <text x="4" y="128" font-family='{FONT_SANS}' font-size="16" font-weight="400" fill="{t['text_sec']}">internship or entry-level role.</text>
"""
    return svg_wrap(w, h, body, "Keerthana Devan — Final-year B.Tech CSE student")


def render_section_heading(t: Dict[str, str], title: str) -> str:
    w, h = 860, 32
    text_x = 24
    rule_x = int(text_x + len(title) * 8.8 + 18)
    rule_w = w - 4 - rule_x
    star = four_point_star(10, 16, 6.2, t["accent"])
    body = (
        f'  <defs>\n'
        f'    <linearGradient id="ruleFade" gradientUnits="userSpaceOnUse" x1="{rule_x}" y1="0" x2="{w - 4}" y2="0">\n'
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.80"/>\n'
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0.10"/>\n'
        f'    </linearGradient>\n'
        f'  </defs>\n'
        f'  {star}\n'
        f'  <text x="{text_x}" y="20" font-family=\'{FONT_MONO}\' font-size="11.5" font-weight="600" '
        f'letter-spacing="1.8" fill="{t["text"]}">{esc(title)}</text>\n'
        f'  <rect x="{rule_x}" y="15.4" width="{rule_w}" height="1.2" rx="0.6" fill="url(#ruleFade)"/>\n'
    )
    return svg_wrap(w, h, body, title)


def render_project_row(t: Dict[str, str], name: str, desc: str, show_rule: bool) -> str:
    """Open-canvas project row (NO box!): star bullet + name + crisp 1-line description."""
    w, h = 860, 56
    rule = (
        f'  <line x1="4" y1="{h - 1}" x2="{w - 4}" y2="{h - 1}" stroke="{t["rule"]}" stroke-width="1"/>\n'
        if show_rule else ""
    )
    body = (
        f'  {four_point_star(10, 26, 5.8, t["accent"])}\n'
        f'  <text x="26" y="29" font-family=\'{FONT_SANS}\' font-size="22" font-weight="700" '
        f'letter-spacing="-0.4" fill="{t["text"]}">{esc(name)}</text>\n'
        f'  <text x="{26 + len(name) * 12.6 + 16:.1f}" y="28" font-family=\'{FONT_SANS}\' '
        f'font-size="15.5" font-weight="400" fill="{t["text_sec"]}">—  {esc(desc)}</text>\n'
        f'{rule}'
    )
    return svg_wrap(w, h, body, f"{name} — {desc}")


def render_project_inline_halves(
    t: Dict[str, str], name: str, desc: str | List[str], secondary_label: str
) -> tuple[str, str]:
    """Single-row (or clean 2-line) open-canvas project (NO box!): left slice has name+desc+Code ↗, right slice has Download/Live ↗."""
    lines = [desc] if isinstance(desc, str) else desc
    w = 860
    h = 44 if len(lines) == 1 else 62
    split_x = 714  # left 83%, right 17%
    name_offsets = {"Exply": 68, "UniX": 58, "SkySense": 100}
    desc_x = 26 + name_offsets.get(name, int(len(name) * 12.2 + 18))
    cy = 26.5 if len(lines) == 1 else 33.5
    marker_y = 21 if len(lines) == 1 else 28

    if len(lines) == 1:
        desc_svg = (
            f'  <text x="{desc_x}" y="26.5" font-family=\'{FONT_SANS}\' font-size="14.5" '
            f'font-weight="400" fill="{t["text_sec"]}">—  {esc(lines[0])}</text>\n'
        )
    else:
        desc_svg = (
            f'  <text x="{desc_x}" y="24" font-family=\'{FONT_SANS}\' font-size="14.5" '
            f'font-weight="400" fill="{t["text_sec"]}">—  {esc(lines[0])}</text>\n'
            f'  <text x="{desc_x + 20}" y="44" font-family=\'{FONT_SANS}\' font-size="14.5" '
            f'font-weight="400" fill="{t["text_sec"]}">{esc(lines[1])}</text>\n'
        )

    marker = (
        f'<path d="M 7,{marker_y - 4} L 13,{marker_y} L 7,{marker_y + 4}" stroke="{t["accent"]}" stroke-width="1.6" '
        f'stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    )
    body = (
        f'  {marker}\n'
        f'  <text x="26" y="{cy + 0.5}" font-family=\'{FONT_SANS}\' font-size="20" font-weight="700" '
        f'letter-spacing="-0.4" fill="{t["text"]}">{esc(name)}</text>\n'
        f'{desc_svg}'
        f'  <text x="{split_x - 14}" y="{cy}" text-anchor="end" font-family=\'{FONT_SANS}\' '
        f'font-size="13.5" font-weight="600" fill="{t["accent"]}">Code ↗</text>\n'
        f'  <text x="{split_x + 4}" y="{cy}" text-anchor="middle" font-family=\'{FONT_MONO}\' '
        f'font-size="13" fill="{t["text_muted"]}">·</text>\n'
        f'  <text x="{split_x + 18}" y="{cy}" font-family=\'{FONT_SANS}\' '
        f'font-size="13.5" font-weight="600" fill="{t["text"]}">{esc(secondary_label)} ↗</text>\n'
        f'  <line x1="26" y1="{h - 1}" x2="{w - 6}" y2="{h - 1}" stroke="{t["rule"]}" stroke-width="1" opacity="0.65"/>\n'
    )
    left = svg_wrap(split_x, h, body, f"{name} — Code")
    right_w = w - split_x
    right = svg_wrap(right_w, h, body, f"{name} — {secondary_label}")
    right = right.replace(f'viewBox="0 0 {right_w} {h}"', f'viewBox="{split_x} 0 {right_w} {h}"')
    return left, right


def render_text_link(t: Dict[str, str], label: str, width: int, accent: bool = False) -> str:
    """Minimal transparent Space Grotesk link (zero box, zero blue underline)."""
    h = 26
    color = t["accent"] if accent else t["text_sec"]
    body = (
        f'  <text x="2" y="18" font-family=\'{FONT_SANS}\' font-size="14" font-weight="600" '
        f'fill="{color}">{esc(label)} ↗</text>\n'
    )
    return svg_wrap(width, h, body, label)


def render_skills(t: Dict[str, str]) -> str:
    """Uncategorized rounded-rect hashtag skill tags (# Python, # GitHub) matching portfolio style."""
    w, h = 860, 102
    skills = [
        "C", "Java", "Python", "HTML", "CSS", "JavaScript",
        "SQL", "MySQL", "Firebase", "Git", "GitHub",
    ]
    tag_h = 38
    tag_rx = 9
    gap_x = 11
    gap_y = 13

    rows: List[List[tuple[str, int]]] = [[]]
    row_w = 0
    for label in skills:
        pw = int(len(label) * 9.0 + 48)
        if rows[-1] and row_w + gap_x + pw > w - 8:
            rows.append([])
            row_w = 0
        rows[-1].append((label, pw))
        row_w += pw + (gap_x if len(rows[-1]) > 1 else 0)

    parts: List[str] = []
    for r_idx, row in enumerate(rows):
        py = 6 + r_idx * (tag_h + gap_y)
        px = 4
        for label, pw in row:
            parts.append(
                f'  <rect x="{px:.1f}" y="{py}" width="{pw}" height="{tag_h}" rx="{tag_rx}" '
                f'fill="{t["surface"]}" stroke="{t["accent_border"]}" stroke-width="1"/>\n'
                f'  <text x="{px + pw / 2:.1f}" y="{py + 24}" text-anchor="middle" '
                f'font-family=\'{FONT_MONO}\' font-size="14.5" font-weight="500">'
                f'<tspan fill="{t["accent"]}"># </tspan>'
                f'<tspan fill="{t["text"]}">{esc(label)}</tspan>'
                f'</text>\n'
            )
            px += pw + gap_x

    return svg_wrap(
        w,
        h,
        "".join(parts),
        "Skills: C, Java, Python, HTML, CSS, JavaScript, SQL, MySQL, Firebase, Git, GitHub",
    )


def render_contact_item(
    t: Dict[str, str], label: str, icon_svg: str, width: int
) -> str:
    """Editorial open-canvas contact item: thin #8faac8 line icon + label + subtle bottom accent rule."""
    h = 34
    body = (
        f'  <g transform="translate(2, 7)" stroke="{t["accent"]}" stroke-width="1.5" '
        f'stroke-linecap="round" stroke-linejoin="round" fill="none">\n'
        f"    {icon_svg}\n"
        f"  </g>\n"
        f'  <text x="27" y="20" font-family=\'{FONT_SANS}\' font-size="14.5" font-weight="500" '
        f'fill="{t["text"]}">{esc(label)}</text>\n'
        f'  <text x="{width - 14}" y="20" font-family=\'{FONT_SANS}\' font-size="12.5" '
        f'font-weight="600" fill="{t["accent"]}">↗</text>\n'
        f'  <rect x="2" y="29" width="{width - 4}" height="1.2" rx="0.6" fill="{t["accent"]}" opacity="0.45"/>\n'
    )
    return svg_wrap(width, h, body, label)


def render_end_divider(t: Dict[str, str]) -> str:
    w, h = 860, 28
    cx, cy = w / 2, h / 2
    side_w = cx - 38
    star = four_point_star(cx, cy, 7.2, t["accent"])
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

    def write(name: str, content: str) -> None:
        (ASSETS / name).write_text(content, encoding="utf-8")
        generated.append(name)

    for mode, t in THEMES.items():
        write(f"header-{mode}.svg", render_header(t, mode))
        write(f"h-projects-{mode}.svg", render_section_heading(t, "PROJECTS"))
        write(f"h-skills-{mode}.svg", render_section_heading(t, "SKILLS"))

        for pname, pdesc, sec_lbl in [
            ("exply", "VS Code extension to learn, debug & practise Python.", "Download"),
            ("unix", "All-in-one campus platform for skill exchange, trading & lost & found.", "Live"),
            ("skysense", "Weather & air quality dashboard with 5-day forecasts.", "Live"),
        ]:
            display_name = {"exply": "Exply", "unix": "UniX", "skysense": "SkySense"}[pname]
            pl, pr = render_project_inline_halves(t, display_name, pdesc, sec_lbl)
            write(f"proj-{pname}-left-{mode}.svg", pl)
            write(f"proj-{pname}-right-{mode}.svg", pr)

        write(f"skills-{mode}.svg", render_skills(t))
        write(f"divider-{mode}.svg", render_end_divider(t))

    # Clean up any unused SVG files
    keep = set(generated)
    removed = []
    for existing in ASSETS.glob("*.svg"):
        if existing.name not in keep:
            existing.unlink()
            removed.append(existing.name)

    print(f"Generated {len(generated)} open-canvas SVGs in {ASSETS}; removed {len(removed)} unused.")


if __name__ == "__main__":
    main()
