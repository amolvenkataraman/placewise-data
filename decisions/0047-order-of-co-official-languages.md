---
id: "0047"
title: The order of co-official languages within a region
status: proposed
places:
  - iso:BE-BRU
  - iso:CH-FR
  - iso:CH-VS
  - iso:CH-GR
  - iso:CA-NB
  - iso:CA-NU
  - iso:ES-BI
  - iso:ES-SS
  - iso:ES-VI
  - iso:ES-NA
  - iso:ES-V
  - iso:ES-A
  - iso:ES-CS
  - iso:IT-BZ
  - iso:IT-AO
  - iso:FI-12
  - iso:GB-GWN
  - iso:GB-ELS
  - iso:RO-HR
  - iso:RO-CV
  - iso:KZ
  - iso:MA
views: [de_facto]
labels:
  de_facto: "The more used language first (Brussels: fr, nl; Bolzano: de, it, lld; Valencia: es, ca)"
focus: {lat: 50.8467, lon: 4.3525, zoom: 4}
points:
  - {name: "Brussels (fr, nl)", lat: 50.8467, lon: 4.3525}
  - {name: "Valencia (es, ca)", lat: 39.4699, lon: -0.3763}
  - {name: "Bilbao (eu, es)", lat: 43.263, lon: -2.935}
  - {name: "Pamplona (es, eu)", lat: 42.8125, lon: -1.6458}
  - {name: "Bolzano (de, it, lld)", lat: 46.4983, lon: 11.3548}
  - {name: "Aosta (fr, it)", lat: 45.7375, lon: 7.3154}
  - {name: "Fribourg (fr, de)", lat: 46.8065, lon: 7.1619}
  - {name: "Vaasa (sv, fi)", lat: 63.096, lon: 21.6158}
  - {name: "Caernarfon (cy, en)", lat: 53.1393, lon: -4.2731}
  - {name: "Stornoway (gd, en)", lat: 58.209, lon: -6.3849}
  - {name: "Iqaluit (iu, en, fr, ikt)", lat: 63.7467, lon: -68.517}
  - {name: "Miercurea Ciuc (hu, ro)", lat: 46.3593, lon: 25.8045}
  - {name: "Astana (kk-Cyrl, ru)", lat: 51.1694, lon: 71.4491}
  - {name: "Rabat (ar, zgh, fr)", lat: 34.0209, lon: -6.8416}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0047: The order of co-official languages within a region

## Question

Where two or more languages are official for place names in one region, which goes first? The
first is the `local` name a lookup shows by default.

## Places affected

The regions in `places` above, in `bel.json`, `che.json`, `can.json`, `esp.json`, `ita.json`,
`fin.json`, `gbr.json`, `rou.json`, `rus.json` (every republic: Russian first) and `world.json`
(Kazakhstan, Morocco). Quick-links: Europe, Middle East, Africa.

## Current behaviour

English only.

## Options considered

1. **The state's own order** (constitution or statute order): often alphabetical or historical,
   and silent for regions.
2. **The region's titular or protected language first**: Basque, Catalan, Welsh, Romansh, Tibetan
   first everywhere they are official; right for some regions (the Western Isles), wrong where few
   people use it (Graubünden's Romansh, about 15%).
3. **The more used language for place names first** (proposed), judged from the region's census or
   survey and from the form its official names take: Brussels French then Dutch; Fribourg and
   Valais French then German; Graubünden German, Romansh, Italian; the Basque Country Basque first
   (its official names are Basque or bilingual); Navarre Castilian first (Basque only in the north);
   the Valencian Community Castilian first (Valencian official, Castilian more spoken and the inland
   districts' only language); South Tyrol German first; the Aosta Valley French first (its
   municipalities' official names are French); Ostrobothnia Swedish first; Gwynedd, Anglesey,
   Ceredigion and Carmarthenshire Welsh first, the rest of Wales English first; the Western Isles
   Gaelic first; Harghita and Covasna Hungarian first; Nunavut Inuktitut first; Kazakhstan Kazakh
   first (the state language, first on signs); Morocco Arabic, Tamazight, French; Russia's
   republics Russian first.

## Sources

The sources each entry names: `be-constitution`, `be-language-laws`, `ch-constitution`,
`ch-geonv`, `ch-cantonal-languages`, `nb-ola`, `nu-ola`, `es-*`, `it-taa-statute`,
`it-vda-statute`, `fi-language-act`, `fi-language-statistics`, `gb-welsh-measure`,
`gb-welsh-census`, `gb-gaelic-act`, `ro-administrative-code`, `ro-census-2021`,
`ru-republic-constitutions`, `kz-languages-law`, `ma-constitution`.

## Rule chosen

[0044](0044-local-languages-rule.md) rule 7, with option 3.

## Rationale

`local` is meant to give the name most people there would read and write. Where the official
forms themselves are in one language (Aosta, Galicia, Catalonia), that language goes first even
when another is more spoken; otherwise the more used language does. Every other co-official
language stays in the list, so its names are found and shown when the first has none.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | as today | as today | the first name in the region's list | as today |

## Open questions

- Brussels: French first (proposed) or Dutch first? Both are equal in law; French is spoken by far
  more residents.
- Valencian Community: Castilian first (proposed) or Valencian first?
- Russia's republics: Russian first everywhere (proposed), or the titular language first where it
  is the majority's (Chechnya, Tuva, Chuvashia)?
- Kazakhstan: Kazakh first (proposed, the state language) or Russian first (more spoken, as CLDR)?
- Morocco: is French, not official but the language of most romanised names, rightly listed?
