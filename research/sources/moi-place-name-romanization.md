---
updates: unknown
---

# moi-place-name-romanization: place name romanization data, Ministry of the Interior (Taiwan)

## What it is

地名譯寫資料, published by the Department of Land Administration (地政司), Ministry of the Interior:
96,361 place names in Traditional Chinese with their Tongyong Pinyin (`CommonPhonetic`) and Hanyu
Pinyin (`ChinesePhonetic`) forms and the ministry's recommended form (`Suggestion`, often the
customary English spelling: "Kaohsiung City", "Keelung City"), a type, and county and township
names and codes. UTF-8 CSV with a BOM (`地名譯寫資料_20250528.csv`, 9.7 MB).

| Type | Rows |
|---|---|
| 街道 (streets) | 39,078 |
| 具有地標意義公共設施 (landmark facilities) | 24,160 |
| 聚落 (settlements) | 20,114 |
| 行政區域 (administrative areas: counties, townships, villages) | 9,673 |
| 自然地理實體 (mountains, lakes, ponds and other natural features) | 2,075 |

## Where it comes from

- Landing page: https://data.gov.tw/dataset/7064
- Download (`place_names`):
  https://opdadm.moi.gov.tw/api/v1/no-auth/resource/api/dataset/4FECC3B1-4E35-49A5-BB46-C49A19B5B1D3/resource/82C14CCA-2531-402D-B7AC-66DF8355E154/download
  (plain HTTPS, no login; the server ignores range requests). The archive keeps it under the URL's
  last path segment, `download`.

## Terms

Registry licence id: `OGDL-Taiwan-1.0`. The dataset page gives 授權方式 (licence) 政府資料開放授權條款-第1版
(Open Government Data License, version 1.0), https://data.gov.tw/dataset/7064 (retrieved
2026-12-15). The licence's terms and required notice are in `licences/OGDL-Taiwan-1.0.md`; the
registry credit fills in the agency, year and release name.

## Coverage

Taiwan (the areas the ROC administers, Kinmen and Lienchiang included). County codes are the
Ministry's older ones in places (Taichung 10019, Tainan 10021); the prototype joins counties by
their Chinese name instead.

## Quirks and how packbuild uses it

Names prototype only (placewise#14). County rows join admin-1 through a fixed table of the 22
counties and cities to Natural Earth's ISO 3166-2 codes (New Taipei is Natural Earth's `TW-TPQ`,
ISO's `TW-NWT`); townships, villages, settlements, natural features and landmarks join cities,
towns, notable places, water and parks by name within their county. Streets are not read.
`PlaceName` is kind `official` (`zh-Hant-TW`), `ChinesePhonetic` a `zh-Latn-pinyin`
transliteration, `Suggestion` an `en` name of kind `official`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `place_names/download` | 2026-12-15 | 9,683,452 | `6e352eaf6a6f2204975a5156d957f9b5803eb95dabce3aba137d53c8a9af4ba4` | yes |
<!-- lock:end -->
