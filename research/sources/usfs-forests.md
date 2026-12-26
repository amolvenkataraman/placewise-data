---
updates: continuous
---

# usfs-forests: USDA Forest Service administrative forest boundaries

## What it is

Publisher: USDA Forest Service (Automated Lands Program), a US federal agency. Dataset:
"Administrative Forest Boundaries", one feature per administrative forest (the unit the Forest
Service runs, which can join several proclaimed national forests), from the Forest Service's
Enterprise Data Warehouse (EDW).

## Where it comes from

Landing page: https://data.fs.usda.gov/geodata/edw/datasets.php

Download URL packbuild uses:

| Key | URL |
|---|---|
| forests | https://data.fs.usda.gov/geodata/edw/edw_resources/shp/S_USA.AdministrativeForest.zip |

**The upstream has moved.** On 2026-12-15 the EDW datasets page no longer links
`S_USA.AdministrativeForest.zip`. Its "Administrative Forest Boundaries" entry now offers:

- shapefile: https://data.fs.usda.gov/geodata/edw/edw_resources/shp/BdyAdm_LSRS_AdministrativeForest.zip
  (93 MB, "Date of last refresh: Dec 12, 2026", Last-Modified 2026-12-14)
- geodatabase: https://data.fs.usda.gov/geodata/edw/edw_resources/fc/BdyAdm_LSRS_AdministrativeForest.gdb.zip
- metadata: https://data.fs.usda.gov/geodata/edw/edw_resources/meta/BdyAdm_LSRS_AdministrativeForest.xml
  (title "S_USA.BdyAdm_LSRS_AdministrativeForest", publication date 2026-12-12)
- map service: https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_ForestSystemBoundaries_01/MapServer

The registry's URL still answers HTTP 200 (HEAD request, 2026-12-15), but it is a frozen older
file: 45,012,944 bytes, Last-Modified 2025-07-06, and its metadata
(https://data.fs.usda.gov/geodata/edw/edw_resources/meta/S_USA.AdministrativeForest.xml) gives a
publication date of 2025-06-29. The registry's download should move to the BdyAdm_LSRS file,
after checking that its schema (field names such as FORESTORGCODE) still matches what packbuild
reads.

## Terms

Registry licence id: `LicenseRef-public-domain`. Registry credit: "USDA Forest Service (public
domain)".

The data are a work of a US federal agency:

> Copyright protection under this title is not available for any work of the United States Government

17 U.S.C. 105(a), https://www.law.cornell.edu/uscode/text/17/105 (retrieved 2026-12-15).

The FGDC metadata of both the old and the new file carries the same constraints:

> Access constraints: None

> Use constraints: The USDA Forest Service makes no warranty, expressed or implied, including the warranties of merchantability and fitness for a particular purpose, nor assumes any legal liability or responsibility for the accuracy, reliability, completeness or utility of these geospatial data, or for the improper or incorrect use of these geospatial data. These geospatial data and related maps or graphics are not legal documents and are not intended to be used as such. The data and maps may not be used to determine title, ownership, legal descriptions or boundaries, legal jurisdiction, or restrictions that may be in place on either public or private land. Natural hazards may or may not be depicted on the data and maps, and land users should exercise due caution. The data are dynamic and may change over time. The user is responsible to verify the limitations of the geospatial data and to use the data accordingly.

(`accconst` and `useconst` elements of)
https://data.fs.usda.gov/geodata/edw/edw_resources/meta/S_USA.AdministrativeForest.xml and
https://data.fs.usda.gov/geodata/edw/edw_resources/meta/BdyAdm_LSRS_AdministrativeForest.xml
(both retrieved 2026-12-15).

The datasets page itself says only:

> This dataset is intended for read-only use.

https://data.fs.usda.gov/geodata/edw/datasets.php (retrieved 2026-12-15).

Assessment: the licence id is supported. No licence is stated anywhere; the data are public
domain by statute, the access constraint is "None", and the use constraint is a no-warranty
disclaimer plus a warning that the boundaries are not legal boundaries. "Read-only use" refers
to the EDW service (no editing), not to reuse. No attribution is required; the credit is
courtesy.

## Coverage

United States (lower 48, Alaska, Puerto Rico): the National Forest System's administrative
forests. English names. Vintage: the registry file is the June 2025 extract;
the current file is refreshed continuously (last on 2026-12-12).

## Quirks and how packbuild uses it

- Shapefile in NAD83 longitude/latitude, read as WGS84 (1-2 m apart in the US), simplified by
  the build to 10 m.
- One feature per administrative forest; ids are `usfs:<FORESTORGCODE>`.
- Feeds `usa-parks/parks_state` (the layer of non-national-park public lands).
- See "Where it comes from": the registry URL points at a file the publisher no longer lists.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `forests/S_USA.AdministrativeForest.zip` | 2026-12-15 | 45,012,944 | `a13d25243fe121c8800c13cca2a9823f64aeaeb9467d63b34c4d22352bd1d4da` | yes |
<!-- lock:end -->
