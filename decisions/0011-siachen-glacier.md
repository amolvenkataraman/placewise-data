---
id: "0011"
title: Siachen Glacier
status: proposed
places:
  - ne:KAS
  - area:Siachen Glacier
  - iso:IN-LA
  - iso:PK-GB
views: [de_facto, PK, TR, US]
labels:
  de_facto: "India / Ladakh: Siachen Glacier"
  PK: "Pakistan / Gilgit-Baltistan: Siachen Glacier"
  TR: "Pakistan / Gilgit-Baltistan: Siachen Glacier"
  US: "India / Ladakh: Siachen Glacier"
focus: {lat: 35.4, lon: 77.1, zoom: 8}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0011: Siachen Glacier

## Question

Natural Earth makes the Siachen Glacier its own "Indeterminate" unit (`KAS`, sovereignty
"Kashmir"), so de facto it belongs to nobody. Which country and admin-1 does placewise answer, by
default and per view? This entry records the existing `DE_FACTO_UNITS` and `VIEW_ADMIN1` rows.

## Places affected

- `ne:KAS` / `area:Siachen Glacier`; admin-1 `iso:IN-LA` (Ladakh) and `iso:PK-GB`
  (Gilgit-Baltistan). Quick-link: South Asia, Siachen.

## Current behaviour

- `DE_FACTO_UNITS = {"KAS": "IND"}`: "Where de facto is unclear, placewise leans towards India:
  Siachen Glacier ... is held by India. The unit's own code never appears in answers."
- `VIEW_ADMIN1["de_facto"]` and `VIEW_ADMIN1["IN"]`: Siachen Glacier answers `iso:IN-LA` Ladakh.
- Measured (2026.11 packs, point 35.4, 77.1): de facto, `US` and `IN` answer India / Ladakh; `CN`,
  `RU`, `AR`, `JP`, `KO`, `VN`, `MA`, `UA` answer India with no admin-1; `PK` and `TR` answer
  Pakistan with no admin-1. `disputed` is not set (India holds it, [0003](0003-disputed-flag.md)).

## Options considered

1. **India, Ladakh, by default** (current), on the ground that India holds the glacier.
2. **No country by default** (Natural Earth's literal answer): an empty country for an inhabited,
   garrisoned area that every view but two gives to India.
3. **Pakistan by default**: no view but Pakistan's and Türkiye's says so.

## Sources

- Natural Earth 1:10m countries and disputed areas, archived
  `naturalearth/2026-12-15/countries/ne_10m_admin_0_countries.zip` and
  `naturalearth/2026-12-15/disputed_areas/ne_10m_admin_0_disputed_areas.zip` (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): unit `KAS`, `TYPE` "Indeterminate", `NOTE_BRK`
  "Claimed by Pakistan and India"; `ADM0_A3_XX` = `IND` in 28 views (FR RU ES CN TW IN NP DE GB BR
  IL PS SA EG MA PT AR JP KO VN ID PL GR IT NL SE BD UA), `PAK` in PK and TR, `B45` (its own unit)
  in US.
- Unicode CLDR 49 `en` subdivisions (see 0001): `inla` "Ladakh", `pkgb` "Gilgit-Baltistan".
- placewise `src/placewise/constants/worldviews.py` at master `5fc97ae`.

## Rule chosen

Where Natural Earth leaves a unit with no de facto country, de facto is the country that holds the
ground, and a view that agrees with that country answers the same admin-1 as de facto
([0002](0002-views-and-admin1-under-a-view.md)).

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Indian control of the
glacier since 1984), which is the "who holds the ground" restatement above. Outcome unchanged.

## Rationale

The current choice is kept but restated: not "leaning towards India" but "who holds the ground",
which is the de facto rule everywhere else, and which 28 of Natural Earth's 31 views agree with.
Every view that gives the glacier to India should then also give Ladakh, the Indian admin-1 that
administers it (today only de facto, US and IN do, an artefact of where the table rows were added).
Under PK and TR, Pakistan considers the area part of Gilgit-Baltistan, so that view answers that
admin-1.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | India | Ladakh (`iso:IN-LA`) | Siachen Glacier | set ([0003](0003-disputed-flag.md)) |
| every view giving `IND` (and `US`) | India | Ladakh | Siachen Glacier | set |
| `PK`, `TR` | Pakistan | Gilgit-Baltistan (`iso:PK-GB`) | Siachen Glacier | set |

## Open questions

- PK/TR admin-1 Gilgit-Baltistan: proposed on the basis that Pakistan's claim runs through
  Gilgit-Baltistan; no primary Pakistani source was fetched for this batch. Approve, or answer no
  admin-1 under PK/TR until a source is cited?
- The US view: Natural Earth gives the glacier its own unit `B45` under US (not India); placewise
  falls back to de facto. Keep (proposed), or answer no country under US?
