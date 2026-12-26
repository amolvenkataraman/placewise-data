---
updates: multiyear
---

# ghsl-pop: GHSL population grid (GHS-POP R2023A)

## What it is

The Global Human Settlement Layer's population grid, GHS-POP release R2023A, produced by the
European Commission's Joint Research Centre (JRC): residential population per cell, from CIESIN's
GPWv4.11 census and administrative-unit counts (integrating the UN World Population Prospects 2022
country totals) disaggregated to cells by the GHSL built-up volume of the same epoch. Multitemporal,
1975-2030 in five-year epochs (2025 and 2030 are projections). placewise uses the 2020 epoch at
1 km in World Mollweide (ESRI:54009), product version V1-0, the same epoch and projection as the
`ghsl` settlement grid, whose classes are computed from this grid. Citation: Schiavina M., Freire
S., MacManus K. (2023): GHS-POP R2023A - GHS population grid multitemporal (1975-2030),
doi:10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE (DataCite record, retrieved 2026-12-15).

## Where it comes from

- Landing page: https://human-settlement.emergency.copernicus.eu/ghs_pop2023.php
- Download packbuild uses: `pop`:
  https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/GHS_POP_GLOBE_R2023A/GHS_POP_E2020_GLOBE_R2023A_54009_1000/V1-0/GHS_POP_E2020_GLOBE_R2023A_54009_1000_V1_0.zip
  (322,293,568 bytes, `Last-Modified: Tue, 24 Sep 2024 12:26:08 GMT` on 2026-12-15).
- The zip holds the GeoTIFF (261 MB, BigTIFF, LZW tiles, float64), its overviews (`.tif.ovr`),
  `GHSL_Data_Package_2023.pdf` and `GHS_POP_GLOBE_R2023A_input_metadata.xlsx` (the census inputs
  per country).
- The release folder also offers the same epoch at 100 m (54009) and at 3 and 30 arcseconds
  (EPSG:4326, resampled); the 1 km Mollweide grid is the native equal-area product, 30% smaller
  than the 30-arcsecond one.

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "© European Union, 1995-2026, GHSL (JRC),
CC BY 4.0; Schiavina M., Freire S., MacManus K. (2023): GHS-POP R2023A,
doi:10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE". The terms support both.

> Copyright notice
> (c) European Union, 1995-2026
> The Commission's reuse policy is implemented by the Commission Decision of 12 December 2011 on
> the reuse of Commission documents [1]. Any copyright and/or sui generis right on the dataset
> is licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0) licence [2].
> Reuse is allowed provided appropriate credit is given and any changes are indicated.
> [1] https://eur-lex.europa.eu/eli/dec/2011/833/oj
> [2] https://creativecommons.org/licenses/by/4.0

https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/GHS_POP_GLOBE_R2023A/GHS_POP_E2020_GLOBE_R2023A_54009_1000/V1-0/copyright.txt
(dated 2026-03-05, retrieved 2026-12-15; the text is the same as the `ghsl` settlement grid's)

The conditions are CC BY 4.0's ([analysis](../licences/CC-BY-4.0.md)): credit, and "any changes
are indicated". No grid values are redistributed: placewise publishes only per-country shares
computed with the grid as a weight, and each report credits the source and states the change
(see below).

## Coverage

Whole world except Antarctica, 1 km cells (36,082 x 18,000). Cells over the sea and outside the
projection's ellipse hold the no-data value -200; the 138,081,116 cells with data are the grid's
land, 30,365,402 of them populated. The 2020 epoch totals 7,840,952,947 people. Releases are
immutable, release-coded folders; new ones come every 2-3 years.

## Quirks and how packbuild uses it

- Not in any pack. `packbuild coverage` (placewise#23, `python -m packbuild.coverage`) sums the
  grid into square blocks (2 km by default), places each block at its centre, and weights the
  coverage shares with the blocks' population and land area; the computed reports in
  `coverage/computed/` hold only per-country shares and totals.
- The land mask is GHSL's, not Natural Earth's: a populated coastal cell whose centre falls
  outside Natural Earth's 1:10m coast is still counted, under the country the engine reports
  within 12 nautical miles.
- Countries smaller than a block may hold no block's centre and then go unmeasured (Vatican City
  at 2 km; Monaco holds a few); their people count towards the neighbour whose ground holds the
  centre.
- Population is residential (night-time), disaggregated from census units: precise for country
  totals, approximate inside large census units.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `pop/GHS_POP_E2020_GLOBE_R2023A_54009_1000_V1_0.zip` | 2026-12-15 | 322,293,568 | `846c03076da12d9d998e6b9946a0774ca134ea76b0731d11483058a7f9185bbf` | yes |
<!-- lock:end -->
