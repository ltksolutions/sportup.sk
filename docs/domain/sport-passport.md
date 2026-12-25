# Športový pas osoby a digitálna športová žiacka knižka

> **Návrh na pripomienkovanie** (ROADMAP, Fáza 2). Športový pas je prehľad jednej osoby poskladaný zo záznamov, ktoré v SportUp už existujú. Nie je to nová evidencia ani nový register.

Právne otázky tohto návrhu nie sú posúdené právnikom. Sú zhrnuté v časti [Otvorené otázky](#otvorené-otázky) a do ich vyriešenia platí všetko nižšie iba ako návrh.

## Účel

Človek prejde športom mnohými rolami: školský krúžok, klub, súťaže, neskôr tréner, rozhodca, dobrovoľník alebo funkcionár. Dnes má o tom každá organizácia svoj kúsok a človek sám nemá nič.

Športový pas dáva tieto kúsky dohromady **pre samotnú osobu**:

- kde a v akej role pôsobila a pôsobí,
- akých aktivít sa zúčastnila a ako pravidelne sa hýbe,
- aké kvalifikácie získala.

**Digitálna športová žiacka knižka** je školská časť pasu. Ukazuje, čo o pohybe žiaka zapísala škola: krúžky, školské súťaže a telesnú výchovu.

## Zásady

1. **Pas je pohľad, nie zdroj.** Do pasu sa nič nezapisuje. Každý riadok má pôvod v zázname `Affiliation`, v účasti na `Activity` alebo v `Qualification` a uvádza organizáciu, ktorá ho zapísala. Oprava sa robí v zdroji.
2. **Pas patrí osobe.** Vidí ho osoba sama, pri maloletom zákonný zástupca. Organizácia vidí iba to, čo sama zapísala, alebo to, čo jej osoba výslovne zdieľa.
3. **Štát pas nevidí.** Výstupy pre štát a samosprávu sa nemenia: štát dostáva pseudonymizované záznamy o aktivitách (kód namiesto mena), samospráva súhrnné údaje. Pas k nim nič nepridáva.
4. **Pas nie je verejný.** Nemá verejný profil, rebríčky ani porovnanie s inými osobami.
5. **Citlivé záznamy do pasu nepatria.** Zdravie, antidoping, disciplinárne konania a financie majú vlastné účely a prísnejší prístup.
6. **Vlastné záznamy sú oddelené.** To, čo zapísal organizátor, a to, čo si osoba zapísala sama (`recorded_by: self`), sa v pase nikdy nezlieva do jedného čísla bez rozlíšenia.

## Z čoho sa pas skladá

| Časť pasu | Zdroj | Čo ukazuje |
|---|---|---|
| Roly v čase | [`Affiliation`](entities/affiliation.md) (projekcia `person_timeline`) | rola, organizácia, šport, od kedy do kedy |
| Aktivity | [`Activity`](entities/activity.md) a účasť osoby ([`EventParticipation`](entities/event-participation.md)) | typ, šport, dátum, trvanie, miesto, organizátor |
| Pravidelnosť | vypočítaná z pohybových aktivít | v koľkých týždňoch sa osoba hýbala |
| Kvalifikácie | [`Qualification`](entities/qualification.md) | licencie a certifikáty s platnosťou |
| Vlastné záznamy | `Activity` typu `self_tracked` | dobrovoľný záznam z aplikácie, hodiniek alebo QR kódu na mieste |

Pas zobrazuje aktivity týchto skupín z číselníka [`activities.md`](../catalogs/activities.md): Tréning, Zápas a pretek, Cvičenie a pohyb, Rozhodovanie a kontrola (bez antidopingovej kontroly), Organizácia a dobrovoľníctvo, Vzdelávanie a rozvoj.

### Dobrovoľníctvo a vzdelávanie

Rozhodnutie Jána Letka z 25. 12. 2026: dobrovoľníctvo a vzdelávanie patria do pasu **zo všetkých organizácií**, ktoré ich zapísali, nielen zo športových klubov a zväzov. Na zobrazenie v pase netreba osobitný súhlas, lebo pas ukazuje osobe jej vlastné údaje.

- Zapisuje ich organizátor cez certifikovanú aplikáciu: zväz, klub, škola, obec, VÚC alebo usporiadateľ podujatia.
- Právny základ samotného zápisu sa tým nemení. Registrácia dobrovoľníka na podujatí je v katalógu účelov na základe súhlasu (`REG-DOBROVOLNIK-001`).
- Zdieľanie s inou organizáciou je stále samostatný súhlas.
- Do pravidelnosti pohybu sa nepočítajú, v číselníku nie sú pohybové.

### Čo do pasu nepatrí

| Záznam | Dôvod |
|---|---|
| Starostlivosť o zdravie (`medical`), účely ZDR-* | údaje o zdraví, osobitná kategória |
| Antidopingová kontrola (`doping_control`) | citlivé, vlastný režim |
| Disciplinárne konania a tresty, účely DIS-* | vlastný účel a prístup |
| Platby, príspevky, dotácie, účely FIN-* | financie nie sú športová dráha |
| Dar, sponzoring, fanúšikovia | podpora športu, nie vlastná športová činnosť (návrh) |
| Návšteva cez QR kód bez pripísania k osobe | záznam o mieste, osobu neobsahuje ([ADR-0004](../architecture/decisions/0004-qr-site-visits.md)) |
| Aktivita bez organizátora evidovaná iba počtom | osobu neobsahuje (scenár 07) |

Tieto záznamy osoba naďalej uvidí v prehľade vlastných údajov podľa práva na prístup. Iba nie sú súčasťou pasu, a teda ani toho, čo sa dá z pasu zdieľať.

## Časová os

Časová os je zoznam **úsekov**. Úsek vzniká z jednej afiliácie: rola v organizácii a športe od `valid_from` do `valid_to`. K úseku sa priraďujú aktivity, ktoré v ňom organizácia zapísala.

Príklad (vymyslená osoba z [`person.md`](entities/person.md)):

| Obdobie | Rola | Organizácia | Šport | Časť pasu |
|---|---|---|---|---|
| 2001 – 2007 | účastníčka krúžku | základná škola | atletika | školská |
| 2006 – 2011 | amatérska športovkyňa | športový klub | atletika | klubová |
| 2019 – 2019 | dobrovoľníčka | organizátor behu | beh | podujatia |
| 2022 – trvá | trénerka mládeže | základná škola | atletika | školská |
| 2024 – trvá | amatérska športovkyňa | športový klub | futbal, futsal | klubová |

Pravidlá:

- Úseky sa môžu prekrývať. Osoba môže byť v tom istom čase hráčkou, trénerkou aj dobrovoľníčkou.
- Úsek sa nikdy nemaže preto, že sa skončil. Aktuálnosť sa odvodzuje z dátumov.
- Prestup je koniec jedného úseku a začiatok druhého ([ADR-0002](../architecture/decisions/0002-saga-pattern-for-transfers.md)).
- Pozastavená afiliácia ostáva v pase ako úsek s vyznačenou prestávkou. Dôvod pozastavenia sa nezobrazuje.
- Pred spustením systému pas obsahuje iba to, čo organizácie doplnia hromadným importom. Prázdne roky neznamenajú, že osoba nešportovala.

## Pravidelnosť v pase

Pas počíta pravidelnosť z **pohybových** aktivít osoby (stĺpec Pohybová v číselníku). Ukazuje týždne, v ktorých mala osoba aspoň jednu pohybovú aktivitu.

- Pravidlo výpočtu je rovnaké ako pri ukazovateli pre štát. Dnes je iba príkladom: aspoň jedna pohybová aktivita týždenne v 4 zo 6 posledných týždňov. Presnú definíciu určí štát so zväzmi (Q-028 v repozitári `ltksolutions/activity`).
- Pas uvádza zvlášť týždne s aktivitou od organizátora a týždne iba s vlastným záznamom.
- Telesná výchova sa žiakovi do pravidelnosti počíta. Týždne, v ktorých mal iba telesnú výchovu, pas uvádza zvlášť (rozhodol Ján Letko 25. 12. 2026). Inak by bol počas školského roka pravidelne aktívny takmer každý žiak a ukazovateľ by nič nehovoril o pohybe mimo vyučovania.
- Štát dostáva telesnú výchovu iba súhrnne, preto sa pravidelnosť žiaka v pase môže líšiť od údaja v štatistike štátu.
- Výsledok je informácia pre osobu. Nie je to hodnotenie, známka ani podmienka na čokoľvek. Organizácii sa odovzdá iba vtedy, keď ho osoba sama zdieľa.
- Pas je projekcia. Keď sa definícia zmení, prepočíta sa aj spätne.

Rovnakú aktivitu môže zapísať organizátor aj osoba sama. Pravidlá pre takú duplicitu sú otvorené (`NEXT.md`, vlastný záznam pohybu). Do ich určenia má v pase prednosť záznam organizátora.

## Digitálna športová žiacka knižka

Knižka je školská časť pasu žiaka od materskej po vysokú školu. Obsahuje záznamy, ktoré zapísala **škola** cez svoj certifikovaný systém:

| Záznam | Typ aktivity | Na úrovni |
|---|---|---|
| Školský krúžok | `training`, `exercise`, `course` | žiaka (prihlásení a prítomní) |
| Školská súťaž | `match` (neoficiálne organizovaná) | žiaka (účastníci) |
| Telesná výchova | `school_pe` | žiaka (tí, ktorí cvičili) |

Čo knižka **neobsahuje**: známky a hodnotenie z telesnej výchovy, oslobodenie od telesnej výchovy a iné údaje o zdraví, telesné miery, výsledky telesných testov, poznámky o správaní.

### Telesná výchova za každého žiaka

Rozhodnutie Jána Letka z 25. 12. 2026: telesná výchova sa v knižke eviduje za každého žiaka, nie iba za triedu. Platí s výhradou právneho posúdenia (P-01, P-03).

Návrh pravidiel k tomuto rozhodnutiu:

- Škola zapíše hodinu raz a k nej žiakov, ktorí cvičili. Zdrojom je školský systém, učiteľ nič neopisuje druhýkrát.
- **Kto necvičil, nemá záznam.** Neuvádza sa neprítomnosť ani jej dôvod. Dôvod by mohol prezradiť údaj o zdraví.
- Pas nevypisuje „chýbajúce“ hodiny a neporovnáva žiaka s triedou.
- Zákonný zástupca vidí hodiny svojho dieťaťa, nie zoznam triedy.

Zostáva riziko: z dlhodobo chýbajúcich hodín sa dá oslobodenie odhadnúť. Preto sa hodiny telesnej výchovy nezdieľajú jednotlivo a pravidelnosť sa v zdieľanom súhrne neuvádza, ak o to osoba alebo zákonný zástupca výslovne nepožiada.

Pravidlá knižky:

- **Škola vidí iba školskú časť.** Klubové aktivity, vlastné záznamy ani kvalifikácie žiaka nevidí, pokiaľ jej ich zákonný zástupca nezdieľa.
- **Zákonný zástupca vidí celý pas dieťaťa**, teda aj knižku.
- **Zmena školy.** Záznamy pôvodnej školy ostávajú v pase žiaka. Nová škola ich nevidí automaticky.
- **Koniec školy.** Škola stráca prístup k pasu. Vlastné záznamy si uchováva podľa svojich lehôt.
- **Štát** dostáva zo školskej telesnej výchovy naďalej iba súhrnné počty, tak ako to uvádza číselník aktivít. Evidencia za žiaka slúži jeho pasu.

## Kto čo vidí

| Kto | Čo vidí | Na základe čoho |
|---|---|---|
| Plnoletá osoba | celý svoj pas | je to prehľad jej vlastných údajov |
| Zákonný zástupca | celý pas maloletého | vzťah zákonného zástupcu, do dovŕšenia 18 rokov |
| Maloletý sám | svoj pas na čítanie (návrh, pozri P-02) | účet zriadený zákonným zástupcom |
| Škola | školskú časť: to, čo sama zapísala | je zdrojom týchto záznamov |
| Klub, zväz, iný organizátor | to, čo sám zapísal | je zdrojom týchto záznamov |
| Príjemca zdieľania | iba zdieľaný rozsah, do konca platnosti | súhlas osoby alebo zákonného zástupcu |
| Štát | pas nevidí; dostáva pseudonymizované záznamy o aktivitách | bez zmeny oproti stránke Aktivita |
| Samospráva | pas nevidí; dostáva súhrnné údaje | bez zmeny |
| Verejnosť | nič | pas nie je verejný |

Každé nahliadnutie do pasu inou osobou než jeho držiteľom sa zapisuje. Držiteľ, a pri maloletom zákonný zástupca, vidí zoznam: kto, kedy a v akom rozsahu.

## Maloletí

Vychádza z pravidiel v [`person.md`](entities/person.md):

- Za maloletého koná zákonný zástupca. Súhlasy udeľuje on.
- Vlastný záznam pohybu (`self_tracked`) dieťaťa vzniká iba so súhlasom zákonného zástupcu.
- Vzťah zákonného zástupcu má začiatok a koniec. Keď zanikne, zaniká aj prístup k pasu.

**Dovŕšenie 18 rokov:**

1. Prístup zákonného zástupcu sa končí v deň 18. narodenín, bez žiadosti.
2. Osoba dostane výzvu potvrdiť súhlasy (už dnes v `person.md`).
3. Zdieľania, ktoré udelil zákonný zástupca, sa končia, ak ich osoba nepotvrdí (návrh lehoty: 60 dní, ako pri novej verzii účelu).
4. História z detstva ostáva v pase a patrí osobe. Zákonný zástupca ju uvidí znova iba vtedy, keď mu ju osoba zdieľa.

**Vlastný prístup dieťaťa.** Zákon č. 18/2018 Z. z. v § 15 viaže súhlas v súvislosti so službami informačnej spoločnosti na vek 16 rokov; mladším ho poskytuje alebo schvaľuje zákonný zástupca. Návrh: od 16 rokov môže mať žiak vlastné prihlásenie a pas čítať, zdieľať ho môže stále iba zákonný zástupca. Či sa § 15 na pas vzťahuje a či umožniť čítanie aj mladším, je otvorené (P-02).

## Zdieľanie a export

Zdieľanie je vždy súhlas podľa [ADR-0003](../architecture/decisions/0003-granular-consent.md): jedna osoba, jeden účel, jeden príjemca, s koncom platnosti.

| Rozsah | Obsah |
|---|---|
| `summary` | športy, organizácie a roky; pravidelnosť (áno alebo nie) iba na výslovnú voľbu |
| `timeline` | roly v čase a platné kvalifikácie |

Jednotlivé aktivity (dátum, miesto) sa v prvej verzii nezdieľajú vôbec.

- **Jednorazové preukázanie:** krátkodobý overovací odkaz alebo QR kód, rovnaký mechanizmus ako v scenári 04. Príklad: nový klub pri nábore.
- **Trvalejšie zdieľanie:** súhlas pre konkrétnu organizáciu s koncom platnosti. Príklad: škola na jeden školský rok.
- **Odvolanie:** kedykoľvek; príjemca stráca prístup okamžite. To, čo si príjemca medzitým prevzal do vlastnej evidencie, pas späť nevezme.
- **Export:** osoba si pas stiahne ako dokument alebo dáta. Je to jej vlastný úkon, nie zdieľanie.

Účely pre zdieľanie pasu v katalógu účelov zatiaľ nie sú. Ich doplnenie prejde bežným postupom zmeny účelu (P-05).

## Oprava, námietka, výmaz

- **Záznam organizátora** osoba neupravuje. Podá k nemu námietku, ktorá ide zdrojovej organizácii. Do vybavenia je záznam v pase označený ako sporný.
- **Vlastný záznam** osoba upraví alebo zmaže sama. Odvolaním súhlasu so zdieľaním pohybu zmiznú vlastné záznamy z pasu aj zo štatistík.
- **Výmaz** (scenár 10): pas sa zruší a znova sa nevytvára. Čo po výmaze ostáva v zdrojových evidenciách s kódom namiesto mena, rieši scenár 10 a otvorená právna otázka v `NEXT.md`.
- **Zlúčenie duplicitných osôb:** pas sa prepočíta pre výslednú osobu.
- **Úmrtie** (scenár 05): pas sa uzavrie a prístup iných osôb sa končí.

## Technický náčrt

Pas je projekcia nad úložiskom udalostí a nad záznamami aktivít ([`../api/projections.md`](../api/projections.md)). Dá sa kedykoľvek zahodiť a vypočítať znova.

Projekcia reaguje na udalosti afiliácií a kvalifikácií, na zápis a opravu účasti na aktivite, na udelenie a odvolanie súhlasu, na vznik a zánik vzťahu zákonného zástupcu, na `PersonsMerged`, `PersonDeceased` a `PersonalDataPseudonymized`.

```json
{
  "person_id": "550e8400-e29b-41d4-a716-446655440000",
  "generated_at": "2026-12-24T09:00:00Z",
  "periods": [
    {
      "source": "affiliation",
      "affiliation_id": "a3f8b9d0-1234-5678-90ab-cdef01234567",
      "role_code": "amatersky_sportovec",
      "organization_id": "7c3a9f1e-...",
      "sport_code": "SK-FTB",
      "valid_from": "2024-08-01",
      "valid_to": null,
      "part": "club"
    }
  ],
  "regularity": {
    "definition": "example-4-of-6-weeks",
    "window_weeks": 6,
    "active_weeks_organizer": 4,
    "active_weeks_school_pe_only": 0,
    "active_weeks_self_only": 1,
    "is_regular": true
  },
  "qualifications": [
    { "qualification_id": "q1234567-...", "qualification_type": "coach_uefa_b", "status": "active" }
  ]
}
```

Náčrt rozhrania (detail príde do dokumentácie API):

```
GET    /v1/my/passport
GET    /v1/my/passport/activities?from=&to=
GET    /v1/my/passport/access-log
GET    /v1/my/passport/export
POST   /v1/my/passport/shares
DELETE /v1/my/passport/shares/{share_id}
GET    /v1/my/wards/{person_id}/passport
```

## Obrazovka „Môj športový pas“

Návrh pre mobil od 390 px, dotykové ciele aspoň 44 px. Zhora nadol:

1. **Hlavička:** meno, rok narodenia, prepínač „Môj pas“ a pas dieťaťa (iba zákonný zástupca).
2. **Teraz:** aktuálne roly, každá s organizáciou a športom.
3. **Pravidelnosť:** posledných 6 týždňov ako šesť kruhov. Plný kruh je týždeň s aktivitou od organizátora, polovičný je týždeň iba s telesnou výchovou, obrys je týždeň iba s vlastným záznamom, prázdny je týždeň bez pohybu. Pod tým veta, nie skóre.
4. **Časová os:** úseky od najnovšieho, s rokmi a časťou pasu (škola, klub, podujatia).
5. **Kvalifikácie:** názov, vydavateľ, platnosť.
6. **Zdieľanie:** komu, v akom rozsahu, dokedy; tlačidlo Zrušiť pri každom.
7. **Kto si pas pozrel:** posledné nahliadnutia.
8. **Pätička:** Stiahnuť pas, Nahlásiť chybu v zázname.

Obrazovka je návrh konceptu, nie hotová aplikácia.

## Otvorené otázky

| Č. | Otázka | Kto rozhodne |
|---|---|---|
| P-01 | Na akom právnom základe škola zapisuje krúžky, súťaže a telesnú výchovu do SportUp a kto je prevádzkovateľom týchto údajov. | právnik |
| P-02 | Od akého veku môže mať dieťa vlastné prihlásenie a čo smie robiť samo (čítať, zdieľať). Vzťahuje sa na pas § 15 zákona č. 18/2018 Z. z.? | právnik |
| P-03 | Telesná výchova sa eviduje za každého žiaka (rozhodnuté 25. 12. 2026). Ostáva posúdiť primeranosť takého záznamu a či z chýbajúcich hodín nevzniká údaj o zdraví. | právnik |
| P-04 | Viac zákonných zástupcov: stačí na zdieľanie súhlas jedného? Ako postupovať, keď sa nezhodnú. | právnik |
| P-05 | Nové účely pre zdieľanie pasu (so školou, s klubom, jednorazové preukázanie) a ich právny základ. | Ján Letko, právnik |
| P-06 | Rozhodnuté 25. 12. 2026: dobrovoľníctvo a vzdelávanie patria do pasu zo všetkých organizácií. | — |
| P-07 | Vyriešené 25. 12. 2026: materská škola je v číselníku typov organizácií (`skola_materska`). | — |
| P-08 | Majú sa do knižky dostať výsledky telesných testov žiakov? Návrh ich vynecháva. | Ján Letko, právnik |
| P-09 | Ako dlho sa uchováva zoznam nahliadnutí do pasu. | právnik |
| P-10 | Rozhodnuté 25. 12. 2026: týždne iba s telesnou výchovou sa počítajú a pas ich uvádza zvlášť. Či ich započíta aj ukazovateľ pre štát, určí definícia pravidelnosti (Q-028). | — |

## Referencie

- [`sport-passport-app.md`](sport-passport-app.md) — návrh aplikácie pre každého, motivácia a odmeny
- [`entities/person.md`](entities/person.md) — maloletí, zákonní zástupcovia
- [`entities/affiliation.md`](entities/affiliation.md) — roly v čase
- [`entities/activity.md`](entities/activity.md), [`../catalogs/activities.md`](../catalogs/activities.md) — aktivity a pravidelnosť
- [`entities/qualification.md`](entities/qualification.md) — kvalifikácie
- [ADR-0003](../architecture/decisions/0003-granular-consent.md) — granulárny súhlas
- [ADR-0004](../architecture/decisions/0004-qr-site-visits.md) — QR návštevy a `self_tracked`
- Scenáre [01](../scenarios/01-youth-registration.md), [04](../scenarios/04-commercial-verification.md), [05](../scenarios/05-death-cascade.md), [10](../scenarios/10-data-erasure-request.md)
- Zákon č. 18/2018 Z. z. o ochrane osobných údajov, § 15 — [Slov-Lex](https://www.slov-lex.sk/pravne-predpisy/SK/ZZ/2018/18/20260818#paragraf-15)
