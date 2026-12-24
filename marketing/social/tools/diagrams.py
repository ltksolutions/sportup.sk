# SPDX-FileCopyrightText: 2026 LTK Solutions s.r.o.
# SPDX-License-Identifier: EUPL-1.2
"""
SportUp — diagramy pre carousely (pohľad na šport zhora vs. zboku).

Diagramy sú mozaika z kruhov podľa Design Systemu v2. Farby majú stály význam:
  navy         — vrcholový a reprezentačný šport
  mosaic-grey  — súťažný šport
  blue         — šport pre všetkých

Pri diagrame je vždy aj text.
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

SIDE_W, SIDE_H, STEP = 912, 252, 12            # jemný raster: jednotka 10 px, medzera 2 px


def _dot(x, y, r, cls):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="{cls}"/>'


def above(size=440):
    """Pohľad zhora — sústredné kruhy. Ukazuje pozornosť, nie počty ľudí."""
    rings, step = 11, 20
    c = rings * step + 10
    dots = [_dot(c, c, 8.4, "top")]
    for k in range(1, rings + 1):
        cls = "top" if k <= 2 else "org" if k <= 9 else "all"
        for i in range(6 * k):
            a = math.tau * i / (6 * k)
            dots.append(_dot(c + k * step * math.cos(a), c + k * step * math.sin(a), 8.4, cls))
    return f'<svg class="diagram" width="{size}" height="{size}" viewBox="0 0 {2 * c} {2 * c}">{"".join(dots)}</svg>'


def _inside(x, y, a, b, c):
    """Leží bod v trojuholníku a-b-c?"""
    def cross(p, q):
        return (q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0])
    s = [cross(a, b), cross(b, c), cross(c, a)]
    return all(v >= 0 for v in s) or all(v <= 0 for v in s)


def side(highlight=None, age_marks=False):
    """Pohľad zboku — pyramída v páse. highlight: None | 'top' | 'org' | 'all'.

    Celý pás je šport pre všetkých, veľký trojuholník súťažný šport a malý
    trojuholník pri základni vrcholový a reprezentačný šport.
    """
    org = ((20, SIDE_H), (SIDE_W / 2, 30), (SIDE_W - 60, SIDE_H))
    top = ((SIDE_W / 2 - 58, SIDE_H), (SIDE_W / 2, SIDE_H - 78), (SIDE_W / 2 + 58, SIDE_H))
    dots = []
    for row in range(SIDE_H // STEP):
        for col in range(SIDE_W // STEP):
            x, y = (col + .5) * STEP, (row + .5) * STEP
            cls = "top" if _inside(x, y, *top) else "org" if _inside(x, y, *org) else "all"
            if highlight and cls != highlight:
                cls = "off"
            dots.append(_dot(x, y, 5 if cls != "off" else 1.8, cls))
    w, marks = SIDE_W, ""
    if age_marks:
        for part, label in ((.36, "U23"), (.62, "U15"), (.90, "U4–5")):
            y = SIDE_H * part
            marks += (f'<line x1="350" x2="{SIDE_W + 14}" y1="{y}" y2="{y}" stroke="#1A2D47" stroke-width="3"/>'
                      f'<text x="{SIDE_W + 26}" y="{y + 10}" font-size="30" font-weight="700" fill="#1A2D47">{label}</text>')
        w += 120
    return f'<svg class="diagram" width="912" viewBox="0 0 {w} {SIDE_H}">{"".join(dots)}{marks}</svg>'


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
