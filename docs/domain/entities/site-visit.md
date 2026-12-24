# Entity: Checkpoint, SiteVisit, SiteFeedback (QR návštevy)

> Záznam o mieste, nie o človeku. Rozhodnutie: [ADR-0004](../../architecture/decisions/0004-qr-site-visits.md).

## Účel

Na voľne prístupnom športovisku alebo trase nikto návštevy nezapisuje. Prevádzkovateľ tam umiestni tabuľku s QR kódom. Návštevník kód naskenuje, dá vedieť, že tam bol, a ak chce, ohodnotí stav miesta.

Tri entity:

- **Checkpoint** — QR bod, teda jedna tabuľka s kódom.
- **SiteVisit** — jedna zaznamenaná návšteva QR bodu.
- **SiteFeedback** — jedno hodnotenie stavu miesta.

Žiadna z nich neobsahuje `person_id`. Prepojenie s osobou je voliteľné a ide cez `Activity` typu `self_tracked`.

## Checkpoint (QR bod)

| Pole | Typ | Popis |
|---|---|---|
| `checkpoint_id` | UUID | Primárny kľúč |
| `code` | String | Krátky kód v adrese `sportup.sk/tu/<code>`; vytlačený na tabuľke aj čitateľne |
| `facility_id` | UUID FK | → Facility (športovisko alebo trasa z katalógu) |
| `label` | String | Názov bodu, napr. „Vstup na kurt“ alebo „Tabuľa č. 3“ |
| `coordinates` | GeoPoint | Súradnice tabuľky; verejné |
| `radius_m` | Integer | Okruh uznania návštevy; predvolene 200, najviac 200 |
| `operator_org_id` | UUID FK | → Organization (prevádzkovateľ, ktorý bod založil) |
| `contribution` | Object \| null | `url`, `suggested_amount_eur`; odkaz na platbu prevádzkovateľa |
| `valid_from` / `valid_to` | Date | Platnosť bodu |
| `status` | Enum | `active` / `retired` / `reported` (nahlásený problém, napr. prelepený kód) |

Jedno športovisko môže mať viac QR bodov. Na trase má každá tabuľka vlastný.

## SiteVisit (návšteva)

| Pole | Typ | Popis |
|---|---|---|
| `visit_id` | UUID | Primárny kľúč |
| `checkpoint_id` | UUID FK | → Checkpoint |
| `facility_id` | UUID FK | → Facility (kópia pre súčty) |
| `occurred_on` | Date | Deň návštevy |
| `hour_band` | Integer 0–23 | Hodina dňa; presný čas sa neukladá |
| `location_verified` | Boolean | Vždy `true`; návšteva bez overenej polohy nevznikne |
| `source` | Enum | `qr` |

Čo záznam zámerne **neobsahuje**: osobu, súradnice telefónu, IP adresu, identifikátor zariadenia, odkaz na `self_tracked` aktivitu.

Denný kľúč (`visit_token`) sa drží oddelene, iba na odmietnutie druhej návštevy v ten istý deň, a maže sa do 48 hodín.

Jednotlivé návštevy sa po 30 dňoch nahradia súčtom:

| Projekcia | Obsah |
|---|---|
| `site_visit_daily` | `checkpoint_id`, `occurred_on`, `hour_band`, `count` |

## SiteFeedback (hodnotenie)

| Pole | Typ | Popis |
|---|---|---|
| `feedback_id` | UUID | Primárny kľúč |
| `checkpoint_id` | UUID FK | → Checkpoint |
| `facility_id` | UUID FK | → Facility |
| `submitted_on` | Date | Deň odoslania |
| `condition_rating` | Integer 1–5 | Stav miesta |
| `issue_codes` | Array<String> | Typ poruchy z číselníka nižšie |
| `note` | String \| null | Najviac 500 znakov; vidí iba prevádzkovateľ; maže sa po 12 mesiacoch |
| `location_verified` | Boolean | Či bolo hodnotenie poslané z miesta |
| `status` | Enum | `new` / `acknowledged` / `resolved` |
| `resolved_on` | Date \| null | Kedy prevádzkovateľ poruchu uzavrel |

### Typy porúch (návrh číselníka)

| Kód | Význam |
|---|---|
| `damaged_equipment` | poškodené vybavenie |
| `surface` | povrch |
| `litter` | neporiadok |
| `signage` | značenie alebo informačná tabuľa |
| `lighting` | osvetlenie |
| `safety_hazard` | bezpečnostné riziko |
| `access_blocked` | neprístupné miesto, napr. spadnutý strom |
| `other` | iné |

### Verejné hodnotenie

`Facility.rating` je priemer `condition_rating` za posledných 12 mesiacov. Zverejní sa až od 10 hodnotení. Poznámky sa nezverejňujú nikdy.

## Prepojenie s osobou (voliteľné)

Prihlásený človek si môže návštevu pripísať k sebe. Vznikne samostatná aktivita:

```json
{
  "activity_type": "self_tracked",
  "recorded_by": "self",
  "source": "qr_checkin",
  "facility_id": "fac-vzor-0000-4000-8000-0000000000c1",
  "occurred_at": "2026-06-14T17:00:00+02:00"
}
```

Platia pre ňu pravidlá vlastného záznamu pohybu z [`../../catalogs/activities.md`](../../catalogs/activities.md). `SiteVisit` sa s ňou nespája.

## Kto čo vidí

| Údaj | Verejnosť | Prevádzkovateľ | Štát a samospráva |
|---|---|---|---|
| QR bod a jeho súradnice | áno | áno | áno |
| denné a mesačné súčty návštev | áno | áno | áno |
| rozpad na hodiny | nie | áno | nie |
| priemerné hodnotenie (od 10 hodnotení) | áno | áno | áno |
| typy porúch | nie | áno | súhrnne |
| poznámky | nie | áno | nie |

## Referencie

- [`facility.md`](facility.md) — športovisko
- [`activity.md`](activity.md) — hobby aktivita a `self_tracked`
- [`../../scenarios/12-qr-site-visit.md`](../../scenarios/12-qr-site-visit.md)
- [`../../architecture/decisions/0004-qr-site-visits.md`](../../architecture/decisions/0004-qr-site-visits.md)
