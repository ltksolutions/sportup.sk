# NEXT – otvorené úlohy

Krátky zoznam toho, čo je rozrobené alebo čaká na rozhodnutie. Pravdou je `git log`; pred tvrdením „toto je otvorené“ over, či sa to medzitým nevyriešilo. Hotové položky sa odtiaľto mažú a zapisujú do `CHANGELOG.md` a devlogu (`docs/devlog/`).

Posledná revízia: 25. 12. 2026

## Rozhodnúť

- [ ] **Termíny kampane na sociálnych sieťach** – všetkých osem carouselov je hotových podľa DS v2. `KALENDAR.md` určuje iba poradie, termíny zverejnenia určí Ján Letko.

## Rozpracované

- [ ] **ČR – nadstavba Národního registru sportu** – stretnutie s ministrom 4. 12. 2026 o 9:30 (30 min). Podklady mimo verejného repozitára (rozdielová analýza, prezentácia 18 slajdov, financovanie z eurofondov, podklad k stratégii EK). Otvorené: schváliť v analýze návrhy (kapitola „Soulad s evropskou strategií“, odsek v manažérskom zhrnutí, typy aktivít a „Sport pro všechny: co změříme a kdo to organizuje“) a potom pregenerovať PDF; rozhodnúť žiadateľa (NSA, alebo kabinet ministra na ÚV); overiť u MMR ďalšiu výzvu IROP SC 1.1; zistiť české národné kontaktné miesto HEPA.
- [ ] **Športový pas osoby a digitálna športová žiacka knižka** – doménový popis je v `docs/domain/sport-passport.md` ako návrh. Obrazovka „Môj športový pas“ je schválená ako náčrt, telesná výchova sa eviduje za každého žiaka, dobrovoľníctvo a vzdelávanie sú v pase zo všetkých organizácií. Ostáva: rozhodnúť otvorené otázky P-01 až P-05 a P-08 až P-10 (právny základ zápisu školou, vek pre vlastný prístup dieťaťa, primeranosť evidencie telesnej výchovy za žiaka a jej podiel na pravidelnosti, viac zákonných zástupcov, nové účely pre zdieľanie) a až potom text na web.
- [ ] **Stránka Číselníky – typy organizácií** – dokumentácia má 40 typov. Na webe chýba materská škola a centrum voľného času a text uvádza približne 35. Znenie schváli Ján Letko.
- [ ] **Aktivita – vlastný záznam pohybu** – pravidlá pre `self_tracked` (zdroje, minimálne trvanie, duplicita s organizovanou aktivitou) a zladenie s indikátormi EÚ po revízii HEPA (Q-029 v `ltksolutions/activity`).
- [ ] **Výmaz údajov – právny základ historických výsledkov** – po žiadosti o výmaz ostávajú výsledky s kódom namiesto mena (scenár 10). Je to stále osobný údaj. Ukážkové dáta uvádzajú oprávnený záujem; či stačí, má posúdiť právnik.
- [ ] **Osobné aktivity – QR návštevy: otvorené otázky** – dátový model je v ADR-0004 (`docs/architecture/decisions/0004-qr-site-visits.md`). Ostáva: právny základ a prevádzkovateľ údajov, súhlas s tajomstvom uloženým v prehliadači, posúdenie obmedzenia počtu požiadaviek podľa IP adresy, overenie hranice presnosti GPS (100 m) v teréne, prahy pre nezvyčajné výkyvy a overenie odkazu na platbu.
- [ ] **Aktivita – definícia pravidelnosti** – na webe a v číselníku uvedená ako príklad (aspoň 1 pohybová aktivita týždenne v 4 zo 6 týždňov); presnú definíciu určí štát so zväzmi (Q-028 v `ltksolutions/activity`).

## Fáza 1 – prázdne miesta v dokumentácii

- [ ] `docs/api/endpoints/README.md` – Organizations, Activities, Qualifications, Consents, Catalogs, Public.
- [ ] `docs/domain/events/README.md` – udalosti Consent a Person.
- [ ] `docs/operations/` – prevádzka, monitoring, deployment.
- [ ] Udalosť vzniku vzťahu zákonného zástupcu má v scenári 01 názov `LegalGuardianRelationCreated` a v scenári 08 `GuardianRelationshipEstablished`; zjednotiť pri doplnení udalostí Person.
