# nlsc-taiwan-boundaries: Taiwan county, township and village boundaries, NLSC (MOI)

## What it is

Publisher: 內政部國土測繪中心 (National Land Surveying and Mapping Center, NLSC, Ministry of the
Interior). Three datasets on Taiwan's open data platform:

| data.gov.tw | Title | Edition | Level |
|---|---|---|---|
| [7442](https://data.gov.tw/dataset/7442) | 直轄市、縣市界線(TWD97經緯度) | 1140318 (2025-03-18) | 22 special municipalities, counties and cities |
| [7441](https://data.gov.tw/dataset/7441) | 鄉鎮市區界線(TWD97經緯度) | 1140318 (2025-03-18) | 368 townships, towns, county-administered cities and districts |
| [7438](https://data.gov.tw/dataset/7438) | 村里界圖(TWD97經緯度) | yearly; modified 2026-11-30 | about 7,700 villages (村) and urban villages (里) |

## Where it comes from

The data.gov.tw API (`https://data.gov.tw/api/v2/rest/dataset/<id>`, read 2026-12-15) gives
publisher OID 2.16.886.101.20003.20001.20053, contact at nlsc.gov.tw, `license: 1`, `cost: free`,
and these distributions on TGOS:

- https://www.tgos.tw/tgos/VirtualDir/Product/1cd4f4c9-6b01-4cf9-bf6c-23a73aa17d24/直轄市、縣(市)界線1140318.zip (SHP; a GML file also exists)
- https://www.tgos.tw/tgos/VirtualDir/Product/3fe61d4a-ca23-4f45-8aca-4a536f40f290/鄉(鎮、市、區)界線1140318.zip
- https://www.tgos.tw/tgos/VirtualDir/Product/a04697c8-64db-450a-a105-3eb471c45abd/村里界_TWD97經緯度.zip

**Not archived yet.** www.tgos.tw answered every scripted request with HTTP 403 on 2026-12-15:
the three files, a ranged GET and its home page. NLSC's own open data site
(whgis-nlsc.moi.gov.tw) did not accept a connection. After one attempt per URL, nothing more was
tried.

Later that day packbuild's headless browser (`packbuild.browser`, recipe `tgos`) opened each
data.gov.tw dataset page (served normally) and followed its SHP link, as a person would. TGOS
answered that request with HTTP 403 too ("403 Forbidden", from a Google front end), and its home
page also answers 403 in the browser. So TGOS refuses the build machine's network, not scripts,
and no browser recipe can help from here. From a network TGOS serves, a maintainer can run
`uv run --group browser python -m packbuild.sources fetch nlsc-taiwan-boundaries` (the lockfile
entries name the recipe and the dataset page), or download the three zips by hand and run
`uv run python -m packbuild.sources add nlsc-taiwan-boundaries <county|town|village> <file>`;
then `lock`.

## Terms

Registry licence id: `OGDL-Taiwan-1.0` (`licence: 1` on data.gov.tw is 政府資料開放授權條款－第1版).
The analysis is `licences/OGDL-Taiwan-1.0.md`. The registry credit fills in its Exhibit
(attribution statement) with the agency, the years and the release names from data.gov.tw, in
Chinese and English, plus the licence statement and URL.

## Coverage

The areas the ROC administers: Taiwan, Penghu, Kinmen and Lienchiang (Matsu) counties, and the
outlying islands each county administers. The township file includes the Kinmen and Matsu
townships, which the Shenzhen-side and Fujian-side checks of placewise#24 need. It does not include
the Pratas (Dongsha) or Taiping (Itu Aba) islands as separate units, beyond whatever the files draw
for 高雄市旗津區 (check when built). Names are Traditional Chinese only (`COUNTYNAME`, `TOWNNAME`,
`VILLNAME`), with the MOI codes `COUNTYCODE`, `TOWNCODE` and `VILLCODE`.

## Quirks and how packbuild uses it

- Not built yet (placewise#24 `twn`).
- TWD97 geographic (EPSG:3824). It is GRS80 / ITRF94 based and equal to WGS84 within about a metre.
- English names: MOI publishes romanised township names in a separate list (not part of these
  files). See #14.
- The edition date is in the file names (1140318 = ROC year 114, 2025-03-18), so a new edition gets
  a new URL and the registry needs updating then.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `county/直轄市、縣(市)界線1140318.zip` | - | - | - | no |
| `town/鄉(鎮、市、區)界線1140318.zip` | - | - | - | no |
| `village/村里界_TWD97經緯度.zip` | - | - | - | no |
<!-- lock:end -->
