# Športový pas v mobile: aplikácia pre každého, motivácia a odmeny

> **Návrh schválený Jánom Letkom 25. 12. 2026** ako smer ďalšej práce. Nadväzuje na [športový pas osoby](sport-passport.md). Je to koncept, nie hotová aplikácia. Právne otázky nie sú posúdené právnikom a sú zhrnuté na konci. Návrh neblokujú, posúdia sa na záver.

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

Prihlásenie štátnym eID je jednou z možností stupňa 2 (rozhodol Ján Letko 25. 12. 2026). Z registra sa pri ňom dajú prevziať aj ďalšie údaje, napríklad trvalý pobyt. Navrhujeme prevziať iba to, čo aplikácia potrebuje:

- **obec trvalého pobytu**, nie adresu: na priradenie človeka k obci a do ligy obcí,
- **rok narodenia**: na pravidlá pre deti a mladistvých.

Človek pri prvom prihlásení vidí, čo sa prevzalo, a potvrdí to. Čo všetko sa smie z registra prevziať, má posúdiť právnik (A-16).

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
- **Pečiatky miest.** Každé miesto s QR kódom dá do pasu pečiatku, podobne ako turistické známky. Pečiatky tvoria zbierky: ihriská môjho mesta, cyklotrasy okresu, plavárne kraja, vrcholy pohoria. Zbierky zostavuje obec, kraj alebo organizácia cestovného ruchu. Prvá výhoda môže prísť už za prvé tri pečiatky, aby ju začiatočník získal skôr než rytmus.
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

## Motivácia pre obce, mestá, kraje a štát

Bez samosprávy to nepôjde. Obce a kraje spravujú veľa miest, kde sa ľudia hýbu, a kampaň potrebuje ich mediálnu aj finančnú podporu. Preto majú vlastné odmeny, rovnako ako ľudia.

### Čo samospráva získa

| Kto | Čo ho motivuje | Čo dostane |
|---|---|---|
| Obec a mesto | viditeľnosť, spokojní obyvatelia, argument pre investície | titul Aktívna obec, prehľad o využití svojich miest, hlásenia porúch, prístup k spolufinancovaniu |
| Okres | okres nie je samospráva, slúži ako územie na porovnanie | okresná liga obcí, okresné derby |
| Kraj | zdravie a cestovný ruch regiónu | titul Aktívny kraj, krajské zbierky pečiatok, mesiac kraja v kampani |
| Štát | plnenie cieľov v športe a zdraví, porovnanie v EÚ | ukazovateľ pravidelnosti za celé Slovensko, podklad pre financovanie, značka navonok |

### Titul Aktívna obec

Titul má tri stupne a udeľuje sa na rok. Hodnotí sa **snaha aj výsledok**, aby mala šancu aj malá obec bez veľkého rozpočtu.

Snaha, teda to, čo obec môže ovplyvniť sama:

- miesta s QR kódom a aktuálne údaje v katalógu športovísk,
- ako rýchlo obec vybaví nahlásenú poruchu,
- podujatia pre verejnosť a ochutnávky s miestnymi klubmi,
- zapojené školy,
- zverejnené financie v katalógu financií.

Výsledok:

- overený pohyb na miestach obce v prepočte na obyvateľa,
- počet aktívnych obyvateľov, teda ľudí s overeným rytmom, ktorí si obec zvolili ako svoju; porovnáva sa **koeficientom aktivity** (počet obyvateľov / počet aktívnych obyvateľov, čím nižší, tým lepšie),
- počet ľudí, ktorí dokončili Prvý krok.

Titul sa nedá kúpiť. Výška rozpočtu ani výška investície sa nehodnotí.

### Zbieranie odmien za územie

Obec zbiera odmeny podobne ako človek:

- **Míľniky obce.** Prvých 100 ľudí s rytmom, prvé miesto s novým povrchom vďaka pohybu, všetky školy zapojené. Míľnik sa zobrazí na mape kampane a na tabuľkách s QR kódom.
- **Ligy podľa veľkosti.** Obce sa porovnávajú iba s podobne veľkými. Veľkostné skupiny určíme s partnermi zo samosprávy.
- **Skokan roka.** Ocenenie za najväčšie zlepšenie oproti vlastnému minulému roku. Vyhrať môže aj obec, ktorá začínala od nuly.
- **Okresné derby.** Dve susedné obce alebo dva okresy si na mesiac vyhlásia priateľský súboj. Počítajú sa súhrnné počty, nie mená.
- **Štafeta krajov.** Každý mesiac patrí kampaň jednému z ôsmich krajov. Kraj v tom mesiaci predstaví svoje miesta, zbierky pečiatok a podujatia.
- **Vyhlásenie roka.** Aktívna obec, mesto, okres a kraj roka, plus skokani roka.

### Finančná motivácia

- **Spolufinancovanie.** Štát alebo kraj pridá k príspevku obce vopred určenú sumu, keď miesto dosiahne cieľ. Obec tak získa na svoje ihrisko viac, než sama vložila.
- **Partner miesta.** Miestna firma podporí konkrétne ihrisko alebo trasu. Jej meno je na tabuľke s QR kódom a v katalógu financií.
- **Miestne výhody.** Obec môže za rytmus alebo za zbierku pečiatok ponúknuť vlastnú výhodu, napríklad vstup na plaváreň alebo klzisko. Overuje sa odpoveďou áno alebo nie.
- **Výzvy.** Titul môže byť jedným z kritérií v dotačných výzvach. Nikdy nie jediným, lebo počty návštev sa dajú nafúknuť.

SportUp peniaze nedrží ani neprerozdeľuje. Každý príspevok vypláca ten, kto ho vyhlásil, a zapíše ho do katalógu financií.

### Mediálna motivácia

- **Mapa Slovenska.** Obce sa na mape kampane rozsvecujú podľa stupňa titulu. Starosta aj obyvatelia vidia svoju obec vedľa susedných.
- **Balík pre obec.** Tabuľky s QR kódom so znakom obce, plagáty, texty do obecných novín a na sociálne siete.
- **Príbehy z obcí.** Kampaň ukazuje konkrétne miesta a ľudí, nie iba celoštátne čísla.

### Prehľad pre samosprávu

Obec a kraj vidia iba súhrnné údaje za svoje územie: zaznamenané návštevy miest, vyťaženie podľa hodín, hodnotenie a poruchy, počet ľudí s rytmom. Počet sa zobrazí až od 20 ľudí. Jednotlivé osoby samospráva nevidí nikdy.

Pri prihlásení cez eID sa obec predvyplní podľa trvalého pobytu. Človek ju môže zmeniť, lebo nie každý žije tam, kde má trvalý pobyt. Bez eID si obec volí sám.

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

## Jedna aplikácia pre ľudí

Rozhodnutie Jána Letka z 25. 12. 2026: pre ľudí bude **jedna spoločná aplikácia** s Activity.SportUp. Obsahuje pas, QR kódy, odmeny, overenie pre partnerov aj osobnú časť Activity.

Scenár 04 ju pracovne volá SportUp-mobil. Odborná práca klubov ostáva v ClubUp a do pasu sa dostáva cez rozhranie. Technicky stačí na začiatok webová aplikácia v telefóne (PWA), ako odporúča otvorená otázka Q-024 v Activity.

## Obrazovky aplikácie

Náčrt šiestich obrazoviek schválil Ján Letko 25. 12. 2026. Návrh je pre mobil od 390 px, dotykové ciele majú aspoň 44 px. Je to náčrt konceptu, nie hotová aplikácia.

Spodné menu má päť položiek: **Dnes, Odmeny, Spolu, Miesta, Pas**. Pas je obrazovka „Môj športový pas“ z [popisu pasu](sport-passport.md#obrazovka-môj-športový-pas) a patria k nemu aj nastavenia.

| Obrazovka | Čo ukazuje |
|---|---|
| 1. Dnes | plán Prvý krok s tromi týždňami, tip na najbližšie miesto, tlačidlá Naskenovať QR kód a Zapísať pohyb ručne, šesť kruhov rytmu, podujatia a ochutnávky v okolí |
| 2. Odmeny pre mňa | zbierka pečiatok obce, výhoda za prvé tri pečiatky a za celú zbierku, odznaky získané aj rozpracované, Môj rok v pohybe |
| 3. Odmeny pre nás | partia s cieľom týždňa a tým, kto sa už hýbal; obec so stupňom titulu, počtom ľudí s rytmom, míľnikom, ligou a okresným derby |
| 4. Odmeny pre miesto | pečiatka miesta, cieľ v počte overených návštev, príspevky obce, kraja a partnera miesta, stav miesta a nahlásené poruchy |
| 5. Výhoda od partnera | jednorazový kód s krátkou platnosťou, zoznam toho, čo sa partner nedozvie, ďalšie výhody v okolí |
| 6. Súkromie a zdieľanie | prepínače zdieľania, prihlásenie štátnym eID a prevzaté údaje, moja obec, prehľad overení, stiahnutie a zmazanie vlastných údajov |

Pravidlá obrazoviek:

- Každá odmena ukazuje aj to, čo ešte chýba. Rozpracovaný odznak je obrys s počtom, napríklad 2 zo 4 týždňov.
- Kde sa počíta spoločenstvo, je na obrazovke veta, že počty sú súhrnné a prečo je v nich človek započítaný.
- Pri výhode je vždy vidieť, kto ju poskytuje a čo sa partner nedozvie.
- Obrazovka Dnes nikdy nevyčíta. Pri prázdnom týždni ponúkne najmenší možný krok.

## Rozsah po krokoch

| Krok | Obsah |
|---|---|
| 1. Pilot v jednom meste | stupne 0 až 2, rytmus, Prvý krok, pečiatky, odznaky, nastavenia zdieľania |
| 2. Spolu | spoločná aktivita, partia, cieľ obce, školy a klubu, prehľad pre samosprávu, Môj rok v pohybe |
| 3. Partneri a územia | výhody od partnerov, príspevok pre miesto a spolufinancovanie, titul Aktívna obec, ligy a štafeta krajov, prepojenie s hodinkami |

## Kampaň

Značka kampane: **Good Idea Sport Slovakia**. Nadväzuje na značku Slovenska Good Idea Slovakia a SportUp ju už používa ako slogan na webe. Pre štátny koncept je to prirodzené zastrešenie.

Podmienky používania značky Good Idea Slovakia sme neoverili. Podľa prvého hľadania ju spravuje ministerstvo zahraničných vecí a používanie upravuje licencia. Treba to potvrdiť pred prvým verejným použitím v kampani.

Slovenský podtitul navrhujeme doplniť, napríklad „Aktívne a zdravé Slovensko“. Kampaň s týmto názvom sme pri prvom hľadaní nenašli.

- **Hlavná myšlienka:** pre mňa, pre nás, pre miesto.
- **Výzva:** začni jednou prechádzkou.
- **Tváre:** obyčajní ľudia zo všetkých skupín, nie iba vrcholoví športovci.
- **Rok kampane:** jar Prvý krok, leto pečiatky Slovenska, jeseň ochutnávky v kluboch, zima Vitaj späť.
- **Miesta:** tabuľky s QR kódom sú zároveň plagátom kampane.
- **Partneri:** obce, mestá a kraje (tituly, ciele, príspevky pre miesta, vlastné médiá), školy, zväzy a kluby (ochutnávky), organizácie cestovného ruchu (zbierky pečiatok). Vhodné je osloviť aj združenia samosprávy.
- **Štafeta krajov:** každý mesiac patrí jednému kraju.
- **Existujúce kampane:** na Slovensku už bežia kampane na podporu pohybu. Treba ich zmapovať a spojiť sa s nimi, nie im konkurovať.
- **Meranie:** počet ľudí s rytmom a počet tých, ktorí dokončili Prvý krok. Súhrnne.

Kampaň sa spustí až vtedy, keď aplikácia a QR kódy fungujú aspoň v pilotnom meste. Dovtedy sa dá hovoriť iba o koncepte.

Podrobný návrh kampane (posolstvá, tri vlny, rok kampane, balík pre obec, kanály) je v [`marketing/kampan/good-idea-sport-slovakia.md`](../../marketing/kampan/good-idea-sport-slovakia.md).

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
| Bohaté obce vyhrajú vždy | ligy podľa veľkosti, hodnotí sa snaha, ocenenie Skokan roka, rozpočet sa nehodnotí |
| Obec tlačí na ľudí, aby skenovali | hodnotu má iba overený pohyb, titul nestojí iba na počtoch návštev, výkyvy sa preverujú |

## Rozhodnutia a otvorené otázky

Ján Letko 25. 12. 2026 súhlasil s odporúčaniami. Otázky A-06 až A-11 čakajú na právnika, dovtedy platí odporúčaný postup.

**Právny postup** (rozhodol Ján Letko 26. 12. 2026):

- Riešenie aj kampaň sa navrhujú do konca. Právnici sa vyjadria na záver.
- Právnym základom je primárne **oprávnený záujem** a **zákonná povinnosť**.
- Kde bude potrebná zmena zákona, osloví sa príslušné ministerstvo.
- Dobrovoľné kroky človeka (zapnúť zdieľanie s partiou, ukázať kód partnerovi) ostávajú jeho vlastnou voľbou bez ohľadu na právny základ.

Čo treba pri tom strážiť: oprávnený záujem sa podľa § 13 ods. 1 písm. f) zákona č. 18/2018 Z. z. nevzťahuje na orgány verejnej moci pri plnení ich úloh a pri deťoch má menšiu váhu. Ak bude prevádzkovateľom štát, bude základom zákon. Mapa právnych základov a zoznam navrhovaných zmien zákona sú v [`../gdpr/legal-basis-map.md`](../gdpr/legal-basis-map.md).

| Č. | Otázka | Odporúčanie | Stav |
|---|---|---|---|
| A-01 | Jedna aplikácia pre ľudí, alebo dve. | Rozhodnuté 25. 12. 2026: jedna spoločná aplikácia s Activity. | — |
| A-02 | Odmeny bez bodov, alebo s bodmi. | Bez bodov. Zbierajú sa odznaky, pečiatky a míľniky. | rozhodnuté: bez bodov |
| A-03 | Značka kampane. | Good Idea Sport Slovakia so slovenským podtitulom. Najprv overiť podmienky používania značky. | rozhodnuté; ministerstvo zahraničných vecí oslovíme pred tvorbou vizuálov |
| A-04 | Kto aplikáciu prevádzkuje a kto platí príspevky. | Prevádzkuje ju ten, kto prevádzkuje SportUp. Príspevok platí ten, kto ho vyhlásil. SportUp peniaze nedrží. | rozhodnuté 26. 12. 2026: kto údaj vkladá, ten zaň zodpovedá; tenkú centrálnu vrstvu má ministerstvo zodpovedné za šport ([mapa právnych základov](../gdpr/legal-basis-map.md)) |
| A-05 | Prah 20 ľudí pre súhrnné počty a šesť týždňov pre odznak Vitaj späť. | Ponechať pre pilot a po ňom vyhodnotiť. | rozhodnuté pre pilot |
| A-06 | Môže byť výhoda naviazaná na údaj o pohybe bez toho, aby spochybnila dobrovoľnosť súhlasu. | Výhodu viazať na rytmus, nie na zdieľanie údajov. Rytmus sa počíta aj bez súhlasu so štatistikou. | čaká na právnika |
| A-07 | Výhody od zdravotných poisťovní a zamestnávateľov. | Do posúdenia ich nezaradiť do pilotu. Začať s obcami a miestnymi partnermi. | čaká na právnika |
| A-08 | Odmeny a odznaky pre deti. | Iba odznaky a pečiatky, žiadne komerčné výhody, rozhoduje zákonný zástupca. | čaká na právnika |
| A-09 | Žrebovanie o ceny. | Nerobiť. Odmena má byť istá, nie vecou náhody. | čaká na právnika |
| A-10 | Pas iba v telefóne: je prevádzkovateľ aplikácie prevádzkovateľom údajov? | Navrhnúť stupeň 1 tak, aby server nedostal nič o osobe. | čaká na právnika |
| A-11 | Príspevok pre miesto a spolufinancovanie z verejných zdrojov. | Začať s príspevkami obcí zo schváleného rozpočtu a so sponzormi. Spolufinancovanie štátu až po posúdení. | čaká na právnika a štát |
| A-12 | Kto udeľuje titul Aktívna obec a kto schvaľuje kritériá. | Štát spolu so združeniami samosprávy, kritériá zverejniť vopred na rok. | rozhodnuté ako zásada; treba dohodu so štátom a samosprávou |
| A-13 | Veľkostné skupiny pre ligy obcí. | Štyri až päť skupín podľa počtu obyvateľov, určiť so samosprávou. | rozhodnuté 26. 12. 2026: päť skupín podľa [modelu odmien](entities/rewards.md); potvrdiť so samosprávou |
| A-14 | Ako sa človek priradí k obci. | Pri eID predvyplniť podľa trvalého pobytu, inak vlastnou voľbou. Jedna obec, zmena najviac raz za rok. | rozhodnuté |
| A-15 | Pilotné mesto a pilotný kraj. | Mesto s hustou sieťou voľne prístupných miest a ochotnou radnicou. | rozhodnuté 26. 12. 2026: Nová Baňa a Banskobystrický samosprávny kraj, prípadne okres Žarnovica; mesto a kraj treba osloviť |
| A-16 | Ktoré údaje sa pri prihlásení cez eID smú prevziať z registra a na akom základe. | Iba totožnosť, rok narodenia a obec trvalého pobytu. Adresu nie. | čaká na právnika |

## Referencie

- [`sport-passport.md`](sport-passport.md) — športový pas osoby a žiacka knižka
- [`entities/site-visit.md`](entities/site-visit.md), [ADR-0004](../architecture/decisions/0004-qr-site-visits.md) — QR návštevy
- [`entities/rewards.md`](entities/rewards.md) — dátový model odmien, pravidlá vlastného záznamu, koeficient aktivity a kritériá titulu
- [`../scenarios/13-rewards-first-step.md`](../scenarios/13-rewards-first-step.md) — ukážkový scenár odmien
- [`../catalogs/activities.md`](../catalogs/activities.md) — typy aktivít a `self_tracked`
- [Scenár 04](../scenarios/04-commercial-verification.md) — overenie bez osobných údajov
- [`entities/person.md`](entities/person.md) — stav overenia totožnosti
