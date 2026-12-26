---
updates: annual
---

# japanpost-ken-all-rome: Postal code data in romaji (KEN_ALL_ROME), Japan Post

## What it is

Japan Post's (日本郵便株式会社) postal code list in romaji, 郵便番号データ（ローマ字）: one row per
postal code with the prefecture, municipality and town area in kanji and in Hepburn romaji
(upper case, single-byte). Shift_JIS CSV in a zip; updated about once a year (the archived copy's
member is dated 2026-10-08). About 124,000 rows.

## Where it comes from

- Landing page: https://www.post.japanpost.jp/service/search/zipcode/download/roman-zip.html
- Description of the columns: https://www.post.japanpost.jp/service/search/zipcode/download/readme_ro.html
- Download (`ken_all_rome`): https://www.post.japanpost.jp/service/search/zipcode/download/roman/KEN_ALL_ROME.zip

## Terms

Registry licence id: `LicenseRef-public-domain`, basis: the publisher's statement. The download
page, under 使用・再配布・移植・改良について (use, redistribution, porting and improvement):

> 郵便番号データに限っては日本郵便株式会社は著作権を主張しません。自由に配布していただいて結構です。

"For the postal code data only, Japan Post Co., Ltd. does not assert copyright. You are welcome to
distribute it freely." https://www.post.japanpost.jp/service/search/zipcode/download/roman-zip.html
(retrieved 2026-12-15; the same sentence is on the kanji file's readme.html). No condition is
attached; the credit line in the registry is a courtesy.

## Coverage

Japan: every postal code, so every prefecture and every municipality and ward that has one. The
readme: kanji parts longer than 17 characters and romaji parts longer than 35 characters are cut
(「超えた部分の収録は行っておりません」). Romanisation is Japan Post's own Hepburn variant (long
vowels written double, "CHUUOU" for 中央, no macrons), not the government's or BGN's.

## Quirks and how packbuild uses it

Names prototype only (`python -m packbuild.localnames`, placewise#14): the prefecture and
municipality romaji become `ja-Latn` transliterations (title-cased: "Sapporo Shi Chuuou Ku"), joined
through the kanji names to the features MLIT N03's names matched. These are postal forms with the
generic (Shi, Ku, Machi) spelled out; they are not English names and rank below every other
source.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `ken_all_rome/KEN_ALL_ROME.zip` | 2026-12-15 | 1,706,353 | `21bcdd0557e07202f4a65a9aef22daf1f9b74a98be6121b28f9675b7c82fc9a7` | yes |
<!-- lock:end -->
