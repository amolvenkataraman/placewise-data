---
id: "0025"
title: Essequibo / Guayana Esequiba
status: proposed
places:
  - area:West of Essequibo River
  - iso:GY
views: [de_facto]
labels:
  de_facto: "Guyana / the region: Essequibo"
focus: {lat: 6.0, lon: -59.5, zoom: 6}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0025: Essequibo / Guayana Esequiba

## Question

What does the area west of the Essequibo River, administered by Guyana and claimed by Venezuela,
answer, and what is it called?

## Places affected

- `area:West of Essequibo River` (Natural Earth `NAME_EN` "Guayana Esequiba"), `iso:GY`.
  Quick-link: Essequibo.

## Current behaviour

- Every view (2026.11 packs, 6.5, -59.0): Guyana / Pomeroon-Supenaam, `disputed` **not set**
  (Natural Earth has no VE view, and no view differs; [0003](0003-disputed-flag.md)).

## Options considered

1. **Guyana, flagged, area name "Essequibo"** (proposed).
2. **Area name "Guayana Esequiba"**: Venezuela's name (and Natural Earth's `NAME_EN`), the name of
   the state Venezuela's 2024 law created on paper; a claim.
3. **Area name "West of Essequibo River"**: Natural Earth's `BRK_NAME`, a neutral but awkward
   descriptor.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): `BRK_NAME` "West of Essequibo River", `NAME_EN`
  "Guayana Esequiba", `ADM0_A3` GUY, `NOTE_BRK` "Admin. by Guyana; Claimed by Venezuela".
- International Court of Justice, *Arbitral Award of 3 October 1899 (Guyana v. Venezuela)*,
  https://www.icj-cij.org/case/171 (retrieved 2026-12-15): application filed by Guyana on 29 March
  2018; pending.
- Venezuela, *Ley Orgánica para la Defensa de la Guayana Esequiba*, Gaceta Oficial N° 6.798
  Extraordinario, 3 April 2024; copy at
  https://venezuela.mapbiomas.org/wp-content/uploads/sites/5/2024/09/Gaceta-Oficial-Guayana-Esequiba_2024_go-6798.pdf
  (retrieved 2026-12-15; a copy on a third-party site, the official gazette site was not reached).

## Rule chosen

De facto; [0003](0003-disputed-flag.md); [0001](0001-default-english-labels.md) rule 4 (the area's
geographic name, not a claimant's state name).

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Guyana's
administration; Venezuela's 2023 referendum did not change control), so de facto Guyana. Outcome
unchanged.

## Rationale

Guyana administers the area and no Natural Earth view says otherwise. The flag records the claim,
which is before the ICJ. "Essequibo" (after the river) is the common English name of the region
and the root of both sides' terms; Venezuela's "Guayana Esequiba" is an alias. A VE view is not
offered: Natural Earth has no VE column; if one is added later, it would answer Venezuela / Guayana
Esequiba.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | Guyana | as the polygon (Pomeroon-Supenaam, Barima-Waini, ...) | Essequibo | set |

## Open questions

- Add a `VE` names-and-assignment view (curated, no Natural Earth column)? Not proposed for 0.3.0.
