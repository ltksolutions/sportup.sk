# SPDX-FileCopyrightText: 2026 LTK Solutions s.r.o.
# SPDX-License-Identifier: EUPL-1.2
"""
SportUp — diagramy pre carousely (pohľad na šport zhora vs. zboku).

Diagramy sú mozaika z kruhov podľa Design Systemu v2. Farby majú stály význam:
  navy         — vrcholový a reprezentačný šport
  mosaic-grey  — súťažný šport
  blue         — šport pre všetkých

Pri diagrame je vždy aj text. Silueta zboku má viac vrcholov: čo šport, to kopec.
Pomer kruhov je ilustračný, nie je to štatistika.
"""
import math

import brand_slides as B

NAMES = {
    "top": "Vrcholový a reprezentačný šport",
    "org": "Súťažný šport",
    "all": "Šport pre všetkých",
}
NOTE = "Každý kruh je človek. Pomer kruhov je ilustračný."

COLS, ROWS, STEP = 27, 12, 34
PEAKS = ((5, 10), (13, 12), (21, 11))          # (stĺpec, výška) jednotlivých kopcov


def _dot(x, y, r, cls):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="{cls}"/>'


def above(size=440):
    """Pohľad zhora — sústredné kruhy. Ukazuje pozornosť, nie počty ľudí."""
    rings, step = 11, 20
    c = rings * step + 10
    dots = [_dot(c, c, 8.4, "top")]
    for k in range(1, rings + 1):
        cls = "top" if k <= 4 else "org" if k <= 9 else "all"
        for i in range(6 * k):
            a = math.tau * i / (6 * k)
            dots.append(_dot(c + k * step * math.cos(a), c + k * step * math.sin(a), 8.4, cls))
    return f'<svg class="diagram" width="{size}" height="{size}" viewBox="0 0 {2 * c} {2 * c}">{"".join(dots)}</svg>'


def side(highlight=None, age_marks=False):
    """Pohľad zboku — kopce. highlight: None | 'top' | 'org' | 'all'."""
    dots = []
    for col in range(COLS):
        height = max(h - abs(col - p) for p, h in PEAKS)
        for row in range(height):
            cls = "all" if row < 6 else "org" if row < 9 else "top"
            if highlight and cls != highlight:
                cls = "off"
            dots.append(_dot((col + .5) * STEP, (ROWS - row - .5) * STEP, 14 if cls != "off" else 13, cls))
    w, h = COLS * STEP, ROWS * STEP
    marks = ""
    if age_marks:
        for row, label in ((9, "U23"), (6, "U15"), (2, "U4–5")):
            y = (ROWS - row) * STEP
            marks += (f'<line x1="0" x2="{w + 14}" y1="{y}" y2="{y}" stroke="#4A5A70" stroke-width="3"/>'
                      f'<text x="{w + 26}" y="{y + 10}" font-size="30" font-weight="700" fill="#1A2D47">{label}</text>')
        w += 120
    return f'<svg class="diagram" width="912" viewBox="0 0 {w} {h}">{"".join(dots)}{marks}</svg>'


def legend(rows=False):
    items = "".join(f'<span><i class="{k}"></i>{n}</span>' for k, n in NAMES.items())
    return f'<div class="legend{" rows" if rows else ""}">{items}</div>'


def diagram_slide(path, title=None, subtitle=None, kind="side", highlight=None,
                  lines=None, accent=False, age_marks=False, note=NOTE):
    """Slide s diagramom. Pri zvýraznení jedného druhu športu je jeho názov nadpisom."""
    out = ""
    if title:
        out += B.heading(title, 56)
    if subtitle:
        out += f'<p class="body" style="margin-top:12px">{B.escape(subtitle)}</p>'
    out += above() if kind == "above" else side(highlight, age_marks)
    if highlight:
        out += (f'<div style="display:flex;align-items:center;gap:18px;margin-top:36px"><i class="{highlight}"></i>'
                f"{B.heading(NAMES[highlight], 44)}</div>")
    else:
        out += legend()
    if lines:
        out += f'<p class="body" style="margin-top:16px">{B.escape(lines)}</p>'
    if note:
        out += f'<p class="note">{B.escape(note)}</p>'
    B.shoot(path, out, "soft" if accent else "")


def legend_slide(path, title):
    """Slide s diagramom zhora a legendou druhov športu."""
    B.shoot(path, above(400) + f'<div style="margin:40px 0 28px">{B.heading(title, 48)}</div>' + legend(rows=True))
