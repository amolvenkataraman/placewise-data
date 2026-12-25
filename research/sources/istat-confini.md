# istat-confini: Confini delle unità amministrative 2026, Istat

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Istat, Italy's statistical office. The borders of the 7,896 comuni on 1 January 2026, in the edition Istat
itself generalises for statistics, each with its province and region.

## Where it comes from

- Istat's page: https://www.istat.it/it/archivio/222527 (not opened: www.istat.it reset the connection, tried once)
- The file read is a copy on GitHub, guglielmo/geojson-italy at commit
  `ba3347df3a53352891109f8198c597a0273684c0` (2026-08-17), `geojson/limits_IT_municipalities.geojson`. Its README says
  "GeoJSON — unsimplified", made from "the generalised boundary editions" of Istat, 1 January 2026.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). **To open once by the maintainer:** https://www.istat.it/note-legali/. Its words were
read second hand only (2026-12-25):

> salvo diversa indicazione, tutti i contenuti ... sono soggetti alla licenza Creative Commons - Attribuzione - versione 4.0

The copy's README (read at that commit):

> The administrative limits are copyrighted by ISTAT and released under CC-BY (4.0)

## Upstream

Istat, from the comuni and the land registry. That the copy is Istat's data was checked: 7,896 comuni and 110 units of the
second level; the Sardinian units have the codes 112 to 119 of the reform of 2026; every cadastral code is there once;
and at 99.4% of 39,903 places it names the same comune as geoBoundaries' file of 2023 (7,901 comuni).

## Coverage

All of Italy. San Marino and Vatican City are not in it.

## Quirks and how packbuild uses it

- `ita-municipal` shows the comuni as towns; `ita-states` joins them into the 110 units of the second level.
- Generalised: borders lie about 26 m (median) from geoBoundaries' of 2023.
- South Tyrol's names come as "Merano/Meran"; packbuild splits them into Italian and German.
- One comune is called None (cadastral code F931).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `comuni/limits_IT_municipalities.geojson` | 2026-12-25 | 35,850,728 | `b06bfb6f55ec268309df7761d611db77b097dc141804c1a9ae26e87a48ab7363` | yes |
<!-- lock:end -->
