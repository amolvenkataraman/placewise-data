---
id: "0009"
title: Azad Kashmir
status: proposed
places:
  - area:Azad Kashmir
  - iso:PK-JK
  - iso:IN-JK
views: [de_facto, IN, RU, NP]
labels:
  de_facto: "Pakistan / Azad Kashmir: Azad Kashmir"
  IN: "India / Jammu and Kashmir: Azad Kashmir"
  RU: "India / Jammu and Kashmir: Azad Kashmir"
  NP: "India / Jammu and Kashmir: Azad Kashmir"
focus: {lat: 34.2, lon: 73.7, zoom: 7}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0009: Azad Kashmir

## Question

What do the Pakistan-administered parts of Kashmir outside Gilgit-Baltistan answer by default and
per view, and what is the area called? Records the existing `VIEW_ADMIN1["IN"]` and
`VIEW_AREA_NAMES["IN"]` rows.

## Places affected

- `area:Azad Kashmir`, admin-1 `iso:PK-JK` (de facto) and `iso:IN-JK` (IN view). Quick-link:
  South Asia, Kashmir.

## Current behaviour

- De facto (2026.11 packs, Muzaffarabad 34.37, 73.47): Pakistan / Azad Kashmir, `disputed`
  "Azad Kashmir".
- `IN`: India / Jammu and Kashmir, `disputed` **"Pakistan-occupied Kashmir"**
  (`VIEW_AREA_NAMES = {"IN": {"Azad Kashmir": "Pakistan-occupied Kashmir"}}`).
- `RU`, `NP` (Natural Earth gives `IND`): India / Azad Kashmir (the Pakistani admin-1 under India).

## Options considered

Default name:
1. **"Azad Kashmir"** (chosen at G1): the administering authority's name (Azad Jammu and Kashmir, short
   form), CLDR `en` (`pkjk`) and Natural Earth.
2. **"Pakistan-administered Kashmir"**: the neutral descriptor in international media.
3. **"Azad Jammu and Kashmir"**: the full official name.

IN-view name:
4. **"Pakistan-occupied Kashmir"** (current): the Government of India's official term. Removed at
   G1: "occupied" is a characterising term, which no view shows
   ([0001](0001-default-english-labels.md) rule 7).
5. **"Azad Kashmir"** under IN too (chosen at G1): the default name, as in every other view.

## Sources

- Unicode CLDR 49 `en` subdivisions (see [0001](0001-default-english-labels.md#sources)): `pkjk`
  "Azad Kashmir", `injk` "Jammu and Kashmir".
- Natural Earth 1:10m disputed areas, archived (SHA-256 in 0001): "Azad Kashmir", `ADM0_A3` PAK,
  `NOTE_BRK` "Admin. by Pakistan; Claimed by India", `IND` in RU, IN and NP.
- India's "Pakistan-occupied Kashmir" is the existing `VIEW_AREA_NAMES` row, removed by this entry
  (no source needed for a term the register no longer shows).
- placewise `src/placewise/constants/worldviews.py` (`VIEW_ADMIN1`, `VIEW_AREA_NAMES`) at master
  `5fc97ae`.

## Rule chosen

[0001](0001-default-english-labels.md) rules 3, 4 and 7 (no characterising terms under any view);
[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Line of Control
since 1972), so de facto Pakistan.

## Rationale

"Azad" ("free") is the administering side's own word, and so not strictly neutral; but it is the
name of the administrative unit (as with "Northern Cyprus" being the de facto unit's name, a unit
is called what it is officially called by whoever runs it, unless that name asserts statehood or
sovereignty, which "Azad Kashmir" does not). The maintainer ruled at G1 (answer 3) that a view
may use its government's official geographic name but never a characterising term: "Pakistan-
occupied Kashmir" qualifies the other side's presence instead of naming the place, so the IN view
drops it (the `VIEW_AREA_NAMES["IN"]` row is removed) and shows "Azad Kashmir" like every other
view; [0007](0007-jammu-and-kashmir.md) adds no PK-view term in return. The IN view still answers
India / Jammu and Kashmir: the assignment is India's position, the name is the place's. RU and NP
answer India's admin-1, as in [0008](0008-gilgit-baltistan.md).

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Pakistan | Azad Kashmir (`iso:PK-JK`) | Azad Kashmir | set |
| `IN`, `RU`, `NP` | India | Jammu and Kashmir (`iso:IN-JK`) | Azad Kashmir | set |

## Open questions

- None. (Settled at G1: "Azad Kashmir" in every view; no characterising term in either direction,
  with [0007](0007-jammu-and-kashmir.md).)
