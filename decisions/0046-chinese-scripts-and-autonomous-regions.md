---
id: "0046"
title: Chinese in China, Hong Kong, Macao and Taiwan, and China's autonomous regions
status: proposed
places:
  - iso:CN
  - iso:HK
  - iso:MO
  - iso:TW
  - iso:CN-XZ
  - iso:CN-XJ
  - iso:CN-NM
  - iso:CN-GX
views: [de_facto]
labels:
  de_facto: "CN zh-Hans; HK zh-Hant-HK, en; MO zh-Hant-MO, pt; TW zh-Hant-TW; zh-Hans an alternate for mainland readers"
focus: {lat: 22.2793, lon: 114.1628, zoom: 4}
points:
  - {name: "Hong Kong (zh-Hant-HK, en)", lat: 22.2793, lon: 114.1628}
  - {name: "Macao (zh-Hant-MO, pt)", lat: 22.1987, lon: 113.5439}
  - {name: "Taipei (zh-Hant-TW)", lat: 25.033, lon: 121.5654}
  - {name: "Beijing (zh-Hans)", lat: 39.9042, lon: 116.4074}
  - {name: "Lhasa (Tibet: bo, zh-Hans)", lat: 29.65, lon: 91.1}
  - {name: "Ürümqi (Xinjiang: ug, zh-Hans)", lat: 43.8256, lon: 87.6168}
  - {name: "Hohhot (Inner Mongolia: zh-Hans, mn-Mong)", lat: 40.8424, lon: 111.749}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0046: Chinese in China, Hong Kong, Macao and Taiwan, and China's autonomous regions

## Question

Which Chinese does each of China, Hong Kong, Macao and Taiwan write place names in, how is a
mainland reader's preference for Simplified characters expressed, and do China's autonomous
regions list their titular languages, in which order?

## Places affected

- `iso:CN`, `iso:HK`, `iso:MO`, `iso:TW`: each its own `world.json` entry (and `area:Taiwan`).
  Quick-link: China, SARs, Taiwan and seas.
- `iso:CN-XZ` (Tibet), `iso:CN-XJ` (Xinjiang), `iso:CN-NM` (Inner Mongolia), `iso:CN-GX`
  (Guangxi), in `chn.json`.

## Current behaviour

English only. Under the CN view Hong Kong, Macao and Taiwan answer China
([0004](0004-taiwan.md)-[0006](0006-macao.md)); no language follows the view.

## Options considered

1. **One `zh` list for all four**: wrong for every reader; the four write different scripts and,
   for Traditional characters, different character standards.
2. **Script and region subtags, each its own entry** (proposed): `zh-Hans` (CN), `zh-Hant-HK` and
   `en` (HK), `zh-Hant-MO` and `pt` (MO), `zh-Hant-TW` (TW). Mainland readers' `zh-Hans` is an
   *alternate* of each Traditional entry, and Taiwanese and Hong Kong readers' `zh-Hant` an
   alternate of China's: the resolver may substitute it when a reader asks, the default order
   stays what locals use.
3. **Follow the view** (CN view gives Hong Kong, Macao and Taiwan `zh-Hans`): a view is a
   government's position on sovereignty, not on how people there write; script preference belongs
   to the reader.

For the autonomous regions: (a) Chinese only, (b) the titular language first everywhere, (c) by
the share of people using each language (proposed): Tibetan first in Tibet (about nine in ten
Tibetan) and Uyghur in Xinjiang (Uyghurs the largest group), Chinese first in Inner Mongolia and
Guangxi (Han the majority).

## Sources

- `cn-language-law`, `hk-basic-law`, `hk-official-languages`, `mo-basic-law`,
  `tw-national-languages` (`world.json`); `cn-autonomy-law`, `cn-census-2020` (`chn.json`).
- CLDR 49 territoryInfo: HK `zh_Hant` 95% official, `en` 51% official; MO `zh_Hant` official,
  `pt` official; TW `zh_Hant` official.

## Rule chosen

[0044](0044-local-languages-rule.md) rules 2, 4 and 5, with option 2; for the regions, option (c).

## Rationale

The maintainer's locked decisions: HK, MO and TW are separate entries, never inherited; the default
order is what locals use; mainland readers' Simplified preference must be expressible. Alternates
do exactly that without changing the default. Ordering the regions by use applies the same rule as
everywhere else ([0047](0047-order-of-co-official-languages.md)).

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | as today | as today | Hong Kong: its zh-Hant-HK name, then English | as today |
| `CN` | China (for HK, MO, TW) | as [0004](0004-taiwan.md)-[0006](0006-macao.md) | as `de_facto`: the language list does not follow the view | as today |

## Open questions

- Xinjiang: Uyghur first (proposed, by the 2020 census) or Chinese first (the language of most
  official toponymy and of the regional capital)?
- Should Yanbian (Korean), the Tibetan prefectures of Qinghai, Sichuan, Gansu and Yunnan, and
  other autonomous prefectures be listed when admin-2 lands (amolvenkataraman/placewise#20)?
- Taiwan: indigenous townships' official romanised names: record them when admin-3 exists?
