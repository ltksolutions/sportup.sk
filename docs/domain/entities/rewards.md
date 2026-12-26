# Entity: odmeny (odznak, pečiatka, zbierka, partia, výhoda, cieľ miesta, titul obce)

> Návrh dátového modelu k [športovému pasu v mobile](../sport-passport-app.md). Je to koncept, nie hotová aplikácia. Prahy a čísla sú návrh pre pilot. Právne otázky sa posúdia na záver.

## Účel

Model hovorí, z čoho odmeny vznikajú, kde sa ukladajú a kto čo vidí. Drží tri zásady:

- **Odmena je pohľad na záznamy o pohybe.** Nový údaj o človeku vzniká iba tam, kde sa bez neho nedá zaobísť.
- **Body neexistujú.** Žiadna entita nenesie zostatok, ktorý by sa dal previesť alebo vymeniť.
- **Von idú iba počty a odpoveď áno alebo nie.** Obec, partner ani štát nedostanú zoznam osôb.

## Prehľad

| Entita | Čo je | Kto ju zakladá | Osobný údaj |
|---|---|---|---|
| `SelfActivity` | vlastný záznam pohybu (`Activity` typu `self_tracked`) | človek | áno, patrí človeku |
| `BadgeDefinition` | pravidlo odznaku | prevádzkovateľ SportUp | nie |
| `BadgeAward` | získaný odznak | vzniká výpočtom | áno, patrí človeku |
| pečiatka | pohľad na vlastné záznamy z QR kódu | — | neukladá sa zvlášť |
| `StampCollection` | zbierka miest | obec, kraj, organizácia cestovného ruchu | nie |
| `Group`, `GroupMembership` | partia a členstvo | človek | áno, iba pre členov |
| `BenefitOffer` | výhoda od partnera | partner | nie |
| `BenefitVerification` | jedno overenie áno alebo nie | človek | áno, vidí ho iba človek |
| `PlaceGoal`, `Pledge` | cieľ miesta a prisľúbený príspevok | obec, kraj, štát, sponzor | nie |
| `TerritoryStats` | súhrn za obec, okres, kraj | vzniká výpočtom | nie, iba počty |
| `TerritoryTitle`, `TerritoryMilestone`, `TerritoryChallenge` | titul, míľnik a derby územia | udeľovateľ titulu, obce | nie |

## Vlastný záznam pohybu (`SelfActivity`)

Pravidlá vlastného záznamu, na ktoré odkazuje [katalóg aktivít](../../catalogs/activities.md).

| Pole | Typ | Popis |
|---|---|---|
| `activity_id` | UUID | Primárny kľúč |
| `activity_type` | Enum | vždy `self_tracked` |
| `recorded_by` | Enum | `self`; pri dieťati `guardian` |
| `source` | Enum | `qr_checkin` / `device` (hodinky, iná aplikácia) / `manual` |
| `movement_kind` | Enum | `walk`, `run`, `bike`, `swim`, `exercise`, `game`, `hike`, `other` |
| `occurred_on` | Date | Deň pohybu; presný čas sa neukladá |
| `duration_band` | Enum | `under_30` / `30_60` / `over_60` |
| `facility_id` | UUID FK \| null | Miesto; vyplnené iba pri `qr_checkin` |
| `verified` | Boolean | `true` iba pri `qr_checkin` s overenou polohou |
| `together` | Boolean | Spoločná aktivita; s kým, sa neukladá |

Pravidlá:

1. **Týždeň sa počíta raz.** Týždeň má pohyb, ak je v ňom aspoň jeden záznam. Desať záznamov neznamená viac než jeden.
2. **Ručný zápis najviac 7 dní dozadu.** Staršie týždne sa nedajú doplniť.
3. **Jedna pečiatka z miesta za deň.** Druhý sken v ten istý deň nič nepridá.
4. **Overený je iba QR kód s overenou polohou** (do 200 m, podľa [ADR-0004](../../architecture/decisions/0004-qr-site-visits.md)) a záznam organizátora. Hodinky a ručný zápis overené nie sú.
5. **Nič o výkone a zdraví.** Vzdialenosť, rýchlosť, trasa, tep ani kalórie sa neprijmú, ani keď ich zdroj ponúka.
6. **Záznam sa dá kedykoľvek upraviť a zmazať.** Súhrnné počty sa prepočítajú. Cieľ miesta, ktorý už bol dosiahnutý, sa nevracia.
7. **Dieťa** má vlastný záznam iba so súhlasom zákonného zástupcu.

### Dva rytmy

| Hodnota | Z čoho sa počíta | Na čo slúži |
|---|---|---|
| `rhythm` | všetky pohybové záznamy vrátane hodiniek a ručných | vlastný prehľad, šesť kruhov, odznak Rytmus |
| `rhythm_verified` | iba záznamy organizátora a QR s overenou polohou | výhoda od partnera, počet aktívnych obyvateľov obce |

Obe hodnoty používajú to isté pravidlo: pohyb aspoň v 4 zo 6 posledných týždňov. V aplikácii je pri výhode vidieť, koľko overených týždňov chýba.

### Kde sa záznamy ukladajú

| Stupeň | Kde | Čo z toho vyplýva |
|---|---|---|
| 1 – pas iba v telefóne | iba v zariadení | odznaky, pečiatky a rytmus počíta telefón; server o človeku nevie nič; výhody, obec a cieľ miesta nie sú dostupné |
| 2 – overený pas | v účte človeka v SportUp | dostupné sú všetky odmeny; do štatistiky štátu idú záznamy iba po zapnutí prepínača |

## Odznak (`BadgeDefinition`, `BadgeAward`)

| Pole `BadgeDefinition` | Typ | Popis |
|---|---|---|
| `badge_code` | String | Napr. `first_step` |
| `name` | String | Názov v aplikácii |
| `rule` | Object | Pravidlo z tabuľky nižšie |
| `audience` | Enum | `all` / `adults` / `children` |
| `repeatable` | Boolean | Či sa dá získať znova |

| Pole `BadgeAward` | Typ | Popis |
|---|---|---|
| `badge_code` | String FK | → BadgeDefinition |
| `awarded_on` | Date | Deň získania |
| `context` | Object \| null | Napr. `facility_id` prvej pečiatky alebo `collection_id` |

Získaný odznak sa už nestráca. Prestávka ho nezmaže.

### Návrh odznakov pre pilot

| Kód | Názov | Pravidlo | Opakuje sa |
|---|---|---|---|
| `first_stamp` | Prvá pečiatka | prvý QR kód s overenou polohou | nie |
| `first_step` | Prvý krok | pohyb v troch týždňoch po sebe od začatia plánu | nie |
| `rhythm` | Rytmus | `rhythm` splnený prvýkrát | každý rok |
| `welcome_back` | Vitaj späť | pohyb po prestávke dlhšej ako 6 týždňov | áno |
| `together` | Spolu | prvá spoločná aktivita | nie |
| `three_places` | Tri miesta | pečiatky z troch rôznych miest | nie |
| `collection` | Zbierka | všetky miesta jednej zbierky | za každú zbierku |
| `taster` | Ochutnávka | prvá účasť na otvorenej hodine nového športu, zapíše organizátor | za každý šport |
| `thanks` | Poďakovanie | rok v role trénera, rozhodcu alebo dobrovoľníka, potvrdí organizácia | každý rok |
| `place_helper` | Pomohol som miestu | človek má pečiatku z miesta, ktoré dosiahlo cieľ | za každé miesto |

Odznak za počet kilometrov, čas ani dĺžku série neexistuje.

## Pečiatka a zbierka (`StampCollection`)

Pečiatka nie je uložený záznam. Je to pohľad: miesto, z ktorého má človek aspoň jeden `SelfActivity` so `source: qr_checkin`. Anonymná návšteva (`SiteVisit`) sa s ňou nespája.

| Pole `StampCollection` | Typ | Popis |
|---|---|---|
| `collection_id` | UUID | Primárny kľúč |
| `name` | String | Napr. „Ihriská a trasy obce Vzorová“ |
| `owner_org_id` | UUID FK | → Organization (obec, kraj, organizácia cestovného ruchu) |
| `facility_ids` | Array<UUID> | Miesta zbierky; každé musí mať aktívny QR bod |
| `territory_code` | String \| null | Obec, okres alebo kraj z číselníka |
| `valid_from` / `valid_to` | Date | Platnosť |
| `status` | Enum | `draft` / `active` / `closed` |

Zbierka má 3 až 30 miest (návrh). Pri vyradení miesta zbierka ostáva platná a počíta sa bez neho.

## Spoločná aktivita a partia (`Group`, `GroupMembership`)

**Spoločná aktivita:** jeden človek ukáže v aplikácii kód, druhý ho naskenuje. Každému vznikne vlastný záznam s `together: true`. Kto s kým bol, sa neukladá. Dieťaťu záznam zapíše zákonný zástupca.

| Pole `Group` | Typ | Popis |
|---|---|---|
| `group_id` | UUID | Primárny kľúč |
| `name` | String | Názov, ktorý si zvolia členovia |
| `weekly_goal` | Enum | `everyone_once` (každý aspoň raz týždenne) |
| `created_by` | UUID FK | → Person |

| Pole `GroupMembership` | Typ | Popis |
|---|---|---|
| `group_id` | UUID FK | → Group |
| `person_id` | UUID FK | → Person |
| `display_name` | String | Meno, ktoré si člen zvolí pre partiu |
| `sharing_on` | Boolean | Prepínač Partia; bez neho člen v prehľade nie je |
| `managed_by` | UUID FK \| null | Zákonný zástupca pri dieťati |

Partia má 2 až 30 členov (návrh). Členovia vidia jedinú vec:

| Projekcia | Obsah |
|---|---|
| `group_week` | `group_id`, týždeň, `display_name`, `moved` (áno alebo nie), `goal_met` |

Druh pohybu, miesto, deň ani počet sa do partie neprenášajú. Partie sa navzájom neporovnávajú.

## Výhoda od partnera (`BenefitOffer`, `BenefitVerification`)

| Pole `BenefitOffer` | Typ | Popis |
|---|---|---|
| `offer_id` | UUID | Primárny kľúč |
| `provider_org_id` | UUID FK | → Organization (partner, ktorý výhodu poskytuje) |
| `title` | String | Napr. „Vstup na plaváreň za polovicu“ |
| `condition` | Object | Jedna podmienka z tabuľky nižšie |
| `audience` | Enum | `adults` / `all`; komerčný partner iba `adults` |
| `limit_per_person` | Object | Napr. raz za mesiac; stráži ho SportUp, nie partner |
| `territory_code` | String \| null | Kde výhoda platí |
| `valid_from` / `valid_to` | Date | Platnosť |
| `status` | Enum | `draft` / `active` / `paused` / `closed` |

| Podmienka | Význam |
|---|---|
| `rhythm_verified` | človek má overený rytmus |
| `collection_stamps` | človek má aspoň `min` pečiatok zo zbierky `collection_id` |
| `collection_complete` | človek má celú zbierku |
| `active_registration` | platná registrácia športovca (dnešný [scenár 04](../../scenarios/04-commercial-verification.md)) |

Podmienkou nikdy nie je zdieľanie údajov, počet aktivít, šport, vek ani zdravie.

Overenie používa mechanizmus zo scenára 04: jednorazový kód s krátkou platnosťou, odpoveď áno alebo nie.

| Pole `BenefitVerification` | Typ | Popis |
|---|---|---|
| `verification_id` | UUID | Primárny kľúč |
| `offer_id` | UUID FK | → BenefitOffer |
| `performed_at` | Timestamp | Kedy partner kód overil |
| `result` | Boolean | Odpoveď |

Záznam vidí iba človek v zozname „Kto si čo overil“. Partner dostane odpoveď a nič si o človeku neuloží. Verejný je iba počet využití výhody, a to od 20.

## Cieľ miesta a príspevok (`PlaceGoal`, `Pledge`)

| Pole `PlaceGoal` | Typ | Popis |
|---|---|---|
| `goal_id` | UUID | Primárny kľúč |
| `facility_id` | UUID FK | → Facility |
| `declared_by_org_id` | UUID FK | → Organization (kto cieľ vyhlásil) |
| `purpose` | String | Na čo príspevok pôjde, napr. „Nový povrch ihriska“ |
| `target_visits` | Integer | Počet overených návštev |
| `period_from` / `period_to` | Date | Obdobie, v ktorom sa počíta |
| `status` | Enum | `announced` / `under_review` / `reached` / `paid` / `delivered` / `expired` |

| Pole `Pledge` | Typ | Popis |
|---|---|---|
| `pledge_id` | UUID | Primárny kľúč |
| `goal_id` | UUID FK | → PlaceGoal |
| `funder_org_id` | UUID FK | → Organization |
| `kind` | Enum | `base` (vyhlasovateľ) / `match` (spolufinancovanie) / `partner` (partner miesta) |
| `amount_eur` | Number | Prisľúbená suma |
| `finance_record_id` | UUID FK \| null | Záznam v katalógu financií po vyplatení |

**Overená návšteva** je záznam organizátora na mieste alebo QR kód s overenou polohou od človeka s overeným pasom. Počíta sa najviac jedna za človeka, miesto a deň. Do projekcie ide iba počet:

| Projekcia | Obsah |
|---|---|
| `place_goal_progress` | `goal_id`, `verified_visits`, `updated_on` |

Priebeh:

1. `announced` — cieľ a prísľuby sú verejné vopred.
2. `under_review` — pri dosiahnutí cieľa alebo pri nezvyčajnom výkyve sa počty skontrolujú.
3. `reached` — cieľ je potvrdený. Ľudia s pečiatkou z miesta dostanú odznak `place_helper`.
4. `paid` — každý prispievateľ vyplatí svoj prísľub priamo a zapíše ho do katalógu financií. SportUp peniaze nedrží.
5. `delivered` — prevádzkovateľ miesta potvrdí, že sa práca urobila.

Ak cieľ v období nevyjde, stav je `expired` a prísľuby zanikajú. Vyhlasovateľ môže cieľ vyhlásiť znova.

## Územie: aktívni obyvatelia a koeficient (`TerritoryStats`)

Človek s overeným pasom má jednu obec (`home_municipality`). Pri eID sa predvyplní podľa trvalého pobytu, inak si ju volí. Zmeniť ju môže raz za rok. Do počtov obce sa dostane iba so zapnutým prepínačom Moja obec.

**Aktívny obyvateľ** je človek, ktorý má obec zvolenú ako svoju, prepínač Moja obec zapnutý a splnený `rhythm_verified`.

| Pole `TerritoryStats` | Typ | Popis |
|---|---|---|
| `territory_code` | String | Obec, okres alebo kraj |
| `period` | String | Mesiac alebo rok |
| `population` | Integer | Počet obyvateľov z úradnej štatistiky k 1. 1. |
| `active_residents` | Integer | Počet aktívnych obyvateľov |
| `activity_coefficient` | Number | `population` / `active_residents` |
| `first_step_completed` | Integer | Koľko ľudí dokončilo Prvý krok |
| `verified_visits_per_1000` | Number | Overené návštevy miest obce na 1 000 obyvateľov |
| `size_group` | Enum | Veľkostná skupina |

### Koeficient aktivity

Parameter určil Ján Letko 26. 12. 2026:

```
koeficient aktivity = počet obyvateľov / počet aktívnych obyvateľov
```

Koeficient hovorí, na koľko obyvateľov pripadá jeden aktívny. **Čím je nižší, tým lepšie.** Príklad s vymyslenými číslami: obec má 2 400 obyvateľov a 312 aktívnych, koeficient je 7,7. Aktívny je teda zhruba každý ôsmy obyvateľ.

- Koeficient sa dá spočítať rovnako pre obec, mesto, okres, kraj aj celé Slovensko, takže sa dajú porovnať územia rôznej veľkosti.
- Zobrazí sa až od 20 aktívnych obyvateľov. Pod touto hranicou sa nepočíta ani nezverejňuje.
- V aplikácii sa uvádza slovami („aktívny je každý ôsmy“), v tabuľkách číslom.
- Meria iba ľudí s overeným pasom a zapnutým prepínačom. Nie je to podiel všetkých ľudí, ktorí sa v obci hýbu, a pri každom zverejnení to musí byť povedané.

Zdroj počtu obyvateľov treba určiť spolu so štátom.

### Veľkostné skupiny (návrh pre pilot)

| Skupina | Počet obyvateľov |
|---|---|
| `S1` | do 1 000 |
| `S2` | 1 001 až 5 000 |
| `S3` | 5 001 až 20 000 |
| `S4` | 20 001 až 50 000 |
| `S5` | nad 50 000 |

Päť skupín schválil Ján Letko 26. 12. 2026. Potvrdiť ich má ešte samospráva (otázka A-13). Liga porovnáva koeficient iba v rámci skupiny a okresu.

## Titul Aktívna obec (`TerritoryTitle`)

Titul sa udeľuje na rok. Hodnotí sa osem kritérií, každé je splnené alebo nesplnené. Body sa nesčítavajú.

| Kód | Kritérium | Druh | Návrh prahu pre pilot |
|---|---|---|---|
| `E1` | miesta s QR kódom a aktuálne údaje v katalógu športovísk | snaha | aspoň polovica voľne prístupných miest obce |
| `E2` | vybavenie nahlásených porúch | snaha | polovica hlásení uzavretá do 30 dní |
| `E3` | podujatia pre verejnosť a ochutnávky | snaha | aspoň 4 za rok |
| `E4` | zapojené školy | snaha | aspoň jedna škola, v obci bez školy sa kritérium nepočíta |
| `E5` | financie športu zverejnené v katalógu financií | snaha | rozpočet na šport a príspevky za rok |
| `V1` | koeficient aktivity | výsledok | lepší než stred veľkostnej skupiny |
| `V2` | overené návštevy miest na 1 000 obyvateľov | výsledok | lepšie než stred veľkostnej skupiny |
| `V3` | ľudia, ktorí dokončili Prvý krok | výsledok | aspoň 20 za rok |

| Stupeň | Podmienka |
|---|---|
| 1 | aspoň tri kritériá snahy |
| 2 | aspoň štyri kritériá snahy a jedno kritérium výsledku |
| 3 | všetky kritériá snahy a aspoň dve kritériá výsledku |

- Výška rozpočtu ani investície nie je kritériom. Titul sa nedá kúpiť.
- Kritériá sa zverejnia vopred na celý rok a počas roka sa nemenia.
- Malá obec získa prvý stupeň iba snahou, bez ohľadu na počty.
- Prahy sú pracovný návrh. Nastavia sa podľa údajov z pilotu (rozhodnuté 26. 12. 2026).

| Pole `TerritoryTitle` | Typ | Popis |
|---|---|---|
| `territory_code` | String | Obec alebo kraj |
| `year` | Integer | Rok titulu |
| `level` | Integer 1–3 | Stupeň |
| `criteria_met` | Array<String> | Kódy splnených kritérií; verejné |
| `awarded_by_org_id` | UUID FK | Udeľovateľ (otázka A-12) |

### Ďalšie odmeny územia

| Entita alebo výpočet | Pravidlo |
|---|---|
| `TerritoryMilestone` | jednorazový míľnik: prvých 100 aktívnych obyvateľov, prvé miesto s dosiahnutým cieľom, všetky školy zapojené |
| liga | poradie podľa koeficientu v rámci veľkostnej skupiny a okresu |
| skokan roka | najväčšie zlepšenie koeficientu oproti vlastnému minulému roku; iba obce nad prahom 20 v oboch rokoch |
| `TerritoryChallenge` (derby) | dve územia, jeden mesiac, porovnáva sa prírastok aktívnych obyvateľov na 1 000 obyvateľov |
| štafeta krajov | kalendár kampane, bez výpočtu |

## Kto čo vidí

| Údaj | Človek | Partia | Partner | Obec a kraj | Štát | Verejnosť |
|---|---|---|---|---|---|---|
| vlastné záznamy, odznaky, pečiatky | áno | nie | nie | nie | iba po zapnutí štatistiky, s kódom namiesto mena | nie |
| či sa člen tento týždeň hýbal | áno | áno | nie | nie | nie | nie |
| overenie výhody | áno | nie | odpoveď áno alebo nie | nie | nie | nie |
| postup cieľa miesta a prísľuby | áno | — | áno | áno | áno | áno |
| aktívni obyvatelia a koeficient (od 20) | áno | — | — | áno | áno | áno |
| titul, míľniky, liga | áno | — | — | áno | áno | áno |

## Proti zneužitiu

- Hodnotu majú iba overené záznamy. Ručný zápis nič neodomkne.
- Jedna pečiatka a jedna overená návšteva za človeka, miesto a deň.
- Cieľ miesta prejde kontrolou skôr, než sa potvrdí. Pri nezvyčajnom výkyve sa počítanie pozastaví.
- Limit výhody stráži SportUp, takže partner nemusí človeka poznať.
- Titul nie je jediným kritériom v dotačnej výzve.
- Nič sa nedá previesť na iného človeka ani vymeniť.

## Rozhodnutia

Ján Letko 26. 12. 2026 súhlasil so všetkými odporúčaniami.

| # | Otázka | Rozhodnutie |
|---|---|---|
| R-01 | Má sa do aktívnych obyvateľov počítať `rhythm_verified`, alebo `rhythm`? | Iba overený rytmus (`rhythm_verified`). Počet sa používa na porovnanie obcí a titul, preto musí byť overiteľný. |
| R-02 | Odkiaľ sa berie počet obyvateľov a ku ktorému dňu? | Z úradnej štatistiky k 1. 1.; zdroj treba dohodnúť so štátom. |
| R-03 | Majú sa do počtu aktívnych obyvateľov dostať aj deti? | Áno, ak prepínač zapne zákonný zástupca. Počet detí sa zvlášť nezverejňuje. |
| R-04 | Prahy kritérií titulu. | Nastaviť po pilote podľa skutočných údajov. |
| R-05 | Môže stupeň 1 získať výhodu bez účtu? | Nie v pilote. Overenie bez servera by sa dalo obísť. |

## Referencie

- [`../sport-passport-app.md`](../sport-passport-app.md) — návrh aplikácie a odmien
- [`../sport-passport.md`](../sport-passport.md) — športový pas osoby
- [`site-visit.md`](site-visit.md) — QR bod a návšteva
- [`activity.md`](activity.md) — aktivita
- [`../../catalogs/activities.md`](../../catalogs/activities.md) — typ `self_tracked` a pravidelnosť
- [`../../scenarios/13-rewards-first-step.md`](../../scenarios/13-rewards-first-step.md) — ukážkový scenár
- [`../../scenarios/04-commercial-verification.md`](../../scenarios/04-commercial-verification.md) — overenie áno alebo nie
