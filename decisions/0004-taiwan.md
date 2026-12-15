---
id: "0004"
title: Taiwan, Kinmen and Matsu
status: proposed
places:
  - iso:TW
  - area:Taiwan
  - iso:TW-KIN
  - iso:TW-LIE
  - iso:CN-FJ
views: [de_facto, CN, RU]
labels:
  de_facto: "Taiwan"
  CN: "China / Taiwan; Kinmen, Matsu: China / Fujian"
  RU: "China / Taiwan; Kinmen, Matsu: China / Fujian"
focus: {lat: 24.15, lon: 120.67, zoom: 6}
points:
  - {name: "Taiwan (Taipei)", lat: 25.033, lon: 121.5654}
  - {name: "Kinmen", lat: 24.44, lon: 118.35}
  - {name: "Matsu (Nangan)", lat: 26.1582, lon: 119.9329}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0004: Taiwan, Kinmen and Matsu

## Question

What is Taiwan's default English name, which country does it answer by default and per view, and
what do Kinmen and Matsu (the islands off Fujian that Taiwan administers) answer?

## Places affected

- `iso:TW` (Natural Earth `TWN`, which is also a disputed area, `area:Taiwan`), admin-1
  `iso:TW-KIN` Kinmen County and `iso:TW-LIE` Lienchiang County (Matsu), and `iso:CN-FJ` Fujian.
  Quick-link: China, SARs, Taiwan and seas (Taiwan, Kinmen and Matsu).

## Current behaviour

- De facto (2026.11 packs): Taipei answers **Taiwan** / Taipei City, Kinmen answers Taiwan /
  Kinmen; `disputed` set ("Taiwan").
- `CN` (and RU, NP, PK, EG, MA, ID, BD, which Natural Earth gives `CHN`): China, with the Taiwanese
  admin-1 under it (China / Taipei City, China / Kinmen).
- Country name: Natural Earth `NAME_EN` "Taiwan", unchanged by the ISO short-name step (placewise's
  `COUNTRIES` names TW "Taiwan" with ISO's "Taiwan, Province of China" as an alias).

## Options considered

Name:
1. **"Taiwan"** (proposed): CLDR `en`'s only value for TW, the name Taiwan's own government uses in
   English, and the name in general English usage.
2. **"Taiwan, Province of China"**: ISO 3166-1's short name, following UN practice; the PRC's
   position, which the people and government of Taiwan reject.
3. **"Republic of China"** / **"Republic of China (Taiwan)"**: the formal name; rarely used as a
   label, and confusable with the People's Republic.
4. **"Chinese Taipei"**: the Olympic and some international-organisation designation; a
   membership compromise, not a place name.

Kinmen and Matsu, under the CN view:
5. **Fujian** (proposed): the PRC administers its claim to both island groups as counties of its
   Fujian province (Jinmen under Quanzhou, Matsu under Lianjiang, Fuzhou), not of its notional
   "Taiwan Province"; the ROC also groups them as its (streamlined) Fujian Province.
6. **No admin-1** under CN, as for Taiwan proper ([0002](0002-views-and-admin1-under-a-view.md)).

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `TW`
  "Taiwan", no alternative forms. CLDR 49 `en` subdivisions: `twkin` "Kinmen", `twlie`
  "Lienchiang", `cnfj` "Fujian"; no `cntw` subdivision.
- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in 0001): `TWN` `NAME_EN`
  "Taiwan", `ISO_A2` "CN-TW", `ISO_A2_EH` "TW", `TYPE` "Sovereign country"; disputed area "Taiwan",
  `NOTE_BRK` "Self admin.; Claimed by China", `CHN` in RU CN NP PK EG MA ID BD. Kinmen and Matsu
  are part of the `TWN` polygon; Natural Earth has no separate area for them.
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): no entry for Taiwan.
- Office of the President, Republic of China (Taiwan), https://english.president.gov.tw/ (retrieved
  2026-12-15): site title "Office of the President Republic of China(Taiwan)". Government portal,
  https://www.taiwan.gov.tw/content_1.php (retrieved 2026-12-15), "Government Portal of the Republic
  of China (Taiwan)": "Its jurisdiction extends to the archipelagos of Penghu, Kinmen and Matsu, as
  well as numerous other islets." (The Ministry of the Interior's English county names "Kinmen
  County" and "Lienchiang County" could not be confirmed from its script-driven site; CLDR's
  `twkin` and `twlie` are cited instead.)
- Debian iso-codes, `data/iso_3166-1.json`,
  https://salsa.debian.org/iso-codes-team/iso-codes/-/raw/main/data/iso_3166-1.json (retrieved
  2026-12-15): `"alpha_2": "TW", "common_name": "Taiwan", "name": "Taiwan, Province of China"`. ISO's
  short name is "Taiwan, Province of China"; iso-codes itself gives "Taiwan" as the common name.

## Rule chosen

[0001](0001-default-english-labels.md) rule 1 (CLDR `en`), with the locked worldview policy (Hong
Kong, Macao and Taiwan are separate countries by default; the CN view merges them).

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (the ROC has
administered Taiwan since 1949, Kinmen and Matsu included), so de facto Taiwan. Outcome unchanged.

## Rationale

"Taiwan" is what CLDR, Taiwan's own government and ordinary English usage all say, so it needs no
override; the maintainer's policy note asks for exactly this ("standard usage even though the PRC
doesn't recognise it"). ISO's "Province of China" is a sovereignty claim and stays an alias for
search only. Under the CN view the country is China (Natural Earth and the locked policy); the
admin-1 there is the PRC's notional province for Taiwan proper, which has no ISO 3166-2 entry in
CLDR, and Fujian for Kinmen and Matsu. Names of places inside Taiwan are not changed by any view.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Taiwan | as the polygon (Taipei City, Kinmen, Lienchiang ...) | Taiwan | set |
| `CN` (and RU, NP, PK, EG, MA, ID, BD) | China | Taiwan proper: "Taiwan" (`iso:CN-TW`, ISO 3166-2:CN's code); Kinmen and Matsu: Fujian (`iso:CN-FJ`) | Taiwan | set |

Views not listed answer as `de_facto`.

## Open questions

- CN-view admin-1 for Taiwan proper: "Taiwan" (`iso:CN-TW`, as ISO 3166-2:CN lists it) as
  proposed, or none? The ISO 3166-2:CN entry itself was not fetched for this batch (the ISO OBP is
  not scriptable); confirm before approval.
- Kinmen and Matsu under CN: Fujian (proposed) or none? The PRC's county listings for Jinmen and
  Lianjiang were not fetched for this batch; cite them before approval.
- Should the views other than CN that give `CHN` (RU, NP, PK, EG, MA, ID, BD) also answer CN's
  admin-1, or none? Proposed: the same as CN, since they adopt the PRC's position.
