# SPDX-FileCopyrightText: 2026 LTK Solutions s.r.o.
# SPDX-License-Identifier: EUPL-1.2
"""
SportUp — generátor carousel slidov pre sociálne siete.

Vizuál podľa website/brand/design-system/ (verzia 2): biela plocha, text navy,
písmo Inter, modrá ako jediná akcentová farba. Prvý a záverečný slide sú navy.

Formáty:
  square   1080×1080  — LinkedIn, Facebook
  portrait 1080×1350  — Instagram (4:5)

Slide je HTML stránka, ktorú odfotí Chromium. Písmo a logo sa čítajú
z website/, pripojenie na internet netreba.

Závislosti: Pillow (PDF), Playwright a Chrome/Chromium. Cestu k vlastnému
prehliadaču možno zadať v premennej OG_CHROME.
Použitie:   python3 tools/render.py
"""
import os
import re
import tempfile
from html import escape as _escape
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

REPO = Path(__file__).resolve().parents[3]
FONTS = REPO / "website" / "fonts"
LOGO = REPO / "website" / "brand" / "logo"
ASSETS = Path(__file__).resolve().parent / "assets"

FORMATS = {"square": (1080, 1080), "portrait": (1080, 1350)}
W, H = FORMATS["square"]

CSS = """
@font-face { font-family: Inter; font-weight: 400 700; src: url('%(fonts)s/inter-latin-ext.woff2') format('woff2');
  unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+20A0-20AB; }
@font-face { font-family: Inter; font-weight: 400 700; src: url('%(fonts)s/inter-latin.woff2') format('woff2');
  unicode-range: U+0000-00FF, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212; }
:root {
  --surface: #FFFFFF; --surface-2: #F3F6F9; --navy: #1A2D47; --muted: #4A5A70; --line: #D5DBE3; --line-strong: #7C899C;
  --blue: #388FC3; --blue-ink: #2A6F9B; --blue-tint: #E3EFF8; --on-navy: #FFFFFF; --blue-on-navy: #7FB8DE;
  --mosaic-grey: #D5DBE3; --k: 1;
}
* { box-sizing: border-box; margin: 0; }
body { width: %(w)dpx; height: %(h)dpx; padding: 64px 84px 56px; display: flex; flex-direction: column;
  background: var(--surface); color: var(--navy); font: 400 32px/1.5 Inter; }
header img { display: block; width: 216px; height: auto; }
main { flex: 1; min-height: 0; margin: 36px 0 28px; display: flex; flex-direction: column; justify-content: center;
  overflow: hidden; }
footer { padding-top: 22px; border-top: 2px solid var(--line); font-weight: 700; font-size: 28px; line-height: 1.3;
  color: var(--blue-ink); }
h1 { font-size: calc(var(--hs) * var(--k)); line-height: 1.16; font-weight: 700; letter-spacing: -.02em; text-wrap: balance; }
.kicker { margin-bottom: 20px; font-size: 25px; font-weight: 600; letter-spacing: 1.5px; text-transform: uppercase;
  color: var(--blue-ink); }
.badge { align-self: flex-start; margin-bottom: 24px; padding: 7px 22px; border-radius: 999px; font-size: 26px;
  font-weight: 600; background: var(--blue-tint); color: var(--navy); }
.body { margin-top: 24px; font-size: calc(33px * var(--k)); color: var(--muted); text-wrap: pretty; }
.card { margin-top: 36px; padding: 30px 34px; border-radius: 12px; background: var(--surface-2);
  font-size: calc(31px * var(--k)); line-height: 1.42; }
.card.plus { background: var(--blue-tint); }
.card p + p { margin-top: calc(20px * var(--k)); }
.vs .card { margin-top: 26px; }
.vs .card p + p { margin-top: calc(10px * var(--k)); }
.label { margin-bottom: 14px; font-size: 24px; font-weight: 600; letter-spacing: 1.5px; text-transform: uppercase;
  color: var(--blue-ink); }
.vs .card:not(.plus) .label { color: var(--muted); }
.shot { flex: 0 1 auto; min-height: 0; margin: 32px auto 0; max-width: 100%%; object-fit: contain;
  border: 2px solid var(--line); border-radius: 12px; }
.note { margin-top: 20px; font-size: 25px; line-height: 1.4; color: var(--muted); }
.diagram { display: block; flex: none; margin: 32px auto 0; }
.diagram:first-child { margin-top: 0; }
.legend { display: flex; flex-wrap: wrap; gap: 10px 20px; margin-top: 28px; font-size: 24px; font-weight: 600; line-height: 1.4; }
.legend span { display: flex; align-items: center; gap: 9px; }
.legend.rows { flex-direction: column; gap: 18px; font-size: 32px; }
.legend.rows span { gap: 16px; }
i { flex: none; width: 24px; height: 24px; border-radius: 50%%; }
.legend:not(.rows) i { width: 18px; height: 18px; }
.top { background: var(--navy); fill: var(--navy); }
.org { background: var(--mosaic-grey); fill: var(--mosaic-grey); }
.all { background: var(--blue); fill: var(--blue); }
.off { fill: var(--line-strong); opacity: .55; }
.dark { background: var(--navy); color: var(--on-navy); }
.dark .kicker, .dark footer { color: var(--blue-on-navy); }
.dark .body { color: var(--on-navy); }
.dark footer { border-color: #3B4F6E; }
.soft { background: var(--surface-2); }
.soft .card { background: var(--surface); }
"""

# Zmenšuje písmo, kým sa obsah nezmestí. Vráti false, ak nestačí ani najmenšie.
FIT = """() => {
  const m = document.querySelector('main');
  for (let k = 1; k >= 0.76; k -= 0.02) {
    document.documentElement.style.setProperty('--k', k);
    if (m.scrollHeight <= m.clientHeight && m.scrollWidth <= m.clientWidth) return true;
  }
  return false;
}"""

_play = _browser = _page = None


def set_format(name):
    global W, H
    W, H = FORMATS[name]


def _get_page():
    global _play, _browser, _page
    if _page is None:
        _play = sync_playwright().start()
        _browser = _play.chromium.launch(executable_path=os.environ.get("OG_CHROME") or None)
        _page = _browser.new_page()
    return _page


def close():
    """Zavrie prehliadač po dokončení generovania."""
    global _play, _browser, _page
    if _browser:
        _browser.close()
        _play.stop()
    _play = _browser = _page = None


def shoot(path, content, tone=""):
    """Vykreslí obsah slidu do PNG. tone: '' biely, 'soft' jemná plocha, 'dark' navy."""
    logo = LOGO / ("SportUp-dark.svg" if tone == "dark" else "SportUp-primary.svg")
    css = CSS % {"fonts": FONTS.as_uri(), "w": W, "h": H}
    html = (f'<!DOCTYPE html><html lang="sk"><meta charset="utf-8"><style>{css}</style>'
            f'<body class="{tone}"><header><img src="{logo.as_uri()}" alt=""></header>'
            f"<main>{content}</main><footer>sportup.sk</footer></body></html>")
    page = _get_page()
    page.set_viewport_size({"width": W, "height": H})
    # Dočasný súbor mimo repozitára: z file:// sa načíta logo aj písmo.
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html)
    try:
        page.goto(Path(tmp.name).as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready.then(() => 1)")
        if not page.evaluate("[...document.fonts].some(f => f.status === 'loaded')"):
            raise RuntimeError("Písmo Inter sa nenačítalo z website/fonts/.")
        if page.evaluate("[...document.images].some(i => !i.naturalWidth)"):
            raise RuntimeError(f"{path}: obrázok alebo logo sa nenačítalo.")
        if not page.evaluate(FIT):
            raise ValueError(f"{path}: text sa nezmestí ani po zmenšení, treba ho skrátiť.")
        page.screenshot(path=str(path))
    finally:
        os.unlink(tmp.name)


def escape(text):
    """HTML text so slovenským zalomením: predložka ani pomlčka neostane sama."""
    text = re.sub(r"(?<!\w)([aikosuvzAIKOSUVZ]) ", "\\1\u00a0", text)
    return _escape(text.replace(" — ", "\u00a0— "))


def heading(text, size):
    return f'<h1 style="--hs:{round(size * 1.12)}px">{escape(text)}</h1>'


def card(text, label=None, cls=""):
    """Odseky oddeľuje znak | ."""
    head = f'<div class="label">{escape(label)}</div>' if label else ""
    paras = "".join(f"<p>{escape(p.strip())}</p>" for p in text.split("|"))
    return f'<div class="card {cls}">{head}{paras}</div>'


def slide(path, headline, example=None, ex_label=None, body=None, badge=None,
          kicker=None, accent=False, cta=False, hsize=58):
    """Štandardný slide. Prvý (01) a záverečný (cta) sú na navy ploche."""
    dark = cta or Path(path).stem == "01"
    out = ""
    if kicker:
        out += f'<div class="kicker">{escape(kicker)}</div>'
    if badge:
        out += f'<div class="badge">{escape(badge)}</div>'
    out += heading(headline, hsize)
    if body:
        out += f'<p class="body">{escape(body)}</p>'
    if example:
        out += card(example, ex_label)
    shoot(path, out, "dark" if dark else "soft" if accent else "")


def slide_vs(path, headline, before, after, hsize=52):
    """Porovnávací slide: stav dnes vs. stav so SportUp."""
    shoot(path, f'<div class="vs">{heading(headline, hsize)}{card(before, "Dnes")}'
                f'{card(after, "So SportUp", "plus")}</div>')


def slide_image(path, headline, image, body=None, caption=None, accent=False,
                hsize=52):
    """Slide so snímkou obrazovky pod nadpisom.

    image — názov súboru v tools/assets/ alebo absolútna cesta.
    caption — krátky popisok pod obrázkom (napr. zdroj alebo vysvetlenie).
    """
    src = Path(image)
    if not src.is_absolute():
        src = ASSETS / image
    out = heading(headline, hsize)
    if body:
        out += f'<p class="body">{escape(body)}</p>'
    out += f'<img class="shot" src="{src.as_uri()}" alt="">'
    if caption:
        out += f'<p class="note">{escape(caption)}</p>'
    shoot(path, out, "soft" if accent else "")


def build_pdf(png_dir, out_pdf):
    """Zlúči square slidy do PDF — formát dokumentového carouselu na LinkedIn."""
    files = sorted(Path(png_dir).glob("*.png"))
    if not files:
        return None
    ims = [Image.open(p).convert("RGB") for p in files]
    ims[0].save(out_pdf, save_all=True, append_images=ims[1:], resolution=72, quality=92)
    return out_pdf
