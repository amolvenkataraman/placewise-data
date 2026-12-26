---
updates: irregular
---

# gdw: Global Dam Watch (GDW) database v1.0

## What it is

The Global Dam Watch database of river barriers and reservoirs, version 1.0 (Technical
Documentation version 1.0, July 2024), prepared by Bernhard Lehner on behalf of the Global Dam
Watch initiative. It merges GOODD, GRanD and FHReD with the Global River Obstruction Database and
JRC Global Surface Water reservoirs: 41,145 barriers and 35,295 reservoir polygons. Citation:
Lehner, B. et al. (2024): The Global Dam Watch database of river barrier and reservoir information
for large-scale applications. Scientific Data 11: 1069. Data: figshare,
doi:10.6084/m9.figshare.25988293 (v1, published 2024-07-25).

## Where it comes from

- Landing page: https://www.globaldamwatch.org (database page https://www.globaldamwatch.org/database)
- Data record: https://figshare.com/articles/dataset/Global_Dam_Watch_database_version_1_0/25988293
- Download packbuild uses: `reservoirs`: https://ndownloader.figshare.com/files/47913754, which is
  `GDW_v1_0_shp.zip` (69,745,749 bytes, MD5 `5064cf2315ef6159d9133b03596e761a` per the figshare
  API). The record also holds `GDW_v1_0_gdb.zip` (file 47913742) and `GDW_TechDoc_v1_0.pdf`
  (file 47913739).

The figshare HTML page answered HTTP 403 to automated fetches on 2026-12-15; the record was read
through the figshare API (https://api.figshare.com/v2/articles/25988293) and DataCite, and the
technical documentation PDF was fetched from figshare file 47913739.

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "This product incorporates data from the
GDW database © Global Dam Watch (2024). Lehner, B., Beames, P., [...] (2024): The Global Dam Watch
database [...]. Scientific Data 11: 1069. Data at doi:10.6084/m9.figshare.25988293, CC BY 4.0".
The terms support both; section 4.5's required statement opens the credit line, as it should.

> 4.1 License agreement
> The Global Dam Watch (GDW) database is licensed under a Creative Commons Attribution 4.0
> International License. By downloading and using the data the user agrees to the terms and
> conditions of this license. A copy of the license is available at
> http://creativecommons.org/licenses/by/4.0/. Notwithstanding this free license, we ask users to
> refrain from redistributing the data in whole in its original format on other websites without
> the explicit written permission from the authors.

> 4.5 Copyright and required attribution
> The following copyright statement should be displayed with, attached to, or embodied (in a
> reasonable manner) in the documentation or metadata of products that are utilizing parts or all
> of the GDW database:
> This product incorporates data from the GDW database © Global Dam Watch (2024).

GDW Technical Documentation v1.0, sections 4.1 and 4.5, `GDW_TechDoc_v1_0.pdf`,
https://ndownloader.figshare.com/files/47913739 (retrieved 2026-12-15)

> We kindly ask users to cite the Global Dam Watch (GDW) database in any published material
> produced using the data. If possible, online links to the GDW website should be provided
> (https://www.globaldamwatch.org).

GDW Technical Documentation v1.0, section 4.4 (retrieved 2026-12-15). The citation printed there
still reads "[please insert journal volume and DOI once released]"; the registry fills in
Scientific Data 11: 1069.

> The GDW database will be updated periodically and is distributed under a free CC BY license.

https://www.globaldamwatch.org/database (retrieved 2026-12-15)

The DOI's DataCite metadata (https://api.datacite.org/dois/10.6084/m9.figshare.25988293, retrieved
2026-12-15) gives `rightsList`: "Creative Commons Attribution 4.0 International",
`rightsIdentifier` `cc-by-4.0`.

Points to note:

- The figshare API returned `"license": {"value": null, "name": null, "url": null}` for this record
  on 2026-12-15, so the record's licence field could not be confirmed directly; DataCite (which
  figshare populates), the technical documentation shipped in the zip and the GDW site all say
  CC BY 4.0.
- As with HydroLAKES, the "refrain from redistributing [...] in its original format" sentence is a
  request beside the licence, not a condition of it. placewise ships only a filtered, simplified
  derivative in its own format.
- Section 4.5's statement is phrased "should be displayed", which placewise treats as required
  attribution text.

## Coverage

Global. 41,145 river barriers (points) and 35,295 reservoir polygons with dam and reservoir
attributes (names, year, use, capacity), co-registered to HydroSHEDS. The GDW site says each GDW
reservoir is part of HydroLAKES version 1.1 (placewise uses HydroLAKES 1.0). Vintage: 2024.

## Quirks and how packbuild uses it

From the registry (`sources/water.json`):

- Feeds `world-water/reservoirs`. Only the reservoir polygons are read.
- Kept: reservoirs of 10 km² or more (the lakes' threshold) with a name, built as reservoirs
  (natural lakes behind a lake-control dam, such as Lake Tahoe, stay lakes), outlines simplified
  to 30 m, and only those no named lake of the lakes layer already covers (Lake Mead, Hirakud and
  most large reservoirs are named HydroLAKES outlines; GDW adds the rest, such as the Tehri
  reservoir).
- Names are the reservoir's own (`RES_NAME`), else the dam's (`DAM_NAME`) less its "Dam", with
  "Reservoir" added where the name does not say it is water (Tehri -> Tehri Reservoir).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `reservoirs/47913754` | 2026-12-15 | 69,745,749 | `2fe0b367ed3fcfb299160cd9652b16a8a19338951026ee2ac91edfebf1f3b7ae` | yes |
<!-- lock:end -->
