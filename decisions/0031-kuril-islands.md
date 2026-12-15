---
id: "0031"
title: Kuril Islands / Northern Territories
status: proposed
places:
  - area:Kuril Is.
  - iso:RU-SAK
  - iso:JP-01
views: [de_facto, JP, RU]
labels:
  de_facto: "Russia / Sakhalin: Southern Kuril Islands"
  JP: "Japan / Hokkaido: Northern Territories"
  RU: "Russia / Sakhalin: Southern Kuril Islands"
focus: {lat: 44.03, lon: 145.86, zoom: 6}
points:
  - {name: "Iturup (Kurilsk)", lat: 45.0288, lon: 147.7536}
  - {name: "Kunashir (Yuzhno-Kurilsk)", lat: 44.03, lon: 145.86}
  - {name: "Shikotan", lat: 43.7929, lon: 146.7759}
  - {name: "Habomai Islands", lat: 43.5094, lon: 146.1626}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0031: Kuril Islands / Northern Territories

## Question

What do the southern Kuril Islands (administered by Russia, claimed by Japan) answer by default and
per view, and what are they called?

## Places affected

- `area:Kuril Is.` (Natural Earth's area for the islands Japan claims), admin-1 `iso:RU-SAK`
  Sakhalin and, under JP, `iso:JP-01` Hokkaido. Quick-link: Kurils.

## Current behaviour

- De facto (2026.11 packs, Iturup 45.0, 147.8): Russia / Sakhalin, `disputed` "Kuril Is.".
- `JP`, `CN`, `TW` (Natural Earth `JPN`): **Japan / Sakhalin** (a Russian admin-1 under Japan; see
  [0002](0002-views-and-admin1-under-a-view.md)).

## Options considered

1. **Area name "Southern Kuril Islands" by default, "Northern Territories" under JP; island names
   per view** (chosen at G1): Iturup, Kunashir, Shikotan, Habomai by default; Etorofu, Kunashiri,
   Shikotan, Habomai under JP.
2. **"Kuril Islands"** for the area: the whole chain is the Kurils, but only the southern islands
   are disputed, and Japan does not count them as Kurils.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): "Kuril Is.", `NAME_EN` "Kuril Islands",
  `ADM0_A3` RUS, `NOTE_BRK` "Admin. by Russia; Claimed by Japan", `JPN` in CN, TW and JP.
- Unicode CLDR 49 `en` subdivisions (see 0001): `rusak` "Sakhalin", `jp01` "Hokkaidō".
- Cabinet Secretariat of Japan, https://www.cas.go.jp/jp/ryodo_eg/taiou/index.html (retrieved
  2026-12-15): "The Northern Territories, which consist of Etorofu Island, Kunashiri Island,
  Shikotan Island, and the Habomai Islands, ... are inherent territories of Japan." The office's
  pamphlet of 2 March 2026, https://www.cas.go.jp/jp/ryodo_eg/img/data/260302-hoppou-en.pdf, lists
  the same names (found, not separately quoted).

## Rule chosen

As [0029](0029-senkaku-diaoyu.md): the administrator's names by default, the claimant's under its
view (G1 answer 4, which names "Southern Kuril Islands"); [0002](0002-views-and-admin1-under-a-view.md)
for the admin-1; [0043](0043-default-assignment-of-disputed-areas.md): stable de facto control
(Soviet, then Russian, administration since 1945), so de facto Russia.

## Rationale

Russia administers the islands as part of Sakhalin Oblast; Japan claims them as part of Hokkaido
(Nemuro Subprefecture) and calls them the Northern Territories. "Southern Kuril Islands" describes
exactly the disputed part in the administrator's terms. CN and TW follow Natural Earth (Japan) and
so answer Japan's admin-1 too; their own names for the islands are not researched.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Russia | Sakhalin (`iso:RU-SAK`) | Southern Kuril Islands | set |
| `JP` | Japan | Hokkaido (`iso:JP-01`; CLDR "Hokkaidō") | Northern Territories | set |
| `CN`, `TW` | Japan | Hokkaido | Southern Kuril Islands | set |

## Open questions

- Area name: settled at G1 ("Southern Kuril Islands").
- CLDR's "Hokkaidō" (macron) vs today's "Hokkaido": a CLDR-wide question for Japanese prefectures
  (rule 3 of 0001 takes CLDR's spelling); confirm.
