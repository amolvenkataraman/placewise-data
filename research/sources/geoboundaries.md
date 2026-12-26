---
updates: irregular
---

# geoboundaries: geoBoundaries gbOpen (William & Mary geoLab)

## What it is

geoBoundaries (William & Mary geoLab; Runfola et al. 2020, PLoS ONE 15(4): e0231866) collects
administrative boundaries for every country, one file per country and level. Each file keeps the
licence of its upstream. gbOpen is the release meant for any use, as opposed to gbHumanitarian and
gbAuthoritative. Build of 2 November 2026 (API `buildDate`).

## Where it comes from

Landing page: https://www.geoboundaries.org. The API answer
`https://www.geoboundaries.org/api/current/gbOpen/ALL/ALL/` lists all 719 boundaries (ADM0 233, ADM1
198, ADM2 180, ADM3 82, ADM4 22, ADM5 4). For each it gives the licence, the source, the year and
the download URLs, which point into a content-addressed snapshot
(`https://www.geoboundaries.org/data/snapshots/<hash>/gbOpen/<ISO>/<ADM>/geoBoundaries-<ISO>-<ADM>-all.zip`).

| Key | What |
|---|---|
| `metadata` | the gbOpen ALL/ALL API answer (licence and source of every boundary) |
| `gha_adm2` | Ghana ADM2, 260 units (Ghana Statistical Service via USAID), CC BY 4.0 |
| `nzl_adm2` | New Zealand ADM2, 88 units (Stats NZ), CC BY 4.0 |
| `gnq_adm2` | Equatorial Guinea ADM2 (WRI Congo Basin Forest Atlas), CC BY 4.0 |
| `tuv_adm2` | Tuvalu ADM2 (Pacific Data Hub), CC BY 4.0 |
| `lva_adm2` | Latvia ADM2, 589 pagasti and towns of 2021 (State Land Service, VZD), CC BY 4.0 |
| `lva_adm1` | Latvia ADM1, 43 municipalities of 2021 (Geoportal of Latvia), CC BY 4.0 |

Latvia's two files (2026-12-25; the maintainer has not approved them) are read from geoBoundaries' GitHub repository at
commit `8ce2700661a28ee944350e2b329bbabb58d2ff83`. VZD publishes its address register,
these borders included, under CC BY 4.0 (https://data.gov.lv/dati/lv/dataset/varis-atvertie-dati, read 2026-12-25). Compared
with its file of that day, 562 of 587 names have the same borders; 25 changed since 2021.

## Terms

Registry licence id: `CC-BY-4.0`. geoBoundaries states one licence per boundary (`boundaryLicense`,
with `licenseSource` linking the upstream's terms). Of the 180 ADM2 boundaries, licences include
ODbL (OpenStreetMap-derived), CC BY-SA 2.0 and 3.0, CC BY 4.0, CC BY 3.0 IGO, "Public Domain",
CC0, PDDL, Etalab 2.0, OGL v3.0, dl-de/by-2.0, KOGL Type 1, Singapore ODL, swisstopo, "Other -
Direct Permission" and "Other - Humanitarian" (API metadata, retrieved 2026-12-15).

This registry entry lists only ADM2 files whose stated licence is CC BY 4.0, whose upstream is a
national agency or an IGO, and that are the best licensable admin 2 for their country
(`research/admin2-sources.md`). The four above meet those conditions. Not used, with the reason:

- **CHN ADM2** (2,391 units, "PDDL v1.0", source "National Administration of Surveying, Mapping and
  Geoinformation of China, Revolutionary GIS"): the licence source is a 2014 WordPress post
  (revolutionarygis.wordpress.com/2014/01/18/...). It declares PDDL over files whose only stated
  origin is "国家基础地理信息系统1_400万数据" (NGCC 1:4M national data; post of 2017-04-11 linking
  github.com/justinelliotmeyers/-1_400-). A third party cannot dedicate NGCC's data to the public
  domain, so this is not a credible grant.
- "Public Domain" or CC0 claims whose source is "Wikipedia" or "Wikimedia Commons" (e.g. PAK, ISR,
  JOR, GEO, DZA, SUR, BLZ): blank SVG maps traced into polygons. The PD claim covers the drawing,
  not a verified upstream. Not used.
- KOR ADM2 (CC BY 3.0, "geoBoundaries, citypopulation.de"): citypopulation.de's terms of use are not
  an open licence for its maps. Not used.
- JPN, TWN, RUS and other OpenStreetMap-derived ADM2 (ODbL, CC BY-SA 2.0): share-alike, so `-sa`
  packs only.
- CC BY 3.0 IGO and public-domain files that are the best source for their country are registered
  under their own licence ids, since one registry source has one licence: `geoboundaries-igo` (EGY,
  UZB, CPV) and `geoboundaries-pd` (BEN, PRI, GUM, MNP), archived 2026-12-16. El Salvador's
  "public domain" ADM2 is traced from a Wikimedia Commons PNG, so it is not registered. China's ADM2
  is archived as `geoboundaries-chn` for measurement only (publish-blocked).

## Coverage

See `research/admin2-sources.md`. geoBoundaries is the best licensable admin 2 for 12 countries
(2.5% of world population). For most others, COD-AB or a national portal is better.

## Quirks and how packbuild uses it

- `lva-municipal` and `lva-states` read Latvia; the rest is not built yet (placewise#25).
- Snapshot URLs change with each build. The lockfile pins the bytes, and the metadata answer records
  which snapshot the URLs pointed to.
- `-all.zip` holds GeoJSON, TopoJSON, Shapefile, a simplified GeoJSON, the metadata and the citation
  text. Names are usually in English or the Latin-script local name (`shapeName`), with an ISO code
  per unit (`shapeISO`) where one exists.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `gha_adm2/geoBoundaries-GHA-ADM2-all.zip` | 2026-12-15 | 23,686,439 | `97e4473daebb98eca1f08876c063c27fe843838fc7204bb2ce3c64ad3779c1f3` | yes |
| `gnq_adm2/geoBoundaries-GNQ-ADM2-all.zip` | 2026-12-15 | 607,367 | `b7918bca293c796e7479b83819d45340953be445897a8cc65518a08da985cf29` | yes |
| `lva_adm1/geoBoundaries-LVA-ADM1.geojson` | 2026-12-25 | 11,543,719 | `2966ba92efbac546c8a4135a02c8b471b4de5a3fd24310cf41c18e8fecf3c9c1` | no |
| `lva_adm2/geoBoundaries-LVA-ADM2.geojson` | 2026-12-25 | 35,169,981 | `1233852cf0893311357e7fae5da3092aec10e68f60f575f969d9e62b562dc825` | no |
| `metadata/ALL` | 2026-12-15 | 1,572,432 | `adf31baa79c62f575097cf5d42c5b66e3aea9de1af1fd3e71f3080efb2c7ce5b` | yes |
| `nzl_adm2/geoBoundaries-NZL-ADM2-all.zip` | 2026-12-15 | 37,419,795 | `d7b03a4202c5941095947fb2775be09d24a6246a9e805c17bd2f010d6b9b25fd` | yes |
| `tuv_adm2/geoBoundaries-TUV-ADM2-all.zip` | 2026-12-15 | 127,606 | `9733eed3fe90911bbc5d3c6b6fd2c36223b16606519ceb8c8c95ce5ea29f8efc` | yes |
<!-- lock:end -->
