# Names in local languages: sources, conflicts, coverage and sizes (placewise#14)

A prototype, `python -m packbuild.localnames` (placewise `packbuild/README.md`, "Names prototype"),
collects every name that the registry's names sources give to each feature of the 14 packs of
2026.11.1. It compares those names and measures what a names layer would cover and weigh. No pack
reads anything from it. The numbers below come from
[`coverage/names/2026.11.1.json`](../coverage/names/2026.11.1.json), which the tool writes.
`candidates.tsv.gz` (12 million rows, 96 MB) stays in the build's output folder because it is
derived from the raw data.

## Sources

| Source | What the prototype reads | Licence | Archived | Names | Features |
|---|---|---|---:|---:|---:|
| `geonames` | alternateNamesV2 (all rows of the packs' GeoNames ids) | CC-BY-4.0 | 205 MB (already archived) | 1,724,446 | 185,061 |
| `wikidata` | labels, aliases, P1448, P1705, P1813 of 242k linked items, via QLever | CC0-1.0 | 312 MB (new) | 8,811,855 | 355,421 |
| `naturalearth`, `naturalearth-physical` | `name_*` columns: countries, admin-1, populated places (new), marine, lakes, rivers | public domain | 3 MB new | 477,303 | 18,310 |
| `cldr` | the CLDR 49 release zip: territory and subdivision names, language aliases, likely subtags, territoryInfo | Unicode-3.0 | 37 MB (new) | 275,767 | 4,422 |
| `mlit-ksj-n03` | prefecture and municipality names (DBF only) | CC-BY-4.0 compatible (existing record) | 803 MB (already archived) | 1,481 | 1,477 |
| `japanpost-ken-all-rome` | prefecture and municipality romaji | public domain (publisher's statement) | 1.7 MB (new) | 1,452 | 1,448 |
| `molit-legal-dong` | province and 시군구 names | public domain (Copyright Act art. 24-2; to confirm) | 1.5 MB (new) | 140 | 140 |
| `moi-place-name-romanization` | Taiwan place names with pinyin and recommended English | OGDL-Taiwan-1.0 | 9.7 MB (new) | 1,572 | 451 |
| `nga-gns` | (registered only) | public domain (17 U.S.C. 105) | not archived: host unreachable | - | - |

The new archived data comes to 0.36 GB. In total the prototype reads 1.4 GB. OSM is out of scope
here; another study covers it.

**China.** No national gazetteer could be licensed. The National Bureau of Statistics' division
codes (统计用区划代码) are under restrictive site terms, and the bureau withdrew them in October
2024. The Ministry of Civil Affairs' 行政区划代码 and
全国行政区划信息查询平台 pages did not answer from the build machine and state no terms. Tianditu's
gazetteer service needs a registered key. Chinese names come from
CLDR, Wikidata, GeoNames and Natural Earth.

**Japan, Korea and Taiwan.** The other candidates were rejected:
- the GSI 地名集日本 is "ALL RIGHTS RESERVED", and only a PDF;
- MIC's 全国地方公共団体コード is PDL 1.0, for which there is no analysis yet;
- NGII is KOGL Type 3 or needs a login;
- MOIS's English road-name database has no scriptable download;
- Chunghwa Post's XML is usable but adds nothing to MOI's list.

## Joins and match rates

Every row records how it reached its feature:
- the feature's own key: GeoNames id, Wikidata QID, ISO 3166-1 or 3166-2, IATA or ICAO code;
- a link through another source: GeoNames `wkdt`, Natural Earth `WIKIDATAID`, Wikidata P1566 or
  P882, LGD codes;
- as a last resort, the name within its admin-1, or the name within 25 km.

| Group | Features | with a Wikidata item | with GeoNames names |
|---|---:|---:|---:|
| country | 258 | 245 | 245 |
| admin1 | 4,712 | 4,568 | 4,382 |
| admin2 (US, CA, IN) | 4,426 | 4,123 | - |
| admin3 (CA CSD) | 5,161 | 0 | - |
| city | 172,855 | 124,669 | 144,393 |
| town | 39,220 | 29,816 | 36,041 |
| locality (neighbourhoods) | 63,960 | 0 | 0 |
| airport | 6,146 | 4,637 | - |
| notable POI | 177,600 | 177,593 | - |
| park | 207,895 | 4,105 | - |
| water | 9,091 | 5,665 | - |

How the 361,215 Wikidata links were found:

| Method | Links |
|---|---:|
| the feature's own QID | 187,408 |
| through P1566 (GeoNames id) | 95,485 |
| through GeoNames `wkdt` | 61,722 |
| through Natural Earth | 7,720 |
| through IATA or ICAO codes | 4,637 |
| through FIPS or LGD codes | 4,243 |

Natural Earth's populated places joined as follows: 6,485 by GeoNames id, 260 by QID, 130 by name
within 25 km, and 467 did not join.

The national gazetteers join by name, and only reach features the packs have:

| Gazetteer | Matched | Not matched |
|---|---:|---:|
| Japan: prefectures | 47 | 0 |
| Japan: municipalities and wards | 1,117 | 788 |
| Korea: provinces | 15 | 1 |
| Korea: 시군구 | 74 | 195 |
| Taiwan: administrative areas | 78 | 9,595 |
| Taiwan: settlements | 119 | 20,143 |
| Taiwan: landmarks | 381 | 24,003 |

Most unmatched Japanese, Korean and Taiwanese units have no feature in the packs: wards,
districts, villages and neighbourhoods, which world/cities does not hold. They become joinable
once those countries get admin-2 and admin-3 layers. The other unmatched units have an ambiguous
name within their admin-1 and are left out.

## Conflicts

A conflict is two sources whose primary names differ for the same feature and language key. A
source's primary name is its official name, else its local one; aliases are not compared.

| Group | Feature x language keys | Disagree | Different name | Qualifier only | Diacritics | Case, space, punctuation | Han variant | Script |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| admin1 | 268,420 | 51,445 (19%) | 45,267 | 72,089 | 2,153 | 13,594 | 1,293 | 294 |
| admin2 | 4,141 | 1,020 (25%) | 93 | 927 | 1 | 7 | 0 | 0 |
| city | 674,814 | 73,555 (11%) | 44,507 | 33,562 | 5,967 | 5,227 | 2,194 | 1,336 |
| country | 42,372 | 14,140 (33%) | 19,308 | 5,991 | 1,477 | 1,062 | 435 | 212 |
| town | 248,541 | 33,480 (13%) | 27,858 | 10,688 | 4,181 | 2,936 | 942 | 473 |
| water | 26,765 | 8,865 (33%) | 1,827 | 6,872 | 37 | 236 | 125 | 4 |

| Source pair | Pairs | Same | Different name |
|---|---:|---:|---:|
| geonames | wikidata | 996,460 | 87.6% | 6.3% |
| naturalearth | wikidata | 353,767 | 87.1% | 4.9% |
| cldr~provisional | wikidata | 201,655 | 85.5% | 6.7% |
| geonames | naturalearth | 192,810 | 78.6% | 9.7% |
| cldr~provisional | geonames | 117,833 | 82.9% | 7.5% |
| cldr~provisional | naturalearth | 88,546 | 77.2% | 4.9% |
| cldr | wikidata | 36,775 | 59.9% | 22.5% |
| cldr | geonames | 33,347 | 85.2% | 6.2% |

What the examples show (`conflicts.examples` in the JSON):

- **Qualifiers make up most of the disagreements.** Wikidata labels disambiguate: "Anantnag
  district", "Jammu and Kashmir (union territory)", "Malappuram Municipality", "那曲市" against
  Natural Earth's "那曲镇". CLDR's provisional subdivision names add generics: "잠무 카슈미르 주",
  "รัฐชัมมูและกัศมีร์". A display name needs the generic and the parenthesised qualifier removed,
  or the source that omits them chosen.
- **Short and formal names.** For countries, Wikidata's and Natural Earth's names in many
  languages are the formal state names: zh "中华人民共和国", zh-Hant "中華民國" for Taiwan, cs "Česká
  republika", sq "Republika e Kosovës". CLDR uses the short names: "中國", "台灣", "Česko", "Kosovë".
  CLDR agrees with the proposed rule on 99.95% of country and admin-1 keys; Wikidata, on 95%.
- **Han script and tags.**
  - Wikidata's bare `zh` labels are often Traditional ("烏克蘭").
  - GeoNames' `zh-Hant`/`zh-TW` rows are sometimes Simplified ("中国" and "台湾" under zh-Hant).
  - The CLDR locale `zh` is Simplified, but its tag carries no script. The prototype keys it as
    `zh`, so for China's `zh-Hans` key the rule picks Natural Earth's formal "中华人民共和国".
  - The fix is to give CLDR's own locales their likely script (`zh` to `zh-Hans`) and to check
    every Han name's script against its tag.
- **Stale gazetteer entries.**
  - MOI's list still gives Taoyuan airport as "中正國際機場 / C.K.S International Airport". It was
    renamed in 2006.
  - National-gazetteer precedence should therefore cover administrative units and settlements
    only, not airports or landmarks.
- **Contested names.**
  - **Palestine.** CLDR en is "Palestinian Territories", and its ar and he names say the same,
    while every other source has "Palestine" / "فلسطين". Wikidata's and Natural Earth's he name is
    "ארץ ישראל" (the Land of Israel), which is wrong for the feature and characterising. It needs
    an override.
  - **Crimea.** Wikidata, Natural Earth and GeoNames give "Autonomous Republic of Crimea"; CLDR
    gives "Crimea".
  - **Türkiye, Czechia, Côte d'Ivoire.** CLDR en has "Türkiye", "Czechia" and "Côte d’Ivoire";
    the packs' Natural Earth names are "Turkey", "Czech Republic" and "Ivory Coast". Decision
    0001 already takes CLDR, so this gap closes once names come from CLDR.
- **Characterising terms.** Seven aliases match the regex, and none is a label or an official
  name:
  - Wikidata en "Red China" and "Communist China" (China);
  - GeoNames "occupied Palestinian Territory";
  - Wikidata fr "Cisjordanie occupée";
  - Wikidata ar "مليلية المغربية المحتلة" (Melilla);
  - GeoNames "Pakistan Occupied Kashmir";
  - a historical "Maida Island (during Japanese WW2 occupation)".

  Aliases go into search only, but they still need this filter. Separately, 1,940 names carry a
  status descriptor ("Republic of …"); a display name should not.
- **Bot-generated languages.** `ceb` (Cebuano) is the fifth-largest language by bytes. Its names
  are lsjbot's copies of GeoNames. A names pack should weigh such languages by their speakers, not
  by their row counts.

## Proposed ranking rule

The rule applies per feature and language key, to official and local names only. Aliases and
transliterations are search keys and never displayed.

1. **Curated override.** Overrides would live in `datasets/names/overrides.csv`: feature id, tag,
   name, decision id, reason. They follow decision 0001: CLDR en with " & " written "and" and
   "St." written "Saint"; per-view official names (`#<view>` feature ids, as the packs already
   use); dual names for long-disputed water; never a characterising term. The first candidates
   are:
   - PS he;
   - TW zh-Hant per view: "台灣" de facto, "中華民國" in the TW view if that view's
     official-name rule wants the formal name;
   - CN zh-Hans, until the CLDR tag fix lands.
2. **National gazetteer**, for administrative units and settlements, in the country's own
   languages: MLIT N03, MOLIT, MOI, and later the US, Canada and India packs' own authorities.
3. **Countries and admin-1:** CLDR `contributed`/`approved`, then Wikidata label, then Natural
   Earth, then GeoNames preferred, then CLDR provisional/unconfirmed.
   **Places:** the national packs' stored names, then Wikidata label, then GeoNames preferred,
   then Natural Earth.
4. **GNS** approved names (N, NS), once archived.
5. **Wikidata P1448 official names last.** They are formal long forms ("People's Republic of
   China"), so they serve as aliases, not display names.

Before comparing, qualifiers should be stripped: the parenthesised part, and a generic that
another source omits. Most disagreements are of that class (see the table above). The rule's agreement with each source is in
`conflicts.rule_agreement`, and is 100% for the national gazetteers by construction:

| Source | Admin keys | Agreement | Place keys | Agreement |
|---|---:|---:|---:|---:|
| Wikidata | 306,089 | 95.1% | 948,356 | 99.4% |
| GeoNames | 210,422 | 90.1% | 796,750 | 89.2% |
| Natural Earth | 111,781 | 80.5% | 249,665 | 91.4% |
| CLDR (approved) | 39,693 | 99.95% | | |
| CLDR (provisional) | 202,975 | 88.4% | | |

## Coverage

Local languages are CLDR 49 territoryInfo's languages for a territory with an official, de
facto official, official regional or official minority status. Seven territories list none and
get their most-spoken language instead. placewise-data's `datasets/languages` (data#1) is not on
main yet; when it lands it replaces this list, and the numbers should be re-run.

Two kinds of shares are reported:
- **Feature shares** (`feature_coverage`) count the features with at least one official or local
  name in a local language, and in English.
- **Population shares** (`population_coverage`, through `packbuild.coverage` on GHS-POP R2023A at
  4 km blocks) count the people at whose location the packs answer with a feature named in a
  local language (`local`), in a local language that is not English (`local-nonen`), or in
  English (`en`).

World, de facto view:

| Key | Any name | Local | Local, not English | English |
|---|---:|---:|---:|---:|
| country | 100.0% | 99.9% | 98.9% | 100.0% |
| admin-1 | 100.0% | 99.9% | 98.5% | 100.0% |
| admin-2 (US, CA, IN only) | 22.5% | 22.0% | 22.0% | 22.0% |
| locality (city, town, neighbourhood) | 95.2% | 79.9% | 77.1% | 74.7% |

Features, world (official or local names):

| Group | Features | Local | English |
|---|---:|---:|---:|
| country | 258 | 94.2% | 100.0% |
| admin1 | 4,719 | 99.0% | 99.9% |
| admin2 | 4,426 | 93.4% | 93.4% |
| city | 172,855 | 77.6% | 72.5% |
| town | 39,220 | 79.4% | 76.3% |
| locality | 63,960 | 59.5% | 59.5% |
| airport | 6,146 | 82.7% | 100.0% |
| poi | 177,600 | 99.0% | 100.0% |
| park | 207,896 | 90.8% | 97.8% |
| water | 9,091 | 78.9% | 100.0% |

Localities by population for the 24 most populous countries, with features shares of world/cities:

| Country | People (M) | any locality | local | local, not English | English | cities with a local name | with English |
|---|---:|---:|---:|---:|---:|---:|---:|
| CN China | 1,425 | 93% | 79% | 79% | 61% | 3562/4971 | 2334/4971 |
| IN India | 1,396 | 99% | 75% | 72% | 75% | 4649/8062 | 4621/8062 |
| US United States | 336 | 100% | 99% | 92% | 99% | 16808/17345 | 16801/17345 |
| ID Indonesia | 272 | 97% | 85% | 85% | 63% | 1613/2021 | 488/2021 |
| PK Pakistan | 227 | 97% | 85% | 71% | 85% | 417/572 | 411/572 |
| BR Brazil | 213 | 99% | 60% | 60% | 78% | 1003/5883 | 2260/5883 |
| NG Nigeria | 208 | 97% | 59% | 54% | 59% | 442/929 | 441/929 |
| BD Bangladesh | 166 | 98% | 72% | 72% | 79% | 96/242 | 111/242 |
| RU Russia | 148 | 99% | 98% | 98% | 95% | 4788/4933 | 4541/4933 |
| MX Mexico | 126 | 100% | 93% | 93% | 83% | 7528/8944 | 5360/8944 |
| JP Japan | 125 | 100% | 97% | 97% | 85% | 1887/2160 | 1043/2160 |
| ET Ethiopia | 116 | 74% | 33% | 33% | 57% | 86/256 | 175/256 |
| PH Philippines | 112 | 100% | 95% | 94% | 83% | 4223/4528 | 3303/4528 |
| EG Egypt | 107 | 100% | 94% | 94% | 78% | 228/260 | 161/260 |
| VN Vietnam | 96 | 100% | 81% | 81% | 47% | 596/906 | 217/906 |
| CD DR Congo | 93 | 60% | 55% | 54% | 55% | 95/118 | 99/118 |
| IR Iran | 87 | 99% | 93% | 93% | 84% | 1809/2165 | 1353/2165 |
| TR Türkiye | 84 | 100% | 98% | 98% | 96% | 2585/2841 | 2507/2841 |
| DE Germany | 83 | 100% | 76% | 76% | 85% | 4981/7701 | 6240/7701 |
| TH Thailand | 72 | 100% | 97% | 97% | 60% | 968/1070 | 358/1070 |
| GB United Kingdom | 67 | 100% | 100% | 99% | 100% | 4592/4645 | 4588/4645 |
| FR France | 67 | 100% | 74% | 74% | 71% | 4980/8942 | 4597/8942 |
| KR South Korea | 52 | 100% | 94% | 94% | 90% | 241/307 | 127/307 |
| TW Taiwan | 24 | 100% | 100% | 100% | 99% | 86/89 | 80/89 |

Some countries have a low share of people with a local-language locality name even though the
packs answer almost everywhere:

| Country | Local | Any locality |
|---|---:|---:|
| Cambodia | 29% | 99% |
| Laos | 37% | 80% |
| Guatemala | 46% | 99% |
| Côte d'Ivoire | 53% | 100% |
| Brazil | 60% | 99% |
| France | 74% | 100% |
| Germany | 76% | 100% |

There are two causes:
- GeoNames' main name has no language tag, and Wikidata's label is missing for unlinked GeoNames
  cities (about a quarter of them).
- For Cambodia and Laos, only romanised names exist.

Each Wikidata link added through P1566 raises these shares. India's and China's English shares (75%
and 61%) are the lowest of the large countries.

## Sizes (for the pack planner, placewise#21)

Each name is counted as its UTF-8 text plus 8 bytes per row: feature index u32, tag u16, kind and
source u8. Rows are sorted by feature and compressed with zlib level 9, standing in for zstd. A
name stays in the location packs when it is English or in a local language of its country, and
goes to names packs otherwise. "Display" counts one name per feature and language (the rule's
winner); "all" adds aliases and transliterations.

| | Rows | Raw | Compressed |
|---|---:|---:|---:|
| location packs, display | 1.11 M | 31 MB | 13.6 MB |
| location packs, all | 2.35 M | 65 MB | 20.7 MB |
| names packs, display | 6.38 M | 159 MB | 70.3 MB |
| names packs, all | 9.07 M | 226 MB | 83.5 MB |

Display names-pack bytes by continent, compressed:

| Continent | Compressed |
|---|---:|
| Europe | 28.5 MB |
| North America | 13.9 MB |
| Asia | 13.3 MB |
| Natural Earth's "Seven seas" (water and island states) | 5.3 MB |
| Africa | 4.4 MB |
| South America | 3.0 MB |
| Oceania | 1.4 MB |

770 language keys appear. 490 of them are under 10 kB a continent. The largest, worldwide:

| Language | Compressed |
|---|---:|
| fr | 2.0 MB |
| nl | 2.0 MB |
| de | 1.8 MB |
| zh | 1.7 MB |
| ceb | 1.7 MB |
| ru | 1.6 MB |
| sv | 1.4 MB |
| pl | 1.4 MB |
| ja | 1.3 MB |
| it | 1.3 MB |
| hi | 1.3 MB |

Packing plans: one pack per continent x language at or above a threshold, plus one
`<continent>-names-other` pack:

| Scope | Threshold | Assets |
|---|---:|---:|
| display | 0.5 MB | 20 |
| display | 1 MB | 9 |
| display | 2 MB | 9 |
| all | 0.5 MB | 29 |
| all | 1 MB | 12 |
| all | 2 MB | 9 |

Every plan fits easily within the 800-asset budget. The "other" packs are large, though: Europe's
is 22 MB. A language-first split (one pack per language worldwide, or per language family) costs
about 100 assets and keeps each pack under 2 MB.

The location packs grow by 13.6 MB, or 20.7 MB with aliases.

## Open questions

- The Korean licence basis (`licences/LicenseRef-public-domain.md`, proposed basis 3) and Japan
  Post's no-copyright statement need the maintainer's confirmation.
- CLDR 49's release zip carries "Copyright © 2001–2026 Unicode, Inc."; placewise's
  `UNICODE_NOTICE` has cldr-json's 2015-2024. If names ship from the zip, the notice changes.
- GNS: the archive needs a copy downloaded by hand from a network that NGA serves.
- Should P1448 rank last (as proposed) or be kept as a per-view "official name"?
- Where do overrides live: `datasets/names/` or decisions? The proposal is a CSV citing decision
  ids.
