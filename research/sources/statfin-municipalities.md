---
updates: annual
---

# statfin-municipalities: municipality-based statistical units 2026, Statistics Finland

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Statistics Finland (Tilastokeskus). The borders of the 308 kunta (municipalities) and 19 maakunta (regions) of
1 January 2026, for maps of 1:1,000,000.

## Where it comes from

- Statistics Finland's own service (GeoJSON, EPSG:3067), layers `kunta1000k_2026` and `maakunta1000k_2026` of
  https://geo.stat.fi/geoserver/tilastointialueet/wfs. The registry has the addresses.
- The service writes the time into every answer, so the locked files can't be downloaded again and must be kept.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). Statistics Finland's terms of use,
https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use (read 2026-12-25):

> Statistics Finland's open data materials and public content of the web service are covered by the Creative Commons
> Attribution 4.0 International licence. According to the licence, you can copy, edit and share these data either in original or
> edited format. You can also combine the data with other data and use the data for commercial purposes as well.

They ask for the source, and show how to name data of the interface service; the registry's credit follows that form.

## Upstream

Statistics Finland itself. Its pages read here don't say which survey the lines were first drawn from.

## Coverage

All of Finland. Åland's 16 kunta are left out: Åland has a country code of its own (AX), as in the world pack.

## Quirks and how packbuild uses it

- Drawn for maps of 1:1,000,000: a border can be a few hundred metres off.
- `fin-municipal` shows the kunta as towns, in Finnish and Swedish; `fin-states` joins them into 18 regions, each kunta going to
  the region that holds it.
- Of 30,000 places 93.7% name the town that answers, against 79.3% with data 2026.12.1.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `kunta/kunta1000k_2026` | 2026-12-25 | 2,854,337 | `c2b2044bef3560771646218c28820601bdb42f46dbf8f07570c3e533eb7abe79` | no |
| `maakunta/maakunta1000k_2026` | 2026-12-25 | 2,386,499 | `c36e8fa80e5e9a5751d03cdcec481957093f5425e558d58247cee5cdcce2358c` | no |
<!-- lock:end -->
