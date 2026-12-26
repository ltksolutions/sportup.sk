# Mapa právnych základov: športový pas, aplikácia a odmeny

> Pracovný návrh, **neposúdený právnikom**. Hovorí, na akom právnom základe navrhujeme každé spracovanie údajov a kde bude potrebná zmena zákona. Právnici sa vyjadria na záver, otázky pre nich sú v [`NEXT.md`](../../NEXT.md).

## Zadanie

Rozhodnutie Jána Letka z 26. 12. 2026:

- riešenie aj kampane sa navrhujú do konca, právnici sa vyjadria na záver,
- právnym základom je primárne **oprávnený záujem** a **zákonná povinnosť**,
- kde bude potrebná zmena zákona, osloví sa príslušné ministerstvo.

## Čo z toho vyplýva

Tri veci overené v zákone č. 18/2018 Z. z. o ochrane osobných údajov:

1. **Oprávnený záujem neplatí pre orgány verejnej moci pri plnení ich úloh** (§ 13 ods. 1 písm. f)). Štát, obec ani kraj sa naň pri svojich úlohách oprieť nemôžu.
2. **Zákonná povinnosť musí byť v zákone** (§ 13 ods. 2). Zákon má určiť účel, okruh osôb a zoznam údajov.
3. **Pri deťoch má oprávnený záujem menšiu váhu** (§ 13 ods. 1 písm. f)) a pri službách informačnej spoločnosti platí hranica 16 rokov (§ 15).

Preto rozhoduje, **kto je prevádzkovateľom**.

## Kto je prevádzkovateľom

Rozhodnutie Jána Letka z 26. 12. 2026 má dve časti.

**1. Kto údaj vkladá, ten zaň zodpovedá.** Každý zdroj je prevádzkovateľom vlastných údajov a opiera sa o vlastný právny základ. Platforma je pre tieto údaje iba sprostredkovateľ, teda technický dodávateľ bez vlastných práv k údajom.

| Kto vkladá | Čo | Jeho základ |
|---|---|---|
| mesto, obec, kraj | podujatia, kurzy, športoviská, QR body, hlásenia porúch | úloha samosprávy podľa zákona |
| klub, zväz | členovia, tréningy, súťaže, kvalifikácie | členstvo, zmluva, oprávnený záujem organizácie |
| škola | telesná výchova | školské predpisy |
| partner | ponuka výhody | nejde o osobné údaje |

**2. Tenkú centrálnu vrstvu má ministerstvo zodpovedné za šport**, aj za cenu zmeny zákona alebo iných predpisov. Do tejto vrstvy patrí iba to, čo žiadna organizácia nevkladá:

- účet a overený pas človeka,
- vlastné záznamy pohybu, odznaky a pečiatky,
- spájanie zdrojov do pasu, overený rytmus a overenie výhody,
- počty za územie: aktívni obyvatelia a koeficient aktivity.

Pri pase iba v telefóne (stupeň 1) centrálna vrstva nedrží nič.

Čo z toho vyplýva:

- **Centrálna vrstva potrebuje zákon.** Ministerstvo je orgán verejnej moci, o oprávnený záujem sa neoprie. Zákon má určiť účel, okruh osôb a zoznam údajov (námety Z-01, Z-02 a Z-05).
- **Podmienky pripojenia.** Každé mesto, klub a škola ich uzavrie s ministerstvom. Kde sa údaje spájajú, ide o spoločných prevádzkovateľov (čl. 26 GDPR) a dohoda určí, kto za čo zodpovedá.
- **Jedno miesto pre človeka.** Žiadosť o prístup, opravu alebo výmaz podá na jednom mieste, aj keď údaje patria viacerým zdrojom.
- **Technický dodávateľ** je samostatná rola, sprostredkovateľ ministerstva. Vyberá sa obstarávaním.
- **Mesto nepočíta údaje o obyvateľoch.** Počty za územie počíta centrálna vrstva a mesto dostane iba hotový počet od 20 ľudí.

### Pilot pred zmenou zákona

Kým zákon nie je, centrálna vrstva nemá o čo oprieť povinné ani plošné spracovanie. Rozsah pilotu v Novej Bani schválil Ján Letko 26. 12. 2026:

| Časť | V pilote | Základ |
|---|---|---|
| údaje mesta, klubov a škôl | bežia naplno | základ každého zdroja |
| QR návštevy bez mena (stupeň 0) | bežia naplno | záznam o mieste |
| pas iba v telefóne (stupeň 1) | beží naplno | centrálna vrstva nedostane nič |
| účet, obec, partia, výhody, cieľ miesta (stupeň 2) | iba pre dobrovoľníkov pilotu | dobrovoľná účasť človeka, kým nie je zákon |

Či dobrovoľná účasť stačí ministerstvu ako základ pre stupeň 2, posúdi právnik. Ak nie, pilot pobeží so stupňami 0 a 1 a stupeň 2 počká na zákon.

## Mapa spracovaní

„Dnes“ znamená pilot pred zmenou zákona. „Cieľ“ je stav po zmene zákona. Kde je v stĺpci „Kto ho robí“ centrálna vrstva, je ňou ministerstvo zodpovedné za šport.

Stĺpec „Základ dnes“ vznikol pred rozhodnutím o ministerstve. Pri riadkoch 3, 5 až 8, 10 a 16 uvádza zmluvu alebo oprávnený záujem; pri ministerstve ich nahrádza dobrovoľná účasť v pilote a po zmene zákona zákon.

| # | Spracovanie | Kto ho robí | Základ dnes | Cieľ | Poznámka |
|---|---|---|---|---|---|
| 1 | QR návšteva bez mena (stupeň 0) | prevádzkovateľ miesta | záznam neobsahuje osobu; denný kľúč sa maže do 48 hodín | bez zmeny | či je denný kľúč osobným údajom, je otázka 9 pre právnika |
| 2 | Pas iba v telefóne (stupeň 1) | človek vo vlastnom zariadení | server nedostane nič o osobe, základ netreba | bez zmeny | podmienkou je, že to technicky naozaj platí (otázka A-10) |
| 3 | Účet a overený pas (stupeň 2) | centrálna vrstva | zmluva: služba, o ktorú človek sám požiadal | bez zmeny | nie súhlas; človek účet zruší kedykoľvek |
| 4 | Prevzatie roku narodenia a obce z registra pri eID | centrálna vrstva, zdroj štát | na žiadosť človeka pri prihlásení | zákon určí rozsah údajov | adresa sa nepreberá (otázka A-16) |
| 5 | Vlastné záznamy, odznaky, pečiatky, rytmus | centrálna vrstva | zmluva | bez zmeny | slúžia iba človeku |
| 6 | Partia | centrálna vrstva | zmluva; zdieľanie zapína človek sám | bez zmeny | členovia vidia iba áno alebo nie za týždeň |
| 7 | Overenie výhody odpoveďou áno alebo nie | centrálna vrstva na žiadosť človeka | zmluva; partner nedostane osobný údaj | bez zmeny | scenár 04 dnes uvádza súhlas; navrhujeme zmeniť na žiadosť človeka |
| 8 | Moja obec: započítanie do súhrnného počtu | centrálna vrstva | oprávnený záujem; prepínač je poistka navyše | zákon: súhrnná štatistika športu pre všetkých | obec dostane iba počet od 20 ľudí |
| 9 | Štatistika pre štát s kódom namiesto mena | centrálna vrstva, príjemca štát | dobrovoľné zapnutie človekom | zákon: štatistika pohybovej aktivity | bez zákona to inak než dobrovoľne nejde, príjemcom je orgán verejnej moci |
| 10 | Cieľ miesta a počty overených návštev | centrálna vrstva | oprávnený záujem; von ide iba počet | bez zmeny | — |
| 11 | Záznamy organizátora (klub, zväz) | klub, zväz | zmluva alebo členstvo, oprávnený záujem organizácie | bez zmeny | riadi sa pravidlami organizácie |
| 12 | Školská telesná výchova a žiacka knižka | škola | iba podľa školských predpisov | zákon: rozsah záznamu a jeho zobrazenie v pase | škola je vo verejnej moci, oprávnený záujem nepripadá do úvahy; otázky 1 až 7 |
| 13 | Podujatia a kurzy obce | obec | úloha obce podľa zákona | spresniť rozsah údajov | obec sa neopiera o oprávnený záujem |
| 14 | Prehľad pre samosprávu a štát | centrálna vrstva | súhrnné údaje, nie osobné | bez zmeny | prah 20 ľudí |
| 15 | Titul, ligy, koeficient aktivity | udeľovateľ titulu | súhrnné údaje, nie osobné | bez zmeny | — |
| 16 | Ochrana pred zneužitím | centrálna vrstva | oprávnený záujem | bez zmeny | iba nevyhnutný rozsah a krátke uchovanie |
| 17 | Výmaz a uchovanie výsledkov | organizácie, centrálna vrstva | zákonná povinnosť a výnimky z výmazu (§ 23 ods. 4) | bez zmeny | otázka 8 |
| 18 | Fotografie a príbehy ľudí v kampani | nositeľ kampane | súhlas | bez zmeny | tu sa súhlasu nedá vyhnúť; pri deťoch zákonný zástupca |

## Kde ostáva vlastná voľba človeka

Oprávnený záujem ani zákon nemajú nahradiť to, na čom aplikácia stojí. Bez ohľadu na právny základ platí:

- účet si človek zakladá sám a sám ho ruší,
- zdieľanie s partiou, obcou a organizáciou zapína sám,
- kód pre partnera vydáva iba na vlastné vyžiadanie,
- vlastný záznam môže kedykoľvek zmazať.

Pri oprávnenom záujme má človek navyše právo namietať. Prepínač v nastaveniach je jeho najjednoduchšia podoba.

## Test oprávneného záujmu

Test sa týka zdrojov mimo verejnej moci, teda klubov, zväzov a partnerov. Ministerstvo ani samospráva ho nepoužijú. Pred pilotom ho treba spísať v troch krokoch:

1. **Záujem.** Aký je a čí: napríklad obec potrebuje vedieť, koľko ľudí sa hýbe, aby vedela, kam investovať.
2. **Nevyhnutnosť.** Dá sa to dosiahnuť s menej údajmi? Preto idú von iba počty od 20 ľudí.
3. **Váženie.** Čo to znamená pre človeka: čo očakáva, či ho to môže poškodiť, ako vie namietať. Pri deťoch prísnejšie.

Test je spísaný v [`legitimate-interest-test.md`](legitimate-interest-test.md) a pôjde právnikovi spolu s ostatnými otázkami.

## Návrhy zmien zákona

Zoznam pre ministerstvá. Sú to námety, nie paragrafové znenie. Znenie pripraví právnik.

| # | Čo má zákon doplniť | Prečo | Komu |
|---|---|---|---|
| Z-01 | Súhrnnú štatistiku športu pre všetkých: ukazovateľ pravidelnosti a koeficient aktivity za obec, okres, kraj a štát | štát a samospráva dnes nemajú zákonný podklad pre údaje o pohybe ľudí mimo športových organizácií | ministerstvo zodpovedné za šport |
| Z-02 | Účel a rozsah údajov pri prihlásení štátnym eID do športového pasu: totožnosť, rok narodenia, obec trvalého pobytu | zákonná povinnosť musí mať v zákone účel, okruh osôb a zoznam údajov | ministerstvo zodpovedné za šport, ministerstvo vnútra |
| Z-03 | Záznam o účasti na školskej telesnej výchove a jeho zobrazenie zákonnému zástupcovi v pase | škola sa neopiera o oprávnený záujem ani o súhlas | ministerstvo školstva |
| Z-04 | Postavenie obce, kraja a školy ako zdroja údajov o športe pre všetkých | dnešný informačný systém športu je vymedzený športovými organizáciami | ministerstvo zodpovedné za šport |
| Z-05 | Centrálnu vrstvu na ministerstve: účet a športový pas osoby, vlastné záznamy, spájanie zdrojov, pravidlá pseudonymizácie pre štatistiku | ministerstvo potrebuje zákonné poverenie s účelom, okruhom osôb a zoznamom údajov |
| Z-07 | Podmienky pripojenia zdrojov a spoločných prevádzkovateľov | mestá, kluby a školy zodpovedajú za vlastné údaje, spojenie údajov musí mať pravidlá | ministerstvo zodpovedné za šport |
| Z-06 | Pravidlá spolufinancovania cieľov miest z verejných zdrojov | príspevok viazaný na počet návštev nemá dnes oporu (otázka A-11) | ministerstvo zodpovedné za šport, ministerstvo financií |

Konkrétne paragrafy zákona č. 440/2015 Z. z. o športe a školských predpisov sme pre tento zoznam neoverili. Overí ich právnik.

## Čo sa týmto mení v návrhu

- Súhlas ostáva iba tam, kde sa mu nedá vyhnúť: fotografie v kampani a dobrovoľná štatistika pre štát do prijatia zákona.
- Overenie výhody navrhujeme viesť ako službu na žiadosť človeka, nie na súhlase. Je to zmena oproti scenáru 04 a potvrdí ju právnik.
- Variant so subjektom mimo verejnej moci ako centrálnym prevádzkovateľom sa ďalej nesleduje.
- Prepínače v aplikácii ostávajú. Sú poistkou a spôsobom, ako namietať, nie právnym základom.

## Referencie

- [`purpose-catalogue.md`](purpose-catalogue.md) — katalóg účelov
- [`consent-flow.md`](consent-flow.md) — súhlasy
- [`../domain/sport-passport-app.md`](../domain/sport-passport-app.md) — návrh aplikácie a otázky A-01 až A-16
- [`../domain/entities/rewards.md`](../domain/entities/rewards.md) — model odmien
- [`../scenarios/04-commercial-verification.md`](../scenarios/04-commercial-verification.md) — overenie áno alebo nie
- Zákon č. 18/2018 Z. z. o ochrane osobných údajov: [§ 13](https://www.slov-lex.sk/pravne-predpisy/SK/ZZ/2018/18/#paragraf-13), [§ 15](https://www.slov-lex.sk/pravne-predpisy/SK/ZZ/2018/18/#paragraf-15), [§ 23](https://www.slov-lex.sk/pravne-predpisy/SK/ZZ/2018/18/#paragraf-23)
