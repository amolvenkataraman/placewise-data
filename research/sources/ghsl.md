---
updates: multiyear
---

# ghsl: GHSL Settlement Model grid (GHS-SMOD R2023A)

## What it is

The Global Human Settlement Layer's settlement model grid, GHS-SMOD release R2023A, produced by the
European Commission's Joint Research Centre (JRC) and published through the Copernicus Emergency
Management Service: the Degree of Urbanisation (stage I) applied to GHS-POP R2023A and
GHS-BUILT-S R2023A, multitemporal 1975-2030. placewise uses the 2020 epoch at 1 km in World
Mollweide (ESRI:54009), product version V2-0. Citation: Schiavina M., Melchiorri M., Pesaresi M.
(2023): GHS-SMOD R2023A, doi:10.2905/A0DF7A6F-49DE-46EA-9BDE-563437A6E2BA.

## Where it comes from

- Landing page: https://human-settlement.emergency.copernicus.eu/ghs_smod2023.php
- Download packbuild uses: `smod`:
  https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/GHS_SMOD_GLOBE_R2023A/GHS_SMOD_E2020_GLOBE_R2023A_54009_1000/V2-0/GHS_SMOD_E2020_GLOBE_R2023A_54009_1000_V2_0.zip
  (35,853,870 bytes, `Last-Modified: Tue, 24 Sep 2024 14:49:47 GMT` on 2026-12-15).
- The same JRC FTP folder also holds separate `..._UC_V2_0.zip` (urban centres, 14 MB) and
  `..._DUC_V2_0.zip` (dense urban clusters, 17 MB) archives and a `copyright.txt` (dated
  2026-03-05).

The landing page renders its content with JavaScript; a plain fetch returns only the title
("GHS-SMOD R2023A - GHS settlement layers, application of the Degree of Urbanisation methodology
(stage I) to GHS-POP R2023A and GHS-BUILT-S R2023A, multitemporal (1975-2030)") and no licence text.
The JRC Data Catalogue record (https://data.jrc.ec.europa.eu/dataset/a0df7a6f-49de-46ea-9bde-563437a6e2ba)
answered "Request Rejected" on 2026-12-15. The terms below are from the copyright notice JRC
publishes beside the files, which is the publisher's own statement for this dataset.

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "© European Union, 1995-2026, GHSL (JRC),
CC BY 4.0; Schiavina M., Melchiorri M., Pesaresi M. (2023): GHS-SMOD R2023A,
doi:10.2905/A0DF7A6F-49DE-46EA-9BDE-563437A6E2BA". The terms support both.

> Copyright notice
> (c) European Union, 1995-2026
> The Commission's reuse policy is implemented by the Commission Decision of 12 December 2011 on
> the reuse of Commission documents [1].
> Any copyright and/or sui generis right on the dataset is licensed under the Creative Commons
> Attribution 4.0 International (CC BY 4.0) licence [2]. Reuse is allowed provided appropriate
> credit is given and any changes are indicated.
> [1] https://eur-lex.europa.eu/eli/dec/2011/833/oj
> [2] https://creativecommons.org/licenses/by/4.0

https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/GHS_SMOD_GLOBE_R2023A/GHS_SMOD_E2020_GLOBE_R2023A_54009_1000/V2-0/copyright.txt
(retrieved 2026-12-15; the release folder's own `copyright.txt` has the same text)

The conditions are CC BY 4.0's: credit, and "any changes are indicated". placewise changes the
data substantially (see below), so the pack's attribution should say so; the registry notes
describe the changes. The year range "1995-2026" in the notice moves with the file's date; the
registry credit line matches the current notice.

## Coverage

Whole world, 1 km cells, epoch 2020 (the R2023A release covers 1975-2030 in five-year epochs).
Classes of the Degree of Urbanisation: urban centre (30), dense urban cluster (23), semi-dense
urban cluster (22), suburban (21), rural and water classes. Releases are immutable,
release-coded folders; new ones come every 2-3 years.

## Quirks and how packbuild uses it

From the registry (`sources/places.json`) and packbuild's README:

- Feeds `world-towns/towns`. Urban centres (class 30) and dense and semi-dense urban clusters (23,
  22) are traced into outlines, cut at Natural Earth's borders, simplified, unprojected and named
  from GeoNames; populations come from the zip's own urban centre and dense urban cluster extracts
  (`packbuild.towns`).
- The grid is read without GDAL (`packbuild/sources/ghsl/geotiff.py`: BigTIFF, LZW tiles).
- The US, Canada and India are dropped (their packs carry their own places). 2026.11.1 build:
  1,102,488 settlement cells, 39,220 named clusters.
- Gaps: the 2020 grid misses newer growth; one urban centre can hold several cities.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `smod/GHS_SMOD_E2020_GLOBE_R2023A_54009_1000_V2_0.zip` | 2026-12-15 | 35,853,870 | `a02f4741f4ff37143ea0b53179d834eb2caa522e7e34b39b51ddcc3011d0a251` | yes |
<!-- lock:end -->
