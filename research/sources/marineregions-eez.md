---
updates: irregular
---

# marineregions-eez: Maritime Boundaries Geodatabase, Flanders Marine Institute (VLIZ)

## What it is

Publisher: Flanders Marine Institute (VLIZ), Marine Regions. The Maritime Boundaries Geodatabase
layers used are:

| Key | Layer | Version |
|---|---|---|
| `eez` | Exclusive Economic Zones (200 NM) | v12, 2023 |
| `eez_boundaries` | Maritime Boundaries (lines; treaties, median lines, disputed and joint-regime delimitations) | v12, 2023 |
| `eez_12nm` | Territorial Seas (12 NM) | v4, 2023 |
| `eez_24nm` | Contiguous Zones (24 NM) | v4, 2023 |
| `eez_internal_waters` | Internal Waters | v4, 2023 |
| `eez_archipelagic_waters` | Archipelagic Waters | v4, 2023 |
| `ecs` | Extended Continental Shelves (CLCS submissions, recommendations and claims) | v02, 2024 |
| `high_seas` | High Seas | v2, 2024 |

From the `eez_boundaries` abstract: "Boundaries have been built using information about treaties
between coastal countries. When treaties are not available, median lines have been calculated. This
dataset also contains delimitation of disputed boundaries and joint regimes."

## Where it comes from

Landing page: https://www.marineregions.org/eez.php. The downloads page
(https://www.marineregions.org/downloads.php) puts the zips behind a form that asks for a name,
organisation and e-mail address. placewise does not send personal details, so it uses VLIZ's public
GeoServer WFS instead:
`https://geo.vliz.be/geoserver/MarineRegions/wfs?service=WFS&version=1.0.0&request=GetFeature&outputFormat=SHAPE-ZIP&typeName=MarineRegions:<layer>`.
The layer titles and abstracts above come from the WFS GetCapabilities (2026-12-15).

## Terms

Registry licence id: `CC-BY-4.0`. The disclaimer page:

> Marine Regions' products have been licensed under CC-BY since Maritime Boundaries version 11
> (2019).

and the citation "Flanders Marine Institute (2026): MarineRegions.org. Available online at
www.marineregions.org. Consulted on 2026-12-15." It also says: "Marine Regions is not meant to be
used for legal, economical (in the sense of exploration of natural resources) or navigational
purposes", "We kindly request our users not to make our products available for download
elsewhere", and "If any of the abovementioned provisions divert from or contradict the provisions
of the CC-license in any way, the CC-license provisions prevail."
https://www.marineregions.org/disclaimer.php (retrieved 2026-12-15)

The EEZ layer's own abstract in the WFS capabilities ends: "The Maritime Boundaries dataset is
available under a CC-BY license at http://marineregions.org". The WFS service-level
`AccessConstraints` reads "Please contact VLIZ if you want to use a layer". That is a generic
service field, and the dataset-level statements above govern.

Assessment: CC BY 4.0, attribution-only. The request not to re-host is a request, and the CC licence
prevails by the page's own terms. placewise never re-hosts raw data anyway, and packs carry derived
data. The IHO Sea Areas are a different product and remain refused (`marineregions-iho`,
CC BY-NC-SA 4.0, `licences/CC-BY-NC-SA-4.0.md`).

## Coverage

The world's coastal states. Each polygon carries its sovereign(s) and territory (`SOVEREIGN1..3`,
`TERRITORY1..3`, ISO codes) and `POL_TYPE`: 200NM, Overlapping claim, or Joint regime. The
archived EEZ layer has 285 polygons: 229 200NM, 35 overlapping claims and 21 joint regimes. Of
placewise#20's disputes it has Senkaku (TWN/JPN/CHN), Liancourt Rocks (JPN/KOR), the Kurils
(JPN/RUS), Taiwan (TWN/CHN), Crimea (UKR/RUS) and Falklands (GBR/ARG). The South China Sea is a
*single* overlapping-claim polygon naming China only, and there is no Aegean entry (see
`../maritime-and-official-views.md`). Territorial seas and internal waters give the 12 NM belt that point
lookups at sea need.

## Quirks and how packbuild uses it

- Not built yet (placewise#20, maritime layer of `world-water`).
- WFS SHAPE-ZIP output is generated on request, so the bytes can differ between requests. The
  lockfile pins the archived copy (like a live query). Each layer is archived as
  `<key>/wfs`, the URL path's last part.
- `eez` is not a "worldview" in itself. Overlapping-claim polygons are where a view decides.
  Marine Regions draws the de facto or median-line EEZ elsewhere.
- Not for navigation or legal use (VLIZ). placewise's DISCLAIMER covers the same ground.

## Alternatives considered

- **Natural Earth** `ne_10m_admin_0_boundary_lines_maritime_indicator` (public domain): lines only,
  no zones, 1:10m. Usable as a fallback for drawing, not for point lookups at sea.
- **UN DOALOS Maritime Space** (deposited coordinates and charts, https://www.un.org/depts/los/):
  official claims per state, but as PDFs and coordinate lists with no single geodataset or stated
  licence. A source for checking disputes, not for building packs.
- **IHO Sea Areas** (Marine Regions): CC BY-NC-SA. Refused.
- **US State Dept LSIB**: land boundaries only (the US "Limits in the Seas" studies are documents,
  not a dataset).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `ecs/wfs` | 2026-12-15 | 4,456,657 | `98c34257be2d0ebe1f1e7e535933f832627e844213bb86ff83b91230043b5b56` | yes |
| `eez/wfs` | 2026-12-15 | 118,171,224 | `4f9ed28d05b6b7b137f84170c57d145659858a09904b3455f5f8a89b71883266` | yes |
| `eez_12nm/wfs` | 2026-12-15 | 52,745,842 | `b3da75f78b78cf7183a149b706e1a330783dd84ee5d6ce26d346e38f3db0949a` | yes |
| `eez_24nm/wfs` | 2026-12-15 | 48,146,879 | `55906ed2ec44b79f4b2220e0399bdbee322a115d3422d891845792185a6ad322` | yes |
| `eez_archipelagic_waters/wfs` | 2026-12-15 | 29,249,378 | `408a0d3c52877de735a5e60ac2d11967fdde65eb313a09a8cd0c1907b972d63f` | yes |
| `eez_boundaries/wfs` | 2026-12-15 | 11,121,254 | `13fa21b2497039788ea6d62fa82a22d8f1e9f680984013e6fd8648d4a5e9b7f4` | yes |
| `eez_internal_waters/wfs` | 2026-12-15 | 57,238,457 | `506440f068fd6fc170028818635ef44f1c12dad27305b288ba7842afed4c5add` | yes |
| `high_seas/wfs` | 2026-12-15 | 6,502,534 | `35225d59c797bf520daf8990a458e6e9438f1284399a103be0aaa9eefafca8dd` | yes |
<!-- lock:end -->
