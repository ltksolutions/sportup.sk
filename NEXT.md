# NEXT – otvorené úlohy

Krátky zoznam toho, čo je rozrobené alebo čaká na rozhodnutie. Pravdou je `git log`; pred tvrdením „toto je otvorené“ over, či sa to medzitým nevyriešilo. Hotové položky sa odtiaľto mažú a zapisujú do `CHANGELOG.md` a devlogu (`docs/devlog/`).

Posledná revízia: 26. 12. 2026

## Rozhodnúť

- [ ] **Termíny kampane na sociálnych sieťach** – všetkých osem carouselov je hotových podľa DS v2. `KALENDAR.md` určuje iba poradie, termíny zverejnenia určí Ján Letko.

## Osloviť

- [ ] **Ministerstvo zahraničných vecí** – podmienky používania značky Good Idea Slovakia pre názov Good Idea Sport Slovakia. Pred tvorbou vizuálov (rozhodol Ján Letko 26. 12. 2026).
- [ ] **Mesto Nová Baňa a Banskobystrický samosprávny kraj** – pilot, prípadne celý okres Žarnovica (vybral Ján Letko 26. 12. 2026). Zatiaľ neoslovené.
- [ ] **Štát** – nositeľ kampane a prevádzkovateľ tenkej centrálnej vrstvy (rozhodnuté 26. 12. 2026), udeľovanie titulu Aktívna obec, zdroj počtu obyvateľov k 1. 1. pre koeficient aktivity, námety na zmenu zákona Z-01 až Z-07.
- [ ] **Združenia samosprávy** – potvrdiť päť veľkostných skupín obcí a kritériá titulu.
- [ ] **Národné športové centrum** – nadväznosť ochutnávok na Európsky týždeň športu.

## Čaká na právnika

Podklad s 18 otázkami je pripravený od 25. 12. 2026 mimo verejného repozitára. Odoslanie zabezpečí Ján Letko. Po odpovediach zapracovať do uvedených dokumentov.

**Postup** (rozhodol Ján Letko 26. 12. 2026): riešenie aj kampane sa navrhujú do konca, otvorené právne otázky návrh neblokujú. Právnici sa vyjadria na záver. Kde bude potrebná zmena zákona, osloví sa príslušné ministerstvo. Právnym základom je primárne oprávnený záujem a zákonná povinnosť.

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

**Aplikácia a odmeny** (`docs/domain/sport-passport-app.md`)

- [ ] 12. Môže byť výhoda naviazaná na pravidelný pohyb bez toho, aby spochybnila dobrovoľnosť súhlasu (A-06).
- [ ] 13. Výhody od zdravotných poisťovní a zamestnávateľov: čo je prípustné (A-07).
- [ ] 14. Odmeny a odznaky pre deti a hranica voči marketingu zameranému na deti (A-08).
- [ ] 15. Žrebovanie o ceny; návrh ho nerobí (A-09).
- [ ] 16. Pas iba v telefóne bez overenej totožnosti: je prevádzkovateľ aplikácie prevádzkovateľom údajov (A-10).
- [ ] 17. Príspevok pre miesto a spolufinancovanie z verejných zdrojov: aké pravidlá platia (A-11).
- [ ] 18. Ktoré údaje sa pri prihlásení cez eID smú prevziať z registra (obec trvalého pobytu, rok narodenia) a na akom základe (A-16).

## Rozpracované

- [ ] **Kampaň Good Idea Sport Slovakia** – návrh v `marketing/kampan/good-idea-sport-slovakia.md`: posolstvá pre ľudí a inštitúcie, tri vlny (pilot, kraj, Slovensko), rok kampane, balík pre obec, kanály, meranie koeficientom aktivity. Ján Letko 26. 12. 2026 rozhodol: nositeľom je štát, kampaň sa začne až po pilote, tvárou sú obyčajní ľudia. Ostáva: podtitul (K-02), poradie krajov (K-06), naceniť náklady. Ďalší krok: text na web.
- [ ] **Model odmien** – návrh v `docs/domain/entities/rewards.md` a scenár 13. Obsahuje pravidlá vlastného záznamu, odznaky, zbierky, partie, výhody, cieľ miesta, koeficient aktivity (počet obyvateľov / počet aktívnych obyvateľov, určil Ján Letko 26. 12. 2026) a kritériá titulu Aktívna obec. Ján Letko 26. 12. 2026 súhlasil s odporúčaniami R-01 až R-05: aktívny obyvateľ má overený rytmus, deti sa počítajú so súhlasom zákonného zástupcu, päť veľkostných skupín. Ostáva: prahy titulu po pilote.
- [ ] **Mapa právnych základov a návrhy zmien zákona** – pracovný návrh v `docs/gdpr/legal-basis-map.md`: 18 spracovaní s právnym základom dnes a po zmene zákona, dva varianty prevádzkovateľa, sedem námetov na zmenu zákona (Z-01 až Z-07). Rozhodnuté 26. 12. 2026: kto údaj vkladá, ten zaň zodpovedá; tenkú centrálnu vrstvu má ministerstvo. Rozsah pilotu pred zmenou zákona je schválený: stupne 0 a 1 a údaje mesta, klubov a škôl naplno, stupeň 2 iba pre dobrovoľníkov. Test oprávneného záujmu pre kluby, zväzy a partnerov je v `docs/gdpr/legitimate-interest-test.md` (otázky OZ-1 až OZ-5). Ostáva: posúdenie právnikom na záver.
- [ ] **Športový pas v mobile** – návrh v `docs/domain/sport-passport-app.md` schválil Ján Letko 25. 12. 2026 ako smer: jedna spoločná aplikácia s Activity, odmeny bez bodov (pre mňa, pre nás, pre miesto), motivácia pre obce, mestá, kraje a štát, kampaň Good Idea Sport Slovakia. Pilot: Nová Baňa a Banskobystrický samosprávny kraj. Stránka `website/sportovy-pas.html` je na webe. Oslovenia sú v časti Osloviť. Právne otázky 12 až 18 sa posúdia na záver. Náčrt šiestich obrazoviek je schválený a opísaný v návrhu.
- [ ] **ČR – nadstavba Národního registru sportu** – stretnutie s ministrom 4. 12. 2026 o 9:30 (30 min). Podklady mimo verejného repozitára (rozdielová analýza, prezentácia 18 slajdov, financovanie z eurofondov, podklad k stratégii EK). Otvorené: schváliť v analýze návrhy (kapitola „Soulad s evropskou strategií“, odsek v manažérskom zhrnutí, typy aktivít a „Sport pro všechny: co změříme a kdo to organizuje“) a potom pregenerovať PDF; rozhodnúť žiadateľa (NSA, alebo kabinet ministra na ÚV); overiť u MMR ďalšiu výzvu IROP SC 1.1; zistiť české národné kontaktné miesto HEPA.
- [ ] **Športový pas osoby a digitálna športová žiacka knižka** – doménový popis je v `docs/domain/sport-passport.md` ako návrh. Obrazovka „Môj športový pas“ je schválená ako náčrt, telesná výchova sa eviduje za každého žiaka, dobrovoľníctvo a vzdelávanie sú v pase zo všetkých organizácií, týždne iba s telesnou výchovou sa uvádzajú zvlášť. Ostáva: text na web. Právne otázky 1 až 7 sa posúdia na záver.
- [ ] **Aktivita – vlastný záznam pohybu** – pravidlá pre `self_tracked` (zdroje, minimálne trvanie, duplicita s organizovanou aktivitou) a zladenie s indikátormi EÚ po revízii HEPA (Q-029 v `ltksolutions/activity`).
- [ ] **Osobné aktivity – QR návštevy: otvorené otázky** – dátový model je v ADR-0004 (`docs/architecture/decisions/0004-qr-site-visits.md`). Ostáva: overenie hranice presnosti GPS (100 m) v teréne, prahy pre nezvyčajné výkyvy a overenie odkazu na platbu.
- [ ] **Aktivita – definícia pravidelnosti** – na webe a v číselníku uvedená ako príklad (aspoň 1 pohybová aktivita týždenne v 4 zo 6 týždňov); presnú definíciu určí štát so zväzmi (Q-028 v `ltksolutions/activity`).
- [ ] **Karusel A1 Športový pas** – 11 slidov a texty pre tri siete sú v `marketing/social/`. Termín nie je určený. Pred zverejnením overiť podmienky značky Good Idea Sport Slovakia.

## Fáza 1 – prázdne miesta v dokumentácii

- [ ] `docs/api/endpoints/README.md` – Organizations, Activities, Qualifications, Consents, Catalogs, Public.
- [ ] `docs/domain/events/README.md` – udalosti Consent a Person.
- [ ] `docs/operations/` – prevádzka, monitoring, deployment.
- [ ] Udalosť vzniku vzťahu zákonného zástupcu má v scenári 01 názov `LegalGuardianRelationCreated` a v scenári 08 `GuardianRelationshipEstablished`; zjednotiť pri doplnení udalostí Person.
