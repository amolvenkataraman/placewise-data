---
updates: daily
---

# geonames: GeoNames

## What it is

GeoNames, a gazetteer run by unxos GmbH that aggregates over a hundred sources and user edits. Its
free daily extracts (`export/dump/`) and its separate postal code extract (`export/zip/`) are
rebuilt daily and carry no version or edition; the lockfile hash pins what was used.

## Where it comes from

- Landing page: https://www.geonames.org ; data page https://www.geonames.org/export/
- Readmes: https://download.geonames.org/export/dump/readme.txt and
  https://download.geonames.org/export/zip/readme.txt
- Downloads packbuild uses:
  - `cities`: https://download.geonames.org/export/dump/cities1000.zip
  - `admin1_codes`: https://download.geonames.org/export/dump/admin1CodesASCII.txt
  - `country_info`: https://download.geonames.org/export/dump/countryInfo.txt
  - `time_zones`: https://download.geonames.org/export/dump/timeZones.txt
  - `alternate_names`: https://download.geonames.org/export/dump/alternateNamesV2.zip
  - `postal_world`: https://download.geonames.org/export/zip/allCountries.zip
  - `postal_us`: https://download.geonames.org/export/zip/US.zip

On 2026-12-15 `cities1000.zip` had `Last-Modified: Tue, 15 Dec 2026 02:47:27 GMT`: the files change
daily under the same URLs.

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "GeoNames (geonames.org), CC BY 4.0. UK
postal codes: Contains Royal Mail data Royal Mail copyright and database right 2022." The terms
support both.

> This work is licensed under a Creative Commons Attribution 4.0 License,
> see https://creativecommons.org/licenses/by/4.0/
> The Data is provided "as is" without warranty or any representation of accuracy, timeliness or completeness.

https://download.geonames.org/export/dump/readme.txt (retrieved 2026-12-15)

> This work is licensed under a Creative Commons Attribution 4.0 License.
> This means you can use the dump as long as you give credit to geonames (a link on your website to www.geonames.org is ok)
> see https://creativecommons.org/licenses/by/4.0/
> UK (GB_full.csv.zip): Contains Royal Mail data Royal Mail copyright and database right 2022.
> The Data is provided "as is" without warranty or any representation of accuracy, timeliness or completeness.

https://download.geonames.org/export/zip/readme.txt (retrieved 2026-12-15)

> cc-by licence (creative commons attribution license). You should give credit to GeoNames when
> using data or web services with a link or another reference to GeoNames.
> commercial usage is allowed

https://www.geonames.org/export/ (retrieved 2026-12-15)

The export page says "cc-by" without a version; both readmes name 4.0, and the readmes travel with
the files, so CC BY 4.0 is the right id. The postal readme's Royal Mail line concerns the full UK
file (`GB_full.csv.zip`); `allCountries.zip` also contains the UK outward codes, so the line is
worth carrying in the credit of any pack that keeps UK postal codes (world-postal). The registry
credit line carries it since 2026-12-15 (one credit per source, so every pack with GeoNames data
shows it; placewise's tests check it is there).

## Coverage

- `cities1000.zip`: "all cities with a population > 1000 or seats of adm div down to PPLA3 (ca
  130.000)" (dump readme). The registry's "Places with population 1000+" leaves out the
  administrative-seat rule.
- `admin1CodesASCII.txt`: "names in English for admin divisions"; `countryInfo.txt`: ISO and FIPS
  codes, languages, capital, area, population and more per country, with no reference year;
  `timeZones.txt`: IANA zones per country with offsets; `alternateNamesV2.zip`: alternate names
  with language codes, with `from` and `to` columns.
- Postal codes: about 120 countries. Per the postal readme some countries are partial: Chile,
  Ireland and Malta keep only the first part "for copyright reasons", China only codes ending in
  00, Argentina the first 5 positions; the UK file in `allCountries.zip` has outward codes only.

## Quirks and how packbuild uses it

From the registry (`sources/places.json`, `countries.json`, `postal.json`):

- `world/cities`, and names for `world-towns/towns`; alias columns of `world/admin1` and
  `world/countries`; the generated `constants/countries/<country>/cities.py`. Each city carries an
  IANA time zone, used until a boundary pack exists.
- `alternateNamesV2` (streamed from the zip) gives English names, abbreviations, IATA codes attached
  to cities and short names; historic names only where a curated dataset confirms them
  (`packbuild.world_aliases`).
- `world/country_facts`: capital, area, population, TLD, calling code, postal format, languages
  and neighbours from `countryInfo.txt`; IANA zones from `timeZones.txt`; capital coordinates from
  the PPLC city in `cities1000`. No reference year is given for population and area.
- `world-postal/postal` (optional pack, points only) leaves out the US, Canada and India (whose
  packs carry postal areas); Singapore, Portugal and the UAE (undocumented sources; the UAE has no
  postcode system); Hong Kong and Macau (placeholder codes); Northern Ireland's BT codes, which
  the registry says fall under Land and Property Services' terms (internal business use only)
  rather than the Royal Mail licence; and business-mail CEDEX codes. Crown Dependency rows (GG,
  JE, IM) have no documented source and are kept, flagged.
- `usa-zip/zcta`: `US.zip` (41,490 ZIP Codes) gives a ZCTA's postal city only where ZIP Code
  Business Patterns has none (about 2,700 of 33,791 ZCTAs); the readme does not name the US file's
  upstream.

## Names (placewise#14)

`src/placewise/sources/names.json` lists `alternate_names`, `cities` and `country_info` for the
names prototype (`python -m packbuild.localnames`, nothing in a pack yet). From alternateNamesV2 it
reads every alternate name of the GeoNames ids the packs reference (cities, towns, admin1, and each
country's geonameid from countryInfo.txt): language codes are canonicalised to BCP-47 with CLDR's
language aliases ("zh-TW" becomes "zh-Hant-TW"); the preferred name, or a language's only plain
name, is kind `local`, the others `alias`; `piny` rows are `zh-Latn-pinyin` transliterations;
historic names and the pseudo-languages (`post`, `iata`, `icao`, `link`, `wkdt`, `unlc` ...) are
left out. The `wkdt` rows link 61,722 pack features to Wikidata items. About 7.4 million of the
file's 18 million rows carry no language code at all; those are kept as `und` aliases. Counts and
conflicts: `research/names-coverage.md`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `admin1_codes/admin1CodesASCII.txt` | 2026-12-15 | 151,571 | `2e4867f5397acb056ea26377601b57af37cb4c81399770225018e9e439e91ad3` | yes |
| `alternate_names/alternateNamesV2.zip` | 2026-12-15 | 205,225,454 | `d00885fafff094353dc7169b936844e925dd4086d02dac362669dbcfcd34892f` | yes |
| `cities/cities1000.zip` | 2026-12-15 | 11,118,821 | `b0ebcae250ab8d7601cef60d6256a06b3b388124047f6521ae2e3c9ca52fcdb9` | yes |
| `country_info/countryInfo.txt` | 2026-12-15 | 32,112 | `79f8f59ea01cbb40438bf1856dd6c2ff201f03f8fc72d0530b2646aaf603ef04` | yes |
| `postal_us/US.zip` | 2026-12-15 | 634,376 | `08e58a038deaa0cb9243df4f53bcb0e6d181c0443611e184517c2293d6262397` | yes |
| `postal_world/allCountries.zip` | 2026-12-15 | 20,000,605 | `d025b84c7ece346f14920f92c9638876aee05870a47a5b06a6af3b509c513856` | yes |
| `time_zones/timeZones.txt` | 2026-12-15 | 13,896 | `efa95af085ea8a6d41f876c64649f6e38feda01b1e6f612d5765067f50114de2` | yes |
<!-- lock:end -->
