---
updates: annual
---

# statistik-austria-gemeinden: Gliederung Österreichs in Gemeinden 2026, Statistik Austria

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Statistik Austria. The borders of Austria's 2,092 Gemeinden on 1 January 2026; Vienna is in the file as its 23
districts.

## Where it comes from

- Publisher's page: https://data.statistik.gv.at/web/meta.jsp?dataset=OGDEXT_GEM_1 (opened 2026-12-25)
- The file, straight from the publisher's service (EPSG:31287, a zipped shapefile):
  https://www.statistik.gv.at/gs-open/GEODATA/ows?service=WFS&version=1.0.0&request=GetFeature&typeName=GEODATA:STATISTIK_AUSTRIA_GEM_20260101&outputFormat=SHAPE-ZIP&format_options=CHARSET:UTF-8
- The service writes the time into every zip it sends. Two downloads had the same `.shp` and `.dbf` and different
  checksums, so the lock's checksum can only be met by the archived copy.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). The publisher's page (read 2026-12-25):

> Lizenz Creative Commons Namensnennung 4.0 International

Credit it asks for: "Datenquelle: Statistik Austria - data.statistik.gv.at".

## Upstream

Statistik Austria.

## Coverage

All of Austria.

## Quirks and how packbuild uses it

- `aut-municipal` shows the Gemeinden as towns; `aut-states` joins them into Länder by the first digit of their number.
- Vienna's 23 districts are joined into the city, under its own number, 90001.
- The mergers since 2021 are in it, under new numbers: Matrei am Brenner (70370) and Fürstenfeld with Söchau (62280).
- It takes the place of a copy of 2021 on GitHub that kept 5% of the vertices: of 199,994 places 96.5% name the Gemeinde
  that answers, 94.3% with the copy.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `gemeinden/STATISTIK_AUSTRIA_GEM_20260101.zip` | 2026-12-25 | 26,646,200 | `e9f7742d0b09f71cc7075a98847197458819c24fdb84393509436ddf1c229151` | no |
<!-- lock:end -->
