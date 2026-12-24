# Scenár 12 — QR návšteva na voľne prístupnom kurte

## Východisko

Obec Vzorová má voľne prístupný **tenisový kurt**. Nikto na ňom nevedie rezervácie ani zápisy. Obec chce vedieť, ako sa kurt využíva a čo na ňom treba opraviť, a zároveň ponúknuť možnosť prispieť na údržbu.

Pri vstupe preto umiestni tabuľku s QR kódom:

> **Športovali ste tu? Dajte nám vedieť.**
> Naskenujte kód, a ak chcete, ohodnoťte, v akom je to tu stave. Pomôžete nám lepšie prevádzkovať toto miesto pre váš zážitok. Bez registrácie a bez mena.

Kľúčový princíp: návšteva je **záznam o mieste, nie o človeku** ([ADR-0004](../architecture/decisions/0004-qr-site-visits.md)). Obec, kurt aj sumy sú vymyslené.

## Aktéri

- **Obec Vzorová** — prevádzkovateľ kurtu (`org-vzor-0000-4000-8000-0000000000a1`)
- **Facility** — Tenisový kurt Vzorová (`fac-vzor-0000-4000-8000-0000000000c1`)
- **Checkpoint** — QR bod „Vstup na kurt“ (`chk-vzor-0000-4000-8000-0000000000d1`, kód `VZR7K2`)
- **Návštevník** — neznámy; systém o ňom nič nevie a nič nezisťuje

## Cieľ

1. Založiť QR bod so súradnicami a okruhom 200 m.
2. Zaznamenať návštevu bez osobných údajov a bez odoslania polohy.
3. Prijať hodnotenie stavu kurtu.
4. Ukázať prevádzkovateľovi súčty a hlásenia.
5. Ukázať hranice: čo systém zámerne nerobí.

## Kroky

### Krok 1: Obec založí QR bod

```http
POST /v1/facilities/fac-vzor-0000-4000-8000-0000000000c1/checkpoints HTTP/1.1
Authorization: Bearer <token certifikovanej aplikácie obce>
Content-Type: application/json
Idempotency-Key: chk-vzor-vstup-2026

{
  "label": "Vstup na kurt",
  "coordinates": { "lat": 48.4250, "lng": 18.6400 },
  "radius_m": 200,
  "contribution": {
    "url": "https://platby.vzorova.example/kurt",
    "suggested_amount_eur": 5
  }
}
```

```json
{
  "checkpoint_id": "chk-vzor-0000-4000-8000-0000000000d1",
  "code": "VZR7K2",
  "public_url": "https://sportup.sk/tu/VZR7K2",
  "status": "active"
}
```

```
Event: CheckpointCreated
  aggregate: Checkpoint
  aggregate_id: chk-vzor-0000-4000-8000-0000000000d1
  data: { facility_id, label, coordinates, radius_m: 200 }
```

Adresa `sportup.sk/tu/VZR7K2` je na tabuľke vytlačená aj čitateľne, nielen v kóde.

### Krok 2: Návštevník naskenuje kód

Telefón otvorí stránku QR bodu. Tá si vyžiada verejné údaje:

```http
GET /v1/public/checkpoints/VZR7K2 HTTP/1.1
```

```json
{
  "label": "Vstup na kurt",
  "facility_name": "Tenisový kurt Vzorová",
  "operator_name": "Obec Vzorová",
  "coordinates": { "lat": 48.4250, "lng": 18.6400 },
  "radius_m": 200,
  "contribution": { "url": "https://platby.vzorova.example/kurt", "suggested_amount_eur": 5 }
}
```

Meno prevádzkovateľa pochádza z registra organizácií, nie z údajov na tabuľke.

### Krok 3: Telefón overí polohu a zapíše návštevu

Prehliadač so súhlasom návštevníka zistí polohu a **sám** vypočíta vzdialenosť od súradníc QR bodu. Vyjde 35 m pri presnosti do 25 m. Na server odíde iba výsledok a denný kľúč:

```http
POST /v1/public/checkpoints/VZR7K2/visits HTTP/1.1
Content-Type: application/json

{
  "location_check": "within",
  "accuracy_band": "le_25",
  "visit_token": "9f2c…e41a"
}
```

```json
{ "recorded": true, "occurred_on": "2026-06-14" }
```

```
Event: SiteVisitRecorded
  aggregate: Checkpoint
  aggregate_id: chk-vzor-0000-4000-8000-0000000000d1
  data: { occurred_on: "2026-06-14", hour_band: 17, location_verified: true, source: "qr" }
```

Event nenesie denný kľúč, súradnice telefónu ani nič o zariadení.

### Krok 4: Návštevník ohodnotí stav kurtu

```http
POST /v1/public/checkpoints/VZR7K2/feedback HTTP/1.1
Content-Type: application/json

{
  "condition_rating": 3,
  "issue_codes": ["damaged_equipment"],
  "note": "Sieť je na jednej strane roztrhnutá.",
  "location_check": "within",
  "visit_token": "9f2c…e41a"
}
```

```
Event: SiteFeedbackSubmitted
  aggregate: Checkpoint
  aggregate_id: chk-vzor-0000-4000-8000-0000000000d1
  data: { condition_rating: 3, issue_codes: ["damaged_equipment"], location_verified: true }
```

Text poznámky v evente nie je. Uloží sa mimo event store, aby sa dal po 12 mesiacoch zmazať.

### Krok 5: Príspevok na údržbu

Stránka ponúkne odkaz na platbu obce s odporúčanou sumou 5 €. **Platba prebehne mimo SportUp.** SportUp nevie, či návštevník zaplatil. Obec vyzbieranú sumu vykáže v katalógu financií.

### Krok 6: Obec si pozrie súčty a hlásenia

```http
GET /v1/facilities/fac-vzor-0000-4000-8000-0000000000c1/visit-stats?period=2026-06 HTTP/1.1
Authorization: Bearer <token certifikovanej aplikácie obce>
```

```json
{
  "period": "2026-06",
  "recorded_visits": 212,
  "busiest_hour_bands": [17, 18, 10],
  "feedback": { "count": 14, "average_rating": 3.6, "open_issues": 2 },
  "data_form": "aggregate_only_no_pii"
}
```

Obec poruchu opraví a hlásenie uzavrie (`SiteFeedbackResolved`).

## Side effects

| Projekcia | Zmena |
|---|---|
| `site_visit_daily` | súčet za QR bod, deň a hodinové pásmo |
| `facility_feedback_summary` | priemer a počet hodnotení; verejné od 10 hodnotení |
| `facility_open_issues` | otvorené hlásenia pre prevádzkovateľa |

Žiadna projekcia o osobách sa nedotkne.

## Edge cases

### Sken mimo okruhu

Výsledok `outside` návštevu nezapíše. Stránka vysvetlí, že návšteva platí do 200 m od tabuľky. Hodnotenie sa poslať dá, uloží sa s `location_verified: false`.

### Poloha nepovolená alebo nepresná

Pri `not_shared` alebo presnosti nad 100 m sa návšteva nezapíše. Stránka ponúkne opakovanie. Hodnotenie ostáva možné.

### Druhý sken v ten istý deň

Server podľa denného kľúča vráti `{ "recorded": false, "reason": "already_recorded_today" }`. Súčet sa nezmení.

### Prihlásený návštevník

Ak je návštevník prihlásený v aplikácii, môže zvoliť „pripísať k mojim aktivitám“. Vznikne samostatná `Activity` typu `self_tracked` so `source: qr_checkin`. Návšteva v súčtoch miesta ostáva bez odkazu na osobu.

### Meno v poznámke

Poznámka môže obsahovať meno, napríklad sťažnosť na konkrétneho človeka. Preto ju vidí iba prevádzkovateľ, nikdy sa nezverejní a po 12 mesiacoch sa maže. Formulár na to pri písaní upozorní.

### Prelepený kód

Ak niekto nahlási, že tabuľka vedie inam, QR bod prejde do stavu `reported`. Stránka zobrazí upozornenie a odkaz na platbu sa skryje, kým prevádzkovateľ tabuľku neskontroluje.

### Nezvyčajný výkyv

Ak počet návštev QR bodu prudko prekročí bežnú úroveň, bod sa označí na posúdenie a do verejných súčtov sa dočasne nezaradí. Prahy určí prevádzka.

## Test data

`data/scenarios/12-qr-site-visit/`:

```
fixtures.json    ← obec Vzorová, tenisový kurt, QR bod VZR7K2
expected.json    ← site_visit_daily + facility_feedback_summary (bez PII)
events.json      ← CheckpointCreated + SiteVisitRecorded + SiteFeedbackSubmitted
```

## Status

- [x] Obsah doplnený
- [ ] Review
- [ ] Schválené

## Referencie

- [`../architecture/decisions/0004-qr-site-visits.md`](../architecture/decisions/0004-qr-site-visits.md)
- [`../domain/entities/site-visit.md`](../domain/entities/site-visit.md)
- [`07-hobby-activity.md`](07-hobby-activity.md) — hobby aktivita bez osobných údajov
- [`06-facility-registration.md`](06-facility-registration.md) — registrácia športoviska
