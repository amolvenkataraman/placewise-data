---
id: "0048"
title: Local languages of disputed areas, and the views that change them
status: proposed
places:
  - "area:*"
  - area:Crimea
  - area:Donetsk People's Republic
  - area:Luhansk People's Republic
  - area:Arunachal Pradesh
  - area:Aksai Chin
  - area:Shaksgam Valley
  - area:Kuril Is.
  - area:Dokdo
  - area:Pinnacle Is.
  - area:Falkland Is.
  - area:Paracel Is.
  - area:Spratly Is.
views: [de_facto, CN, IN, JP, UA, RU, AR, VN, TW]
labels:
  de_facto: "The people's own list, with the de facto holder (Crimea: ru, uk, crh; Arunachal Pradesh: en, hi; Kurils: ru)"
  CN: "Arunachal Pradesh and the Senkaku, Paracel and Spratly Islands: zh-Hans"
  IN: "Aksai Chin, Shaksgam Valley: en, hi; Azad Kashmir, Gilgit-Baltistan: en, hi, ur"
  JP: "Kuril Islands, Dokdo: ja"
  UA: "Crimea: uk, crh, ru"
  RU: "Occupied areas of Donetsk and Luhansk: ru, uk"
  AR: "Falkland Islands, South Georgia, South Sandwich Islands: es"
  VN: "Paracel and Spratly Islands: vi"
  TW: "Senkaku, Paracel, Spratly Islands and Scarborough Shoal: zh-Hant-TW"
focus: {lat: 44.9521, lon: 34.1024, zoom: 2}
points:
  - {name: "Crimea (Simferopol)", lat: 44.9521, lon: 34.1024}
  - {name: "Donetsk", lat: 48.0159, lon: 37.8029}
  - {name: "Arunachal Pradesh (Itanagar)", lat: 27.0844, lon: 93.6053}
  - {name: "Aksai Chin", lat: 35.2, lon: 79.3}
  - {name: "Kunashir (Yuzhno-Kurilsk)", lat: 44.0306, lon: 145.8556}
  - {name: "Dokdo", lat: 37.2417, lon: 131.8667}
  - {name: "Uotsuri-jima", lat: 25.743, lon: 123.473}
  - {name: "Falklands (Stanley)", lat: -51.6977, lon: -57.8517}
  - {name: "Woody Island (Paracels)", lat: 16.8336, lon: 112.3385}
  - {name: "Itu Aba (Spratlys)", lat: 10.3768, lon: 114.3657}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0048: Local languages of disputed areas, and the views that change them

## Question

Which local-use list does each Natural Earth disputed area get (`world.json` `areas`), and when
does a worldview change it?

## Places affected

Every `area:<name>` of the world pack's `worldviews` layer and every Natural Earth admin-0 unit
without an ISO code (`ne:SOL`, `ne:CYN`, `ne:KAS`, `ne:PGA`, `ne:SCR`, `ne:BRT` ...): 116 entries,
each naming its `holder` (the de facto answer of [0043](0043-default-assignment-of-disputed-areas.md)
and the place's own entry) and, where one covers it, its `decision`. Quick-links: every group.

## Current behaviour

English only; no area has a language of its own, so an area would inherit its country's list by
accident (Crimea would get Russia's, Arunachal Pradesh India's, Northern Cyprus none).

## Options considered

1. **The holder's country list**: inherits by accident, the thing the locked decisions forbid, and
   is wrong where the people use another language than the holder's state (Transnistria,
   Abkhazia, Northern Cyprus, East Jerusalem).
2. **The claimant's language under every view that gives the claimant the area**: turns the
   language of a place into a statement on sovereignty, and changes names for readers of views
   (GB, US ...) whose governments name nothing.
3. **The people's own list, with the de facto holder recorded; a view changes it only where the
   claimant's own government names the place in a language the people there do not use**
   (proposed). Views keyed by the claimant's own Natural Earth view: China's names for Arunachal
   Pradesh (`CN`), India's for Aksai Chin and the Shaksgam Valley (`IN`), Japan's for the Kurils and
   Dokdo (`JP`), Argentina's for the Falklands (`AR`), Ukraine's for Crimea (`UA`), Russia's for the
   areas occupied since 2022 (`RU`), Nepal's for Kalapani (`NP`), Pakistan's for Junagadh and
   Siachen (`PK`), Morocco's for Ceuta, Melilla and the plazas (`MA`), Spain's for Gibraltar
   (`ES`), Portugal's for Olivenza (`PT`), the claimants' for the South China Sea islands (`CN`,
   `VN`, `TW`).

## Sources

- Natural Earth 1:10m breakaway and disputed areas (source `natural-earth-areas`): each area's
  administrator and claimants (`NOTE_BRK`).
- The decision register's entries per area ([0004](0004-taiwan.md), [0007](0007-jammu-and-kashmir.md)-[0032](0032-south-china-sea-islands.md), [0043](0043-default-assignment-of-disputed-areas.md)).
- CLDR 49 territoryInfo for the holders' and claimants' languages; the `notes` of each entry.

## Rule chosen

[0044](0044-local-languages-rule.md) rules 2 and 6, with option 3.

## Rationale

A reader of the de facto view in Simferopol sees the names the people there use; a reader who
chose Ukraine's view sees Ukraine's official names first, which is what choosing a government's
view asks for. Views of governments that name nothing keep the people's list. Recording the holder
beside the list ties each entry to the assignment the register already approved.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | as [0043](0043-default-assignment-of-disputed-areas.md) | as today | the first name in the area's list | set |
| `CN` | as each entry | as each entry | Arunachal Pradesh, Senkaku, Paracel, Spratly: the zh-Hans name first | set |
| `IN` | as each entry | as each entry | Aksai Chin, Shaksgam: en, hi; Azad Kashmir, Gilgit-Baltistan: en, hi, ur | set |
| `JP` | as each entry | as each entry | Kurils, Dokdo: the Japanese name first | set |
| `UA` | Ukraine | Crimea | Crimea: uk, crh, ru | set |
| `RU` | Russia | as [0014](0014-crimea.md) | occupied Donetsk and Luhansk: ru, uk | set |
| `AR` | Argentina | Tierra del Fuego | Falklands, South Georgia, South Sandwich: the Spanish name first | set |
| `VN` | as [0032](0032-south-china-sea-islands.md) | as 0032 | Paracel, Spratly: vi | set |
| `TW` | as each entry | as each entry | Senkaku, Paracel, Spratly, Scarborough: zh-Hant-TW | set |

## Open questions

- The areas of Donetsk and Luhansk occupied since 2022: Ukrainian first de facto (proposed, as the
  holder under 0043's fragile-dispute rule) even though Russian is the language most residents
  speak?
- Natural Earth draws two areas named "W. Sahara" (west and east of the berm) under one id; the
  entry gives Morocco's list to both until placewise-data#8 gives stable ids. The east of the berm
  uses Arabic and Spanish.
- Northern Cyprus: Turkish only (proposed), or Turkish and Greek (the pre-1974 names)?
