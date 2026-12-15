---
id: "0027"
title: Abyei
status: proposed
places:
  - area:Abyei
  - iso:SD
  - iso:SS
views: [de_facto, "*"]
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0027: Abyei

## Question

What does the Abyei Area, between Sudan and South Sudan and under a UN interim force, answer?

## Places affected

- `area:Abyei` (Natural Earth `ADM0_A3` SDN; `B13` in most views). Quick-link: Abyei.

## Current behaviour

- Every view (2026.11 packs, 9.6, 28.43): Sudan / South Kordufan, `disputed` **not set**: Natural
  Earth gives Sudan de facto and its own unit `B13` in 29 views; `B13` is not a country, so
  placewise falls back to Sudan and sees no disagreement.

## Options considered

1. **Sudan, flagged** (current country, with the flag added by [0003](0003-disputed-flag.md)).
2. **No country, flagged** (proposed): Natural Earth's own answer in 29 of 31 views is "neither"
   (`B13`), the area has a special status and is under a UN interim force (UNISFA); answering Sudan de facto picks a side.
3. **South Sudan**: no Natural Earth view says so.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Abyei `ADM0_A3` SDN, `NOTE_BRK` "Admin. by
  Sudan; Claimed by South Sudan"; `B13` in US FR ES TW IN NP PK DE GB BR IL PS SA EG MA PT AR JP KO
  VN TR ID PL GR IT NL SE BD UA; `SDN` in RU and CN.
- UN Security Council resolution 1990 (2011), 27 June 2011,
  https://documents.un.org/api/symbol/access?s=S/RES/1990(2011)&l=en&t=pdf (retrieved
  2026-12-15): "Decides to establish, for a period of 6 months, the United Nations Interim Security
  Force for Abyei (UNISFA)".

## Rule chosen

Natural Earth's views read literally where they name an "indeterminate" unit for an area with a
special international status; [0003](0003-disputed-flag.md).

## Rationale

Unlike the Golan's `B16` ([0018](0018-golan-heights.md)), where one state clearly administers the
ground, Abyei's administration is itself the dispute, and Natural Earth's de facto `SDN` is the
weakest of its de facto calls. No country with the area named and both claimants listed is the
least partisan answer; RU and CN, which Natural Earth gives Sudan, answer Sudan.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` and the 29 `B13` views | none | none | Abyei | set (claimants Sudan, South Sudan) |
| `RU`, `CN` | Sudan | none ([0002](0002-views-and-admin1-under-a-view.md): South Kordufan is not Abyei's unit) | Abyei | set |

## Open questions

- No country de facto (proposed) or Sudan, as Natural Earth's de facto column says? This is the
  entry I am least sure of: the facts on the ground since 2022 are not in any source cited here.
