# admin2 worldwide: the best licensable source per country (placewise#25, data#9)

For each country or territory in Natural Earth's admin 0 (the countries placewise answers), this lists the best second-level subdivision source that passes the licence gate (placewise#28), with its licence, family, levels and date. The coverage estimate follows. Built on 2026-12-15 from the OCHA COD-AB global metadata table (`global_admin_boundaries_metadata_latest.csv`), the geoBoundaries gbOpen API (`gbOpen/ALL/ALL`) and the national portals named below. Both metadata files are archived (`ocha-cod-ab` `global_metadata`, `geoboundaries` `metadata`).

## How a source is chosen

1. **A national portal** under an analysed attribution-only licence, for the large markets and wherever placewise already ships one (USA, CAN, IND). These are the newest and most detailed, and they have local names.
2. **OCHA COD-AB** (`ocha-cod-ab`, CC BY 3.0 IGO), when its upstream (the metadata `source` column) is a national agency, an IGO or an NGO. It is **not** used where the upstream is GADM (non-commercial), OpenStreetMap (ODbL) or UN SALB (non-commercial: `licences/LicenseRef-UN-SALB-Terms-of-Use.md`).
3. **geoBoundaries gbOpen** (`geoboundaries`) when its stated licence for that country's ADM2 is analysed and in an accepted family, and its source is credible. It is not used where the source is Wikipedia, Wikimedia Commons, citypopulation.de or Pixabay, or for the CHN ADM2 'PDDL' (see `china-family.md`).
4. **COD-AB with unattested provenance** (FAO contributions citing only "HDX COD-AB (OCHA)": CHN, CUB, MAR, TJK) is listed as *flagged*: usable on OCHA's licence statement if the maintainer accepts that (`china-family.md`). The maintainer accepted it on 2026-12-16: these four ship with a provenance caveat in the source record (`sources/ocha-cod-ab.md`). The tables below are the 2026-12-16 measurement, taken before that decision.
5. Otherwise a **gap**, with the reason. `gap-sa` means only share-alike data (OSM via COD-AB or geoBoundaries) exists, which suits a `-sa` pack (D10).

Population is Natural Earth 10m admin 0 `POP_EST`. Area is the geodesic area of the Natural Earth polygons on WGS84 (land only, excluding Antarctica). Both are for an estimate. The computed coverage metrics (#6, `packbuild coverage`, GHS-POP) replace them once packs exist.

## Coverage, measured (2026-12-16)

Measured by `python -m packbuild.admin2` (placewise `packbuild/admin2/`) with packbuild coverage's
definitions: 34.6 million 2 km cells of GHS-POP 2020 land, each counted in the country the engine
answers (de facto), population- and land-weighted (`packbuild/coverage/metrics.py`). Every
candidate is read from the archive; the generated per-country table, with each country's chosen
source, licence and share, is `coverage/computed/admin2-sources.md` (JSON beside it).

| Admin 2 answered by | Population | Land |
|---|---|---|
| **today's packs** (usa/counties, can/cd, ind/districts; coverage 2026.11.1) | **22.5%** | 16.2% |
| national portals (USA, CAN, IND India Post, JPN, DEU, FRA, GBR, AUS, TWN) | 27.4% | 23.0% |
| COD-AB, national/IGO/NGO upstreams (157 countries) | 71.4% | 70.7% |
| geoBoundaries, accepted files (11 countries) | 2.4% | 1.5% |
| **any publishable today (`attr`)** | **75.9%** | **72.7%** |
| **each country's chosen source, publishable today** | **75.7%** | |
| COD-AB FAO contributions, publish-blocked (CHN, MAR, CUB, TJK; also JPN, GHA, UZB, which have better sources) | 21.1% | 8.0% |
| **attr + blocked**, were CHN/MAR/CUB/TJK signed off | **94.6%** | **79.9%** |
| each country's chosen source, blocked included | 94.4% | 79.5% |
| every candidate, refused ones included (GADM, SALB, OSM-derived COD-AB; geoBoundaries CHN) | 98.8% | 95.8% |
| local-language names, `attr` | 60.5% | |

So the sources chosen here take admin 2 from **22.5% of the world's people today to 75.7%**
with nothing blocked, and to **94.4%** once the maintainer signs off COD-AB's FAO contributions
(China alone is 18.0 points). Countries over a million people with no publishable admin 2:
Russia (148 M), Iran (87 M), Algeria (43 M), Jordan, the UAE, Israel, Hong Kong, Nicaragua,
Turkmenistan, El Salvador, Somaliland, Georgia, Albania, Guinea-Bissau, Kosovo, Trinidad and
Tobago and Mauritius (together 352 M, 4.5%; Mauritius has no admin 2 at all). For all of them except the UAE, El Salvador,
Somaliland, Trinidad and Tobago and Mauritius, OpenStreetMap is the `-sa` fallback
(`osm-sa-study.md`). The earlier estimate on Natural Earth's populations (76.6% / 95.5%) agrees
to within a point.

National portals for the largest gaps, searched 2026-12-15/16 (terms quoted in the second-pass
table below): nothing publishable for Russia, Iran, Algeria, Jordan, Nicaragua, Turkmenistan,
Georgia, Albania, Kosovo, Suriname, Montenegro or Brunei (unreachable hosts, non-commercial or
login-gated terms, or nothing published).

### Second pass: national portals for the gaps (2026-12-16)

| Country | Product (publisher) | Terms | Verdict |
|---|---|---|---|
| RUS | none official; the public cadastral map (Rosreestr) | "exclusively for non-commercial use"; rosstat.gov.ru/opendata TLS error, nspd.gov.ru timeout | nothing; OSM `-sa` |
| IRN | none (Statistical Centre and NCC hosts unreachable); HDX COD-AB IRN is OSM | HDX caveat: "derived from OpenStreetMap under ODbL 1.0 … not compatible with CC BY-IGO" | OSM `-sa` |
| DZA | none (ons.dz certificate error, inct.mil.dz DNS failure); COD-AB DZA is OSM | - | OSM `-sa` |
| JOR | none (data.gov.jo DNS failure); COD-AB JOR is SALB | - | gap |
| ARE | Abu Dhabi SDI "Municipality" | "For use by Abu Dhabi government entities only" | refused |
| ISR | CBS statistical areas 2011 (geo-layers, 2017-2020 editions) | CBS Open License v2.1 (attribution, no official-status suggestion) | attribution-only but **statistical areas, not admin 2**, and "not a basis for reconstructing boundaries"; candidate for a later analysis |
| GEO, XKX | Global Map (NAPR 2013; Kosovo Cadastral Agency 2011) | "redistribution, or commercial use is not allowed without prior permission" / academic use | refused |
| ALB | ASIG geoportal | login (CAS) | refused (registration) |
| TTO | Caribbean Marine Atlas regional corporations | "No License Provided" | refused (none) |
| MUS | COD-AB MUS (Statistics Mauritius) | CC BY 3.0 IGO | admin 1 only (12 districts): Mauritius has no admin 2 |
| MLT | COD-AB MLT (Malta Planning Authority, 2026-12-06) | CC BY 3.0 IGO | 68 local councils as **admin 1**: Malta has no admin 2 |
| SGP | URA Master Plan 2019 planning areas (data.gov.sg) | Singapore Open Data Licence v1.0: "You shall indemnify the Agency …" | refused (indemnity) |
| KOR (upgrade) | SGIS boundaries, Statistics Korea (data.go.kr 15129688), 2025 Q2, 269 MB, no login | "이용허락범위 제한 없음" (no limit on scope of use) | candidate: needs an analysis of KOGL Type 0; COD-AB KOR already answers 96.8% |
| MEX (upgrade) | INEGI Marco Geoestadístico 2024, 3.3 GB (`794551132173_s.zip`) | Términos de Libre Uso (accepted) | candidate: COD-AB MEX (INEGI 2020) already answers 99.7%; the 2024 edition adds local names and currency at 3.3 GB of archive |

## Large markets

| Country | Chosen | Licence | Levels | Date | Alternative considered |
|---|---|---|---|---|---|
| JPN Japan | `mlit-ksj-n03` | CC-BY-4.0 | prefectures, municipalities (1,900+ incl. wards) | 2026-01-01 | COD-AB JPN (1,892 admin 2, FAO, provenance unstated); geoBoundaries ADM2 is OSM (CC BY-SA 2.0) |
| KOR South Korea | `ocha-cod-ab` | CC-BY-3.0-IGO | adm1 17, adm2 250 | 2023-04-15 | Korean national boundaries (NGII / 국토지리정보원, 행정안전부) under KOGL Type 1 sit behind VWorld or SGIS logins (registration), not analysed; COD-AB's upstream gisdeveloper.co.kr is a third-party redistribution of them |
| BRA Brazil | `ocha-cod-ab` | CC-BY-3.0-IGO | adm1 27, adm2 5572 | 2020-09-30 | IBGE Malhas Municipais 2024 (5,571 municípios; IBGE's terms allow reuse with citation; licence not yet analysed); COD-AB is IBGE's 2020 edition |
| MEX Mexico | `ocha-cod-ab` | CC-BY-3.0-IGO | adm1 32, adm2 2457 | 2020-06-23 | INEGI Marco Geoestadístico 2024 (Términos de Libre Uso de la Información del INEGI, attribution-type; not yet analysed); COD-AB is INEGI 2020 |
| DEU Germany | `bkg-vg250` | DL-DE-BY-2.0 | Länder, Kreise (400), Gemeinden | 2026-01-01 | COD-AB DEU (EuroGeographics, 2024) |
| FRA France | `ign-admin-express` | etalab-2.0 | régions, départements (101), arrondissements, communes | 2026-01-01 | COD-AB FRA (EuroGeographics) |
| GBR United Kingdom | `ons-lad` | OGL-UK-3.0 | local authority districts (361) | 2025-12 | COD-AB GBR (EuroGeographics, 176 admin 2) |
| AUS Australia | `abs-asgs` | CC-BY-4.0 | states (2021), LGAs (~550, 2025) | 2025 | COD-AB AUS (ABS via FAO, 2026) |
| IDN Indonesia | `ocha-cod-ab` | CC-BY-3.0-IGO | adm1 34, adm2 522, adm3 7069, adm4 81912 | 2020-04-08 | BIG Ina-Geoportal 'Batas Wilayah' (licence not stated in English; not analysed); COD-AB is BPS 2020 with admin 3 and 4 |

Archived for the large markets: N03 (JPN), VG250 (DEU), ADMIN EXPRESS (FRA), ONS LAD (GBR), ABS LGA and STE (AUS), and the COD-AB country files for KOR, BRA, MEX and IDN. See each source's record for hashes.

## Per-country table

Columns: population (millions, NE), the chosen source, its licence and family, the levels it has, the source date, and the download (COD-AB: country dataset `cod-ab-<iso3>` on HDX with its Shapefile size; it is also inside the archived `global_admin2`). Gaps give the reason.

| ISO3 | Country | Pop (M) | Best licensable admin 2 | Licence | Family | Levels | Date | Download, size / reason |
|---|---|---|---|---|---|---|---|---|
| ABW | Aruba | 0.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 55 | 2023-08-31 | cod-ab-abw, 0.4 MB; upstream: Center for International Earth Science Information Network (CIESIN) - Columbia University |
| AFG | Afghanistan | 38.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 34, adm2 457 | 2026-06-01 | cod-ab-afg, 25.3 MB; upstream: Afghanistan Land Authority (ARAZI), General Statistics and Information Authority (GSIA) |
| AGO | Angola | 31.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 21, adm2 326 | 2026-01-02 | cod-ab-ago, 34.8 MB; upstream: WFP CO |
| AIA | Anguilla | 0.0 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| ALA | Åland | 0.0 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| ALB | Albania | 2.9 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: CC-BY-2.5 (attribution, licence not analysed) |
| AND | Andorra | 0.1 | *share-alike only* | - | - | - | - | COD-AB: OpenStreetMap upstream (ODbL); geoBoundaries: no ADM2 |
| ARE | United Arab Emirates | 9.8 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| ARG | Argentina | 44.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 24, adm2 526 | 2020-05-04 | cod-ab-arg, 38.7 MB; upstream: Instituto Geografico Nacional and UNHCR |
| ARM | Armenia | 3.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 11, adm2 39 | 2014-10-01 | cod-ab-arm, 0.5 MB; upstream: Government of Armenia (various agencies - see metadata) |
| ASM | American Samoa | 0.1 | *none* | - | - | - | - | COD-AB: UN SALB upstream, refused (non-commercial, `licences/LicenseRef-UN-SALB-Terms-of-Use.md`); geoBoundaries: no ADM2 |
| ATA | Antarctica | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| ATF | Fr. S. Antarctic Lands | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| ATG | Antigua and Barb. | 0.1 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| AUS | Australia | 25.4 | `abs-asgs` | CC-BY-4.0 | attribution | states (2021), LGAs (~550, 2025) | 2025 | abs.gov.au LGA_2025_AUST_GDA2020.zip + STE_2021 |
| AUT | Austria | 8.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 9, adm2 94, adm3 2093 | 2024-12-02 | cod-ab-aut, 13.1 MB; upstream: Federal Office of Metrology and Surveying |
| AZE | Azerbaijan | 10.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 14, adm2 74 | 2015-01-01 | cod-ab-aze, 1.1 MB; upstream: FAO GAUL 2015 |
| BDI | Burundi | 11.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 42, adm3 462, adm4 3067 | 2026-07-07 | cod-ab-bdi, 152.9 MB; upstream: Bureau de Centralisation de Géomatique (BCG) |
| BEL | Belgium | 11.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 3, adm2 11, adm3 43, adm4 580 | 2026-12-06 | cod-ab-bel, 2.8 MB; upstream: National Geographic Institute |
| BEN | Benin | 11.8 | `geoboundaries-pd` | LicenseRef-public-domain | public-domain | adm2 77 | 2007 | geoBoundaries gbOpen ADM2, 0.4 MB; upstream: Map Maker Ltd., Stanford earthworks |
| BFA | Burkina Faso | 20.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 17, adm2 47, adm3 351 | 2020-03-23 | cod-ab-bfa, 29.6 MB; upstream: Institut Geographique Burkina (IGB) |
| BGD | Bangladesh | 163.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 64, adm3 507 | 2010-01-01 | cod-ab-bgd, 25.4 MB; upstream: Bangladesh Bureau of Statistics (BBS) |
| BGR | Bulgaria | 7.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 28, adm2 265 | 2022-10-18 | cod-ab-bgr, 3.6 MB; upstream: UNICEF |
| BHR | Bahrain | 1.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 4, adm2 180, adm3 499 | 2026-11-16 | cod-ab-bhr, 0.7 MB; upstream: Bahrain Ministry of Municipalities Affairs & Urban Planning |
| BHS | Bahamas | 0.4 | *share-alike only* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: ODbL-1.0 (share-alike) |
| BIH | Bosnia and Herz. | 3.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 3, adm2 12, adm3 143 | 2018-01-01 | cod-ab-bih, 1.6 MB; upstream: Federal Administration for Geodetic and Real Property Affairs |
| BJN | Bajo Nuevo Bank | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| BLM | St-Barthélemy | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| BLR | Belarus | 9.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 7, adm2 119 | 2019-07-30 | cod-ab-blr, 1.1 MB; upstream: UNICEF |
| BLZ | Belize | 0.4 | *none* | - | - | - | - | COD-AB: geoBoundaries upstream; geoBoundaries: LicenseRef-public-domain (public-domain, doubtful provenance: geoBoundaries, Wikipedia) |
| BMU | Bermuda | 0.1 | *share-alike only* | - | - | - | - | COD-AB: OpenStreetMap upstream (ODbL); geoBoundaries: no ADM2 |
| BOL | Bolivia | 11.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 9, adm2 112, adm3 342 | 2023-01-01 | cod-ab-bol, 19.0 MB; upstream: Ministry of Development Planning |
| BRA | Brazil | 211.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 27, adm2 5572 | 2020-09-30 | cod-ab-bra, 21.8 MB; upstream: Instituto Brasileiro de Geografia e Estatística (IBGE) |
| BRB | Barbados | 0.3 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| BRN | Brunei | 0.4 | *none* | - | - | - | - | COD-AB: UN SALB upstream, refused (non-commercial, `licences/LicenseRef-UN-SALB-Terms-of-Use.md`); geoBoundaries: LicenseRef-public-domain (public-domain, doubtful provenance: geoBoundaries, Wikimedia Commons; credit to user 'Rarelibra') |
| BRT | Bir Tawil | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| BTN | Bhutan | 0.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 20, adm2 205 | 2020-01-01 | cod-ab-btn, 2.8 MB; upstream: OCHA ROAP |
| BWA | Botswana | 2.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 17, adm2 28, adm3 519 | 2021-05-18 | cod-ab-bwa, 1.0 MB; upstream: UNFPA |
| CAF | Central African Rep. | 4.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 20, adm2 85 | 2003-01-01 | cod-ab-caf, 1.5 MB; upstream: ICASEES |
| CAN | Canada | 37.6 | `statcan-boundaries-2021` | LicenseRef-StatCan-Open-Licence | attribution | provinces, census divisions (293) - already shipped | 2021 | already in can pack |
| CHE | Switzerland | 8.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 26, adm2 143, adm3 2144 | 2024-01-01 | cod-ab-che, 4.5 MB; upstream: Federal Office of Topography |
| CHL | Chile | 19.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 16, adm2 56, adm3 345 | 2018-09-05 | cod-ab-chl, 206.0 MB; upstream: La Biblioteca del Congreso Nacional de Chile (BCN) |
| CHN | China | 1397.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 31, adm2 358 | 2024-02-22 | cod-ab-chn, 8.5 MB; upstream: HDX COD-AB (OCHA) (**provenance flagged**) |
| CIV | Côte d'Ivoire | 25.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 33, adm2 108, adm3 510 | 2018-08-06 | cod-ab-civ, 6.4 MB; upstream: Comité National de Télédétection et d'Information Géographique (CNTIG) |
| CMR | Cameroon | 25.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 58, adm3 360 | 1987-08-22 | cod-ab-cmr, 5.9 MB; upstream: Institut National de Cartographie (INC) |
| CNM | Cyprus U.N. Buffer Zone | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| COD | Dem. Rep. Congo | 86.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 26, adm2 165, adm3 519, adm4 9566 | 2026-08-19 | cod-ab-cod, 337.6 MB; upstream: GRID3 (CIESIN, Columbia University) and Ministère de la Santé Publique, Hygiène et Prévention (MSPHP), Democratic Republic of the Congo; modified with WHO |
| COG | Congo | 5.4 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 12, adm2 102, adm3 83 | 2017-07-06 | cod-ab-cog, 2.4 MB; upstream: GAUL revised by WFP; WFP CO (OPERATIONAL) |
| COK | Cook Is. | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| COL | Colombia | 50.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 33, adm2 1122 | 2019-12-01 | cod-ab-col, 107.3 MB; upstream: Departamento Administrativo Nacional de Estadística (DANE) |
| COM | Comoros | 0.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 3, adm2 17, adm3 55 | 2019-12-05 | cod-ab-com, 0.9 MB; upstream: Comoros National Disaster Management Agency (COSEP-Centre des secours et de la protection civil) |
| CPV | Cabo Verde | 0.5 | `geoboundaries-igo` | CC-BY-3.0-IGO | attribution | adm2 32 | 2020 | geoBoundaries gbOpen ADM2, 9.2 MB; upstream: OCHA ROWCA, OCHA ROWCA |
| CRI | Costa Rica | 5.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 7, adm2 84, adm3 492 | 2022-06-21 | cod-ab-cri, 43.0 MB; upstream: Costa Rica National Statistics Office (NSO) |
| CUB | Cuba | 11.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 16, adm2 168 | 2026-01-22 | cod-ab-cub, 2.4 MB; upstream: HDX COD-AB (OCHA) (**provenance flagged**) |
| CUW | Curaçao | 0.2 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| CYM | Cayman Is. | 0.1 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| CYN | N. Cyprus | 0.3 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| CYP | Cyprus | 1.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 6, adm2 538 | 2018-09-03 | cod-ab-cyp, 2.4 MB; upstream: Department of Lands and Surveys |
| CZE | Czechia | 10.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 14, adm2 77, adm3 6258 | 2022-10-01 | cod-ab-cze, 16.2 MB; upstream: Land Survey Office |
| DEU | Germany | 83.1 | `bkg-vg250` | DL-DE-BY-2.0 | attribution | Länder, Kreise (400), Gemeinden | 2026-01-01 | daten.gdz.bkg.bund.de vg250_01-01.utm32s.gpkg.ebenen.zip (71 MB) |
| DJI | Djibouti | 1.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 6, adm2 23, adm3 93 | 2023-01-23 | cod-ab-dji, 0.3 MB; upstream: DISED |
| DMA | Dominica | 0.1 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| DNK | Denmark | 5.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 99, adm3 2166 | 2026-12-06 | cod-ab-dnk, 67.8 MB; upstream: Danish Ministry of Energy, Utilities and Climate / Agency for Climate Data |
| DOM | Dominican Rep. | 10.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 32, adm3 155, adm4 386 | 2017-09-06 | cod-ab-dom, 23.2 MB; upstream: Oficina Nacional de Estadística |
| DZA | Algeria | 43.1 | *share-alike only* | - | - | - | - | COD-AB: OpenStreetMap upstream (ODbL); geoBoundaries: LicenseRef-public-domain (public-domain, doubtful provenance: geoBoundaries, Wikimedia Commons) |
| ECU | Ecuador | 17.4 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 25, adm2 224, adm3 1040 | 2017-05-30 | cod-ab-ecu, 49.6 MB; upstream: INEC - Instituto Nacional de Estadística y Censos |
| EGY | Egypt | 100.4 | `geoboundaries-igo` | CC-BY-3.0-IGO | attribution | adm2 365 | 2020 | geoBoundaries gbOpen ADM2, 6.6 MB; upstream: OCHA ROMENA/HDX, Central Agency for Public Mobilization and Statistics (CAPMAS) |
| ERI | Eritrea | 6.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 6, adm2 58 | 2020-04-29 | cod-ab-eri, 3.4 MB; upstream: OCHA ROSEA |
| ESB | Dhekelia | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| ESH | W. Sahara | 0.6 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| ESP | Spain | 47.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 19, adm2 52, adm3 8212 | 2024-12-31 | cod-ab-esp, 48.5 MB; upstream: CNIG |
| EST | Estonia | 1.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 15, adm2 79 | 2018-01-01 | cod-ab-est, 36.3 MB; upstream: Land and Spatial Developement Board |
| ETH | Ethiopia | 112.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 15, adm2 107, adm3 1148 | 2023-08-01 | cod-ab-eth, 21.1 MB; upstream: CSA (Central Statistics Agency) + Regional Bureau of Finance and Economic Development (BoFED) |
| FIN | Finland | 5.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 18, adm2 293 | 2021-01-01 | cod-ab-fin, 1.4 MB; upstream: National Land Survey of Finland |
| FJI | Fiji | 0.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 4, adm2 15, adm3 86 | 2017-01-01 | cod-ab-fji, 18.7 MB; upstream: POPGIS, Fiji Islands Bureau of Statistics, Pacific Catastrophe Risk Assessment and Financing Initiative (PCRAFI) |
| FLK | Falkland Is. | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| FRA | France | 67.1 | `ign-admin-express` | etalab-2.0 | attribution | régions, départements (101), arrondissements, communes | 2026-01-01 | data.geopf.fr ADMIN-EXPRESS-COG-CARTO 4.0 GPKG 2026-01-01 (.7z) |
| FRO | Faeroe Is. | 0.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 6, adm2 29 | 2026-12-06 | cod-ab-fro, 0.1 MB; upstream: Dataset is provided by Denmark |
| FSM | Micronesia | 0.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 4, adm2 75 | 2019-06-17 | cod-ab-fsm, 2.2 MB; upstream: Federated States of Micronesia Division of Statistics,  2010 Census of Population and Housing and Secretariat of the Pacific Community, Statistics for Development Division |
| GAB | Gabon | 2.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 9, adm2 48 | 2026-06-01 | cod-ab-gab, 1.4 MB; upstream: INC Gabon (Institut National de Cartographie) |
| GBR | United Kingdom | 66.8 | `ons-lad` | OGL-UK-3.0 | attribution | local authority districts (361) | 2025-12 | ONS hub item 54b2a8f8... GeoJSON (14 MB) |
| GEO | Georgia | 3.7 | *none* | - | - | - | - | COD-AB: UN SALB upstream, refused (non-commercial, `licences/LicenseRef-UN-SALB-Terms-of-Use.md`); geoBoundaries: LicenseRef-public-domain (public-domain, doubtful provenance: geoBoundaries, Wikimedia Commons) |
| GGY | Guernsey | 0.1 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| GHA | Ghana | 30.4 | `geoboundaries` | CC-BY-4.0 | attribution | adm2 260 | 2019 | geoBoundaries gbOpen ADM2, 23.7 MB; upstream: USAID Ghana HPNO, Ghana Statistical Service |
| GIB | Gibraltar | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| GIN | Guinea | 12.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 34, adm3 340 | 2017-08-03 | cod-ab-gin, 1.8 MB; upstream: World Food Programme |
| GMB | Gambia | 2.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 49, adm3 115 | 2022-08-17 | cod-ab-gmb, 0.6 MB; upstream: Gambia National Disaster Management Agency (NDMA) |
| GNB | Guinea-Bissau | 1.9 | *share-alike only* | - | - | - | - | COD-AB: UN SALB upstream, refused (non-commercial, `licences/LicenseRef-UN-SALB-Terms-of-Use.md`); geoBoundaries: ODbL-1.0 (share-alike) |
| GNQ | Eq. Guinea | 1.4 | `geoboundaries` | CC-BY-4.0 | attribution | adm2 31 | 2013 | geoBoundaries gbOpen ADM2, 0.6 MB; upstream: World Resources Institute, Congo Forest Basin Atlas |
| GRC | Greece | 10.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 14, adm3 333 | 2022-01-01 | cod-ab-grc, 20.4 MB; upstream: Hellenic Military Geographical Service |
| GRD | Grenada | 0.1 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| GRL | Greenland | 0.1 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| GTM | Guatemala | 16.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 22, adm2 342 | 2019-02-15 | cod-ab-gtm, 2.7 MB; upstream: Coordinadora Nacional Para La Reducción De Desastres |
| GUM | Guam | 0.2 | `geoboundaries-pd` | LicenseRef-public-domain | public-domain | adm2 19 | 2021 | geoBoundaries gbOpen ADM2, 0.1 MB; upstream: United States Census Bureau, MAF/TIGER |
| GUY | Guyana | 0.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 27 | 2021-06-23 | cod-ab-guy, 0.7 MB; upstream: DEVInfo LAC project |
| HKG | Hong Kong | 7.5 | *none* | - | - | - | - | HKSAR open data terms refused (indemnity, no adaptation right; `licences/LicenseRef-HKSAR-Open-Data-Terms.md`); COD-AB: none; geoBoundaries: no ADM2 |
| HMD | Heard I. and McDonald Is. | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| HND | Honduras | 9.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 18, adm2 298 | 2015-06-25 | cod-ab-hnd, 59.3 MB; upstream: Sistema Nacional de Información Territorial (SINIT), Secretaria Técnica de Planificación y Cooperación Externa (SEPLAN), 2010 |
| HRV | Croatia | 4.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 21, adm2 556 | 2026-12-06 | cod-ab-hrv, 42.4 MB; upstream: State Geodetic Administration of the Republic of Croatia |
| HTI | Haiti | 11.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 140, adm3 570 | 1987-03-29 | cod-ab-hti, 2.8 MB; upstream: Centre National de l'Information Géo-Spatiale (CNIGS) |
| HUN | Hungary | 9.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 20, adm2 197 | 2022-03-09 | cod-ab-hun, 2.1 MB; upstream: OSM |
| IDN | Indonesia | 270.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 34, adm2 522, adm3 7069, adm4 81912 | 2020-04-08 | cod-ab-idn, 465.9 MB; upstream: Badan Pusat Statistik (BPS - Statistics Indonesia) |
| IMN | Isle of Man | 0.1 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| IND | India | 1366.4 | `indiapost-pincode-directory` | LicenseRef-GODL-India | attribution | states, districts (India Post, since data 2026.12; 56 newer districts missing: `ind-districts.md`) | 2024 | already in ind pack (LGD); COD-AB IND archived for GAUL's disputed-unit geometries (not India's view: `maritime-and-official-views.md`) |
| IOT | Br. Indian Ocean Ter. | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| IRL | Ireland | 4.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 31, adm2 166, adm3 3455 | 2025-06-01 | cod-ab-irl, 17.0 MB; upstream: Lands Ireland |
| IRN | Iran | 82.9 | *share-alike only* | - | - | - | - | COD-AB: OpenStreetMap upstream (ODbL); geoBoundaries: ODbL-1.0 (share-alike) |
| IRQ | Iraq | 39.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 18, adm2 101, adm3 294 | 2019-06-05 | cod-ab-irq, 1.7 MB; upstream: Iraq Central Statistics Office |
| ISL | Iceland | 0.4 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 62 | 2026-01-07 | cod-ab-isl, 16.9 MB; upstream: Landmælingar Íslands |
| ISR | Israel | 9.1 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: CC0-1.0 (public-domain, doubtful provenance: geoBoundaries, Wikimedia Commons) |
| ITA | Italy | 60.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 20, adm2 107, adm3 7896 | 2024-12-10 | cod-ab-ita, 62.4 MB; upstream: Italian Military Geographic Institute |
| JAM | Jamaica | 2.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 14, adm2 131, adm3 775 | 2017-09-09 | cod-ab-jam, 3.0 MB; upstream: Jamaica Social Development Commission (sdc.gov.jm) |
| JEY | Jersey | 0.1 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| JOR | Jordan | 10.1 | *none* | - | - | - | - | COD-AB: UN SALB upstream, refused (non-commercial, `licences/LicenseRef-UN-SALB-Terms-of-Use.md`); geoBoundaries: LicenseRef-public-domain (public-domain, doubtful provenance: geoBoundaries, Wikimedia Commons) |
| JPN | Japan | 126.3 | `mlit-ksj-n03` | CC-BY-4.0 | attribution | prefectures, municipalities (1,900+ incl. wards) | 2026-01-01 | nlftp.mlit.go.jp N03-20260101_GML.zip (632 MB 2025 / 766 MB 2026) |
| KAS | Siachen Glacier | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| KAZ | Kazakhstan | 18.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 20, adm2 218 | 2023-01-05 | cod-ab-kaz, 5.7 MB; upstream: UNHCR from Open Street Map |
| KEN | Kenya | 52.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 47, adm2 290 | 2018-07-03 | cod-ab-ken, 5.9 MB; upstream: IEBC |
| KGZ | Kyrgyzstan | 6.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 9, adm2 55 | 2018-11-21 | cod-ab-kgz, 2.2 MB; upstream: Ministry of Emergency Situations of the Kyrgyz Republic |
| KHM | Cambodia | 16.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 25, adm2 203, adm3 1646 | 2023-01-17 | cod-ab-khm, 9.4 MB; upstream: MLMUPC revised by WFP RBB |
| KIR | Kiribati | 0.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 3, adm2 36 | 2020-01-13 | cod-ab-kir, 1.4 MB; upstream: Secretariat of the Pacific Community, Statistics for Development Division (kiribati.popgis.spc.int) |
| KNA | St. Kitts and Nevis | 0.1 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| KOR | South Korea | 51.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 17, adm2 250 | 2023-04-15 | cod-ab-kor, 8.1 MB; upstream: gisdeveloper.co.kr |
| KOS | Kosovo | 1.8 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| KWT | Kuwait | 4.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 6, adm2 177 | 2026-10-27 | cod-ab-kwt, 0.6 MB; upstream: Public Authority for Civil Information (PACI) |
| LAO | Laos | 7.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 18, adm2 148 | 2019-01-01 | cod-ab-lao, 3.9 MB; upstream: National Geographic Department (NGD) |
| LBN | Lebanon | 6.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 26, adm3 1609 | 2014-05-02 | cod-ab-lbn, 9.5 MB; upstream: Council for Development and Reconstruction (CDR) |
| LBR | Liberia | 4.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 15, adm2 136 | 2017-12-27 | cod-ab-lbr, 1.4 MB; upstream: UNMIL |
| LBY | Libya | 6.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 3, adm2 22 | 2018-11-13 | cod-ab-lby, 0.6 MB; upstream: UNITAR-UNOSAT, Libyan Bureau of Statistics, WFP, and Global Logistics Cluster, International Organisation for Migration (IOM) |
| LCA | Saint Lucia | 0.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 547 | 2019-05-01 | cod-ab-lca, 5.2 MB; upstream: Department of Physical Planning |
| LIE | Liechtenstein | 0.0 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| LKA | Sri Lanka | 21.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 9, adm2 25, adm3 339, adm4 14043 | 2022-08-02 | cod-ab-lka, 134.1 MB; upstream: Survey Department of Sri Lanka (http://www.survey.gov.lk) |
| LSO | Lesotho | 2.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 78 | 2019-01-08 | cod-ab-lso, 3.0 MB; upstream: FAO and the Ministry of Local Government 2016 |
| LTU | Lithuania | 2.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 60, adm3 542 | 2024-07-31 | cod-ab-ltu, 4.0 MB; upstream: Construction Sector Development Agency, public enterprise |
| LUX | Luxembourg | 0.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 12, adm2 100 | 2023-09-01 | cod-ab-lux, 0.4 MB; upstream: Administration of the Cadastre and Topography |
| LVA | Latvia | 1.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 43, adm2 592 | 2021-07-01 | cod-ab-lva, 5.9 MB; upstream: Latvian Geospatial Information Agency |
| MAC | Macao | 0.6 | *none* | - | - | - | - | no geospatial open data (`china-family.md`); COD-AB: none; geoBoundaries: no ADM2 |
| MAF | St-Martin | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| MAR | Morocco | 36.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 69 | 2024-01-03 | cod-ab-mar, 6.6 MB; upstream: HDX COD-AB (OCHA) (**provenance flagged**) |
| MCO | Monaco | 0.0 | *share-alike only* | - | - | - | - | COD-AB: OpenStreetMap upstream (ODbL); geoBoundaries: ODbL-1.0 (share-alike) |
| MDA | Moldova | 2.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 37, adm2 982 | 2016-01-01 | cod-ab-mda, 3.4 MB; upstream: Institute of Geodesy, Engineering Research and Cadastre |
| MDG | Madagascar | 27.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 24, adm2 120, adm3 1645, adm4 17465 | 2009-08-01 | cod-ab-mdg, 58.6 MB; upstream: Bureau National de Gestion des Risuqes et Catastrphe (BNGRC) |
| MDV | Maldives | 0.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 21, adm2 1556 | 2024-01-01 | cod-ab-mdv, 3.9 MB; upstream: Government of the republic of Maldives |
| MEX | Mexico | 127.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 32, adm2 2457 | 2020-06-23 | cod-ab-mex, 74.1 MB; upstream: Instituto Nacional de Estadística y Geografía (INEGI) |
| MHL | Marshall Is. | 0.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 25, adm2 148 | 2025-09-12 | cod-ab-mhl, 0.4 MB; upstream: UNICEF |
| MKD | North Macedonia | 2.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 80, adm2 1785 | 2024-06-30 | cod-ab-mkd, 5.1 MB; upstream: Agency for Real Estate Cadastre |
| MLI | Mali | 19.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 20, adm2 160 | 2025-02-20 | cod-ab-mli, 1.3 MB; upstream: Mali Institut Géographique  (IGM) |
| MLT | Malta | 0.5 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| MMR | Myanmar | 54.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 18, adm2 80, adm3 330 | 2024-03-11 | cod-ab-mmr, 10.7 MB; upstream: Myanmar Information Management Unit (MIMU) |
| MNE | Montenegro | 0.6 | *share-alike only* | - | - | - | - | COD-AB: OpenStreetMap upstream (ODbL); geoBoundaries: no ADM2 |
| MNG | Mongolia | 3.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 22, adm2 339 | 2020-10-26 | cod-ab-mng, 3.8 MB; upstream: National Statistical Office of Mongolia |
| MNP | N. Mariana Is. | 0.1 | `geoboundaries-pd` | LicenseRef-public-domain | public-domain | adm2 4 | 2021 | geoBoundaries gbOpen ADM2, 0.1 MB; upstream: United States Census Bureau, MAF/TIGER |
| MOZ | Mozambique | 30.4 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 11, adm2 161, adm3 457, adm4 1712 | 2017-01-01 | cod-ab-moz, 56.2 MB; upstream: INE- Instituto Nacional de Estatisca
  |
| MRT | Mauritania | 4.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 15, adm2 63, adm3 238 | 2026-01-16 | cod-ab-mrt, 1.2 MB; upstream: OCHA (FISS) |
| MSR | Montserrat | 0.0 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| MUS | Mauritius | 1.3 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| MWI | Malawi | 18.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 3, adm2 32, adm3 432 | 2025-04-24 | cod-ab-mwi, 20.8 MB; upstream: OCHA (WFP CO) |
| MYS | Malaysia | 31.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 16, adm2 144 | 2021-01-01 | cod-ab-mys, 5.9 MB; upstream: UNHCR |
| NAM | Namibia | 2.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 14, adm2 121 | 2023-01-17 | cod-ab-nam, 3.7 MB; upstream: NSA |
| NCL | New Caledonia | 0.3 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| NER | Niger | 23.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 67, adm3 266 | 2006-01-01 | cod-ab-ner, 1.0 MB; upstream: IGNN |
| NFK | Norfolk Island | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| NGA | Nigeria | 201.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 37, adm2 774, adm3 714 | 1996-10-01 | cod-ab-nga, 6.3 MB; upstream: Office for the Surveyor General of the Federation of Nigeria (OSGOF), Ehealth, United Nations Cartographic Section (UNCS) |
| NIC | Nicaragua | 6.5 | *share-alike only* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: ODbL-1.0 (share-alike) |
| NIU | Niue | 0.0 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| NLD | Netherlands | 17.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 12, adm2 342 | 2020-01-01 | cod-ab-nld, 1.0 MB; upstream: Cadastre, Land Registry and Mapping Agency |
| NOR | Norway | 5.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 15, adm2 357 | 2024-12-31 | cod-ab-nor, 4.9 MB; upstream: Norwegian Mapping Authority |
| NPL | Nepal | 28.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 7, adm2 77, adm3 775 | 2024-01-01 | cod-ab-npl, 25.4 MB; upstream: Survey Department of Nepal (http://ngiip.gov.np/index.php), UN Resident Coordinators Office in Nepal (https://un.org.np/) |
| NRU | Nauru | 0.0 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| NZL | New Zealand | 4.9 | `geoboundaries` | CC-BY-4.0 | attribution | adm2 88 | 2021 | geoBoundaries gbOpen ADM2, 37.4 MB; upstream: Stats NZ |
| OMN | Oman | 5.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 11, adm2 63 | 2023-01-08 | cod-ab-omn, 1.0 MB; upstream: National Centre for Statistics and Information (NCSI), Sultanate of Oman |
| PAK | Pakistan | 216.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 32, adm3 139, adm4 520 | 2024-09-11 | cod-ab-pak, 15.8 MB; upstream: WFP CO |
| PAN | Panama | 4.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 13, adm2 76 | 2023-04-15 | cod-ab-pan, 5.8 MB; upstream: Instituto Nacional de Estadística y Censo |
| PCN | Pitcairn Is. | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| PER | Peru | 32.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 25, adm2 196, adm3 1873 | 2015-07-24 | cod-ab-per, 40.3 MB; upstream: Instituto Geográfico Nacional - IGN |
| PGA | Spratly Is. | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| PHL | Philippines | 108.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 17, adm2 88, adm3 1641, adm4 42047 | 2018-02-09 | cod-ab-phl, 114.0 MB; upstream: National Mapping and Resource Information Authority (NAMRIA), Philippines Statistics Authority (PSA) |
| PLW | Palau | 0.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 16, adm2 77 | 2025-09-12 | cod-ab-plw, 0.2 MB; upstream: UNICEF |
| PNG | Papua New Guinea | 8.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 22, adm2 87, adm3 326 | 2019-05-10 | cod-ab-png, 6.6 MB; upstream: Papua New Guinea National Statistics Office |
| POL | Poland | 38.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 16, adm2 380, adm3 2477 | 2024-01-01 | cod-ab-pol, 24.2 MB; upstream: Head Office of Geodesy and Cartography |
| PRI | Puerto Rico | 3.2 | `geoboundaries-pd` | LicenseRef-public-domain | public-domain | adm2 78 | 2021 | geoBoundaries gbOpen ADM2, 0.6 MB; upstream: United States Census Bureau, MAF/TIGER |
| PRK | North Korea | 25.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 11, adm2 179 | 2008-01-01 | cod-ab-prk, 1.4 MB; upstream: World Food Programme |
| PRT | Portugal | 10.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 29, adm2 308, adm3 3092 | 2024-02-26 | cod-ab-prt, 39.0 MB; upstream: Directorate General for Territory |
| PRY | Paraguay | 7.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 18, adm2 263, adm3 7994 | 2022-01-01 | cod-ab-pry, 61.8 MB; upstream: Dirección General de Estadísticas, Encuestas y Censos (DGEEC), INE: Instituto Nacionel de Estadistica Paraguay  |
| PSE | Palestine | 4.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 2, adm2 16 | 1995-09-28 | cod-ab-pse, 0.5 MB; upstream: Palestinian Authority Ministry of Planning |
| PYF | Fr. Polynesia | 0.3 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| QAT | Qatar | 2.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 90, adm3 781 | 2015-11-30 | cod-ab-qat, 12.3 MB; upstream: Qatar planning and statistics authority |
| ROU | Romania | 19.4 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 42 | 2022-03-09 | cod-ab-rou, 7.7 MB; upstream: ANCPI - Agenția Națională de Cadastru și publicitate imobiliară |
| RUS | Russia | 144.4 | *share-alike only* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: ODbL-1.0 (share-alike) |
| RWA | Rwanda | 12.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 30, adm3 416 | 2018-09-27 | cod-ab-rwa, 11.9 MB; upstream: National Institute of Statistics of Rwanda (NISR). |
| SAU | Saudi Arabia | 34.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 13, adm2 146 | 2024-04-12 | cod-ab-sau, 13.3 MB; upstream: National Center for Vegetation Cover (NCVC), Ministry of Environment, Water and Agriculture (MOEWA), and the Geospatial Unit of Natural Resources Management (NRM) FAO-KSA |
| SCR | Scarborough Reef | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| SDN | Sudan | 42.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 18, adm2 188 | 2013-08-13 | cod-ab-sdn, 1.3 MB; upstream: Information Management Working Group (IMWG), OCHA |
| SEN | Senegal | 16.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 14, adm2 46, adm3 125 | 2019-04-30 | cod-ab-sen, 8.4 MB; upstream: Government of Senegal, 2009 (updated by OCHA/ROWCA) 04 august 2018 |
| SER | Serranilla Bank | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| SGP | Singapore | 5.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 55 | 2025-09-12 | cod-ab-sgp, 0.3 MB; upstream: UNICEF |
| SGS | S. Geo. and the Is. | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| SHN | Saint Helena | 0.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 3, adm2 10 | 2024-01-18 | cod-ab-shn, 0.3 MB; upstream: Stanford University |
| SLB | Solomon Is. | 0.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 50, adm3 183 | 2018-01-12 | cod-ab-slb, 12.3 MB; upstream: Solomon Islands National Statistics Office (SINSO), 2009 Census of Population and Housing	 |
| SLE | Sierra Leone | 7.8 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 16, adm3 209, adm4 1319 | 2023-01-17 | cod-ab-sle, 5.8 MB; upstream: OCHA (SSL) revised by WFP |
| SLV | El Salvador | 6.5 | *none* | - | - | - | - | geoBoundaries' 'public domain' ADM2 is traced from a Wikimedia Commons PNG (`File:El_Salvador_municipalities.png`): not credible, not registered (2026-12-16); COD-AB SLV: no admin2 |
| SMR | San Marino | 0.0 | *share-alike only* | - | - | - | - | COD-AB: OpenStreetMap upstream (ODbL); geoBoundaries: no ADM2 |
| SOL | Somaliland | 5.1 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| SOM | Somalia | 10.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 18, adm2 91 | 1984-06-23 | cod-ab-som, 0.4 MB; upstream: OCHA Somalia |
| SPI | Southern Patagonian Ice Field | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| SPM | St. Pierre and Miquelon | 0.0 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| SRB | Serbia | 6.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 63, adm2 206 | 2019-03-25 | cod-ab-srb, 2.0 MB; upstream: Republički geodetski zavod; Kosovo Cadastral Agency |
| SSD | S. Sudan | 11.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 78, adm3 511 | 2020-11-01 | cod-ab-ssd, 2.0 MB; upstream: South Sudan Information Management Working Group (IMWG), National Bureau of Statistics (NBS), International Organization for Migration (IOM) and OCHA |
| STP | São Tomé and Principe | 0.2 | *share-alike only* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: ODbL-1.0 (share-alike) |
| SUR | Suriname | 0.6 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: LicenseRef-public-domain (public-domain, doubtful provenance: geoBoundaries, Wikimedia Commons) |
| SVK | Slovakia | 5.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 8, adm2 79, adm3 2927 | 2023-12-31 | cod-ab-svk, 11.3 MB; upstream: Geodetic and Cartographic Institute Bratislava |
| SVN | Slovenia | 2.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 212, adm2 6034 | 2016-03-30 | cod-ab-svn, 11.4 MB; upstream: Surveying and Mapping Authority of the Republic of Slovenia |
| SWE | Sweden | 10.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 21, adm2 290 | 2017-01-01 | cod-ab-swe, 3.4 MB; upstream: The Swedish mapping, cadastral and land registration authority |
| SWZ | eSwatini | 1.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 4, adm2 59 | 2018-01-01 | cod-ab-swz, 2.1 MB; upstream: WFP CO |
| SXM | Sint Maarten | 0.0 | *none* | - | - | - | - | COD-AB: no admin2; geoBoundaries: no ADM2 |
| SYC | Seychelles | 0.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 4, adm2 8, adm3 27 | 2020-05-28 | cod-ab-syc, 22.3 MB; upstream: Seychelles National Bureau of Statistics |
| SYR | Syria | 17.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 14, adm2 62, adm3 272 | 1960-01-01 | cod-ab-syr, 3.5 MB; upstream: United Nations Cartographic Section (UNCS) and partners |
| TCA | Turks and Caicos Is. | 0.0 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| TCD | Chad | 15.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 23, adm2 70 | 2012-09-04 | cod-ab-tcd, 0.6 MB; upstream: Institut National de la Statistique, des Etudes Economiques et Démographiques du Tchad |
| TGO | Togo | 8.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 40, adm3 373 | 2020-01-12 | cod-ab-tgo, 0.9 MB; upstream: Global Administrative Unit Layers (GAUL) |
| THA | Thailand | 69.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 77, adm2 928, adm3 7425 | 2022-01-01 | cod-ab-tha, 373.0 MB; upstream: Royal Thai Survey Department |
| TJK | Tajikistan | 9.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 65 | 2022-05-31 | cod-ab-tjk, 1.1 MB; upstream: HDX COD-AB (OCHA) (**provenance flagged**) |
| TKM | Turkmenistan | 5.9 | *share-alike only* | - | - | - | - | COD-AB: UN SALB upstream, refused (non-commercial, `licences/LicenseRef-UN-SALB-Terms-of-Use.md`); geoBoundaries: CC-BY-SA-3.0 (share-alike) |
| TLS | Timor-Leste | 1.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 13, adm2 65, adm3 442 | 2020-01-01 | cod-ab-tls, 6.1 MB; upstream: WHO |
| TON | Tonga | 0.1 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 5, adm2 23, adm3 166 | 2023-01-17 | cod-ab-ton, 0.8 MB; upstream: OCHA (TDoS) |
| TTO | Trinidad and Tobago | 1.4 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| TUN | Tunisia | 11.7 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 6, adm2 24, adm3 264, adm4 2084 | 2022-08-15 | cod-ab-tun, 27.6 MB; upstream: Institut National de la Statistique Tunisie |
| TUR | Turkey | 83.4 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 81, adm2 973 | 2014-03-30 | cod-ab-tur, 20.5 MB; upstream: General Command of Mapping (obtained by Regional IM Working Group - Europe) |
| TUV | Tuvalu | 0.0 | `geoboundaries` | CC-BY-4.0 | attribution | adm2 34 | 2017 | geoBoundaries gbOpen ADM2, 0.1 MB; upstream: Pacific Data Hub |
| TWN | Taiwan | 23.6 | `nlsc-taiwan-boundaries` | OGDL-Taiwan-1.0 | attribution | counties (22), townships (368), villages (7,986) | 2025-03-18 / 2026-11-26 | archived (maintainer's browser download, tgos.tw) |
| TZA | Tanzania | 58.0 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 31, adm2 170, adm3 3643 | 2018-10-19 | cod-ab-tza, 28.4 MB; upstream: Tanzania National Bureau of Statistics / UN OCHA ROSA |
| UGA | Uganda | 44.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 4, adm2 135, adm3 203, adm4 1520 | 2020-06-11 | cod-ab-uga, 31.2 MB; upstream: Uganda Bureau of Statistics with support from WHO |
| UKR | Ukraine | 44.4 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 27, adm2 139, adm3 1769 | 2025-09-01 | cod-ab-ukr, 38.0 MB; upstream: State Scientific Production Enterprise "Kartographia" |
| UMI | U.S. Minor Outlying Is. | 0.0 | *none* | - | - | - | - | COD-AB: UN SALB upstream, refused (non-commercial, `licences/LicenseRef-UN-SALB-Terms-of-Use.md`); geoBoundaries: no ADM2 |
| URY | Uruguay | 3.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 19, adm2 203 | 2023-04-15 | cod-ab-ury, 1.2 MB; upstream: Instituto Nacional de Estadistica |
| USA | United States of America | 328.2 | `uscensus` | LicenseRef-public-domain | public-domain | states, counties (3,144) - already shipped | 2025 | already in usa pack |
| USG | USNB Guantanamo Bay | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| UZB | Uzbekistan | 33.6 | `geoboundaries-igo` | CC-BY-3.0-IGO | attribution | adm2 199 | 2020 | geoBoundaries gbOpen ADM2, 1.0 MB; upstream: OCHA ROCCA |
| VAT | Vatican | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| VCT | St. Vin. and Gren. | 0.1 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| VEN | Venezuela | 28.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 25, adm2 336, adm3 1135 | 2018-05-02 | cod-ab-ven, 18.9 MB; upstream: Instituto Nacional de Estadística |
| VGB | British Virgin Is. | 0.0 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| VIR | U.S. Virgin Is. | 0.1 | *none* | - | - | - | - | COD-AB: non-commercial upstream (GADM); geoBoundaries: no ADM2 |
| VNM | Vietnam | 96.5 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 34, adm2 3317 | 2026-02-18 | cod-ab-vnm, 125.6 MB; upstream: Vietnam Department of Surveying, Mapping and Geographic Information - Ministry of Agriculture and Environment |
| VUT | Vanuatu | 0.3 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 6, adm2 66 | 2017-10-31 | cod-ab-vut, 3.7 MB; upstream: PopGIS2: Secretarial of the Pacific Community (SPC), Statistics for Development Division (http://vanuatu.popgis.spc.int/#l=en;v=map4) |
| WLF | Wallis and Futuna Is. | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| WSB | Akrotiri | 0.0 | *none* | - | - | - | - | COD-AB: none; geoBoundaries: no ADM2 |
| WSM | Samoa | 0.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 11, adm2 43 | 2025-09-12 | cod-ab-wsm, 0.5 MB; upstream: UNICEF |
| YEM | Yemen | 29.2 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 22, adm2 335 | 2023-10-09 | cod-ab-yem, 4.1 MB; upstream: Central Statistical Organization (CSO) |
| ZAF | South Africa | 58.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 9, adm2 52, adm3 213, adm4 4392 | 2018-12-27 | cod-ab-zaf, 85.3 MB; upstream: South African Municipal Demarcation Board |
| ZMB | Zambia | 17.9 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 116, adm3 156, adm4 1853 | 2020-11-26 | cod-ab-zmb, 51.2 MB; upstream: Disaster Management and Mitigation Unit (DMMU) Zambia |
| ZWE | Zimbabwe | 14.6 | `ocha-cod-ab` | CC-BY-3.0-IGO | attribution | adm1 10, adm2 91, adm3 1961 | 2018-08-31 | cod-ab-zwe, 34.0 MB; upstream: Zimbabwe National Statistics Agency (ZIMSTAT www.zimstat.co.zw) Central Statistics Office |

## What was fetched, and what was not

Fetched into the archive (lockfile entries and hashes in the source records): COD-AB `global_admin2` (654 MB, covers every COD-AB row above in one edge-matched file) and `global_metadata`; COD-AB country files for CHN, KOR, BRA, MEX, IDN, IND, UKR and PAK; geoBoundaries metadata and the CC BY 4.0 ADM2 of GHA, NZL, GNQ and TUV; the national sources of JPN, DEU, FRA, GBR and AUS. Taiwan's files were then downloaded by the maintainer in a browser and archived (2026-12-15). With LSIB and the Marine Regions layers, this delivery archived 2.72 GB in total.

Fetched on 2026-12-16 (data#9, second delivery), each registered under its own licence id: `geoboundaries-igo` (EGY, UZB, CPV; CC BY 3.0 IGO), `geoboundaries-pd` (BEN, PRI, GUM, MNP; public domain) and `geoboundaries-chn` (China ADM2, measured only, publish-blocked). 27 MB in all. El Salvador's file was not registered (traced from a Wikimedia PNG).

Not fetched: the other COD-AB country files, since the global admin 2 already holds their geometry; Korea's SGIS boundaries (269 MB, licence to analyse) and INEGI's Marco Geoestadístico 2024 (3.3 GB), both upgrades of countries COD-AB already answers.

## Open items

- **SALB terms**: read on 2026-12-15 (`licences/LicenseRef-UN-SALB-Terms-of-Use.md`): non-commercial use only and no changes to the geometry without the contributor's consent, so refused. COD-AB's CC BY 3.0 IGO label can't add rights SALB did not give: EGY, GEO, JOR, NZL, TKM, BRN and the other SALB countries stay without a COD-AB admin 2.
- **Licences not analysed**, whose national sources are not used for now (maintainer, 2026-12-20):
  KOGL Type 1 (KOR, plus registration), IBGE terms (BRA), INEGI Términos de Libre Uso (MEX), CC BY
  3.0 unported and CC BY 2.5 generic (geoBoundaries ALB and others), Singapore ODL, swisstopo.
- **RUS**: no licensable admin 2. Rosstat's municipal boundaries are not published as open geodata; COD-AB RUS is GADM and geoBoundaries RUS is OSM. Only a `-sa` pack can have it.
- **COD-AB provenance** for CHN, CUB, MAR and TJK (FAO contributions): shipped with a caveat
  (`sources/ocha-cod-ab.md`).
