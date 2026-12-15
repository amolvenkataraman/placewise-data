---
id: "0017"
title: Western Sahara
status: proposed
places:
  - iso:EH
  - area:W. Sahara
  - iso:MA-15
  - iso:MA-16
views: [de_facto, MA, US, ES]
labels:
  de_facto: "west of the berm Morocco / the region, east Western Sahara: Western Sahara"
  MA: "Morocco: Western Sahara"
  US: "Morocco: Western Sahara (corrected per Proclamation 10126)"
  ES: "Western Sahara: Western Sahara"
focus: {lat: 24.5, lon: -13.0, zoom: 5}
points:
  - {name: "W. Sahara, Moroccan-held (Laayoune)", lat: 27.1536, lon: -13.2033}
  - {name: "W. Sahara, Moroccan-held (Dakhla)", lat: 23.7136, lon: -15.9355}
  - {name: "W. Sahara, east of the berm (Tifariti)", lat: 26.158, lon: -10.567}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0017: Western Sahara

## Question

What is Western Sahara called and what do its two parts (the Moroccan-administered west of the
berm, the Polisario-administered east) answer by default and per view?

## Places affected

- `iso:EH` (Natural Earth `SAH`, the eastern part), the two `area:W. Sahara` polygons (`MAR` west
  and `SAH` east), Moroccan admin-1 `iso:MA-15` and `iso:MA-16` (Natural Earth's pre-2015 regions).
  Quick-link: Western Sahara.

## Current behaviour

- West of the berm (2026.11 packs, Laayoune 27.15, -13.2), de facto: **Morocco** / Laâyoune -
  Boujdour - Sakia El Hamra, `disputed` "W. Sahara". Under the views that give `SAH` (US RU ES CN
  TW NP PK DE GB BR IL EG PT AR JP KO VN GR IT SE BD UA): **Western Sahara** / the same Moroccan
  admin-1.
- East of the berm (26.0, -10.5), de facto: Western Sahara; under FR IN PS SA MA TR ID PL NL:
  Morocco.
- Under `US`: **Western Sahara**, although the United States recognised Moroccan sovereignty over
  the whole territory in December 2020. Natural Earth 5.1.1 (2022) did not follow.

## Options considered

1. **Name "Western Sahara"** everywhere (proposed): CLDR `EH`, UN M49, both parties' English
   usage of the territory's name ("Sahrawi Arab Democratic Republic" and "Moroccan Sahara" /
   "Southern Provinces" are each side's terms and become aliases).
2. **De facto split along the berm** (current, kept).
3. **US view: Morocco for the whole territory** (proposed correction).

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `EH`
  "Western Sahara". CLDR 49 subdivisions: `ma15` "Laâyoune-Boujdour-Sakia El Hamra", `ma16`
  "Oued Ed-Dahab-Lagouira".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 732 "Western Sahara".
- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in 0001): `SAH` `NAME`
  "W. Sahara", `FORMAL_EN` "Sahrawi Arab Democratic Republic", `TYPE` "Indeterminate"; area
  W. Sahara (`MAR`) `NOTE_BRK` "Admin. by Morocco; Claimed by Western Sahara", `SAH` in 22 views
  including US; area W. Sahara (`SAH`) "Self admin.; Claimed by Morocco", `MAR` in FR IN PS SA MA
  TR ID PL NL.
- Proclamation 10126 of December 4, 2020, *Recognizing the Sovereignty of the Kingdom of Morocco
  Over the Western Sahara*, 85 FR 81329 (December 15, 2020),
  https://www.govinfo.gov/content/pkg/DCPD-202000886/html/DCPD-202000886.htm (retrieved
  2026-12-15): "the United States recognizes Moroccan sovereignty over the entire Western Sahara
  territory".
- UN Special Committee on Decolonization, report for 2024 (A/79/23),
  https://documents.un.org/doc/undoc/gen/n24/203/12/pdf/n2420312.pdf (retrieved 2026-12-15):
  Western Sahara is one of "the 17 Non-Self-Governing Territories on its agenda" (chapter VIII,
  "Gibraltar and Western Sahara").

## Rule chosen

De facto; views from Natural Earth, corrected where a view contradicts the government's own
published act ([0015](0015-kosovo.md)); [0002](0002-views-and-admin1-under-a-view.md) for the
admin-1.

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (the berm has not
moved since the 1991 ceasefire, though the Polisario Front declared the ceasefire over in 2020), so
de facto Morocco west of the berm and Western Sahara east of it. Outcome unchanged; the nearest case
to the stable/fragile line after Scarborough (see 0043's open question).

## Rationale

The berm is the de facto line; Natural Earth draws it and placewise keeps it. Under a view that
answers "Western Sahara" for the Moroccan-held west, a Moroccan admin-1 is a contradiction, so it
is dropped (0002). The US view is corrected from a primary US act that Natural Earth has not
caught up with; the correction is an assignment only (whole Natural Earth polygons), not new
geometry.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | west: Morocco; east: Western Sahara | west: the Moroccan region; east: none | Western Sahara | set |
| FR IN PS SA MA TR ID PL NL | Morocco (whole territory) | the Moroccan region (west); none (east) | Western Sahara | set |
| `US` (corrected) | Morocco (whole territory) | as above | Western Sahara | set |
| the other views | Western Sahara (whole territory) | none | Western Sahara | set |

## Open questions

- Approve the US-view correction (Proclamation 10126)? Several other governments have since moved
  towards Morocco's autonomy plan (France is already `MAR` in Natural Earth); others are not
  re-checked in this batch.
- Natural Earth's Moroccan admin-1 are the pre-2015 regions; the 2015 regions (Laâyoune-Sakia El
  Hamra, Dakhla-Oued Ed-Dahab) need an admin-1 source (amolvenkataraman/placewise-data#9).
