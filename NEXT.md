# NEXT – otvorené úlohy

Krátky zoznam toho, čo je rozrobené alebo čaká na rozhodnutie. Pravdou je `git log`; pred tvrdením „toto je otvorené“ over, či sa to medzitým nevyriešilo. Hotové položky sa odtiaľto mažú a zapisujú do `CHANGELOG.md` a devlogu (`docs/devlog/`).

Posledná revízia: 24. 12. 2026

## Rozhodnúť

- [ ] **Marketingové carousely podľa DS v2** – generátor a `P2` sú hotové. Ostáva pregenerovať `G1`, `P1`, `R1`–`R5` a opraviť texty: `G1` názvy druhov športu, slidy 10 (overiť NKÚ), 11 (vypustiť „nejde o náhradu, ale o doplnenie“) a 12 (ukážka, nie hotový systém, nová snímka portálu) · `P1` „polovica informácií je zastaraná“ je neoverené · `R1`, `R5` súhrnné údaje bez mien namiesto „anonymné“ · `KALENDAR.md` bez dátumov okolo konferencie 3. 9. 2026.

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
