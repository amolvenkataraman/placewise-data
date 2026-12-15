---
id: "0013"
title: Kalapani, Lipulekh and Limpiyadhura
status: proposed
places:
  - area:Near Om Parvat
  - iso:IN-UT
  - iso:NP-P7
views: [de_facto, NP]
labels:
  de_facto: "India / Uttarakhand: Kalapani"
  NP: "Nepal / Sudurpashchim: Kalapani"
focus: {lat: 30.2, lon: 80.9, zoom: 9}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0013: Kalapani, Lipulekh and Limpiyadhura

## Question

What does the India-administered area Nepal claims (Kalapani, the Lipulekh pass and
Limpiyadhura) answer by default and per view, and what is it called?

## Places affected

- `area:Near Om Parvat` (Natural Earth's name for the area), admin-1 `iso:IN-UT` Uttarakhand and,
  under NP, `iso:NP-P7` (Sudurpashchim Province). Quick-link: South Asia, Kalapani/Lipulekh.

## Current behaviour

- De facto (2026.11 packs, 30.2, 80.98): India / Uttarakhand, `disputed` **not set**
  (`UNFLAGGED_HOLDERS`, [0003](0003-disputed-flag.md)).
- Natural Earth's NP column gives Nepal; its GB column gives an "indeterminate" unit `B88` (placewise
  falls back to India).

## Options considered

Name:
1. **"Kalapani"** (proposed): the name both governments use for the area in their statements and
   the name in English reporting; "Lipulekh" (the pass) and "Limpiyadhura" are aliases.
2. **"Near Om Parvat"**: Natural Earth's cartographer's descriptor; nobody's name.

NP-view admin-1:
3. **Sudurpashchim Province** (proposed): Nepal's 2020 map places the area in Darchula district of
   that province. CLDR 49 still calls `NP-P7` "Province 7", its pre-2022 placeholder name.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): "Near Om Parvat" (`NAME_EN` "Om Parvat"),
  `ADM0_A3` IND, `NOTE_BRK` "Admin. by India; Claimed by Nepal", `NPL` in NP, `B88` in GB.
- Unicode CLDR 49 `en` subdivisions (see 0001): `inut` "Uttarakhand", `npp7` "Province 7".
- Office of the President of Nepal, *The Right Honourable President's Message on the Occasion of New
  Year 2078 BS* (April 2021),
  https://president.gov.np/the-right-honourable-presidents-message-on-the-occasion-of-new-year-2078-bs/
  (retrieved 2026-12-15): "amending the constitution to change the emblem of Nepal incorporating
  the new political map consisting of the country's Kalapani, Lipulek, and Limpiyadhura
  territories." (Nepal's MoFA and Survey Department pages could not be read.)
- Ministry of External Affairs of India, *Official Spokesperson's response to media queries on the
  revised map of Nepal* (20 May 2020), https://www.mea.gov.in/response-to-queries.htm?dtl/32697/
  (retrieved 2026-12-15): "Such artificial enlargement of territorial claims will not be accepted
  by India."

## Rule chosen

De facto; Natural Earth's views; [0001](0001-default-english-labels.md) rule 4 for the area's name,
rule 2c (CLDR out of date) for the Nepali province's name.

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Indian
administration; Nepal's 2020 map did not change control), so de facto India. Outcome unchanged.

## Rationale

India administers the area. Nepal's claim, formalised in its 2020 map, is what the NP view answers.
"Kalapani" is the name in both governments' statements, so it is neutral as a label. The province
name is an out-of-date CLDR value, corrected in `datasets/names/admin1.json` citing this entry.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | India | Uttarakhand (`iso:IN-UT`) | Kalapani | set ([0003](0003-disputed-flag.md)) |
| `NP` | Nepal | Sudurpashchim (`iso:NP-P7`) | Kalapani | set |
| `GB` (`B88`) | as `de_facto` | as `de_facto` | Kalapani | set |

## Open questions

- Natural Earth's polygon "Near Om Parvat" may not cover all of what Nepal's 2020 map claims
  (Limpiyadhura lies further west); the geometry is Natural Earth's at 1:10m. Accept for 0.3.0?
- The Sudurpashchim rename (2022) is not sourced in this batch; cite Nepal's provincial assembly
  decision before approval.
