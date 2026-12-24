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
import brand_slides as B

NAMES = {
    "top": "Vrcholový a reprezentačný šport",
    "org": "Súťažný šport",
    "all": "Šport pre všetkých",
}
NOTE = "Každý kruh je človek. Pomer kruhov je ilustračný."

STEP = 12                                      # jemný raster: jednotka 10 px, medzera 2 px

# Pohľad zboku: riadok (zhora) -> prvý a posledný stĺpec. Výška = vek, šírka = počet ľudí.
# Rozdelenie je zhodné s prezentáciou SportUp.sk, slide „Dva pohledy na sport“.
ROWS, COLS = 25, 60
ORG = {10: (28, 31), 11: (26, 33), 12: (25, 34), 13: (23, 36), 14: (22, 37), 15: (20, 39), 16: (18, 41), 17: (17, 42), 18: (15, 44), 19: (14, 45), 20: (12, 47), 21: (10, 49), 22: (9, 50), 23: (7, 52), 24: (6, 53)}
TOP = {19: (29, 30), 20: (28, 31), 21: (27, 32)}
AGES = ((109, "U50"), (227, "U23"), (262, "U15"), (310, "U4–5"))

# Pohľad zhora: druhé mocniny polomerov v jednotkách rastra.
RADIUS, R_TOP, R_ORG, R_ALL = 17, 5, 212, 290


def _dot(col, row, cls):
    r = 1.8 if cls == "off" else 5
    return f'<circle cx="{(col + .5) * STEP:g}" cy="{(row + .5) * STEP:g}" r="{r}" class="{cls}"/>'


def above_cells():
    """Pohľad zhora: (riadok, stĺpec) -> druh športu."""
    cells = {}
    for row in range(2 * RADIUS + 1):
        for col in range(2 * RADIUS + 1):
            d = (row - RADIUS) ** 2 + (col - RADIUS) ** 2
            if d <= R_ALL:
                cells[row, col] = "top" if d <= R_TOP else "org" if d <= R_ORG else "all"
    return cells


def side_cells():
    """Pohľad zboku: (riadok, stĺpec) -> druh športu."""
    def within(spans, row, col):
        return row in spans and spans[row][0] <= col <= spans[row][1]
    return {(row, col): "top" if within(TOP, row, col) else "org" if within(ORG, row, col) else "all"
            for row in range(ROWS) for col in range(COLS)}


def above(size=440):
    """Pohľad zhora — sústredné kruhy. Ukazuje, ako šport vidí evidencia."""
    side_px = (2 * RADIUS + 1) * STEP
    dots = "".join(_dot(c, r, k) for (r, c), k in above_cells().items())
    return f'<svg class="diagram" width="{size}" height="{size}" viewBox="0 0 {side_px} {side_px}">{dots}</svg>'


def side(highlight=None, age_marks=False):
    """Pohľad zboku podľa veku a počtu ľudí. highlight: None | 'top' | 'org' | 'all'."""
    dots = "".join(_dot(c, r, "off" if highlight and k != highlight else k)
                   for (r, c), k in side_cells().items())
    w, h = COLS * STEP, ROWS * STEP
    if highlight:
        return f'<svg class="diagram" width="912" viewBox="0 0 {w} {h}">{dots}</svg>'
    axis = 'stroke="#4A5A70" stroke-width="3" stroke-dasharray="6 6"'
    text = 'font-size="21" font-weight="600" fill="#4A5A70"'
    extra = (f'<line x1="-24" x2="-24" y1="{h}" y2="10" {axis}/><polygon points="-32,14 -24,0 -16,14" fill="#4A5A70"/>'
             f'<text x="-36" y="-12" {text}>vek</text>'
             f'<line x1="10" x2="{w - 10}" y1="{h + 32}" y2="{h + 32}" {axis}/>'
             f'<polygon points="{w - 14},{h + 24} {w},{h + 32} {w - 14},{h + 40}" fill="#4A5A70"/>'
             f'<polygon points="14,{h + 24} 0,{h + 32} 14,{h + 40}" fill="#4A5A70"/>'
             f'<text x="{w / 2}" y="{h + 64}" text-anchor="middle" {text}>počet ľudí</text>')
    right = 0
    if age_marks:
        right = 82
        for y, label in AGES:
            extra += (f'<line x1="430" x2="{w + 16}" y1="{y}" y2="{y}" stroke="#1A2D47" stroke-width="3"/>'
                      f'<text x="{w + 24}" y="{y + 8}" font-size="23" font-weight="700" fill="#1A2D47">{label}</text>')
    return (f'<svg class="diagram" width="912" viewBox="-38 -32 {w + 38 + right} {h + 104}">{dots}{extra}</svg>')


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
