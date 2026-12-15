---
id: "0036"
title: Lake Ontario / Lake America
status: proposed
places:
  - water:Lake Ontario
views: [de_facto, US]
labels:
  de_facto: "Lake Ontario"
  US: "Lake America"
focus: {lat: 43.7, lon: -77.9, zoom: 7}
points:
  - {name: "Lake Ontario, Canadian waters", lat: 43.7, lon: -77.9}
  - {name: "Lake Ontario, US waters", lat: 43.45, lon: -77.9}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0036: Lake Ontario / Lake America

## Question

The US federal government renamed Lake Ontario "Lake America" in 2026. What does placewise call
the lake by default and under the US view? (Not in the brief's list; added because the Great Lakes
are a Sandbox quick-link and the case is the same as [0035](0035-gulf-of-mexico.md).)

## Places affected

- `water:Lake Ontario`: the whole lake (HydroLAKES / Natural Earth lake). Quick-link: the Great
  Lakes (Lake Ontario's US-Canada line).

## Current behaviour

"Lake Ontario" under every view.

## Options considered

1. **"Lake Ontario" by default, "Lake America" under the US view** (chosen at G1), as for the Gulf.
2. **Dual name by default**, "Lake Ontario (Lake America)".
3. **US view renames only the US side of the boundary**: the order names "the body of water
   currently named as Lake Ontario", i.e. the whole lake.

## Sources

- Executive Order 14422 of August 27, 2026, *Honoring the American History of the Great Lakes and
  Renaming Lake Ontario as Lake America*, Federal Register vol. 91 no. 169 (September 2, 2026),
  pp. 56543-56544, FR Doc. 2026-18020,
  https://www.federalregister.gov/documents/full_text/text/2026/09/02/2026-18020.txt (retrieved
  2026-12-15). Sec. 2(b): "to rename as "Lake America" the body of water currently named as Lake
  Ontario, bounded on the south and east by the State of New York, and on the north, west, and
  southwest by the Canadian province of Ontario."
- Secretary's Order 3453 (August 27, 2026),
  https://www.doi.gov/sites/default/files/document_secretarys_orders/so-3453-lake-america-2026-08-27-signed-508.pdf
  (found by search, not fetched; it cites the order as "EO 14420", a numbering slip: the Federal
  Register, whitehouse.gov and GovInfo give 14422).
- Congressional Research Service, IF12881 (version of 2026-09-15),
  https://www.everycrsreport.com/files/2026-09-15_IF12881_33a0b7107aae44ec76d668b3de4a39b87d5227a4.html
  (retrieved 2026-12-15; secondary): GNIS and GNS reflect "Lake America"; the Canadian naming
  authority has not adopted it; H.R. 10196 was introduced to codify it.

## Rule chosen

[0001](0001-default-english-labels.md) rules 6 and 7, as in [0035](0035-gulf-of-mexico.md). G1
answers 3 and 4: "Lake Ontario" is single by default, "Lake America" under the US view.

## Rationale

Same as the Gulf: a US federal designation, not adopted by Canada, the other riparian state, nor by
the province or the international boundary commissions. It applies under the US view to the whole
lake because the order and the federal repositories name the whole lake.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | n/a (water) | n/a | Lake Ontario | not set |
| `US` | n/a | n/a | Lake America | not set |

Views not listed answer as `de_facto`. Both names are aliases everywhere.

## Open questions

- None. (Settled at G1: the entry is wanted; the maintainer's answers name Lake America.)
