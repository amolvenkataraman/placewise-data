---
updates: annual
---

# mlit-ksj-n03: National Land Numerical Information, Administrative Areas (N03), MLIT Japan

## What it is

Publisher: Ministry of Land, Infrastructure, Transport and Tourism (国土交通省), 国土数値情報
(National Land Numerical Information) dataset N03 行政区域 (administrative areas), 2026 edition,
reference date 2026-01-01. It has prefectures (都道府県) and municipalities (市区町村; the wards of
designated cities and Tokyo's special wards are separate units), with the national local-government
code (全国地方公共団体コード). The page says it was built from GSI's Digital Map (Fundamental
Geospatial Data) administrative boundaries, checking GSI tiles and the MIC code list, under survey
approval 「測量法に基づく国土地理院長承認（複製）R 6JHf 503」.

## Where it comes from

Landing page: https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2026.html. The whole-country
file is `N03-20260101_GML.zip` (765.94 MB on the page), at
https://nlftp.mlit.go.jp/ksj/gml/data/N03/N03-2026/N03-20260101_GML.zip. Per-prefecture files
(`_01` to `_47`) also exist, and are not needed.

## Terms

Registry licence id: `CC-BY-4.0`. The dataset page states:

> このデータの使用許諾条件 オープンデータ（CC_BY_4.0）

https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2026.html (retrieved 2026-12-15, read again 2026-12-25). The same
statement is on the 2025 page.

The credit follows MLIT's usual form for processed data: 「国土数値情報（行政区域データ）」（国土交通省）
を加工して作成 ("processed from ... (MLIT)"), with the CC BY 4.0 licence. The survey-approval note is
the publisher's. It does not bind reusers of the published open data. This was not separately
verified with GSI.

## Coverage

Japan, all prefectures and about 1,900 municipal units, in Japanese only (names and readings are not
romanised). The 2026 edition is current to 1 January 2026. It includes the six Northern Territories
villages (色丹村, 泊村, 留夜別村, 留別村, 紗那村, 蘂取村) under Hokkaido, and Takeshima under
Okinoshima town (隠岐の島町), Shimane. That is Japan's official view, and it is what the
official-boundary view needs (placewise#20). The default `de_facto` view should not take those
units from here.

## Quirks and how packbuild uses it

- Not built yet (placewise#25 large markets; placewise#20 JPN official view).
- The zip carries GeoJSON and Shapefile as well as GML. Coordinates are JGD2011 geographic, which
  equals WGS84 within centimetres.
- Islands are separate polygons of their municipality. Unsettled boundary sections (境界未定地) are
  drawn as the publisher chose and flagged in the specification.
- English names come from another source (#14). COD-AB JPN (1,892 admin 2) is the English-named
  alternative, with unclear provenance.

## Names (placewise#14)

Listed again in `sources/names.json` (region `jpn`) for the names prototype, which reads only the
attribute table of `N03-20260101.dbf` from the zip: prefecture names (N03_001, kind `official`, tag
`ja`, joined to admin-1 by the first two digits of N03_007 as `JP-NN`) and municipality and ward
names (N03_003 + N03_004), joined to the city and town features by name within their prefecture.
The national authority's names rank first for these units. Japan Post's romaji (`japanpost-ken-all-rome`)
joins through the same kanji names.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `n03/N03-20260101_GML.zip` | 2026-12-15 | 803,201,348 | `1f714fca019e22e6f84012dba420384fc7b49c6ad8bd0a867ab1cfb593a78477` | yes |
<!-- lock:end -->
