---
updates: annual
---

# uscensus: US Census Bureau boundaries, gazetteer, population and metro delineations

## What it is

Publisher: U.S. Census Bureau (Department of Commerce), a US federal agency. One registry id
covers several Census Bureau products that packbuild reads together:

- Cartographic Boundary Files, 2025 vintage, 1:500,000 (states, counties, places, CBSAs, CSAs,
  American Indian/Alaska Native/Native Hawaiian Areas), and the 2020 ZIP Code Tabulation Area
  (ZCTA) file at the same scale.
- 2025 Gazetteer Files (places and ZCTAs).
- Vintage 2025 Population Estimates for incorporated places (SUB-EST2025, July 2025).
- American Community Survey 2020-2024 5-year estimates, table B01003 (total population), from
  the table-based summary file.
- OMB Bulletin 23-01 metropolitan and micropolitan delineation files (July 2023), lists 1 and 2.
- ZIP Codes Business Patterns 2023 (County Business Patterns programme) totals file.
- The 2020 ZCTA-to-place relationship file.

## Where it comes from

Landing page: https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html

Download URLs packbuild uses (from the registry, all on www2.census.gov):

| Key | URL |
|---|---|
| state | https://www2.census.gov/geo/tiger/GENZ2025/shp/cb_2025_us_state_500k.zip |
| county | https://www2.census.gov/geo/tiger/GENZ2025/shp/cb_2025_us_county_500k.zip |
| place | https://www2.census.gov/geo/tiger/GENZ2025/shp/cb_2025_us_place_500k.zip |
| cbsa | https://www2.census.gov/geo/tiger/GENZ2025/shp/cb_2025_us_cbsa_500k.zip |
| csa | https://www2.census.gov/geo/tiger/GENZ2025/shp/cb_2025_us_csa_500k.zip |
| aiannh | https://www2.census.gov/geo/tiger/GENZ2025/shp/cb_2025_us_aiannh_500k.zip |
| zcta | https://www2.census.gov/geo/tiger/GENZ2020/shp/cb_2020_us_zcta520_500k.zip |
| gazetteer_place | https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2025_Gazetteer/2025_Gaz_place_national.zip |
| gazetteer_zcta | https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2025_Gazetteer/2025_Gaz_zcta_national.zip |
| population | https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/cities/totals/sub-est2025.csv |
| acs_population | https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b01003.dat |
| delineation | https://www2.census.gov/programs-surveys/metro-micro/geographies/reference-files/2023/delineation-files/list1_2023.xlsx |
| principal_cities | https://www2.census.gov/programs-surveys/metro-micro/geographies/reference-files/2023/delineation-files/list2_2023.xlsx |
| zip_cities | https://www2.census.gov/programs-surveys/cbp/datasets/2023/zbp23totals.zip |
| zcta_place | https://www2.census.gov/geo/docs/maps-data/data/rel2020/zcta520/tab20_zcta520_place20_natl.txt |

The keys are spread over `boundaries.json`, `places.json`, `postal.json`, `regions.json` and
`timezones.json`. A HEAD request for the state file answered HTTP 200 on 2026-12-15.

## Terms

Registry licence id: `LicenseRef-public-domain`. Registry credit: "U.S. Census Bureau
(census.gov), public domain".

These are works of a US federal agency, outside copyright in the United States:

> Copyright protection under this title is not available for any work of the United States Government

17 U.S.C. 105(a), https://www.law.cornell.edu/uscode/text/17/105 (retrieved 2026-12-15).

The Census Bureau's own policy pages do not state a licence or the words "public domain". Its
open data page (https://www.census.gov/about/policies/open-gov/open-data.html) and citation page
(https://www.census.gov/about/policies/citation.html) only ask for citation (both retrieved
2026-12-15):

> Proper citation ensures that Census Bureau statistical products and research can be discovered, reused, replicated for verification, and credited for recognition to measure usage and impact.
>
> Data users who create their own estimates using data from disseminated tables and other data should cite the Census Bureau as the source of the original data only. Conclusions drawn from any analysis of these data are the sole responsibility of the performing party.

https://www.census.gov/about/policies/citation.html, "Public-Use Statement" (retrieved 2026-12-15).

The ISO metadata of the 2025 state cartographic boundary file (the other 2025 cartographic files
carry the same block) gives these constraints:

> Access constraints: None

> Use Constraints: The intended display scale for this file is 1:500,000. This file should not be displayed at scales larger than 1:500,000. These products are free to use in a product or publication, however acknowledgement must be given to the U.S. Census Bureau as the source. The boundary information is for visual display at appropriate small scales only. Cartographic boundary files should not be used for geographic analysis including area or perimeter calculation. Files should not be used for geocoding addresses. Files should not be used for determining precise geographic area relationships.

https://meta.geo.census.gov/data/existing/decennial/GEO/CPMB/boundary/2025/19115/shp/cb_2025_us_state_500k.shp.iso.xml
(retrieved 2026-12-15).

Assessment: the licence id is supported. There is no copyright to license, so the metadata's
"acknowledgement must be given" is a request rather than a licence condition; the registry
credit satisfies it anyway. The metadata's advice against "geocoding addresses" and "determining
precise geographic area relationships" is a fitness-for-use warning, not a legal restriction,
but it is worth knowing for a geocoder: packbuild uses these files for point-in-polygon lookups
of coordinates, not address matching, and the notes below already record the generalisation and
shoreline clipping. The registry credit could add the product names and vintages (for example
"2025 Cartographic Boundary Files"), which the citation page asks for.

## Coverage

United States, the District of Columbia and Puerto Rico (and island areas where the file
covers them). Levels: states, counties, incorporated places and census-designated places,
CBSAs and CSAs, AIANNH areas, ZCTAs. English names as the Census Bureau publishes them.
Vintages: boundaries 2025 (ZCTAs 2020), population July 2025 (estimates) and 2020-2024 (ACS),
delineation July 2023, ZIP Codes Business Patterns 2023.

## Quirks and how packbuild uses it

- Boundaries are the 1:500,000 cartographic files, generalised from TIGER/Line and clipped to
  the shoreline, so points in bays and coastal water fall in no county or place.
- ZCTAs exist only in the 2020 vintage (defined once per decennial census); they approximate
  USPS ZIP Code delivery areas, which USPS does not publish as areas.
- Place populations: SUB-EST2025 for incorporated places (and Urban Honolulu CDP), ACS
  2020-2024 B01003 for CDPs and any place SUB-EST lacks; ZCTA populations are ACS.
- CBSA and CSA membership: list 1 for counties, list 2 for principal cities (OMB Bulletin 23-01).
- Each ZCTA's postal city name is the city ZIP Codes Business Patterns 2023 gives its ZIP Code,
  matched to a census place by name within the state, preferring places the 2020 ZCTA-to-place
  relationship file says overlap the ZCTA; ZIP Codes it lacks are named from the other US postal
  source in `postal.json`.
- The AIANNH file draws the Navajo Nation (daylight saving time inside Arizona) and the Annette
  Island Reserve (America/Metlakatla) for the time zone layer.
- NAD83 (EPSG:4269) used as WGS84; 1-2 m apart in the US, within the generalisation.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `acs_population/acsdt5y2024-b01003.dat` | 2026-12-15 | 18,313,708 | `38d1a992bb058d184009b10b9b34987279aee575e4323165cfb5706c69b6ca90` | yes |
| `aiannh/cb_2025_us_aiannh_500k.zip` | 2026-12-15 | 1,527,626 | `79d2f62c00c9c52d4034d56b20eb493a003fcc6e265717077b32a4c5edebe467` | yes |
| `cbsa/cb_2025_us_cbsa_500k.zip` | 2026-12-15 | 4,692,433 | `81b03427132380e392be59827d4412f82e624bf1ca63c6fabc420817dfa3fe96` | yes |
| `county/cb_2025_us_county_500k.zip` | 2026-12-15 | 11,758,981 | `aa976c00b181939755d0da757f4c7c2dc0103c3b3b4530fb2a91c2bb62fc777c` | yes |
| `csa/cb_2025_us_csa_500k.zip` | 2026-12-15 | 1,906,198 | `375e8287e698fd73c4ab06b08e06934055a96067e45a4f1c6ae6a23e83146f61` | yes |
| `delineation/list1_2023.xlsx` | 2026-12-15 | 143,798 | `952c4b1e78acbb54e6ec9412434b7602fedacbf021736351a63c181bdb753629` | yes |
| `gazetteer_place/2025_Gaz_place_national.zip` | 2026-12-15 | 1,214,053 | `49644173a453469d9bd77fb7a493b027f87567e209edaf2078aac7543ac2ee29` | yes |
| `gazetteer_zcta/2025_Gaz_zcta_national.zip` | 2026-12-15 | 952,026 | `51516a4283bab5cd2376eec75609ddc4b363a18297e8adeeaac7b03cf7c84dbe` | yes |
| `place/cb_2025_us_place_500k.zip` | 2026-12-15 | 23,057,021 | `ce0e4019ecd4123d03d53aaa936eed0459b82e3e14b89a3dcd4d5e8b3308627d` | yes |
| `population/sub-est2025.csv` | 2026-12-15 | 7,464,556 | `e3508f5201465913476d4ddf91740f191f7977c9f2614a2a7e30b5fd22027934` | yes |
| `principal_cities/list2_2023.xlsx` | 2026-12-15 | 79,368 | `1e1091de28d1ad1423cebf18e7cdb6db4fbf2204fd357bc68c24e8261dcce161` | yes |
| `state/cb_2025_us_state_500k.zip` | 2026-12-15 | 3,245,373 | `9cbfe171dad1555e11770c981d8f4db9e687a65c86f5bdae684eeb487e2e9b80` | yes |
| `zcta/cb_2020_us_zcta520_500k.zip` | 2026-12-15 | 66,655,314 | `c69a4ede8aebebfc7ed3a98a9075c6aaa1b75d514a129bc5c662fd806d2f3d17` | yes |
| `zcta_place/tab20_zcta520_place20_natl.txt` | 2026-12-15 | 9,811,563 | `698a5dad71ed419411677d0ffd8ecd9331067f59c472cdd239b92c12f698285d` | yes |
| `zip_cities/zbp23totals.zip` | 2026-12-15 | 803,810 | `109c181205bef49a972935fa059d8b067754cb4a0c2fceff7280b4b3c665e6e8` | yes |
<!-- lock:end -->
