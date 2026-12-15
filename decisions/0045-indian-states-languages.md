---
id: "0045"
title: Local languages of India's states and union territories
status: proposed
places:
  - iso:IN
  - iso:IN-TN
  - iso:IN-UP
  - iso:IN-MN
  - iso:IN-JK
  - iso:IN-LA
views: [de_facto]
labels:
  de_facto: "Each state's own official language(s), then English; Hindi only where it is the state's (Tamil Nadu: ta, en)"
focus: {lat: 13.0827, lon: 80.2707, zoom: 4}
points:
  - {name: "Chennai (Tamil Nadu: ta, en)", lat: 13.0827, lon: 80.2707}
  - {name: "Lucknow (Uttar Pradesh: hi, en, ur)", lat: 26.8467, lon: 80.9462}
  - {name: "Imphal (Manipur: mni-Mtei, en)", lat: 24.817, lon: 93.9368}
  - {name: "Srinagar (Jammu and Kashmir: ur, en, hi, ks, doi)", lat: 34.0837, lon: 74.7973}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0045: Local languages of India's states and union territories

## Question

India's local language is per state. Which languages, in which order, does each state and union
territory get in `datasets/languages/ind.json`, and do Hindi and English belong in every list?

## Places affected

- `iso:IN`: the country list, used where no state entry applies.
- Every admin-1 unit of India in the world pack (36, Natural Earth's codes, so Odisha is
  `iso:IN-OR`, Telangana `iso:IN-TG`); the worked examples above. Quick-link: South Asia.

## Current behaviour

English only. Coverage counted English as local in all of India (GeoNames lists `en-IN`).

## Options considered

1. **State language, Hindi, English everywhere** (the three-language formula, and the order of
   railway station boards): matches central-government signage, but puts Hindi in states whose
   own policy excludes it (Tamil Nadu's two-language policy) and is not how those states write
   their own place names.
2. **State official language(s), then English, Hindi only where the state uses it** (proposed):
   follows each state's Official Languages Act as the Commissioner for Linguistic Minorities lists
   them; English is the Union's continuing official language and every state's administrative
   second language.
3. **State language only**: drops English, which is how most Indian place names reach the
   resolver today and which several states (Arunachal Pradesh, Meghalaya, Nagaland, Sikkim) use as
   their sole or first official language.

## Sources

- Constitution of India, Part XVII and the Eighth Schedule; Official Languages Act, 1963 (source
  `in-constitution` in `world.json`).
- Commissioner for Linguistic Minorities, 52nd Report (source `in-ol-states` in `ind.json`): each
  state's official and second official languages.
- Jammu and Kashmir Official Languages Act, 2020 (`jk-official-languages`).
- Manipur's adoption of Meitei Mayek (`mn-meitei-mayek`).

## Rule chosen

[0044](0044-local-languages-rule.md), with option 2: the state's official language or languages in
the order the state uses them for names, then English (first where it is the state's own official
language), then second official languages; Hindi only where it is one of the state's languages.

## Rationale

The resolver's `local` should give a Tamil Nadu place its Tamil name and a Bihar place its Hindi
name; Hindi for Tamil Nadu is what a reader asks for with `languages=` or an operator override
(the resolution order's steps 1-3), not the local default. English stays in every list because
the administration of every state uses it and because most of today's Indian names are English.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | India | the state | the first name in the state's list, else the stored name | as today |

The disputed areas in and around Jammu and Kashmir, Ladakh and Arunachal Pradesh are in
[0048](0048-disputed-areas-languages.md).

## Open questions

- Manipur: Meitei Mayek (`mni-Mtei`) first, with the older Bangla-script spelling as an alternate
  (proposed), or Bangla script first as CLDR's default?
- Jammu and Kashmir: Urdu first (proposed, the written language of its place names until 2020), or
  the 2020 Act's order (Kashmiri, Dogri, Urdu, Hindi, English)?
- Ladakh: Hindi, English, Urdu (proposed), or English first as its administration works?
- Delhi: Punjabi and Urdu after English (proposed), or Hindi, Punjabi, Urdu, English as Delhi's
  signs read?
