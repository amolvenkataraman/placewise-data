---
id: "0027"
title: Abyei
status: proposed
places:
  - area:Abyei
  - iso:SD
  - iso:SS
views: [de_facto, RU, US]
labels:
  de_facto: "Sudan: Abyei"
  RU: "Sudan: Abyei"
  US: "Sudan: Abyei (B13 falls back to de facto)"
focus: {lat: 9.6, lon: 28.4, zoom: 8}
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

1. **Sudan, flagged** (current country, with the flag added by [0003](0003-disputed-flag.md);
   chosen under [0043](0043-default-assignment-of-disputed-areas.md)'s rule).
2. **No country, flagged** (the first G1 draft): Natural Earth's own answer in 29 of 31 views is
   "neither" (`B13`), the area has a special status and is under a UN interim force (UNISFA).
   Superseded by 0043: no country is for claims that cannot be ordered, and these can.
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
- UN General Assembly resolution 65/308, *Admission of the Republic of South Sudan to membership in
  the United Nations* (14 July 2011),
  https://documents.un.org/api/symbol/access?s=A/RES/65/308&l=en&t=pdf (retrieved 2026-12-15,
  SHA-256 `c807206a68443e17d65cfc95fc997873d044a097a0e33901e98e3967bbcfc7b9`).
- Maintainer's answers to gate G1 (2026-12-15), answer 5.

## Rule chosen

[0043](0043-default-assignment-of-disputed-areas.md): the dispute is fragile (an interim status
under a UN force, no agreed administration), so de facto leans to the longer claim, Sudan's.
Natural Earth's `B13` views fall back to de facto, as the Golan's `B16` does
([0018](0018-golan-heights.md)); [0003](0003-disputed-flag.md) flags the area.

## Rationale

Abyei's administration is itself the dispute: the Abyei Protocol's joint administration was never
formed, UNISFA has kept the area since 2011, and the facts on the ground since 2022 are not in any
source cited here. That makes it a fragile dispute under 0043, which leans to the longer claim and
not to who is present. Sudan has claimed the area as part of the state since independence in 1956
(it was attached to Kordofan in 1905); South Sudan's claim is a state's
claim from its independence on 9 July 2011 (admitted to the UN on 14 July 2011). The first G1
draft answered no country; under 0043 no country is reserved for claims the sources cannot order,
and here they can. Natural Earth's de facto column (`SDN`) agrees; its `B13` views fall back to de
facto, as `B16` does for the Golan. The flag lists both claimants.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto`, every view | Sudan | none (South Kordufan is not Abyei's unit: the area has a special administrative status) | Abyei | set (claimants Sudan, South Sudan) |

## Open questions

- Changed by [0043](0043-default-assignment-of-disputed-areas.md)'s rule (no country → Sudan), so
  listed under "Needs a closer look". The longer-claim reading can be argued the other way: the
  Ngok Dinka area was administered with Bahr el Ghazal (now South Sudan) before 1905. Sudan
  (proposed, the state's claim since 1956), or keep no country?
- The `B13` views: fall back to de facto (proposed, as the Golan's `B16`), or answer no country as
  Natural Earth's column literally says?
