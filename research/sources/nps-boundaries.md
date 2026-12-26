---
updates: continuous
---

# nps-boundaries: National Park Service administrative boundaries

## What it is

Publisher: National Park Service (NPS), Land Resources Division, US Department of the Interior.
Dataset: "Administrative Boundaries of National Park System Units - National Geospatial Data
Asset (NGDA) NPS National Parks Dataset", the authoritative boundaries of National Park System
units. The IRMA DataStore record read for this doc (reference 2321443) gives a date of issue of
2026-10-09.

## Where it comes from

Landing page: https://irma.nps.gov/DataStore/Reference/Profile/2321443 (the IRMA DataStore
record; it publishes the boundaries as a File Geodatabase).

Download URL packbuild uses:

| Key | URL |
|---|---|
| boundary | https://services1.arcgis.com/fBc8EJBxQRMcHlei/arcgis/rest/services/NPS_Land_Resources_Division_Boundary_and_Tract_Data_Service/FeatureServer/2 |

Layer 2 of the "NPS Land Resources Division Tract and Boundary Service" is `nps_boundary`. The
service's copyright text is "National Park Service Land Resources Division", and its description
calls it "the authoritative tract and boundary data for the National Park Service" (service JSON,
retrieved 2026-12-15).

## Terms

Registry licence id: `LicenseRef-public-domain`. Registry credit: "National Park Service, Land
Resources Division (public domain)".

The data are a work of a US federal agency:

> Copyright protection under this title is not available for any work of the United States Government

17 U.S.C. 105(a), https://www.law.cornell.edu/uscode/text/17/105 (retrieved 2026-12-15).

The IRMA record states the licence directly:

> License
> Public Domain

https://irma.nps.gov/DataStore/Reference/Profile/2321443. The live page answered HTTP 502 (Bad
Gateway) on 2026-12-15, so this is read from the Internet Archive copy of 2026-11-30:
http://web.archive.org/web/20261130093913/https://irma.nps.gov/DataStore/Reference/Profile/2321443
(retrieved 2026-12-15). The archived record shows no other access or use constraint.

The ArcGIS Online item behind the feature service (item a2848257cf5541338bab9b656440bd0c) has a
"licence info" field that is a disclaimer, not a licence:

> Property ownership data is compiled from deeds, plats, surveys, and other source data. These are not engineering quality drawings and should be used for administrative purposes only. The National Park Service shall not be held liable for improper or incorrect use of the data described and/or contained herein. These data and related graphics are not legal documents and are not intended to be used as such. [...] It is strongly recommended that these data are directly acquired from an NPS server and not indirectly through other sources which may have changed the data in some way.

https://www.arcgis.com/sharing/rest/content/items/a2848257cf5541338bab9b656440bd0c?f=json
(retrieved 2026-12-15).

Assessment: the licence id is supported by the IRMA record and by 17 U.S.C. 105. The registry
notes also say data.gov labels the dataset with the US public domain mark; I could not confirm
that, as the catalog.data.gov search did not return the record on 2026-12-15. The disclaimer
imposes no condition; its "should be used for administrative purposes only" and "directly
acquired from an NPS server" are recommendations. The credit is courtesy, not a requirement.

## Coverage

United States and territories: one polygon (often multipart) per National Park System unit
(national parks, monuments, historic sites, recreation areas, seashores, parkways and so on).
English names. Current boundaries as maintained by the Land Resources Division.

## Quirks and how packbuild uses it

- Read from the Land Resources Division's ArcGIS feature service (layer `nps_boundary`), which
  holds the same administrative boundaries IRMA publishes as a File Geodatabase. placewise
  cannot read a geodatabase without GDAL.
- Queried in Web Mercator, generalised by the service to 10 m (`maxAllowableOffset`).
- Ids are `nps:<UNIT_CODE>` (for example `nps:YOSE`).
- Feeds `usa-parks/parks_national`, `usa-parks/parks_regional` and
  `usa-parks-local/parks_local`.
- The service is live and changes over time (the layer reports a last data edit in mid-October 2026), so the
  archived copy, not the URL, fixes what a pack was built from.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `boundary/nps_boundary` | 2026-12-15 | 7,741,851 | `e56a86be8063109ea07ebd1c2206c79d5c899b4d4f46363c471a050a0ebe83d6` | yes |
<!-- lock:end -->
