# SportUp — Brand Assets

Vizuálna identita projektu **SportUp — Good Idea Sport Slovakia**.
Logo a jeho pravidlá platia podľa SportUp Design Manual, farby, písmo a mozaika
podľa Design Systemu v2 (`design-system/`).

> Otvorené riešenie pre slovenský šport a podporu cestovného ruchu.

---

## Logotyp — dve verzie

SportUp má dve rovnocenné verzie loga. Každá existuje v štyroch farebných variantoch.

---

### Primárna verzia — s pohorím

Plné logo so slovenským pohorím nad wordmarkom. Používa sa všade tam, kde je dostatok priestoru a kde chceme vyjadriť identitu značky v plnej šírke — marketingové materiály, web hero sekcie, dokumenty, prezentácie, tlač.

| Variant | Súbor | Použitie |
|---|---|---|
| Primary | `logo/SportUp-primary-mountain.svg` | Svetlé pozadie — základná verzia |
| Dark | `logo/SportUp-dark-mountain.svg` | Tmavé / navy pozadie (navigácia webu) |
| White | `logo/SportUp-white-mountain.svg` | Farebné / fotografické pozadie |
| Navy | `logo/SportUp-navy-mountain.svg` | Jednofarebná tlač, gravírovanie |

---

### Sekundárna verzia — wordmark (bez pohoria)

Samotný wordmark bez pohoria. Používa sa tam, kde je priestor obmedzený alebo kde sa pohorie zobrazí nekvalitne (pod 32 px výšky, favicony, aplikačné ikony).

| Variant | Súbor | Použitie |
|---|---|---|
| Primary | `logo/SportUp-primary.svg` | Svetlé pozadie |
| Dark | `logo/SportUp-dark.svg` | Tmavé / navy pozadie |
| White | `logo/SportUp-white.svg` | Farebné / fotografické pozadie |
| Navy | `logo/SportUp-navy.svg` | Jednofarebná tlač |

---

### Ikona (SU)

Skrátená verzia — zaoblený štvorec so symbolom SU. Favicon, app ikona, profilový obrázok.

| Variant | Súbor |
|---|---|
| Light | `icon/SportUp-icon-light.svg` |
| Dark | `icon/SportUp-icon-dark.svg` |
| White | `icon/SportUp-icon-white.svg` |
| Navy | `icon/SportUp-icon-navy.svg` |

Favicon set pre web → `/favicon/` v koreni repozitára.

---

## Farebná paleta

Zdroj hodnôt je `design-system/tokens.json`. Tu sú najpoužívanejšie.

| Názov | Token | HEX | Použitie |
|---|---|---|---|
| Navy | `navy` | `#1A2D47` | Text, nadpisy, hlavička |
| Blue | `blue` | `#388FC3` | Výplne a grafika, nie malý text |
| Modrá pre text | `blue-ink` | `#2A6F9B` | Odkazy a akcentový text na svetlom |
| Modrá na tmavom | `blue-on-navy` | `#7FB8DE` | Akcent na tmavej ploche |
| Biela | `surface` | `#FFFFFF` | Základná plocha |
| Jemná plocha | `surface-2` | `#F3F6F9` | Odlíšenie časti obsahu |
| Zvýraznená plocha | `blue-tint` | `#E3EFF8` | Upozornenie na dôležité |
| Tlmený text | `muted` | `#4A5A70` | Popisky a zdroje |
| Linka | `line` | `#D5DBE3` | Členenie obsahu |
| Úspech | `success` | `#276C4E` | Stav, vždy s textom |
| Upozornenie | `warning` | `#8A6508` | Stav, vždy s textom |
| Chyba | `danger` | `#B3362E` | Stav, vždy s textom |

---

## Typografia

| Rola | Font | Váha |
|---|---|---|
| Nadpisy | Inter | 600, 700 |
| Telo textu | Inter | 400, 600 |
| Kód / API | JetBrains Mono | 400 |
| Logotyp | Helvetica Neue Black Italic | len v logu, prevedený na krivky |

Nadpisy nemajú kurzívu, dôraz nesie farba. Písma webu sú v `website/fonts/` (licencia OFL-1.1).

---

## Mozaika

Plocha z rovnakých jednotiek, každá predstavuje človeka. Farby majú vždy rovnaký význam a stojí pri nich text:

| Farba | Význam |
|---|---|
| `navy` | vrcholový a reprezentačný šport |
| `mosaic-grey` | súťažný šport |
| `blue` | šport pre všetkých |

Na webe a sociálnych sieťach je jednotkou kruh, v prezentáciách štvorec s jemným zaoblením, v aplikáciách výrazne zaoblený štvorec. Tvary sa v jednom výstupe nemiešajú a mozaika nikdy neleží pod textom. Podrobnosti sú v `design-system/README.md`.

---

## Slogan

> ***Good Idea Sport Slovakia***

Sub-slogan národnej značky SR pre oblasť športu. Používa sa pod logom alebo ako standalone marketingový claim.

---

## Pravidlá použitia

### ✅ Povolené
- Použiť logo v správnom variante podľa pozadia.
- Použiť primárnu verziu (s pohorím) v marketingových materiáloch.
- Použiť sekundárnu verziu (wordmark) v obmedzených priestoroch (< 120 px šírky).
- Pridať atribúciu „Powered by SportUp" v aplikáciách konzumujúcich SportUp API.

### ❌ Zakázané
- Deformovať alebo otáčať logo.
- Meniť farby alebo pomer Sport/UP.
- Pridávať tieň, glow, gradient alebo iné efekty.
- Umiestňovať logo na pozadie s nízkym kontrastom.
- Oddeľovať pohorie od wordmarku v primárnej verzii.

---

## Minimálne veľkosti

| Verzia | Minimálna šírka |
|---|---|
| Primárna (s pohorím) | 120 px |
| Sekundárna (wordmark) | 80 px |
| Ikona SU | 24 px |

---

## Pre vývojárov certifikovaných aplikácií

1. Použi officiálne SVG z `brand/logo/` — vector-perfect, bez závislosti na fontoch.
2. Vyber variant podľa farby pozadia (tabuľka vyššie).
3. Na navy / tmavom pozadí vždy použiť `-dark-` variant.
4. Zachovaj brand farby — minimálne navy hlavičku a modré akcenty.

---

## Zdroje

| Súbor | Popis |
|---|---|
| `SportUp_Design_Manual.pdf` | Kompletný design manual v2.0 |
| `SportUP_logo.af` | Affinity Designer zdrojový súbor |
| `design-system/` | Design System v2: tokeny, komponenty a pravidlá |
| `preview.html` | Vizuálny prehľad všetkých assetov |

---

© 2026 SportUp — Good Idea Sport Slovakia.
Kontakt: [sportup@ltk.solutions](mailto:sportup@ltk.solutions)
