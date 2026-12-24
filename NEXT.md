# NEXT – otvorené úlohy

Krátky zoznam toho, čo je rozrobené alebo čaká na rozhodnutie. Pravdou je `git log`; pred tvrdením „toto je otvorené“ over, či sa to medzitým nevyriešilo. Hotové položky sa odtiaľto mažú a zapisujú do `CHANGELOG.md` a devlogu (`docs/devlog/`).

Posledná revízia: 2. 12. 2026

## Rozhodnúť

- [ ] **Web podľa design systému v2** – zosúladiť `website/styles.css` a `website/brand/BRAND.md` s `website/brand/design-system/` (Inter namiesto Poppins, bez pozadia Paper, nové farby `muted` a stavové farby, mozaika v tvare kruhu). Väčšia zmena: najprv plán na schválenie.
- [ ] **Marketingové carousely podľa DS v2** – `marketing/social/` používa Poppins a staré názvy vrstiev (voľnočasový / organizovaný / elitný). Rozhodnúť, či nové a pregenerované carousely prejdú na Inter a kategórie vrcholový a reprezentačný · súťažný · šport pre všetkých.

### Plán (pripravený 16. 11., odložený)
- **Web na DS v2:** A1 tokeny DS v2 do `styles.css` a `assets/widgets.css` (Inter, `muted`, stavové farby) · A2 odkaz na písmo v 14 HTML · A3 mozaika (kruh) v hlavnom bloku úvodnej strany a na `aktivita.html` · A4 `brand.html` a `BRAND.md` podľa DS v2 · A5 kontrola 375/768/1100/1440 px. Odhad pol dňa.
- **Karusely:** B1 generátor (`brand_slides.py`, `diagrams.py`, `render.py`) na Inter (TTF do `tools/fonts/`, OFL do REUSE), farby DS v2 a nové kategórie · B2 texty P2, G1, R5 · B3 pregenerovanie (cca 14 MB). Odhad 2–3 h. Pred začatím: ktoré karusely sú už zverejnené.

## Rozpracované

- [ ] **ČR – nadstavba Národního registru sportu** – stretnutie s ministrom 4. 12. 2026 o 9:30 (30 min). Podklady mimo verejného repozitára (rozdielová analýza, prezentácia 18 slajdov, financovanie z eurofondov, podklad k stratégii EK). Otvorené: schváliť v analýze návrhy (kapitola „Soulad s evropskou strategií“, odsek v manažérskom zhrnutí, typy aktivít a „Sport pro všechny: co změříme a kdo to organizuje“) a potom pregenerovať PDF; rozhodnúť žiadateľa (NSA, alebo kabinet ministra na ÚV); overiť u MMR ďalšiu výzvu IROP SC 1.1; zistiť české národné kontaktné miesto HEPA.
- [ ] **Športový pas osoby a digitálna športová žiacka knižka** – zaradené do ROADMAP, Fáza 2. Ďalší krok: doménový popis (časová os aktivít a rolí, pravidelnosť, súhlasy a prístup školy a zákonného zástupcu) v `docs/domain/` a návrh obrazovky „Môj športový pas“ v aplikácii.
- [ ] **Aktivita – vlastný záznam pohybu** – pravidlá pre `self_tracked` (zdroje, minimálne trvanie, duplicita s organizovanou aktivitou) a zladenie s indikátormi EÚ po revízii HEPA (Q-029 v `ltksolutions/activity`).
- [ ] **Osobné aktivity – QR návštevy: otvorené otázky** – dátový model je v ADR-0004 (`docs/architecture/decisions/0004-qr-site-visits.md`). Ostáva: právny základ a prevádzkovateľ údajov, súhlas s tajomstvom uloženým v prehliadači, posúdenie obmedzenia počtu požiadaviek podľa IP adresy, overenie hranice presnosti GPS (100 m) v teréne, prahy pre nezvyčajné výkyvy a overenie odkazu na platbu.
- [ ] **Aktivita – definícia pravidelnosti** – na webe a v číselníku uvedená ako príklad (aspoň 1 pohybová aktivita týždenne v 4 zo 6 týždňov); presnú definíciu určí štát so zväzmi (Q-028 v `ltksolutions/activity`).

## Fáza 1 – prázdne miesta v dokumentácii

- [ ] `docs/api/endpoints/README.md` – Organizations, Activities, Qualifications, Consents, Catalogs, Public.
- [ ] `docs/domain/events/README.md` – udalosti Consent a Person.
- [ ] `docs/operations/` – prevádzka, monitoring, deployment.
