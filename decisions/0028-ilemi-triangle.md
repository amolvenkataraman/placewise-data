---
id: "0028"
title: Ilemi Triangle
status: proposed
places:
  - area:Ilemi Triangle
  - iso:KE-43
views: [de_facto, RU, ES, CN, TW]
labels:
  de_facto: "Kenya / Turkana: Ilemi Triangle"
  RU: "South Sudan: Ilemi Triangle"
  ES: "South Sudan: Ilemi Triangle"
  CN: "South Sudan: Ilemi Triangle"
  TW: "South Sudan: Ilemi Triangle"
focus: {lat: 4.9, lon: 35.4, zoom: 8}
points:
  - {name: "Ilemi Triangle, Kenya-held", lat: 4.9, lon: 35.4}
  - {name: "Ilemi Triangle, South Sudan-held strip", lat: 4.6093, lon: 35.6761}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0028: Ilemi Triangle

## Question

What does the Ilemi Triangle (administered by Kenya, claimed by South Sudan) answer by default and
per view? Natural Earth has two overlapping polygons for it.

## Places affected

- `area:Ilemi Triangle` (Natural Earth's two rows "Ilemi Triangle", `ADM0_A3` KEN, and "Ilemi
  Triange" [sic], `ADM0_A3` SDS; `AREA_NAMES` fixes the spelling), admin-1 `iso:KE-43` Turkana.
  Quick-link: Ilemi.

## Current behaviour

- De facto (2026.11 packs, 4.9, 35.3): Kenya / Rift Valley (Natural Earth's former province), 
  `disputed` "Ilemi Triangle".
- `RU`, `CN` (Natural Earth `SDS`): South Sudan / Rift Valley (a Kenyan admin-1 under South Sudan).

## Options considered

1. **Kenya de facto, South Sudan under RU ES CN TW** (Natural Earth, proposed), admin-1 fixed.
2. **Treat the inner (Kenyan) and outer (South Sudanese) polygons separately**: Natural Earth's
   intent, which the US Office of the Geographer's guidance also reflects (two lines); placewise's
   worldviews layer already reads both rows.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): "Ilemi Triangle" `ADM0_A3` KEN, `NOTE_BRK`
  "Admin. by Kenya; Claimed by South Sudan", `SDS` in RU ES CN TW, `B17` in 17 views; "Ilemi
  Triange" `ADM0_A3` SDS, `KEN` in RU ES, `B74` in 17 views.
- US Department of State, Office of the Geographer, Guidance Bulletin No. 30, *South Sudan - Sudan
  Boundaries* (20 July 2011),
  https://data.geodata.state.gov/guidance/DoS_Bulletin_30-South-Sudan-Sudan-2011.pdf (retrieved
  2026-12-15): "Continue to depict the disputed Ilemi 'triangle' between Kenya and South Sudan".
- Unicode CLDR 49 `en` subdivisions (see 0001): `ke43` "Turkana".

## Rule chosen

De facto; Natural Earth's views; [0002](0002-views-and-admin1-under-a-view.md);
[0001](0001-default-english-labels.md) rule 3 (Kenya's counties since 2013 replace Natural Earth's
former provinces where a source exists).

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Kenyan
administration), so de facto Kenya. Outcome unchanged.

## Rationale

Kenya administers the triangle as part of Turkana County. The views Natural Earth gives to South
Sudan answer South Sudan with no admin-1 (South Sudan's states are not sourced here). Natural
Earth's admin-1 for Kenya is the pre-2013 provinces; that is a general admin-1 source gap, not a
contested call, noted for amolvenkataraman/placewise-data#9.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Kenya | Turkana (`iso:KE-43`) when county data exists; else the polygon's | Ilemi Triangle | set |
| `RU`, `ES`, `CN`, `TW` | South Sudan | none | Ilemi Triangle | set |

## Open questions

- Natural Earth's two rows disagree in detail: the outer row ("Ilemi Triange", de facto South
  Sudan) gives Kenya under RU and ES, while the inner row gives South Sudan under RU, ES, CN and
  TW. placewise applies each row to the points inside it; accept Natural Earth's columns as they
  are (proposed)? The `B17`/`B74` views fall back to de facto, as with the Golan's `B16`.
