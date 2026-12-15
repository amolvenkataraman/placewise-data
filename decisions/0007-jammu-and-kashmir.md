---
id: "0007"
title: Indian-administered Jammu and Kashmir and Ladakh (and Junagadh)
status: proposed
places:
  - area:Jammu and Kashmir
  - area:Junagadh and Manavadar
  - iso:IN-JK
  - iso:IN-LA
views: [de_facto, PK, TR]
labels:
  de_facto: "India / Jammu and Kashmir or Ladakh: Jammu and Kashmir"
  PK: "Pakistan: Jammu and Kashmir"
  TR: "Pakistan: Jammu and Kashmir"
focus: {lat: 33.9, lon: 76.0, zoom: 6}
points:
  - {name: "Jammu and Kashmir (Srinagar)", lat: 34.0837, lon: 74.7973}
  - {name: "Ladakh (Leh)", lat: 34.1526, lon: 77.5771}
  - {name: "Junagadh and Manavadar (Junagadh)", lat: 21.5222, lon: 70.4579}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0007: Indian-administered Jammu and Kashmir and Ladakh

## Question

What do the Indian-administered parts of Kashmir answer by default and under the views that give
them to Pakistan, and what is the area called under each? (Natural Earth's `Junagadh and
Manavadar` area, which the same views give to Pakistan, is decided here too.)

## Places affected

- `area:Jammu and Kashmir` (Natural Earth `BRK_NAME` "Jammu and Kashmir", `NAME_EN` "Kashmir"),
  admin-1 `iso:IN-JK` and `iso:IN-LA`; `area:Junagadh and Manavadar` (Gujarat). Quick-link: South
  Asia, Kashmir (IN/PK/CN).

## Current behaviour

- De facto: India / Jammu and Kashmir or Ladakh; `disputed` **not set** (India holds it,
  `UNFLAGGED_HOLDERS`; see [0003](0003-disputed-flag.md)).
- `PK` and `TR` (Natural Earth `PAK`): Pakistan, with the Indian admin-1 under it.

## Options considered

Name of the area:
1. **"Jammu and Kashmir"** in every view (chosen at G1): the name of the former princely state
   that the dispute is about, and of the Indian union territory.
2. **Under PK, "Indian Illegally Occupied Jammu and Kashmir"**: the term Pakistan's government
   uses officially. Rejected at G1: "illegally occupied" is a characterising term, which no view
   shows ([0001](0001-default-english-labels.md) rule 7).
3. **"Indian-administered Kashmir"**: the neutral descriptor of international media; no view's
   government uses it.

Admin-1 under PK and TR:
4. **None** ([0002](0002-views-and-admin1-under-a-view.md); proposed): Pakistan has no
   administrative unit for the area.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): "Jammu and Kashmir", `ADM0_A3` IND, `NOTE_BRK`
  "Admin. by India; Claimed by Pakistan", `PAK` in PK and TR; "Junagadh and Manavadar" (`NAME_EN`
  "Junagadh State"), `NOTE_BRK` "Admin. by India; Claimed by Pakistan", `PAK` in PK and TR.
- Unicode CLDR 49 `en` subdivisions (see 0001): `injk` "Jammu and Kashmir", `inla` "Ladakh".
- Ministry of Foreign Affairs of Pakistan, *Pakistan reiterates its firm opposition to Indian illegal
  actions in IIOJK* (7 June 2021),
  https://mofa.gov.pk/press-releases/pakistan-reiterates-its-firm-opposition-to-indian-illegal-actions-in-iiojk
  (retrieved 2026-12-15): "the Indian Illegally Occupied Jammu and Kashmir (IIOJK)".
- placewise `src/placewise/constants/worldviews.py` at master `5fc97ae`.

## Rule chosen

[0001](0001-default-english-labels.md) rules 4 and 7: an area's own name by default; a view's
government's official geographic name under that view, never a characterising term;
[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (the Line of Control
has held since 1972), so de facto India.

## Rationale

Under the views that give India the area (every view but PK and TR) there is nothing to rename.
Under PK, Pakistan's official term "Indian Illegally Occupied Jammu and Kashmir" characterises the
other side's presence rather than naming the place. The maintainer ruled at G1 (answer 3) that no
view shows such a term, in either direction: India's "Pakistan-occupied Kashmir" is removed from
the IN view ([0009](0009-azad-kashmir.md)) and no PK-view term is added here. "Jammu and Kashmir"
is shown under every view.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | India | Jammu and Kashmir / Ladakh | Jammu and Kashmir | set ([0003](0003-disputed-flag.md)) |
| `PK` | Pakistan | none | Jammu and Kashmir | set |
| `TR` | Pakistan | none | Jammu and Kashmir | set |

Junagadh and Manavadar: India / Gujarat by default and in every view but PK and TR (Pakistan, no
admin-1, name "Junagadh and Manavadar"); `disputed` set.

## Open questions

- None. (Settled at G1 with 0009: neutral names in every view, no characterising terms.)
