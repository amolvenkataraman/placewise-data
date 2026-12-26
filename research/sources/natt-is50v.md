---
updates: unknown
---

# natt-is50v: IS 50V Mörk (boundaries), Náttúrufræðistofnun

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Náttúrufræðistofnun, the Natural Science Institute of Iceland, which keeps the national map since it took in the
National Land Survey. The borders of the 61 municipalities in the 1:50,000 database IS 50V, release of 18 December 2026.

## Where it comes from

- Metadata: https://gatt.natt.is/geonetwork/srv/eng/catalog.search#/metadata/A1919501-BA1F-4AEE-ABB8-00A3217258AA
- The file, straight from the publisher's service (GeoJSON, EPSG:3057), layer `IS_50V:mork_sveitarf_svaedi`:
  https://gis.natt.is/geoserver/wfs. The registry has the address.
- The service writes the time into every answer, so the locked file can't be downloaded again and must be kept.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). The dataset's metadata (read 2026-12-25) gives "no limitations to public
access" and "Attribution 4.0 International (CC BY 4.0)". The institute's page, https://www.natt.is/en/resources/open-data:

> The open data of the Natural Science Institute of Iceland is published under the CC BY 4.0 – Attribution 4.0 International
> Deed in accordance with Icelandic law on the reuse of public sector information no. 45/2018.

It asks for the author, the dataset's name and the licence; the registry's credit follows its example.

## Upstream

The institute itself (`gagnaeigandi`: NÁTT). EuroGeographics' EuroBoundaryMap is made from this file, not the other way round, by
that dataset's own metadata.

## Coverage

All of Iceland, to the coast.

## Quirks and how packbuild uses it

- `isl-municipal` shows the municipalities as towns; `isl-states` joins them into the eight regions, by the first digit of their
  number. Reykjavík (0) is in the Capital Region.
- Of 21,391 places 87.8% name the town that answers, against 63.9% with data 2026.12.1.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `sveitarfelog/mork_sveitarf_svaedi` | 2026-12-25 | 9,829,552 | `e858cefc2a5bf065fa14ae3d1893f4dc06ffd9b975e6e1df1b50fcf8462e0258` | no |
<!-- lock:end -->
