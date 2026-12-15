---
id: "0023"
title: Abkhazia and South Ossetia
status: proposed
places:
  - area:Abkhazia
  - area:South Ossetia
  - iso:GE-AB
  - iso:GE-SK
views: [de_facto, RU]
labels:
  de_facto: "Georgia / Abkhazia or Shida Kartli: Abkhazia, South Ossetia"
  RU: "Georgia / Abkhazia or Shida Kartli: Abkhazia, South Ossetia"
focus: {lat: 42.85, lon: 41.68, zoom: 7}
points:
  - {name: "Abkhazia (Sukhumi)", lat: 43.0015, lon: 41.0234}
  - {name: "South Ossetia (Tskhinvali)", lat: 42.2257, lon: 43.9701}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0023: Abkhazia and South Ossetia

## Question

What do Abkhazia and South Ossetia answer by default and per view?

## Places affected

- `area:Abkhazia` (Natural Earth unit `B35`), `area:South Ossetia` (`B37`), admin-1 `iso:GE-AB`
  Abkhazia and `iso:GE-SK` Shida Kartli. Quick-link: Abkhazia / S. Ossetia.

## Current behaviour

- Every view (2026.11 packs): Sukhumi → Georgia / Abkhazia, Tskhinvali → Georgia / Shida Kartli;
  `disputed` **not set**. Natural Earth gives `B35`/`B37` (self-administered units) de facto and
  in RU, US and GB, and `GEO` elsewhere; `B35`/`B37` are not countries in the countries layer, so
  placewise falls back to the Georgian polygon and sees no disagreement.

## Options considered

1. **Georgia, flagged** (proposed): every view answers Georgia, as today; `disputed` set with
   administrator "self-administered" and, under RU, the area's own name.
2. **De facto units**: draw Abkhazia and South Ossetia as their own countries de facto (Natural
   Earth's disputed-areas layer suggests this; its countries layer does not). Recognised by Russia
   and a few states.
3. **RU view: separate countries**: Russia recognised both in 2008; Natural Earth's RU column gives
   `B35`/`B37` too, so the RU view would need these units as countries.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Abkhazia `ADM0_A3` B35, South Ossetia B37, both
  `NOTE_BRK` "Self admin.; Claimed by Georgia"; `GEO` in every view but US, RU and GB (and the empty
  UN/WB).
- EU statement of 27 March 2020 on the so-called "presidential elections" in Georgia's Abkhazia
  region,
  https://www.eeas.europa.eu/delegations/council-europe/eu-statement-so-called-%E2%80%9Cpresidential-elections%E2%80%9D-georgia%E2%80%99s-abkhazia-region_en
  (retrieved 2026-12-15): "firm support for the territorial integrity and sovereignty of Georgia
  within its internationally recognized borders"; "the policy of non-recognition and engagement".
- Russia's 2008 recognition decrees (kremlin.ru) could not be fetched (timeout); not cited.
- Unicode CLDR 49 `en` subdivisions (see 0001): `geab` "Abkhazia", `gesk` "Shida Kartli".

## Rule chosen

Natural Earth's countries layer for the country; [0003](0003-disputed-flag.md) for the flag.

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Abkhazia and South
Ossetia's own administrations since 1993 and 2008); placewise has no unit for either, so the country
falls back to the recognised claimant, Georgia, flagged. Outcome unchanged.

## Rationale

As for Transnistria ([0022](0022-transnistria.md)): placewise has no country polygon for either
area, and inventing one for the default view would go beyond Natural Earth's de facto drawing. The
flag makes the separate administration visible. The RU view's separate-country answer (option 3)
is a real difference in Russia's position, but needs the units in the countries layer, which is a
build change for amolvenkataraman/placewise#20.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | Georgia | Abkhazia / Shida Kartli (polygon) | Abkhazia / South Ossetia | set |

## Open questions

- RU view: answer Abkhazia and South Ossetia as countries (option 3)? Needs the `B35`/`B37` units
  promoted to countries in the world pack, and a primary Russian source.
- Natural Earth's US and GB columns give `B35`/`B37` rather than Georgia, although both governments
  support Georgia's territorial integrity; placewise answers Georgia there anyway (fallback).
