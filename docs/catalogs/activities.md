# Číselník: Typy aktivít

> Aktivita je **merná jednotka** SportUp.sk. Nemeriame len, kto je registrovaný, ale ako často sa ľudia skutočne hýbu a ako sa využívajú športoviská. Použité v `Activity.activity_type`.

**20 typov v 8 skupinách.** Zoznam je zhodný s [activity.sportup.sk](https://activity.sportup.sk/aktivity) (rozhodnutia: ADR-015 a ADR-016 zo 16. 11. 2026 a ADR-017 z 2. 12. 2026 v repozitári `ltksolutions/activity`).

Nezamieňať s číselníkom [`sport-roles.md`](sport-roles.md): ten obsahuje **druhy športovej činnosti osôb** (roly: tréner, rozhodca, dobrovoľník…), nie typy aktivít.

## Čo je aktivita

Udalosť v čase, ktorú zapisuje ten, kto šport organizuje: zväz, klub, škola, obec, VÚC, fitness centrum alebo organizátor podujatia, vždy cez certifikovanú aplikáciu. Každá aktivita má:

| Pole | Význam |
|---|---|
| `activity_type` | typ z tabuľky nižšie |
| `occurred_at`, `duration_minutes` | kedy a ako dlho |
| `facility_id` | kde: športovisko z katalógu SportUp.sk (základ pre vyťaženosť športovísk) |
| `sport_code` | šport z [`sports.md`](sports.md) |
| `participants` | kto, a v akej roli z [`sport-roles.md`](sport-roles.md) |
| `organizer_id` | kto aktivitu organizuje a zapísal |
| `recorded_by` | `organizer` (zapísal organizátor cez certifikovanú aplikáciu) alebo `self` (zapísala osoba sama, dobrovoľne); štatistiky ich uvádzajú oddelene |

## Typy aktivít

| Kód | Typ | Skupina | Pohybová | Popis |
|---|---|---|---|---|
| `training` | Tréning | Tréning | áno | kondičný, technický, taktický, regeneračný |
| `camp` | Tábor a sústredenie | Tréning | áno | viacdňový program s ubytovaním a dozorom; pri deťoch safeguarding |
| `match` | Zápas a pretek | Zápas a pretek | áno | účasť hráča, pretekára alebo člena družstva; zápas či pretek určuje šport |
| `exercise` | Cvičenie a pohyb | Cvičenie a pohyb | áno | pravidelné aj príležitostné cvičenie mimo súťaží, ktoré zapisuje organizátor: joga, fitness, beh v skupine |
| `course` | Kurz a lekcia | Cvičenie a pohyb | áno | opakovaná lekcia s lektorom: plávanie, cvičenie seniorov, zdravotné cvičenie |
| `school_pe` | Školská telesná výchova | Cvičenie a pohyb | áno | hodina telesnej výchovy; zapisuje škola, v pase za každého žiaka, pre štát len súhrnné počty |
| `public_event` | Podujatie pre verejnosť | Cvičenie a pohyb | áno | nesúťažné podujatie: beh pre všetkých, cyklojazda, slet, Európsky týždeň športu |
| `hiking` | Turistika | Cvičenie a pohyb | áno | turistika, cykloturistika, pohyb v prírode – s oddielom aj individuálne |
| `self_tracked` | Vlastný záznam | Cvičenie a pohyb | áno | beh, bicykel, chôdza, aktívna doprava z aplikácie alebo hodiniek; **len dobrovoľne**, dá sa vypnúť a zmazať |
| `referee` | Rozhodca | Rozhodovanie a kontrola | áno | rozhodovanie zápasu alebo preteku |
| `delegate` | Delegát | Rozhodovanie a kontrola | nie | práca delegáta zápasu vrátane hodnotenia rozhodcu |
| `doping_control` | Antidopingová kontrola | Rozhodovanie a kontrola | nie | priebeh a výsledok kontroly; **citlivé**, bez zdravotných údajov |
| `organizer` | Organizácia podujatia | Organizácia a dobrovoľníctvo | nie | riaditeľ pretekov, usporiadateľ, technický delegát podujatia; aj za odmenu |
| `volunteering` | Dobrovoľníctvo | Organizácia a dobrovoľníctvo | nie | pomoc pri podujatí, v klube, usporiadateľská služba bez odmeny |
| `education` | Vzdelávanie | Vzdelávanie a rozvoj | nie | kurzy, semináre, antidopingové školenia |
| `mentoring` | Mentoring | Vzdelávanie a rozvoj | nie | štruktúrované stretnutie mentora a mentee |
| `medical` | Starostlivosť o zdravie | Starostlivosť o zdravie | nie | prehliadky, ošetrenia, fyzioterapia; **citlivé údaje** |
| `donation` | Dar | Podpora a fanúšikovia | nie | dar, 2 % z dane, crowdfunding |
| `sponsorship` | Sponzoring | Podpora a fanúšikovia | nie | sponzorská aktivácia, kampane |
| `fans` | Fanúšikovia | Podpora a fanúšikovia | nie | návšteva podujatia, hlasovanie, kvíz |

**Skupina** slúži na štatistiky a výstupy pre štát a samosprávu. Meriame **všetky** aktivity v športe. **Pohybové** aktivity sú v dátach oddeliteľné, aby sa z nich dali počítať štatistiky pohybu populácie a pravidelnosti.

## Šport pre všetkých: kto organizuje a kto zapisuje

Šesť typov skupiny Cvičenie a pohyb pokrýva šport pre všetkých. Európska komisia v stratégii *Reinforcing the European Sport Model* (2026) uznáva aj neformálny a digitálne podporovaný pohyb a navrhuje národné dátové huby pre šport a pohyb ([`docs/zdroje/`](../zdroje/README.md)).

| Aktivita | Typický organizátor | Kto zapisuje |
|---|---|---|
| pravidelné cvičenie, kurzy | telovýchovné jednoty, sokolské a orolské jednoty, asociácie športu pre všetkých, kluby, fitness centrá | organizátor cez svoju aplikáciu |
| školská telesná výchova a krúžky | školy, školské športové asociácie | škola cez školský systém |
| podujatia pre verejnosť | obce a mestá, spolky, kluby, usporiadatelia | usporiadateľ |
| turistika a pohyb v prírode | turistické kluby, oddiely | oddiel alebo osoba sama |
| firemné pohybové programy | zamestnávatelia, poskytovatelia benefitov | zamestnávateľ alebo poskytovateľ |
| vlastný pohyb | osoba sama | osoba, dobrovoľne (`self_tracked`) |

## Pravidelnosť

Zákon č. 440/2015 Z. z. o športe považuje za aktívneho športovca toho, kto sa za posledný rok zúčastnil najmenej na troch súťažiach. O tom, či sa človek hýbe pravidelne, to nehovorí takmer nič, a šport pre všetkých nezachytí vôbec.

SportUp.sk preto počíta pravidelnosť z pohybových aktivít jednej osoby v čase. **Príklad** ukazovateľa (presná definícia je otvorená, Q-028 v repozitári `ltksolutions/activity`):

- aspoň jedna pohybová aktivita týždenne v 4 zo 6 posledných týždňov,
- doplnkovo minúty pohybovej aktivity týždenne v porovnaní s odporúčaním WHO.

Pravidlá vlastného záznamu (`self_tracked`) a rozdiel medzi vlastným a overeným rytmom sú v [modeli odmien](../domain/entities/rewards.md#vlastný-záznam-pohybu-selfactivity).

Štát a samospráva dostávajú len súhrnné údaje (podľa veku, obce, športu a typu športoviska), nie údaje o jednotlivcoch.

## Čo z aktivít vzniká

- **Pravidelnosť pohybu** populácie podľa veku, obce a športu.
- **Vyťaženosť športovísk** z `facility_id`, času a trvania.
- **Športový pas osoby** a **digitálna športová žiacka knižka** (ROADMAP, Fáza 2) — návrh v [`../domain/sport-passport.md`](../domain/sport-passport.md).
