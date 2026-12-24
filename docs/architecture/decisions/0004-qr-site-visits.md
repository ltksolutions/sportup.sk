# ADR-0004: QR návštevy – záznam o mieste, nie o človeku

- **Status:** Accepted (dátový model); právne posúdenie je otvorené, pozri „Otvorené otázky“
- **Date:** 2026-12-24
- **Authors:** @janletko
- **Reviewers:** —

## Context

Osobné aktivity bez organizátora (beh v lese, tenis na voľne prístupnom kurte, turistika) nikto nezapisuje. Prevádzkovateľ športoviska alebo správca trasy preto nevie, ako sa miesto využíva ani v akom je stave.

Ján Letko navrhol (23. 12. 2026) druhú dobrovoľnú cestu popri zdieľaní vlastného pohybu: **QR kód priamo na mieste**. Človek ho naskenuje, dá vedieť, že tam bol, a ak chce, ohodnotí stav miesta. Návšteva platí najviac **200 metrov** od súradníc, pre ktoré bol kód vytvorený.

Obmedzenia, z ktorých rozhodnutie vychádza:

- Cesta musí fungovať **bez registrácie a bez mena**. Inak ju na ihrisku nikto nepoužije.
- Hobby aktivity sa evidujú len súhrnne, bez osobných údajov (scenár 07). QR návštevy to nesmú obísť.
- Poloha telefónu je citlivý údaj. Z opakovaných polôh sa dá zložiť pohyb konkrétneho človeka.
- Prevádzkovateľ má motív ukázať, že miesto žije, najmä ak sa návštevy porovnajú s investíciou do športoviska. Čísla sa teda niekto môže pokúsiť nafúknuť.
- Vytlačený QR kód je nemenný a dá sa prelepiť cudzou nálepkou.
- Event store je nemenný (ADR-0001). Čo sa má dať zmazať, nesmie v ňom skončiť.

## Decision

**QR návšteva je záznam o mieste, nie o človeku.** Kto chce, môže si ju navyše pripísať k sebe ako vlastný záznam pohybu.

### 1. Štyri záznamy

| Záznam | Čo je | Osobné údaje |
|---|---|---|
| `Checkpoint` (QR bod) | tabuľka s kódom na športovisku alebo trase; má vlastné súradnice a okruh | žiadne |
| `SiteVisit` (návšteva) | QR bod, deň, hodinové pásmo, príznak overenej polohy | žiadne |
| `SiteFeedback` (hodnotenie) | známka 1–5, typ poruchy z číselníka, krátka poznámka | iba ak ich niekto napíše do poznámky |
| `Activity` typu `self_tracked` | voliteľne: prihlásený človek si návštevu pripíše k sebe | áno, podľa pravidiel platných pre `self_tracked` |

Schémy sú v [`../../domain/entities/site-visit.md`](../../domain/entities/site-visit.md).

### 2. Poloha sa overí v telefóne

Stránka QR bodu si stiahne jeho verejné súradnice a vzdialenosť vypočíta v prehliadači. Na server odošle iba výsledok: `within` / `outside` / `not_shared` a pásmo presnosti. **Súradnice telefónu zariadenie neopustia.**

- Návšteva sa započíta, ak je výsledok `within` a presnosť polohy je najviac 100 m.
- Okruh je 200 m. Prevádzkovateľ ho môže zmenšiť, nie zväčšiť.
- Na dlhšej trase má každá tabuľka vlastný QR bod s vlastnými súradnicami.
- Kto polohu nepovolí alebo je mimo okruhu, môže stále poslať hodnotenie. Uloží sa s `location_verified: false` a nezapočíta sa ako návšteva.

### 3. Jedna návšteva na zariadenie, QR bod a deň

Prehliadač si pri prvom skene vytvorí náhodné tajomstvo, ktoré neopustí zariadenie. Pre každú návštevu z neho odvodí **denný kľúč**:

```
visit_token = SHA-256(device_secret ‖ checkpoint_id ‖ dátum)
```

Server podľa neho odmietne druhú návštevu toho istého QR bodu v ten istý deň. Kľúče z rôznych dní ani z rôznych QR bodov sa nedajú spojiť, lebo tajomstvo server nepozná. Kľúče sa mažú najneskôr po 48 hodinách a do event store sa nezapisujú.

### 4. Účet je voliteľný

Prihlásený človek môže po návšteve zvoliť „pripísať k mojim aktivitám“. Vznikne `Activity` typu `self_tracked` (`recorded_by: self`, `source: qr_checkin`, `facility_id`). Platí pre ňu všetko, čo pre vlastný záznam pohybu: je dobrovoľná, dá sa zmazať a štát ju dostane bez mena s kódom osoby.

`SiteVisit` odkaz na osobu ani na túto aktivitu **neobsahuje**. Štatistika miesta a štatistika osôb ostávajú oddelené.

### 5. Hodnotenie

- Známka 1–5 a typ poruchy z číselníka. Poznámka je voliteľná, najviac 500 znakov.
- Poznámku vidí **iba prevádzkovateľ** QR bodu. Maže sa po 12 mesiacoch.
- Verejný je iba priemer za posledných 12 mesiacov, a to až **od 10 hodnotení** (`Facility.rating`).
- Fotky sa v prvej verzii neprijímajú.
- Najviac jedno hodnotenie na denný kľúč a QR bod.

### 6. Príspevok prevádzkovateľovi

**SportUp platby nespracúva.** QR bod môže niesť odkaz na platbu prevádzkovateľa a odporúčanú sumu. SportUp nezaznamenáva, kto platil ani či platil. Vyzbieranú sumu vykazuje prevádzkovateľ v katalógu financií ako každý iný príjem.

### 7. Uchovávanie

| Údaj | Ako dlho |
|---|---|
| denný kľúč | najviac 48 hodín |
| jednotlivé návštevy | 30 dní, potom iba denné súčty za QR bod a hodinové pásmo |
| poznámka v hodnotení | 12 mesiacov |
| známka a typ poruchy | bez obmedzenia (neobsahujú osobné údaje) |

Verejné sú denné a mesačné súčty za športovisko. Rozpad na hodiny vidí iba prevádzkovateľ.

## Consequences

### Pozitívne

- Funguje bez registrácie, bez mena a bez toho, aby poloha opustila telefón.
- Nevzniká nový typ aktivity. Prepojenie s osobou používa existujúci `self_tracked`.
- Prevádzkovateľ dostane počet návštev aj hlásenia porúch z miest, kde dnes nemá nič.
- Hranica zo scenára 07 ostáva: k hobby aktivite sa osobné údaje nezapisujú.

### Negatívne / kompromisy

- **Návšteva nie je človek.** Kto kód nenaskenuje, nie je v číslach. Kto príde s dvoma zariadeniami, je v nich dvakrát. Výstupy sa preto volajú „zaznamenané návštevy“ a nemiešajú sa s počtom športujúcich osôb.
- Po vymazaní údajov prehliadača vznikne nové tajomstvo a ten istý deň sa dá započítať druhá návšteva.
- Bez spojenia medzi dňami sa nedá povedať, koľko ľudí sa na miesto vracia. Pravidelnosť sa meria iba cez `self_tracked`.

### Rizikové

- **Nafukovanie čísel.** Overenie v telefóne ani na serveri nezabráni tomu, aby niekto návštevy posielal skriptom. Opatrenia: obmedzenie počtu požiadaviek, sledovanie nezvyčajných výkyvov (QR bod s výkyvom sa do verejných súčtov nezaradí, kým ho niekto neposúdi) a pravidlo, že QR návštevy nie sú jediným podkladom pre rozhodnutie o peniazoch.
- **Podvrhnutý kód.** Prelepenú nálepku technicky nezastavíme. Opatrenia: čitateľná adresa `sportup.sk/tu/<kód>` na tabuľke, názov prevádzkovateľa z registra na stránke QR bodu, možnosť nahlásiť problém, stav `reported`.
- **Presnosť GPS.** V hale alebo v lese býva odchýlka nad 100 m. Hranica 100 m je odhad a treba ju overiť v teréne.

## Alternatívy zvažované

- **Overenie polohy na serveri** — telefón by poslal súradnice a server by vypočítal vzdialenosť. Odmietnuté: poloha sa dá podvrhnúť rovnako ľahko, takže dôveryhodnosť nezíska nič, a server by spracúval polohu ľudí.
- **Počítať každý sken** — najjednoduchšie, ale jeden človek by čísla nafúkol opakovaným skenovaním.
- **Trvalý identifikátor zariadenia** — umožnil by merať návraty, ale z návštev by sa dal zložiť pohyb zariadenia medzi miestami a dňami. To je presne to, čomu sa chceme vyhnúť.
- **Odtlačok z IP adresy a prehliadača s dennou soľou** — nevyžaduje ukladanie v zariadení, ale server by spracúval IP adresu a ľudia za spoločnou adresou by splynuli.
- **Povinný účet** — presné čísla o osobách, ale na ihrisku by to takmer nikto nepoužil a z miesta by sa stal záznam o ľuďoch.
- **Nový typ aktivity pre QR návštevu** — zbytočné, `self_tracked` už dobrovoľný vlastný záznam pokrýva.
- **Platby cez SportUp** — SportUp by vedel, kto platil, a niesol by povinnosti platobnej služby.

## Otvorené otázky

Tieto veci rozhodnutie nerieši a patria zodpovednej osobe alebo prevádzke:

1. **Právny základ a prevádzkovateľ údajov.** Závisí od toho, kto bude SportUp prevádzkovať.
2. **Tajomstvo v prehliadači.** Či naň treba súhlas podľa pravidiel o ukladaní údajov v koncovom zariadení, nevieme potvrdiť.
3. **Obmedzenie počtu požiadaviek.** Krátkodobo pracuje s IP adresou. K návšteve sa neukladá, ale aj toto spracovanie treba posúdiť.
4. **Hranica presnosti GPS** (100 m) a prahy pre nezvyčajné výkyvy. Určia sa po teste v teréne.
5. **Odkaz na platbu.** Ako sa overí, že patrí prevádzkovateľovi QR bodu.

## Implementačné poznámky

- Eventy: `CheckpointCreated`, `CheckpointRetired`, `CheckpointReported`, `SiteVisitRecorded`, `SiteFeedbackSubmitted`, `SiteFeedbackResolved`. Žiadny z nich nenesie denný kľúč ani text poznámky. Oboje žije mimo event store, aby sa dalo zmazať.
- Verejné volania (návrh): `GET /v1/public/checkpoints/{code}`, `POST /v1/public/checkpoints/{code}/visits`, `POST /v1/public/checkpoints/{code}/feedback`.
- Príklad volaní je v [scenári 12](../../scenarios/12-qr-site-visit.md).

## Referencie

- [`../../domain/entities/site-visit.md`](../../domain/entities/site-visit.md) — schémy
- [`../../scenarios/12-qr-site-visit.md`](../../scenarios/12-qr-site-visit.md) — tenisový kurt
- [`../../scenarios/07-hobby-activity.md`](../../scenarios/07-hobby-activity.md) — hobby aktivita bez osobných údajov
- [`../../catalogs/activities.md`](../../catalogs/activities.md) — typ `self_tracked`
- [`0001-event-sourcing-for-affiliations.md`](0001-event-sourcing-for-affiliations.md)
