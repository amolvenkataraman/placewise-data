---
id: "0009"
title: Azad Kashmir / Pakistan-occupied Kashmir
status: proposed
places:
  - area:Azad Kashmir
  - iso:PK-JK
  - iso:IN-JK
views: [de_facto, IN, RU, NP]
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0009: Azad Kashmir / Pakistan-occupied Kashmir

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
1. **"Azad Kashmir"** (proposed): the administering authority's name (Azad Jammu and Kashmir, short
   form), CLDR `en` (`pkjk`) and Natural Earth.
2. **"Pakistan-administered Kashmir"**: the neutral descriptor in international media.
3. **"Azad Jammu and Kashmir"**: the full official name.

IN-view name:
4. **"Pakistan-occupied Kashmir"** (current, proposed to keep): the Government of India's official
   term.

## Sources

- Unicode CLDR 49 `en` subdivisions (see [0001](0001-default-english-labels.md#sources)): `pkjk`
  "Azad Kashmir", `injk` "Jammu and Kashmir".
- Natural Earth 1:10m disputed areas, archived (SHA-256 in 0001): "Azad Kashmir", `ADM0_A3` PAK,
  `NOTE_BRK` "Admin. by Pakistan; Claimed by India", `IND` in RU, IN and NP.
- India's "Pakistan-occupied Kashmir" is the existing `VIEW_AREA_NAMES` row; no Indian government
  page using the term was fetched for this batch (the Ministry of External Affairs uses it routinely;
  cite one before approval).
- placewise `src/placewise/constants/worldviews.py` (`VIEW_ADMIN1`, `VIEW_AREA_NAMES`) at master
  `5fc97ae`.

## Rule chosen

[0001](0001-default-english-labels.md) rules 3, 4 and 7.

## Rationale

"Azad" ("free") is the administering side's own word, and so not strictly neutral; but it is the
name of the administrative unit (as with "Northern Cyprus" being the de facto unit's name, a unit
is called what it is officially called by whoever runs it, unless that name asserts statehood or
sovereignty, which "Azad Kashmir" does not). The IN view keeps India's official term, the existing
behaviour; [0007](0007-jammu-and-kashmir.md) proposes the mirror under PK. RU and NP answer India's
admin-1, as in [0008](0008-gilgit-baltistan.md).

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Pakistan | Azad Kashmir (`iso:PK-JK`) | Azad Kashmir | set |
| `IN` | India | Jammu and Kashmir (`iso:IN-JK`) | Pakistan-occupied Kashmir | set |
| `RU`, `NP` | India | Jammu and Kashmir (`iso:IN-JK`) | Azad Kashmir | set |

## Open questions

- Default "Azad Kashmir" (proposed) or "Pakistan-administered Kashmir"?
- Decide together with 0007's PK-view name (keep both view-specific terms, or neither).
