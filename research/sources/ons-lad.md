---
updates: annual
---

# ons-lad: Local Authority Districts (December 2025) Boundaries UK BGC, ONS

## What it is

Publisher: Office for National Statistics, Open Geography Portal. The 361 local authority districts
of the United Kingdom (England's districts and unitary authorities, Welsh principal areas, Scottish
council areas, Northern Ireland's districts) as at December 2025. BGC means generalised to 20 m and
clipped to the coastline (mean high water). Codes are GSS codes (`LAD25CD`), with English and Welsh
names.

## Where it comes from

Portal: https://geoportal.statistics.gov.uk/. Feature service:
https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/Local_Authority_Districts_DEC_2025_Boundaries_UK_BGC/FeatureServer
(item `54b2a8f849f743aea669488cab415c8f`, layer `LAD_DEC_2025_UK_BGC`). The registry uses the hub's
GeoJSON export,
https://open-geography-portalx-ons.hub.arcgis.com/api/download/v1/items/54b2a8f849f743aea669488cab415c8f/geojson?layers=0.
It redirects to a cached file (14,334,506 bytes on 2026-12-15) and is archived as `lad/geojson`.

## Terms

Registry licence id: `OGL-UK-3.0`. ONS's geography licences page:

> Digital boundary products and reference maps are supplied under the Open Government Licence.
> You must use the following copyright statements when you reproduce or use this material:
> Source: Office for National Statistics licensed under the Open Government Licence v.3.0
> Contains OS data © Crown copyright and database right [year]

https://www.ons.gov.uk/methodology/geography/licences (retrieved 2026-12-15). The credit uses 2025,
the boundaries' year.

## Coverage

United Kingdom (not the Crown Dependencies: Jersey, Guernsey and the Isle of Man are not UK local
authorities). LADs are the admin 2. Counties and unitary authorities (a coarser alternative) and
wards (finer) are on the same portal, under the same licence.

## Quirks and how packbuild uses it

- Not built yet (placewise#25).
- The hub export is regenerated when ONS edits the item. The lockfile pins the bytes. The
  file name is the URL path's last part (`geojson`).
- WGS84 GeoJSON, with `BNG_E`/`BNG_N` label points and `LAT`/`LONG` attributes.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `lad/geojson` | 2026-12-15 | 14,334,506 | `4811161f167f541609ae9917995424270087a74b13b66dbecd5b33f9e76b4cfa` | yes |
<!-- lock:end -->
