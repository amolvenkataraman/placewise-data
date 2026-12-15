---
id: "0026"
title: Hala'ib Triangle and Bir Tawil
status: proposed
places:
  - area:Halayib Triangle
  - area:Bir Tawil
  - ne:BRT
  - iso:EG
  - iso:SD
views: [de_facto]
labels:
  de_facto: "Hala'ib: Egypt / Red Sea: Hala'ib Triangle; Bir Tawil: no country: Bir Tawil"
focus: {lat: 22.2, lon: 34.6, zoom: 7}
points:
  - {name: "Halayib Triangle (Hala'ib)", lat: 22.22, lon: 36.64}
  - {name: "Bir Tawil", lat: 21.8876, lon: 33.6465}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0026: Hala'ib Triangle and Bir Tawil

## Question

What do the Hala'ib Triangle (administered by Egypt, claimed by Sudan) and Bir Tawil (claimed by
neither) answer?

## Places affected

- `area:Halayib Triangle` (Natural Earth's spelling; `NAME_EN` "Hala'ib Triangle"), `area:Bir
  Tawil` and Natural Earth's admin-0 unit `ne:BRT`. Quick-link: Hala'ib / Bir Tawil.

## Current behaviour

- Hala'ib (22.2, 36.3), every view: Egypt / Al Bahr al Ahmar, `disputed` **not set** (no view
  differs; Natural Earth has no SD view).
- Bir Tawil (21.9, 33.7), every view: country **"Bir Tawil"** (Natural Earth's unit `BRT`, `TYPE`
  "Indeterminate", shown as if it were a country) / Red Sea (a Sudanese admin-1 polygon).

## Options considered

Hala'ib:
1. **Egypt, flagged** (proposed), area name "Hala'ib Triangle".

Bir Tawil:
2. **No country, flagged** (proposed): the area is claimed by neither Egypt nor Sudan (each
   claims Hala'ib instead); a country answer of "Bir Tawil" invents a state.
3. **Keep "Bir Tawil" as the country** (current).
4. **Egypt or Sudan**: picks a side neither side asks for.

## Sources

- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Halayib Triangle `ADM0_A3` EGY, `NOTE_BRK`
  "Admin. by Egypt; Claimed by Sudan"; Bir Tawil `ADM0_A3` BRT, `NOTE_BRK` "Between Egypt and
  Sudan"; countries-layer unit `BRT` `TYPE` "Indeterminate".
- Letter dated 16 March 2016 from the Permanent Representative of the Sudan to the President of the
  Security Council (S/2016/252),
  https://documents.un.org/api/symbol/access?s=S/2016/252&l=en&t=pdf (retrieved 2026-12-15): on
  "measures taken by the Egyptian Government in the context of Egyptianization of the Sudanese
  Hala'ib Triangle".
- No primary source on Bir Tawil's unclaimed status was found in this batch; Natural Earth's own
  note ("Between Egypt and Sudan") is the cited basis.

## Rule chosen

De facto; [0003](0003-disputed-flag.md); [0001](0001-default-english-labels.md) rule 2b (Natural
Earth pseudo-units get a curated answer).

[0043](0043-default-assignment-of-disputed-areas.md): Hala'ib is stable (Egyptian administration
since the 1990s), so de facto Egypt; Bir Tawil has no claimant, so no country (0043 point 3).
Outcomes unchanged.

## Rationale

Egypt administers Hala'ib; the flag records Sudan's standing claim. Bir Tawil is the one place in
the brief that has no claimant at all, so the honest answer is no country, with `disputed` set and
the area named; a pseudo-country "Bir Tawil" in `Result.country` would be read as a state.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view, Hala'ib | Egypt | Red Sea (`iso:EG-BA`; CLDR name) | Hala'ib Triangle | set |
| every view, Bir Tawil | none | none | Bir Tawil | set (claimants: none; administered by: none) |

## Open questions

- Bir Tawil with no country (proposed): `Result.country` would be empty on land, which callers may
  not expect; acceptable?
