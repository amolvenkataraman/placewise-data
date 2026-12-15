---
id: "0005"
title: Hong Kong
status: proposed
places:
  - iso:HK
  - iso:CN-HK
views: [de_facto, CN]
labels:
  de_facto: "Hong Kong / the district"
  CN: "China / Hong Kong"
focus: {lat: 22.35, lon: 114.15, zoom: 9}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0005: Hong Kong

## Question

What is Hong Kong's default English label, and what does it answer by default and under the CN
view? Records the existing `VIEW_UNITS["CN"]` row.

## Places affected

- `iso:HK` (Natural Earth `HKG`); under CN, `iso:CN-HK`. Quick-link: Shenzhen-Hong Kong.

## Current behaviour

- De facto (2026.11 packs, 22.2793, 114.1628): **Hong Kong** / Central and Western; `disputed`
  not set.
- `CN`: China / Central and Western, from `VIEW_UNITS = {"CN": {"HKG": "CHN", "MAC": "CHN"}}`
  (Natural Earth keeps HKG apart even in China's own view).

## Options considered

1. **"Hong Kong"** (proposed): CLDR's `-alt-short` form, today's label, the SAR government's own
   short form.
2. **"Hong Kong SAR China"**: CLDR's default value; a status descriptor appended to the name, in a
   form nobody writes in an address or on a map.
3. **"China, Hong Kong Special Administrative Region"**: UN M49; statistical, not a label.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `HK`
  "Hong Kong SAR China", `HK-alt-short` "Hong Kong".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): code 344, "China, Hong Kong Special Administrative Region".
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `HKG` `NAME_EN` "Hong Kong",
  `FORMAL_EN` "Hong Kong Special Administrative Region, PRC", `SOVEREIGNT` "China", `TYPE`
  "Country"; `ADM0_A3_CN` is `HKG` (Natural Earth does not merge it even in China's view).
- GovHK, *Hong Kong - the Facts*, https://www.gov.hk/en/about/abouthk/facts.htm (retrieved
  2026-12-15; revised July 2026): "On 1 July 1997, Hong Kong became a Special Administrative Region
  of the People's Republic of China." The government's own pages use "Hong Kong" as the short name.
- placewise `src/placewise/constants/worldviews.py` (`VIEW_UNITS`) at master `5fc97ae`.

## Rule chosen

[0001](0001-default-english-labels.md) rule 2a (CLDR's `-alt-short` form where the default carries
a status descriptor), and the locked policy (separate by default, merged under CN).

## Rationale

Hong Kong is a separate customs territory, postal system, currency and ISO 3166-1 entry: for a
geocoder its own country-level answer is the useful default, and the locked policy keeps it. The
CN view answers China, as the PRC's own position and the territory's legal status as part of the
PRC both say. Neither label carries the SAR descriptor; the long forms are aliases. Under CN, the
admin-1 is Hong Kong itself, a provincial-level division of the PRC with its own ISO 3166-2:CN
code, rather than one of its 18 districts (which become admin-2).

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Hong Kong | the district (Central and Western ...) | Hong Kong | not set |
| `CN` | China | Hong Kong (`iso:CN-HK`); the district moves to admin-2 | Hong Kong | not set |

## Open questions

- CN-view admin-1 "Hong Kong" with the district as admin-2 (proposed), or keep the district as
  admin-1 as today? This changes the shape of the CN answer, so it needs the engine's admin-2
  support (amolvenkataraman/placewise#20).
- Should RU, PK and the other views that merge Taiwan into China also merge Hong Kong? Natural
  Earth does not in any view; proposed: only CN, as locked.
