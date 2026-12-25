# Športový pas v mobile: aplikácia pre každého, motivácia a odmeny

> **Návrh na schválenie** (25. 12. 2026). Nadväzuje na [športový pas osoby](sport-passport.md). Je to koncept, nie hotová aplikácia. Právne otázky nie sú posúdené právnikom a sú zhrnuté na konci.

## Zámer

Športový pas má mať každý, nielen registrovaný športovec. Registrácia v klube je iba jedna z ciest, ako sa pas plní. Ďalšie sú škola, podujatie pre verejnosť, QR kód na ihrisku a vlastný záznam.

Aplikácia má dve úlohy:

1. **Ukázať človeku jeho vlastný pohyb** na jednom mieste, nech ho zapísal ktokoľvek.
2. **Pomôcť začať tým, ktorí sa nehýbu**, a udržať tých, ktorí začali.

Meradlom úspechu nie je počet stiahnutí. Je ním počet ľudí, ktorí sa hýbu pravidelne.

## Pre koho

| Kto | Čo dnes nemá | Prvý krok v aplikácii | Čo ho udrží |
|---|---|---|---|
| Neaktívny dospelý | dôvod začať a malý cieľ | plán „Prvý krok“: jedna prechádzka týždenne, tri týždne | rytmus, pečiatky miest, spoločný cieľ s niekým blízkym |
| Dôchodca | jednoduchý nástroj a spoločnosť | QR kód na trase v parku, kurz cvičenia v obci | pečiatky, skupina, výhody od obce |
| Rodič | prehľad o pohybe detí a čas na vlastný | pas dieťaťa vedľa vlastného | spoločné aktivity rodiny |
| Registrovaný športovec | celý obraz mimo klubu | klubové záznamy sa zobrazia samy | história, kvalifikácie, výhody |
| Tréner, rozhodca, dobrovoľník | uznanie práce pre šport | roly a roky služby v pase | poďakovania, kvalifikácie |
| Žiak | pohyb mimo školy na jednom mieste | žiacka knižka v pase zákonného zástupcu | odznaky, ochutnávky športov |

## Tri stupne vstupu

Nikto nemusí začať registráciou. Každý stupeň je použiteľný sám osebe.

| Stupeň | Čo treba | Čo človek získa | Kde sú údaje |
|---|---|---|---|
| 0. Bez aplikácie | iba naskenovať QR kód | návšteva miesta sa započíta, dá sa ohodnotiť stav | o osobe nič ([ADR-0004](../architecture/decisions/0004-qr-site-visits.md)) |
| 1. Pas iba v telefóne | nainštalovať aplikáciu, bez mena a bez účtu | vlastné záznamy, rytmus, pečiatky, odznaky, plán Prvý krok | iba v telefóne, server o osobe nevie |
| 2. Overený pas | overenie totožnosti (eID alebo cez organizáciu) | záznamy z klubu, školy a podujatí, zdieľanie, výhody od partnerov, prenos medzi zariadeniami | v SportUp, podľa pravidiel pasu |

Stupeň 1 je odpoveď pre ľudí, ktorí nechcú nikomu nič dávať. Zálohu si urobia exportom do súboru. Pri prechode na stupeň 2 si vyberú, ktoré záznamy z telefónu sa prenesú.

## Čo sa zapisuje a čo nie

Zapisuje sa **pohyb**: typ aktivity, deň, približné trvanie a miesto, ak vzniklo z QR kódu.

Nezapisuje sa:

- tep, váha, kalórie, tlak, diagnózy ani iné údaje o zdraví,
- trasa z GPS (prezrádza bydlisko a zvyky),
- výkon: rýchlosť, vzdialenosť, poradie.

Z hodiniek a iných aplikácií sa preberie iba to, že pohyb bol, aký a ako dlho.

## Motivácia a odmeny

### Pravidlá

1. **Odmeňuje sa pravidelnosť a prvý krok, nie výkon.** Kilometre a kalórie zvýhodňujú tých, ktorí už športujú, a lákajú k preťaženiu aj k podvodu. Prechádzka dôchodcu má rovnakú váhu ako tréning bežca.
2. **Človek sa porovnáva iba sám so sebou.** Rebríčky osôb nie sú. Porovnávať sa môžu iba spoločenstvá, a to zo súhrnných počtov.
3. **Prestávka sa netrestá.** Choroba, zranenie či dovolenka nič nezmažú. Návrat sa odmeňuje.
4. **Odmena s hodnotou iba za overený pohyb.** Ručne zapísaná aktivita stačí na vlastný prehľad, nie na zľavu.
5. **Odmena nesmie byť cenou za údaje.** Žiadna výhoda nie je podmienená tým, že človek zdieľa údaje so štátom alebo s partnerom.
6. **Bez reklamy a bez predaja údajov.**

### Tri druhy odmien: pre mňa, pre nás, pre miesto

Body ani virtuálnu menu nenavrhujeme. Okolo bodov, ktoré sa dajú vymeniť, vzniká obchod a podvody. Namiesto nich sú tri druhy odmien.

#### Pre mňa

- **Rytmus.** Šesť kruhov z pasu. Rytmus má ten, kto sa hýbal aspoň v 4 zo 6 posledných týždňov. Jeden vynechaný týždeň ho nepokazí. Je to tá istá pravidelnosť, ktorú sleduje štát, takže človek aj štatistika hovoria rovnakou rečou.
- **Prvý krok.** Trojtýždňový plán pre začínajúcich: jeden pohyb týždenne. Aplikácia ponúkne najbližšie miesto z katalógu športovísk a najbližšie podujatie pre verejnosť. Za dokončenie je prvý odznak.
- **Vitaj späť.** Odznak za návrat po prestávke dlhšej ako šesť týždňov. Návrat má väčšiu váhu než dlhá séria, lebo je ťažší.
- **Pečiatky miest.** Každé miesto s QR kódom dá do pasu pečiatku, podobne ako turistické známky. Pečiatky tvoria zbierky: ihriská môjho mesta, cyklotrasy okresu, plavárne kraja, vrcholy pohoria. Zbierky zostavuje obec, kraj alebo organizácia cestovného ruchu.
- **Ochutnávky.** Odznak za prvú skúsenosť s novým športom. Kluby a obce môžu vypísať otvorenú hodinu pre verejnosť. Pre klub je to nábor, pre človeka cesta z neregistrovaného pohybu do klubu.
- **Poďakovanie.** Roky a hodiny v role trénera, rozhodcu či dobrovoľníka. Raz ročne poďakovanie od organizácie, pre ktorú človek pracoval.
- **Môj rok v pohybe.** Súkromný ročný súhrn v decembri: miesta, športy, týždne s rytmom. Kto chce, uloží si ho ako obrázok a pošle ďalej sám.

#### Pre nás

- **Spoločná aktivita.** Rodič s dieťaťom, starý rodič s vnúčaťom, dvaja susedia. Počíta sa, že boli spolu, nie kto bol lepší.
- **Partia.** Skupina, ktorú si ľudia vytvoria sami (rodina, kolegovia, klub dôchodcov). Cieľ je spoločný: každý aspoň raz týždenne. Skupina vidí iba to, či cieľ splnila a kto sa už tento týždeň hýbal. Nič ďalšie.
- **Naša obec, naša škola, náš klub.** Spoločný cieľ zo súhrnných počtov: koľko ľudí má rytmus. Obce sa môžu porovnať v prepočte na obyvateľa. Počet sa zobrazí až od 20 ľudí (návrh), aby sa z neho nedal nikto odhadnúť.

#### Pre miesto

Odmena nemusí ísť iba človeku. **Môže ísť ihrisku, na ktorom sa hýbe.**

- Obec, kraj, štát alebo sponzor vopred vyhlási: keď miesto alebo obec dosiahne cieľ, pridá príspevok na údržbu, lavičku, osvetlenie alebo nový prvok.
- Príspevok sa zapíše do katalógu financií ako každý iný. Je teda verejne vidieť, kto dal, koľko a na čo.
- Človek vidí pri svojej pečiatke, k čomu prispel: „Toto ihrisko dostalo vďaka 340 ľuďom nový povrch.“

Spája to všetky tri strany SportUp: športoviská, aktivity aj financie. Dáva dôvod hýbať sa aj tomu, koho zľava nezaujíma.

### Výhody od partnerov

Výhodu poskytne partner, nie SportUp: plaváreň, požičovňa, hotel, obchod, obec, zamestnávateľ, zdravotná poisťovňa.

- Používa sa overenie zo [scenára 04](../scenarios/04-commercial-verification.md). Človek ukáže jednorazový kód, partner dostane iba odpoveď áno alebo nie.
- Dnes sa takto overuje platná registrácia športovca. Navrhujeme pridať druhú otázku: **má človek rytmus?**
- Partner sa nedozvie meno, šport, miesto ani počet aktivít. Každé overenie vidí človek vo svojom zozname.
- Výhoda je vždy niečo navyše. Nikdy nie podmienka ani dôvod na horšie zaobchádzanie. Zamestnávateľ dostane najviac súhrnný počet, nikdy mená.

### Čo sa do ktorej odmeny počíta

| Záznam | Vlastný prehľad a odznaky | Rytmus | Pečiatka | Výhoda od partnera | Cieľ obce a príspevok pre miesto |
|---|---|---|---|---|---|
| Zapísal organizátor (klub, škola, obec, podujatie) | áno | áno | – | áno | áno |
| QR kód s overenou polohou | áno | áno | áno | áno | áno |
| Hodinky alebo iná aplikácia | áno | áno | – | nie | nie |
| Ručný zápis | áno | áno, označený | – | nie | nie |

Výhoda od partnera a príspevok pre miesto vyžadujú stupeň 2, lebo inak by sa nedali overiť.

### Deti

- O všetkom rozhoduje zákonný zástupca.
- Deti dostávajú odznaky, pečiatky a ochutnávky. Výhody od komerčných partnerov nie.
- Cieľ triedy sa počíta iba z pohybu mimo telesnej výchovy a iba súhrnne. Inak by bolo vidieť, kto je z telesnej výchovy oslobodený.

### Čo zámerne nerobíme

- Rebríčky osôb a verejné profily.
- Body za kilometre, kalórie alebo čas.
- Série, ktoré sa jedným vynechaním vynulujú.
- Upozornenia, ktoré vyčítajú.
- Žrebovanie o ceny, kým nie je právne posúdené.

## Nastavenia zdieľania

Po inštalácii je všetko súkromné. Každý prepínač sa dá kedykoľvek vypnúť.

| Prepínač | Čo sa stane po zapnutí | Predvolené |
|---|---|---|
| Štatistika pre štát | vlastné záznamy idú do štatistiky s kódom namiesto mena | vypnuté |
| Moja obec | človek sa započíta do súhrnného počtu obce | vypnuté |
| Partia | členovia skupiny vidia, či sa tento týždeň hýbal | vypnuté, pre každú skupinu zvlášť |
| Organizácia | škola alebo klub vidí súhrn alebo roly v čase, do určeného dátumu | vypnuté, pre každú organizáciu zvlášť |
| Overenie pre partnera | jednorazová odpoveď áno alebo nie | vždy iba na vyžiadanie človeka |

Záznamy, ktoré zapísal klub alebo škola, sa riadia vlastnými pravidlami a tieto prepínače ich nemenia.

## Jedna aplikácia, nie dve

Scenár 04 už počíta s aplikáciou osoby (pracovne SportUp-mobil). Activity.SportUp plánuje vlastnú aplikáciu pre aktivity, mentoring a komunikáciu.

Navrhujeme **jednu aplikáciu pre ľudí**: pas, QR kódy, odmeny a overenie. Odborná práca trénerov, rozhodcov a klubov ostáva v Activity a ClubUp a do pasu sa dostáva cez rozhranie. Technicky stačí na začiatok webová aplikácia v telefóne (PWA), ako odporúča otvorená otázka Q-024 v Activity.

## Rozsah po krokoch

| Krok | Obsah |
|---|---|
| 1. Pilot v jednom meste | stupne 0 až 2, rytmus, Prvý krok, pečiatky, odznaky, nastavenia zdieľania |
| 2. Spolu | spoločná aktivita, partia, cieľ obce, školy a klubu, Môj rok v pohybe |
| 3. Partneri a miesta | výhody od partnerov, príspevok pre miesto, prepojenie s hodinkami |

## Kampaň

Pracovný názov: **Aktívne a zdravé Slovensko**. Kampaň s týmto názvom sme pri prvom hľadaní nenašli, ale názov ani ochranné známky nie sú preverené.

- **Hlavná myšlienka:** pre mňa, pre nás, pre miesto.
- **Výzva:** začni jednou prechádzkou.
- **Tváre:** obyčajní ľudia zo všetkých skupín, nie iba vrcholoví športovci.
- **Rok kampane:** jar Prvý krok, leto pečiatky Slovenska, jeseň ochutnávky v kluboch, zima Vitaj späť.
- **Miesta:** tabuľky s QR kódom sú zároveň plagátom kampane.
- **Partneri:** obce a kraje (ciele a príspevky pre miesta), školy, zväzy a kluby (ochutnávky), organizácie cestovného ruchu (zbierky pečiatok).
- **Existujúce kampane:** na Slovensku už bežia kampane na podporu pohybu. Treba ich zmapovať a spojiť sa s nimi, nie im konkurovať.
- **Meranie:** počet ľudí s rytmom a počet tých, ktorí dokončili Prvý krok. Súhrnne.

Kampaň sa spustí až vtedy, keď aplikácia a QR kódy fungujú aspoň v pilotnom meste. Dovtedy sa dá hovoriť iba o koncepte.

## Riziká

| Riziko | Opatrenie |
|---|---|
| Falošné záznamy kvôli odmene | hodnotu má iba overený pohyb; príspevok pre miesto má strop a nie je nárokom |
| Tlak na ľudí cez zamestnávateľa alebo poisťovňu | iba výhody navyše, iba odpoveď áno alebo nie, zamestnávateľ iba súhrn |
| Vylúčenie ľudí so zdravotným obmedzením | počíta sa každý pohyb bez ohľadu na výkon; ciele si človek určuje sám |
| Odmeny motivujú krátko | dôraz na rytmus, spoločenstvo a miesto, nie na ceny |
| Prázdna aplikácia bez QR kódov v okolí | začať v pilotnom meste s hustou sieťou miest |
| Odhadnutie osoby z malých počtov | súhrn až od 20 ľudí |
| Strata telefónu na stupni 1 | export do súboru a upozornenie pri inštalácii |

## Otvorené otázky

| Č. | Otázka | Kto rozhodne |
|---|---|---|
| A-01 | Jedna aplikácia pre ľudí, alebo samostatná pre pas a pre Activity. | Ján Letko |
| A-02 | Odmeny bez bodov (návrh), alebo s bodmi. | Ján Letko |
| A-03 | Názov kampane a jeho preverenie. | Ján Letko |
| A-04 | Kto aplikáciu prevádzkuje a kto platí príspevky pre miesta. | Ján Letko |
| A-05 | Prah 20 ľudí pre súhrnné počty a hranica šesť týždňov pre odznak Vitaj späť. | Ján Letko |
| A-06 | Môže byť výhoda naviazaná na údaj o pohybe bez toho, aby spochybnila dobrovoľnosť súhlasu. | právnik |
| A-07 | Výhody od zdravotných poisťovní a zamestnávateľov: čo je prípustné. | právnik |
| A-08 | Odmeny a odznaky pre deti a hranica voči marketingu zameranému na deti. | právnik |
| A-09 | Žrebovanie o ceny: pravidlá pre súťaže. | právnik |
| A-10 | Pas iba v telefóne bez overenej totožnosti: je prevádzkovateľ aplikácie prevádzkovateľom údajov? | právnik |
| A-11 | Príspevok pre miesto z verejných zdrojov: aké pravidlá preň platia. | právnik |

## Referencie

- [`sport-passport.md`](sport-passport.md) — športový pas osoby a žiacka knižka
- [`entities/site-visit.md`](entities/site-visit.md), [ADR-0004](../architecture/decisions/0004-qr-site-visits.md) — QR návštevy
- [`../catalogs/activities.md`](../catalogs/activities.md) — typy aktivít a `self_tracked`
- [Scenár 04](../scenarios/04-commercial-verification.md) — overenie bez osobných údajov
- [`entities/person.md`](entities/person.md) — stav overenia totožnosti
