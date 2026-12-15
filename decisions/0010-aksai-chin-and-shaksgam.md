---
id: "0010"
title: Aksai Chin and the Shaksgam Valley
status: proposed
places:
  - area:Aksai Chin
  - area:Shaksgam Valley
  - iso:CN-XJ
  - iso:IN-LA
views: [de_facto, IN, TW]
labels:
  de_facto: "China / Xinjiang: Aksai Chin, Shaksgam Valley"
  IN: "India / Ladakh: Aksai Chin, Shaksgam Valley"
  TW: "Taiwan: Aksai Chin, Shaksgam Valley"
focus: {lat: 35.4, lon: 78.5, zoom: 6}
points:
  - {name: "Aksai Chin", lat: 35.2, lon: 79.4}
  - {name: "Shaksgam Valley", lat: 36.05, lon: 76.6}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0010: Aksai Chin and the Shaksgam Valley

## Question

Which country, admin-1 and name do Aksai Chin and the Shaksgam Valley answer, by default and per
view? Records the existing `VIEW_ADMIN1["IN"]` rows and `AREA_NAMES` fix.

## Places affected

- `area:Aksai Chin`, `area:Shaksgam Valley` (Natural Earth spells it "Shaksam Valley"; corrected at
  build time by `AREA_NAMES`); admin-1 `iso:CN-XJ` Xinjiang, `iso:IN-LA` Ladakh. Quick-link: South
  Asia.

## Current behaviour

- De facto: China / Xinjiang, `disputed` set ("Aksai Chin"). Same in every view except IN and TW.
- `IN`: India / Ladakh (`VIEW_ADMIN1["IN"]`), for both areas.
- `TW`: Natural Earth gives both areas to Taiwan (`TWN`), reflecting the Republic of China's
  historical claims; placewise answers Taiwan with the polygon's admin-1 (Xinjiang).

## Options considered

1. **Keep** de facto China / Xinjiang and IN India / Ladakh (proposed), with TW's admin-1 dropped
   per [0002](0002-views-and-admin1-under-a-view.md).
2. **Use Natural Earth's English name "Trans-Karakoram Tract"** for the Shaksgam Valley: the name
   of the 1963 China-Pakistan boundary agreement's tract, used in Pakistani and Chinese English,
   while "Shaksgam Valley" is the geographic name used by India and most English references.

## Sources

- Natural Earth 1:10m disputed areas, archived
  `naturalearth/2026-12-15/disputed_areas/ne_10m_admin_0_disputed_areas.zip` (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Aksai Chin `ADM0_A3` CHN, `NOTE_BRK` "Admin. by
  China; Claimed by India", `IND` in IN, `TWN` in TW; Shaksam Valley `NAME_EN` "Trans-Karakoram
  Tract", `NOTE_BRK` "Admin. by China; Ceded to China by Pakistan; Claimed by India", `IND` in IN,
  `TWN` in TW.
- Unicode CLDR 49 `en` subdivisions (see 0001): `cnxj` "Xinjiang", `inla` "Ladakh".
- placewise `src/placewise/constants/worldviews.py` (`VIEW_ADMIN1`, `AREA_NAMES`) at master
  `5fc97ae`.

## Rule chosen

[0001](0001-default-english-labels.md) rule 4 (an area's geographic name where it is not itself a
claim) and [0002](0002-views-and-admin1-under-a-view.md).

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Chinese
administration of Aksai Chin since the 1950s, confirmed in 1962; the Shaksgam Valley under the 1963
China-Pakistan agreement), so de facto China. Outcome unchanged.

## Rationale

China administers both areas; India claims both as part of Ladakh, which is exactly what the
existing table answers under IN. "Aksai Chin" is the only English name in use. For the Shaksgam,
the valley's geographic name is neutral; "Trans-Karakoram Tract" names a treaty construct and is an
alias. Under TW, Natural Earth's assignment is kept but the admin-1 is dropped, since Xinjiang is a
PRC subdivision and the ROC's own subdivision for these areas is not documented in any source here.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | China | Xinjiang (`iso:CN-XJ`) | Aksai Chin / Shaksgam Valley | set |
| `IN` | India | Ladakh (`iso:IN-LA`) | Aksai Chin / Shaksgam Valley | set |
| `TW` | Taiwan | none | Aksai Chin / Shaksgam Valley | set |

## Open questions

- Parts of Aksai Chin are administered from Tibet's Ngari prefecture, not Xinjiang; Natural Earth's
  admin-1 polygons decide which. Accept the polygon's answer (proposed)?
