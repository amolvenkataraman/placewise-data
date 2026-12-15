---
id: "0021"
title: Somaliland
status: proposed
places:
  - ne:SOL
  - area:Somaliland
  - iso:SO
views: [de_facto, IL, US]
labels:
  de_facto: "Somaliland / Somaliland: Somaliland"
  IL: "Somaliland / Somaliland: Somaliland (corrected)"
  US: "Somalia: Somaliland"
focus: {lat: 9.8, lon: 46.0, zoom: 6}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0021: Somaliland

## Question

Which country does Somaliland answer by default and per view, and does Israel's recognition in
December 2025 change the IL view?

## Places affected

- `ne:SOL` (Natural Earth unit "Somaliland", no ISO code), `area:Somaliland`, `iso:SO`.
  Quick-link: Somaliland.

## Current behaviour

- De facto (2026.11 packs, Hargeisa 9.56, 44.06): **Somaliland** / Somaliland, `disputed`
  "Somaliland".
- Every Natural Earth view but TW (and the empty UN/WB columns): Somalia / Somaliland. Natural
  Earth's TW column keeps `SOL`.

## Options considered

1. **De facto Somaliland, views Somalia** (current, proposed), name "Somaliland".
2. **IL view: Somaliland**, following Israel's recognition of 26 December 2025 (proposed as a
   correction, like [0015](0015-kosovo.md)'s GB and [0017](0017-western-sahara.md)'s US).
3. **De facto Somalia**: contradicts who administers the ground.

## Sources

- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): `SOL` `NAME` "Somaliland", `FORMAL_EN`
  "Republic of Somaliland", `NOTE_ADM0` "Disputed", `NOTE_BRK` "Self admin.; Claimed by Somalia";
  `ADM0_A3_XX` `SOM` in every view but TW (IL included, as of 5.1.1).
- Al Jazeera, *Israel becomes first country to recognise Somaliland* (26 December 2025),
  https://www.aljazeera.com/news/2025/12/26/israel-becomes-first-country-to-recognise-somaliland
  (found by search on 2026-12-15; **secondary**: the Israeli Prime Minister's Office statement on
  gov.il refused automated fetches). Reports a signed joint declaration of mutual recognition.
- Unicode CLDR 49 `en` territories (see 0001): `SO` "Somalia"; no code for Somaliland.

## Rule chosen

De facto; Natural Earth's views, corrected from a government's own act; [0001](0001-default-english-labels.md)
rule 2b for the name of a unit CLDR has no code for.

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Somaliland's
administration since 1991), so de facto Somaliland. Outcome unchanged.

## Rationale

Somaliland has governed itself since 1991 and Natural Earth's default draws it apart; "Somaliland"
is the name both sides use for the territory. Israel's recognition is a government act of the same
kind as the US proclamation on Western Sahara; if the register corrects one view from such an act it
should correct the other, provided a primary source is cited.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto`, `TW` | Somaliland | Somaliland (Natural Earth's admin-1, as today) | Somaliland | set |
| `IL` (corrected) | Somaliland | as `de_facto` | Somaliland | set |
| every other view | Somalia | none ([0002](0002-views-and-admin1-under-a-view.md)) | Somaliland | set |

## Open questions

- The IL correction rests on a secondary source here; approve only once the Prime Minister's Office
  or Israel MFA statement is cited (gov.il blocks scripts: a browser fetch is needed)?
- Natural Earth's `TW` column keeps Somaliland separate (not researched here); keep, as Natural Earth has it (proposed)?
