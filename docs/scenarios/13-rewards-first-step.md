# Scenár 13 — Prvý krok, tri pečiatky a odmena pre miesto

## Východisko

Jana sa dlho nehýbala. Nainštaluje si aplikáciu, prihlási sa štátnym eID a začne trojtýždňový plán Prvý krok. Obec Vzorová má zbierku pečiatok a na ihrisku pri škole vyhlásený cieľ: po 500 overených návštevách dostane ihrisko nový povrch.

Scenár ukazuje všetky tri druhy odmien naraz: **pre mňa** (odznaky, pečiatky), **pre nás** (obec) a **pre miesto** (príspevok). Model je v [`../domain/entities/rewards.md`](../domain/entities/rewards.md). Osoba, obec, miesta aj sumy sú vymyslené.

## Aktéri

- **Jana** — dospelá, overený pas cez eID (`per-vzor-0000-4000-8000-0000000000e1`), obec Vzorová, prepínač Moja obec zapnutý
- **Obec Vzorová** — 2 400 obyvateľov, veľkostná skupina `S2` (`org-vzor-0000-4000-8000-0000000000a1`)
- **Mestská plaváreň Vzorová** — partner, ktorý poskytuje výhodu (`org-vzor-0000-4000-8000-0000000000a2`)
- **Miesta s QR bodom** — Náučný chodník Háj (`…c2`), Ihrisko pri škole (`…c3`), Park (`…c4`)
- **Zbierka** — „Ihriská a trasy obce Vzorová“, 10 miest (`col-vzor-0000-4000-8000-0000000000f1`)
- **Cieľ miesta** — „Nový povrch ihriska“, 500 overených návštev (`goal-vzor-0000-4000-8000-000000000101`)

## Cieľ

1. Zapísať tri vlastné záznamy z QR kódu v troch týždňoch.
2. Udeliť odznaky bez bodov.
3. Overiť výhodu odpoveďou áno alebo nie.
4. Dosiahnuť cieľ miesta a zapísať príspevky do katalógu financií.
5. Ukázať, že počty obce sa menia iba overeným rytmom.

## Kroky

### Krok 1: Prvá pečiatka (12. 12. 2026)

Jana naskenuje QR kód na začiatku náučného chodníka. Telefón overí polohu a Jana zvolí „pripísať k mojim aktivitám“.

```http
POST /v1/my/activities HTTP/1.1
Authorization: Bearer <token osoby>
Content-Type: application/json

{
  "activity_type": "self_tracked",
  "source": "qr_checkin",
  "movement_kind": "walk",
  "occurred_on": "2026-12-12",
  "duration_band": "30_60",
  "facility_id": "fac-vzor-0000-4000-8000-0000000000c2"
}
```

```json
{
  "activity_id": "act-vzor-0000-4000-8000-000000000201",
  "verified": true,
  "awards": ["first_stamp"],
  "first_step": { "weeks_done": 1, "weeks_needed": 3 },
  "rhythm": { "weeks_with_movement": 1, "of_weeks": 6 }
}
```

Anonymná návšteva miesta (`SiteVisit`) vznikne zvlášť podľa [scenára 12](12-qr-site-visit.md) a s Janou sa nespája.

### Krok 2: Druhý týždeň, ihrisko pri škole (19. 12. 2026)

Jana príde s babkou. Zapíše spoločnú aktivitu (`together: true`). Vznikne odznak `together`. Kto s ňou bol, sa neuloží.

Návšteva sa započíta do cieľa miesta: `place_goal_progress.verified_visits` stúpne zo 498 na 499.

### Krok 3: Tretí týždeň, park (26. 12. 2026)

Tretí záznam v treťom týždni po sebe:

```json
{
  "activity_id": "act-vzor-0000-4000-8000-000000000203",
  "verified": true,
  "awards": ["first_step", "three_places"],
  "collections": [
    { "collection_id": "col-vzor-0000-4000-8000-0000000000f1", "stamps": 3, "of": 10 }
  ],
  "rhythm": { "weeks_with_movement": 3, "of_weeks": 6 }
}
```

Rytmus Jana ešte nemá, chýba jej jeden týždeň.

### Krok 4: Výhoda za tri pečiatky

Plaváreň ponúka vstup za polovicu každému, kto má aspoň tri pečiatky zo zbierky obce:

```json
{
  "offer_id": "off-vzor-0000-4000-8000-000000000301",
  "provider_org_id": "org-vzor-0000-4000-8000-0000000000a2",
  "title": "Vstup na plaváreň za polovicu",
  "condition": { "type": "collection_stamps", "collection_id": "col-vzor-0000-4000-8000-0000000000f1", "min": 3 },
  "audience": "adults",
  "limit_per_person": { "count": 1, "per": "month" }
}
```

Jana si v aplikácii vyžiada kód a ukáže ho pri pokladni. Plaváreň ho overí:

```http
POST /v1/verify/benefit HTTP/1.1
Authorization: Bearer <token certifikovanej aplikácie plavárne>
Content-Type: application/json

{ "token": "vft_7ac1…", "offer_id": "off-vzor-0000-4000-8000-000000000301" }
```

```json
{ "result": { "valid": true, "data_form": "boolean_only_no_pii" } }
```

Plaváreň nevie, kto Jana je, kde bola ani koľko pečiatok má. Jana vidí overenie v zozname „Kto si čo overil“.

### Krok 5: Ihrisko dosiahne cieľ

O deň neskôr zapíše iný človek 500. overenú návštevu. Cieľ prejde do stavu `under_review`, počty sa skontrolujú a stav sa zmení na `reached`.

| Prispievateľ | Druh | Suma |
|---|---|---|
| Obec Vzorová | `base` | 3 000 € |
| kraj | `match` | 3 000 € |
| miestna firma | `partner` | 1 000 € |

Každý prispievateľ vyplatí svoj prísľub priamo a zapíše ho do katalógu financií. SportUp peniaze nedrží. Jana má z ihriska pečiatku, preto dostane odznak `place_helper` a pri pečiatke vidí: „Toto ihrisko dostane nový povrch aj vďaka vám.“

### Krok 6: Počty obce

Jana má prepínač Moja obec zapnutý, ale overený rytmus ešte nemá. Do aktívnych obyvateľov sa preto nezapočíta:

```json
{
  "territory_code": "vzorova",
  "period": "2026-12",
  "population": 2400,
  "active_residents": 312,
  "activity_coefficient": 7.7,
  "first_step_completed": 41,
  "size_group": "S2"
}
```

Koeficient aktivity je 2 400 / 312 = 7,7. Aktívny je zhruba každý ôsmy obyvateľ. Zmení sa až vtedy, keď Jana splní štvrtý týždeň. Počet ľudí, ktorí dokončili Prvý krok, stúpol o jedného hneď.

## Side effects

| Projekcia | Zmena |
|---|---|
| `person_rewards` (iba pre Janu) | odznaky `first_stamp`, `together`, `first_step`, `three_places`, `place_helper`; 3 pečiatky z 10 |
| `place_goal_progress` | 500 z 500, stav `reached` |
| `territory_stats` | `first_step_completed` +1; `active_residents` bez zmeny |
| katalóg financií | tri príspevky po vyplatení |
| `benefit_offer_usage` | +1; verejné od 20 využití |

## Edge cases

### Ručný zápis

Ak by Jana tretí týždeň zapísala ručne, plán Prvý krok aj vlastný rytmus sa splnia. Pečiatka, výhoda ani cieľ miesta sa nezmenia, lebo záznam nie je overený.

### Druhý sken v ten istý deň

Druhý záznam z toho istého miesta v ten istý deň pečiatku ani návštevu nepridá.

### Pas iba v telefóne

Bez overeného pasu Jana získa odznaky aj pečiatky, počíta ich telefón. Výhodu, obec ani cieľ miesta nemá, lebo server o nej nič nevie.

### Druhé overenie v tom istom mesiaci

Limit je raz za mesiac. Ďalší kód sa nevydá a aplikácia ukáže, odkedy bude výhoda znova dostupná. Plaváreň sa nič nedozvie.

### Dieťa

Dieťa dostane odznaky a pečiatky. Výhodu plavárne nie, lebo ponuka je `audience: adults`. Záznam dieťaťu zapisuje zákonný zástupca.

### Obec pod prahom

Obec s menej než 20 aktívnymi obyvateľmi koeficient nemá a v lige sa neuvádza. Prvý stupeň titulu môže získať iba kritériami snahy.

### Zmazaný záznam

Ak Jana záznam z ihriska zmaže, zmizne jej pečiatka a súhrnné počty sa prepočítajú. Cieľ miesta, ktorý už bol potvrdený, sa nevracia.

### Nezvyčajný výkyv

Ak počet overených návštev prudko stúpne, cieľ ostane v stave `under_review`, kým prevádzka výkyv neposúdi.

## Test data

`data/scenarios/13-rewards-first-step/`:

```
fixtures.json    ← obec Vzorová, plaváreň, tri miesta, zbierka, cieľ miesta, ponuka výhody, Jana
expected.json    ← odznaky a pečiatky Jany, postup cieľa, súhrn obce, čo vidí partner
events.json      ← SelfActivityRecorded, BadgeAwarded, VerificationPerformed, PlaceGoalReached
```

## Status

- [x] Obsah doplnený
- [ ] Review
- [ ] Schválené

## Referencie

- [`../domain/entities/rewards.md`](../domain/entities/rewards.md)
- [`../domain/sport-passport-app.md`](../domain/sport-passport-app.md)
- [`12-qr-site-visit.md`](12-qr-site-visit.md)
- [`04-commercial-verification.md`](04-commercial-verification.md)
