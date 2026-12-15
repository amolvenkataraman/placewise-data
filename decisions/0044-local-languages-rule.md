---
id: "0044"
title: Local languages for place names (the rule every language-policy entry applies)
status: proposed
places:
  - "*"
views: [de_facto]
labels:
  de_facto: "A place's local languages: its disputed area's list, else its admin-1's, else its country's (Montreal: fr)"
focus: {lat: 45.5017, lon: -73.5673, zoom: 3}
points:
  - {name: "Montreal (Quebec: fr)", lat: 45.5017, lon: -73.5673}
  - {name: "Toronto (Canada: en, fr)", lat: 43.6532, lon: -79.3832}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0044: Local languages for place names

## Question

What does "local" mean when placewise names a place (amolvenkataraman/placewise#14), and by which
rules is the language policy dataset (`datasets/languages/`, placewise-data#1) curated, so that
every country, first-level region and disputed area gets its order the same way?

## Places affected

- `*`: every ISO 3166-1 country (and Natural Earth's Kosovo), every first-level region listed in a
  per-country file, every Natural Earth disputed area and admin-0 unit without an ISO code.

## Current behaviour

placewise names places in English only (2026.11.1 packs). `packbuild coverage` counted a name as
local when its tag was among GeoNames' `languages` for the country (`country_facts`), one list per
country with no regions, no order and no disputed areas; that made English local wherever GeoNames
lists it (India, the Philippines, Israel ...).

## Options considered

1. **Official languages only** (CLDR `official`): simple and sourced, but misses languages in
   which place names are actually written (French in Morocco) and keeps ones that are not (Swiss
   German, spoken but never the written form of a name).
2. **Spoken languages by population share** (CLDR's `_populationPercent`): orders Cantonese ahead
   of written Chinese in Hong Kong, Wolof ahead of French in Senegal; a spoken language is not
   always the one place names are written in.
3. **The languages place names are written in, ordered by local use** (proposed): seeded from CLDR
   (official and de facto official, most spoken first), then curated where the seed is wrong for
   place names, each departure sourced and explained in the entry's `notes`.

## Sources

- Unicode CLDR 49 `supplemental/territoryInfo.json`, archived
  `cldr/2026-12-15/territory_info/territoryInfo.json`, SHA-256
  `c8aa7654c87de234118f14ada0e1466eb09467bed4048da7eab3e7e63ffe335d` (`sources.lock.json`).
- The laws and statistics each entry cites (`sources` in `datasets/languages/*.json`); the method
  is in [research/languages.md](../research/languages.md).
- placewise's locked decisions (the plan of 2026-12-15): resolution order, default `local`, local
  names required and English best effort.

## Rule chosen

1. **A place's list** is the languages its people and its administration write place names in,
   the most used first. Official status is evidence, not the test.
2. **Lookup**: a disputed area's entry (and, under a view, its `views` list), else the first-level
   region's, else the country's. Special administrative regions (Hong Kong, Macao), Taiwan and
   every disputed area have entries of their own and never inherit from another country.
3. **English** is listed only where it is itself in local use for place names (an official
   language the administration names places in: Canada, India, Nigeria, Singapore ...). A
   Latin-script local name (Mizo, Hawaiian, Afaan Oromo) is not English.
4. **Tags** are canonical BCP-47, with a script subtag where the language is written in more than
   one script in the entry (`sr-Cyrl`, `sr-Latn`), always for Chinese (`zh-Hans`, `zh-Hant`), and
   a region subtag where the region decides the spelling (`zh-Hant-HK`, `zh-Hant-MO`,
   `zh-Hant-TW`, `fa-AF`).
5. **Alternates**: other scripts or variants of a listed language that some readers prefer
   (`zh-Hans` for mainland readers of Hong Kong) are recorded per entry; the resolver may use one
   in place of its local tag when asked, but the default order is the list as written.
6. **Views** change an area's list only where a claimant's own government names the place in a
   language the people there do not use ([0048](0048-disputed-areas-languages.md)).
7. **Order among co-official languages**: by how much each is used for place names there
   ([0047](0047-order-of-co-official-languages.md)).

## Rationale

The dataset answers one question for the resolver: in which languages do the people there write
this place's name? Official status alone answers a different question, and population share alone
counts speech, not writing. Seeding from CLDR keeps the dataset reviewable (`python -m
packbuild.languages seed` prints every departure from the seed) while the curated notes say why.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | as today | as today | the first name the place has in its list; the stored name otherwise | as today |

Views not listed answer as `de_facto`, except the area lists [0048](0048-disputed-areas-languages.md) sets.

## Open questions

- English: listed where the administration names places in it (rule 3). Should countries where
  English appears on every sign but has no official status (the Gulf states) list it? Proposed:
  no; their entries are Arabic only.
- Should a later release record, per entry, the languages that are official but not used for
  place names (Sanskrit in Himachal Pradesh), to tell the two apart in the Sandbox?
