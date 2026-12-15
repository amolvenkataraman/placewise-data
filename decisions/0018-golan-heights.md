---
id: "0018"
title: Golan Heights (and Shebaa Farms)
status: proposed
places:
  - area:Golan Heights
  - area:UNDOF Zone
  - area:Shebaa Farms
  - iso:IL-Z
  - iso:SY-QU
views: [de_facto, US, RU, FR]
labels:
  de_facto: "Israel / Northern District: Golan Heights"
  US: "Israel / Northern District: Golan Heights"
  RU: "Syria / Quneitra: Golan Heights"
  FR: "Israel / Northern District: Golan Heights (B16 falls back to de facto)"
focus: {lat: 33.0, lon: 35.75, zoom: 9}
points:
  - {name: "Golan Heights", lat: 33.0, lon: 35.75}
  - {name: "UNDOF Zone (Quneitra)", lat: 33.1427, lon: 35.8496}
  - {name: "Shebaa Farms", lat: 33.2897, lon: 35.6749}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0018: Golan Heights

## Question

What does the Israeli-administered Golan answer by default and per view, and which admin-1?

## Places affected

- `area:Golan Heights`, `area:UNDOF Zone`, `area:Shebaa Farms`; admin-1 `iso:IL-Z` (Israel's
  Northern District) and `iso:SY-QU` (Quneitra). Quick-link: Golan / West Bank / East Jerusalem /
  Gaza.

## Current behaviour

- De facto (2026.11 packs, 33.0, 35.75): Israel / HaZafon, `disputed` "Golan Heights".
- Views Natural Earth gives `SYR` (RU CN TW IN NP PK PS SA EG MA AR KO VN TR ID BD): **Syria /
  HaZafon** (an Israeli district under Syria; see [0002](0002-views-and-admin1-under-a-view.md)).
- Views Natural Earth gives its own unit `B16` (FR ES DE GB BR PT JP PL GR IT NL SE UA): B16 is not
  a country, so placewise falls back to de facto, Israel.
- `US`: Israel (Natural Earth follows the 2019 US recognition).

## Options considered

1. **Natural Earth as is, with admin-1 fixed** (proposed): de facto and US Israel / Northern
   District; SYR views Syria / Quneitra; B16 views as de facto.
2. **B16 views answer Syria**: those governments regard the Golan as Syrian territory under Israeli
   occupation; Natural Earth chose an "indeterminate" unit rather than Syria for them, which
   placewise would be overriding for 13 views.
3. **B16 views answer no country**: Natural Earth's literal intent, but an empty country for an
   inhabited area.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Golan Heights `ADM0_A3` ISR, `NOTE_BRK` "Admin.
  By Israel; Claimed by Syria", `SYR` in 16 views, `B16` in 13; UNDOF Zone `ADM0_A3` SYR "UN
  Patrolled Zone in Syria"; Shebaa Farms `ADM0_A3` ISR, "Admin. By Israel; Claimed by Lebanon",
  `LBN` in every view but IL.
- Proclamation 9852 of March 25, 2019, *Recognizing the Golan Heights as Part of the State of
  Israel*, 84 FR 11875 (March 28, 2019), FR Doc. 2019-06199,
  https://www.govinfo.gov/content/pkg/FR-2019-03-28/pdf/2019-06199.pdf (retrieved 2026-12-15):
  "the United States recognizes that the Golan Heights are part of the State of Israel."
- Unicode CLDR 49 `en` subdivisions (see 0001): `ilz` "Northern District", `syqu` "Quneitra".

## Rule chosen

De facto; Natural Earth's views; [0002](0002-views-and-admin1-under-a-view.md) for admin-1, with
the claimant's admin-1 where it is clear; [0001](0001-default-english-labels.md) rule 3 for its
name (CLDR's "Northern District" replaces Natural Earth's transliteration "HaZafon").

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Israeli
administration since 1967), so de facto Israel. Outcome unchanged. (Israel's positions in Syria
beyond the Golan since December 2024 are outside Natural Earth's polygon and not decided here.)

## Rationale

Israel administers the Golan, and the US view follows the 2019 proclamation, so both answer Israel
with the district Israel administers it from. The views that give Syria answer Syria's governorate
(Quneitra). Natural Earth's B16 is a deliberate "neither" answer; placewise keeps Natural Earth's
reading rather than substituting its own for 13 governments.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto`, `US`, `IL` | Israel | Northern District (`iso:IL-Z`) | Golan Heights | set |
| RU CN TW IN NP PK PS SA EG MA AR KO VN TR ID BD | Syria | Quneitra (`iso:SY-QU`) | Golan Heights | set |
| FR ES DE GB BR PT JP PL GR IT NL SE UA (`B16`) | as `de_facto` | as `de_facto` | Golan Heights | set |

Shebaa Farms: Israel de facto (and IL); Lebanon (no admin-1) in every other view; `disputed` set.

## Open questions

- `B16` views: keep the de facto fallback (proposed), or answer Syria (option 2), or no country?
