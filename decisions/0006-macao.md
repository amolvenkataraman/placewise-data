---
id: "0006"
title: Macao
status: proposed
places:
  - iso:MO
  - iso:CN-MO
views: [de_facto, CN]
labels:
  de_facto: "Macao / Macao"
  CN: "China / Macao"
focus: {lat: 22.1987, lon: 113.5439, zoom: 11}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0006: Macao

## Question

What is Macao's default English label (Macao or Macau), and what does it answer by default and
under the CN view? Records the existing `VIEW_UNITS["CN"]` row.

## Places affected

- `iso:MO` (Natural Earth `MAC`); under CN, `iso:CN-MO`. Quick-link: Zhuhai-Macau.

## Current behaviour

- De facto (2026.11 packs, 22.19, 113.54): **Macao** / Macau (the country label comes from
  placewise's ISO-derived `COUNTRIES`, "Macao"; Natural Earth's `NAME_EN` is "Macau" and its
  admin-1 polygon is named "Macau"); `disputed` not set.
- `CN`: China / Macau (`VIEW_UNITS`).

## Options considered

1. **"Macao"** (proposed): CLDR's `-alt-short` form, ISO 3166-1, UN M49 and the SAR government's
   official English spelling.
2. **"Macau"**: the Portuguese spelling, common in English journalism and in Natural Earth.
3. **"Macao SAR China"**: CLDR's default value, with a status descriptor.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `MO`
  "Macao SAR China", `MO-alt-short` "Macao".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): code 446, "China, Macao Special Administrative Region".
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `MAC` `NAME` "Macao", `NAME_EN`
  "Macau", `FORMAL_EN` "Macao Special Administrative Region, PRC"; `ADM0_A3_CN` is `MAC`.
- Macao SAR Government Portal, https://www.gov.mo/en/ (retrieved 2026-12-15): "All information on
  this site is based on the official language of the Macao Special Administrative Region"; the
  government spells the name "Macao" in English.
- placewise `src/placewise/constants/worldviews.py` (`VIEW_UNITS`) at master `5fc97ae`.

## Rule chosen

[0001](0001-default-english-labels.md) rule 2a, and the locked policy (separate by default, merged
under CN). As [0005](0005-hong-kong.md).

## Rationale

As for Hong Kong. "Macao" is the spelling of CLDR, ISO, the UN and the SAR government; "Macau"
stays an alias so search finds both. The admin-1 polygon's name ("Macau", from Natural Earth)
should follow the same spelling: `datasets/names/admin1.json` gets a row citing this entry.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Macao | Macao (renamed from NE's "Macau") | Macao | not set |
| `CN` | China | Macao (`iso:CN-MO`) | Macao | not set |

## Open questions

- None beyond those of [0005](0005-hong-kong.md).
