---
updates: annual
---

# istat-confini: Confini delle unità amministrative 2026, Istat

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Istat, Italy's statistical office. The borders of the 7,896 comuni on 1 January 2026, in Istat's
detailed edition, each with its province and region.

## Where it comes from

- Istat's page: https://www.istat.it/it/archivio/222527
- The file, straight from the publisher (EPSG:32632, `Com01012026/Com01012026_WGS84.shp` in it):
  https://www.istat.it/storage/cartografia/confini_amministrativi/non_generalizzati/2026/Limiti01012026.zip

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). Istat's legal notes,
https://www.istat.it/note-legali/ (read 2026-12-25):

> Salvo diversa indicazione, tutti i contenuti pubblicati su questo sito sono soggetti alla licenza Creative Commons –
> Attribuzione – versione 4.0.

## Upstream

Istat, from the comuni and the land registry. Checked: 7,896 comuni and 110 units of the
second level; the Sardinian units have the codes 112 to 119 of the reform of 2026; and at 99.4% of 39,903 places it names the same comune as geoBoundaries' file of 2023 (7,901 comuni).

## Coverage

All of Italy. San Marino and Vatican City are not in it.

## Quirks and how packbuild uses it

- `ita-municipal` shows the comuni as towns; `ita-states` joins them into the 110 units of the second level.
- Istat has a generalised edition too (`Limiti01012026_g.zip`), with 767,761 vertices against 6,968,904: a typical comune's
  border is up to 324 m off in it. At 399,997 Italian places it names the right comune for 94.8%, the detailed one for
  95.1%; within 100 m of a border, 81.0% and 86.1%. The first trial packs read a copy of it on GitHub
  (guglielmo/geojson-italy, commit ba3347d), which has the same outline for every comune, vertex for vertex.
- South Tyrol's names come as "Merano/Meran"; packbuild splits them into Italian and German.
- One comune is called None (code 001168).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `comuni/Limiti01012026.zip` | 2026-12-25 | 98,536,297 | `a9075f8d839dcb2b409099703da7bdd37cc214f8967fa7372b32305875ad046f` | no |
<!-- lock:end -->
