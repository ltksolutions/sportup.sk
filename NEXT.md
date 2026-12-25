# NEXT – otvorené úlohy

Krátky zoznam toho, čo je rozrobené alebo čaká na rozhodnutie. Pravdou je `git log`; pred tvrdením „toto je otvorené“ over, či sa to medzitým nevyriešilo. Hotové položky sa odtiaľto mažú a zapisujú do `CHANGELOG.md` a devlogu (`docs/devlog/`).

Posledná revízia: 25. 12. 2026

## Rozhodnúť

- [ ] **Športový pas v mobile – schváliť návrh** – aplikácia pre každého, motivácia a odmeny (pre mňa, pre nás, pre miesto), nastavenia zdieľania a kostra kampane sú v `docs/domain/sport-passport-app.md`. Doplnená motivácia pre obce, mestá, kraje a štát. Rozhodnuté: jedna spoločná aplikácia s Activity (A-01). Rozhodnúť A-02 až A-05 a A-12 až A-15, pri každej je odporúčanie. Právne otázky A-06 až A-11 po schválení doplniť do podkladu pre právnika. Pred použitím značky Good Idea Sport Slovakia v kampani overiť podmienky jej používania.
- [ ] **Termíny kampane na sociálnych sieťach** – všetkých osem carouselov je hotových podľa DS v2. `KALENDAR.md` určuje iba poradie, termíny zverejnenia určí Ján Letko.

## Čaká na právnika

Podklad s 11 otázkami je pripravený od 25. 12. 2026 mimo verejného repozitára. Odoslanie zabezpečí Ján Letko. Po odpovediach zapracovať do uvedených dokumentov.

**Športový pas a deti** (`docs/domain/sport-passport.md`)

- [ ] 1. Na akom právnom základe môže škola zapisovať športové aktivity žiaka a kto je prevádzkovateľom údajov (P-01).
- [ ] 2. Je primerané evidovať telesnú výchovu za každého žiaka a nevzniká z chýbajúcich hodín údaj o zdraví (P-03).
- [ ] 3. Od akého veku môže mať dieťa vlastné prihlásenie a čo smie robiť samo; vzťahuje sa na pas § 15 zákona č. 18/2018 Z. z. (P-02).
- [ ] 4. Stačí na zdieľanie pasu dieťaťa súhlas jedného zákonného zástupcu a ako postupovať pri nezhode (P-04).
- [ ] 5. Aký právny základ majú mať jednotlivé druhy zdieľania pasu (P-05).
- [ ] 6. Môžu byť v knižke výsledky telesných testov žiakov; návrh ich vynecháva (P-08).
- [ ] 7. Ako dlho uchovávať zoznam nahliadnutí do pasu (P-09).

**Výmaz údajov** (`docs/scenarios/10-data-erasure-request.md`)

- [ ] 8. Na akom základe môžu po žiadosti o výmaz ostať výsledky s kódom namiesto mena. Je to stále osobný údaj. Ukážkové dáta uvádzajú oprávnený záujem, ten však § 13 ods. 1 písm. f) zákona č. 18/2018 Z. z. vylučuje pre orgány verejnej moci pri plnení ich úloh. Posúdiť aj výnimky v § 23 ods. 4.

**QR návštevy** (`docs/architecture/decisions/0004-qr-site-visits.md`)

- [ ] 9. Spracúvajú sa pri návšteve osobné údaje, na akom základe a kto je prevádzkovateľom.
- [ ] 10. Treba súhlas na náhodný kód uložený v prehliadači (predpoklad: zákon č. 452/2021 Z. z., znenie neoverené).
- [ ] 11. Možno krátkodobo použiť IP adresu na obmedzenie počtu požiadaviek a ako dlho.

## Rozpracované

- [ ] **ČR – nadstavba Národního registru sportu** – stretnutie s ministrom 4. 12. 2026 o 9:30 (30 min). Podklady mimo verejného repozitára (rozdielová analýza, prezentácia 18 slajdov, financovanie z eurofondov, podklad k stratégii EK). Otvorené: schváliť v analýze návrhy (kapitola „Soulad s evropskou strategií“, odsek v manažérskom zhrnutí, typy aktivít a „Sport pro všechny: co změříme a kdo to organizuje“) a potom pregenerovať PDF; rozhodnúť žiadateľa (NSA, alebo kabinet ministra na ÚV); overiť u MMR ďalšiu výzvu IROP SC 1.1; zistiť české národné kontaktné miesto HEPA.
- [ ] **Športový pas osoby a digitálna športová žiacka knižka** – doménový popis je v `docs/domain/sport-passport.md` ako návrh. Obrazovka „Môj športový pas“ je schválená ako náčrt, telesná výchova sa eviduje za každého žiaka, dobrovoľníctvo a vzdelávanie sú v pase zo všetkých organizácií, týždne iba s telesnou výchovou sa uvádzajú zvlášť. Ostáva: odpovede právnika (otázky 1 až 7) a až potom text na web.
- [ ] **Aktivita – vlastný záznam pohybu** – pravidlá pre `self_tracked` (zdroje, minimálne trvanie, duplicita s organizovanou aktivitou) a zladenie s indikátormi EÚ po revízii HEPA (Q-029 v `ltksolutions/activity`).
- [ ] **Osobné aktivity – QR návštevy: otvorené otázky** – dátový model je v ADR-0004 (`docs/architecture/decisions/0004-qr-site-visits.md`). Ostáva: odpovede právnika (otázky 9 až 11), overenie hranice presnosti GPS (100 m) v teréne, prahy pre nezvyčajné výkyvy a overenie odkazu na platbu.
- [ ] **Aktivita – definícia pravidelnosti** – na webe a v číselníku uvedená ako príklad (aspoň 1 pohybová aktivita týždenne v 4 zo 6 týždňov); presnú definíciu určí štát so zväzmi (Q-028 v `ltksolutions/activity`).

## Fáza 1 – prázdne miesta v dokumentácii

- [ ] `docs/api/endpoints/README.md` – Organizations, Activities, Qualifications, Consents, Catalogs, Public.
- [ ] `docs/domain/events/README.md` – udalosti Consent a Person.
- [ ] `docs/operations/` – prevádzka, monitoring, deployment.
- [ ] Udalosť vzniku vzťahu zákonného zástupcu má v scenári 01 názov `LegalGuardianRelationCreated` a v scenári 08 `GuardianRelationshipEstablished`; zjednotiť pri doplnení udalostí Person.
