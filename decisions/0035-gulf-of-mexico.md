---
id: "0035"
title: Gulf of Mexico / Gulf of America
status: proposed
places:
  - water:Gulf of Mexico
views: [de_facto, US]
labels:
  de_facto: "Gulf of Mexico"
  US: "Gulf of America"
focus: {lat: 25.0, lon: -90.0, zoom: 4}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0035: Gulf of Mexico / Gulf of America

## Question

What is the gulf bounded by the United States, Mexico and Cuba called by default, and under the
US view?

## Places affected

- `water:Gulf of Mexico`: the whole gulf (Natural Earth marine area). Quick-link: waters around
  the mainland US.

## Current behaviour

"Gulf of Mexico" under every view (Natural Earth's marine-area name).

## Options considered

1. **"Gulf of Mexico" by default, "Gulf of America" under the US view** (chosen at G1).
2. **Dual name by default, "Gulf of Mexico (Gulf of America)"**, as for the long-standing water
   disputes ([0033](0033-sea-of-japan.md), [0034](0034-persian-gulf.md)).
3. **"Gulf of America" by default**: the name only one of the three coastal states uses, and
   that one only for its federal government.
4. **US view renames only the US continental-shelf part**: what the executive order literally
   describes, but no federal repository splits the feature (both GNIS and the foreign-names GNS
   carry the new name), and placewise would have to invent a boundary.

## Sources

- Executive Order 14172 of January 20, 2025, *Restoring Names That Honor American Greatness*,
  Federal Register vol. 90 no. 20 (January 31, 2025), pp. 8629-8631, FR Doc. 2025-02096,
  https://www.federalregister.gov/documents/full_text/text/2025/01/31/2025-02096.txt (retrieved
  2026-12-15). Sec. 4: the Secretary of the Interior "shall ... rename as the ``Gulf of America''
  the U.S. Continental Shelf area bounded on the northeast, north, and northwest by the States of
  Texas, Louisiana, Mississippi, Alabama and Florida and extending to the seaward boundary with
  Mexico and Cuba in the area formerly named as the Gulf of Mexico", update GNIS and have the BGN
  issue guidance for federal use.
- US Department of the Interior, press release of January 24, 2025,
  https://www.doi.gov/pressreleases/interior-department-advances-restoration-historic-names-honoring-american-greatness
  (retrieved 2026-12-15): the name is changed "effective immediately for federal use"; the BGN "is
  working expeditiously to update the official federal nomenclature in the Geographic Names
  Information System".
- Secretary's Order 3423 (February 7, 2025),
  https://doi.gov/sites/default/files/document_secretarys_orders/so-3423-gulf-of-america_final508.pdf
  (cited by CRS IF12881; not re-fetched).
- National Geospatial-Intelligence Agency, release No. 2025-04 of February 11, 2025, *NGA
  implements renaming of Gulf of America in GNS*,
  https://www.nga.mil/assets/files/25-04_Gulf_of_America_Final.pdf (retrieved 2026-12-15): NGA
  "implemented the presidentially-directed name change from the Gulf of Mexico to the Gulf of
  America in the U.S. Geographic Names Server, the official federal repository for foreign
  geographic names". The names in GNS "are provided for the guidance of and use by the federal
  government and for the information of the public".
- Congressional Research Service, *Trump Administration Actions: Geographic Naming*, IF12881
  (version of 2026-09-15), https://www.everycrsreport.com/files/2026-09-15_IF12881_33a0b7107aae44ec76d668b3de4a39b87d5227a4.html
  (retrieved 2026-12-15; secondary): GNIS and GNS "now list the name as the Gulf of America"; BGN
  names bind federal use only; H.R. 276 (to codify the name) passed the House on May 8, 2025, with
  no Senate action reported; UNGEGN resolution II/25 accepts each country's name where countries
  do not agree.
- IHO, *Historic Outcomes at 2026 Assembly* (4 May 2026), https://iho.int/en/historic-outcomes-at-2026-assembly-new-leadership-new-structures-and-global-standards
  (retrieved 2026-12-15): S-130 identifies seas by number, leaving names to each country.

## Rule chosen

[0001](0001-default-english-labels.md) rules 6 and 7: a name one government adopted for its own
use applies under that government's view. A dual default name is kept for disputes in which two or
more coastal states have long each used their own name internationally (rule 6). G1 answer 4:
"Gulf of Mexico" is single by default, "Gulf of America" under the US view.

## Rationale

The rename is a US federal naming decision: binding on US federal agencies, explicitly not on
anyone else, and not adopted by Mexico or Cuba, the other two coastal states. The default label
follows what the three coastal states together and the international references use; the US view
gives US federal usage, as the locked policy asks. Option 2 (dual name by default) would put a
single state's federal designation into everyone's default label, which the dual-name rule does not
do for other one-sided renames. The US view applies to the whole gulf because both US federal
repositories (GNIS for domestic names, GNS for foreign ones) name the whole feature.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | n/a (water) | n/a | Gulf of Mexico | not set |
| `US` | n/a | n/a | Gulf of America | not set |

Views not listed answer as `de_facto`. "Gulf of America" is an alias in every view, and "Gulf of
Mexico" in the US view, so search finds both.

## Open questions

- Default name: settled at G1 (single, "Gulf of Mexico").
- Should the US view's name follow later US federal changes automatically (re-check GNIS each data
  release), or only through a new entry? Proposed: a new entry each time.
