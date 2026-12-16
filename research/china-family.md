# China family: sources for `chn`, `hkg`, `mac` and `twn` (placewise#24, data#9)

What can be licensed for subdivisions of mainland China, Hong Kong, Macao and Taiwan, as of
2026-12-15. The rule is placewise#28: attribution-only licences are accepted once analysed;
share-alike goes only in `-sa` packs; NC, ND, restricted and unlicensed data are refused. Raw files
are archived locally (`$PACKBUILD_ARCHIVE`) and pinned in `sources.lock.json`. Nothing raw is
uploaded.

## Summary

| Pack | Level | Chosen source | Licence | State |
|---|---|---|---|---|
| `twn` | counties (22), townships (368), villages (7,986) | `nlsc-taiwan-boundaries` (NLSC, MOI; data.gov.tw 7442, 7441, 7438) | OGDL-Taiwan-1.0 (attribution) | **archived and complete** (maintainer's browser download, 2026-12-15; verified 2026-12-16, below) |
| `chn` | provinces (31) | Natural Earth admin 1 (already shipped) or `ocha-cod-ab` admin 1 | public domain / CC BY 3.0 IGO | available |
| `chn` | prefecture level (358 admin 2 units) | `ocha-cod-ab` (global admin 2, CHN) | CC BY 3.0 IGO as stated by OCHA | **shipping with a provenance caveat** (maintainer decision 2026-12-16, below) |
| `chn` | county level (~2,800) | none licensable | - | **gap**; OSM (ODbL) in the opt-in `chn-sa` (2,820 counties, decided 2026-12-16) |
| `hkg` | 18 districts | Natural Earth admin 1 (`naturalearth`, 1:10m, already in the world pack) | public domain | available; the only attribution-free HK district geometry (2026-12-16 search, below) |
| `hkg` | finer: DCCA, TPU; HAD's large-scale districts | HKSAR open data (HAD, C&SD, PlanD, EAC) | LicenseRef-HKSAR-Open-Data-Terms: **refused** (indemnity condition, no adaptation right) | **gap**; OSM's 18 districts (ODbL) as admin 2 in the opt-in `world-country-sa` (decided 2026-12-16) |
| `mac` | 7 parishes; statistical zones | none licensable | - | **gap**; OSM's parishes and Cotai (ODbL) in the opt-in `world-country-sa` (decided 2026-12-16) |

## Taiwan (`twn`)

The National Land Surveying and Mapping Center (內政部國土測繪中心) publishes three boundary
datasets on data.gov.tw under licence code 1, which is the Open Government Data License v1.0
(`licences/OGDL-Taiwan-1.0.md`, accepted). They are free of charge, in Traditional Chinese, and
use the MOI codes:

- 直轄市、縣市界線(TWD97經緯度), dataset 7442: 22 counties and special municipalities,
  edition 1140318 (2025-03-18);
- 鄉鎮市區界線(TWD97經緯度), dataset 7441: 368 townships and districts, same edition;
- 村里界圖(TWD97經緯度), dataset 7438: villages, updated yearly (modified 2026-11-30).

They cover the areas the ROC administers, including Kinmen and Lienchiang (Matsu).

**Archived and complete** (verified 2026-12-16 against `sources.lock.json`; the archive's SHA-256s
match): the maintainer downloaded all three from data.gov.tw in a browser on a network in Taiwan
(TGOS answers this machine with HTTP 403) and archived them with `sources add`, plus the county
edition in GML as a reference copy (`county_gml`, not read by the build). As read with GDAL:

| Download | File | Features | Fields | Edition |
|---|---|---|---|---|
| `county` | `COUNTY_MOI_1140318.shp` | 22 | COUNTYID, COUNTYCODE, COUNTYNAME, **COUNTYENG** | 1140318 (2025-03-18) |
| `town` | `TOWN_MOI_1140318.shp` | 368 | TOWNID, TOWNCODE, COUNTYNAME, TOWNNAME, **TOWNENG**, COUNTYID, COUNTYCODE | 1140318 |
| `town` | `Town_Majia_Sanhe.shp` | 1 | as above | Sanhe village, an exclave of Majia township (Pingtung, `10013280`) |
| `village` | `VILLAGE_NLSC_1151126.shp` | 7,986 | VILLCODE, COUNTYNAME, TOWNNAME, VILLNAME, **VILLENG**, ... , NOTE | 1151126 (2026-11-26) |
| `village` | `Village_Sanhe.shp` | 1 | as above | the same exclave at village level |
| `county_gml` | `COUNTY_MOI_1140318.gml` | 22 | 名稱, 行政區域代碼, 比例尺分母 | 1140318 |

CRS: TWD97[2020] geographic (within a metre of WGS84). Each level carries an official English name
(`*ENG`), which `twn` can use as its English names (#14). The `twn` build must add the Majia/Sanhe
exclave file to Majia township (and village Sanhe). Coverage: townships answer **99.4% of
Taiwan's people** and 88.0% of its land as admin 2, all with local (Traditional Chinese) names
(`coverage/computed/admin2-sources.md`; the land share is lower because NLSC's coastline is
detailed and the engine's Taiwan is Natural Earth's coarser outline).

The alternatives are worse. geoBoundaries TWN ADM1 and ADM2 are OpenStreetMap-derived (ODbL and
CC BY-SA 2.0), and its ADM0 carries a Pixabay licence. COD-AB and GAUL 2024 have nothing for Taiwan
("Taiwan Province of China: Administrative boundaries not available", GAUL 2024 L2 metadata).

## Mainland China (`chn`)

### What exists

| Candidate | Levels | Licence as stated | Verdict |
|---|---|---|---|
| **OCHA COD-AB CHN** (`cod-ab-chn`, HDX; also inside the edge-matched global admin 2) | 31 provinces, 358 admin 2 (prefecture-level cities, leagues, autonomous prefectures and the county-level units directly under a province) | CC BY 3.0 IGO (HDX, licensor OCHA) | **chosen, with a provenance flag**. Archived. It is FAO GAUL's China (GAUL codes in `srcid`), with GAUL's 7 disputed units added |
| **FAO GAUL 2024 / 2025** | admin 1, admin 2 | CC BY 4.0 (FAO catalogue); per-country terms in a metadata workbook | for CHN the workbook cites COD-AB CHN: "The Humanitarian Data Exchange (HDX) 2024. Common Operational Dataset (COD) – Subnational Administrative Boundaries. OCHA. ... Licence: CC BY-IGO", with "Coastline has been updated with the USGS Global islands". Same data, same provenance question, so it adds nothing |
| **geoBoundaries CHN ADM2** (2,391 units) | county level | "PDDL v1.0" | **dead end**. The licence source is a WordPress blog (revolutionarygis.wordpress.com, 2014 and 2017 posts) relabelling "国家基础地理信息系统1_400万数据", NGCC's 1:4M national data. A third party cannot dedicate NGCC's data, and NGCC's own terms forbid redistribution (below) |
| **geoBoundaries CHN ADM3** (2,867) | county level | ODbL ("Lee Beryman, OpenStreetMap") | share-alike: `-sa` only |
| **geoBoundaries CHN ADM0/ADM1** | country, provinces | "Public Domain" from Wikimedia Commons blank SVG maps | not credible as boundaries; Natural Earth is better for provinces |
| **NGCC 全国1:100万公众版基础地理信息数据 (2021)** on webmap.cn (全国地理信息资源目录服务系统) | 9 layers incl. 境界与政区 (boundaries and divisions) down to county level, currency 2019 | free download after registration, under the site's 服务条款 | **dead end: restricted**. Article 6(2): "乙方对从网站获取的测绘地理信息数据资料，只享有有限的、不排它的使用权" (a limited, non-exclusive right of use only); 6(3): "未经测绘主管机构允许，不得有偿或无偿转让从网站会员服务区获得的测绘地理信息资料和数据，也不得直接用作供外部使用或向外分发的数据库、产品和服务的一部分" (no transfer, paid or free, and no use as part of any externally distributed database, product or service, without the surveying authority's permission); 6(4): no provision abroad; 6(5): outputs must pass map review (地图审查) before publication. Registration requires true identity. https://www.webmap.cn/main.do?method=otherService&clickFlag=service (retrieved 2026-12-15) |
| **NGCC 1:4M data** (the 2000s "国家基础地理信息系统" release circulating on GitHub and blogs) | provinces, prefectures, counties (c. 2002) | none stated by NGCC | **dead end**: unlicensed; same publisher and restrictions; 20+ years old |
| **天地图 (Tianditu) and 标准地图服务 (bzdt.ch.mnr.gov.cn)** | rendered maps and API | API key registration; standard maps for display with their review number (审图号), unmodified | **dead end**: not data under a licence; not examined further |
| **Ministry of Civil Affairs, 全国行政区划信息查询平台 / GB/T 2260 codes** | names and codes of every unit, no geometry | official notices | **usable for names and codes only**, not boundaries. Wikidata and CLDR give the same names under CC0 / Unicode |
| **Wikidata** | items for every province, prefecture and county, with P442 (China administrative division code), P625 (seat coordinates) and P131 (hierarchy); no polygons (P3896 geoshapes on Commons are mostly OSM-derived, ODbL) | CC0 (`wikidata` is already a source) | **names, codes, hierarchy and seat points**, which suit names packs (#14). It cannot answer point-in-polygon at county level |
| **SEDAC China Dimensions: China Administrative Regions GIS Data, 1:1M, County Level, 1990** (CASM, CITAS, CIESIN; DOI 10.7927/H4C24TCF) | ~2,400 counties as of 1990-12-31 | NASA Earthdata: "openly shared, without restriction" (EOSDIS data use policy); data.gov copy: no licence stated | **dead end for current boundaries**: 36 years old (hundreds of county-to-district conversions and boundary changes since), and the download needs a NASA Earthdata login. A historical layer at most |
| **OpenStreetMap** | province, prefecture, county, often township | ODbL | `-sa` pack only (D10 decides). The only source with current county-level polygons |
| **GADM** | 1 to 3 | non-commercial | refused (`DENIED_SOURCES`) |
| **DataV GeoAtlas (Alibaba) and other commercial-map extracts** (AutoNavi-based GeoJSON widely reused) | 1 to 3 | no open licence found | not pursued |

### The answer

- **Provinces**: licensable (Natural Earth, public domain, already in the world pack; COD-AB admin 1).
- **Prefecture level**: licensable only through OCHA's COD-AB CHN under CC BY 3.0 IGO. OCHA states
  the licence, and FAO republishes it in GAUL under CC BY 4.0. Neither names a national original:
  the dataset was created on HDX on 2018-01-11, and its current version (v01, 2024-02-22) was
  contributed by FAO, citing "HDX COD-AB (OCHA)". If the geometry descends from NGCC data, NGCC's
  terms (no redistribution, no provision abroad) would apply to it whatever OCHA's label says.
  **Decision for the maintainer**: (a) rely on OCHA's licence statement, as an IGO's published
  licence for a dataset it maintains, and ship `chn` prefectures with the provenance caveat in the
  source record; or (b) ask OCHA FISS (ocha-fis-data@un.org) for the upstream first; or (c) ship
  provinces only.
  **Decided 2026-12-16 (maintainer, G2 round 1): (a)**, for CHN and likewise for COD-AB's other
  FAO contributions named in the 2026-12-15 block (CUB, MAR, TJK). The publish blocks in
  `sources.lock.json` are removed, and the caveat in the `ocha-cod-ab` source record, printed in
  ATTRIBUTION.md and carried in the manifest of every pack holding these countries, reads:
  "CHN, CUB, MAR and TJK: the upstream national source is not named by OCHA or FAO (FAO
  contributed these files, edge-matched to FAO GAUL; China's likely derives from NGCC data);
  licensed by OCHA under CC BY 3.0 IGO, on whose published licence placewise relies (maintainer
  decision, 2026-12-16)." Details, and why this is not a Pkl record in `decisions/`, in
  `sources/ocha-cod-ab.md`.
- **County level**: **no licensable source**. The only current county polygons are OSM (ODbL, a
  `-sa` pack) and NGCC's (restricted). The recorded gap is: `chn` admin 3 (county) is not shipped in
  attribution-only packs. It can be shipped in `chn-sa` if D10 accepts OSM. County names, codes and
  seat points can still come from Wikidata (CC0), for names packs and `nearest`.

### COD-AB CHN as archived

Read from the archived `chn_admin_boundaries.shp.zip` (hashes in `sources/ocha-cod-ab.md`):

- `chn_admin1` has **38** features: the 31 provinces, autonomous regions and municipalities
  (`CHN.001` to `CHN.031`), plus 7 of FAO GAUL's disputed units, with their own codes: `XAC`
  Aksai Chin, `XAP` Arunachal Pradesh, `XPI` Paracel Islands, `XSI` Spratly Islands, `XSK` Senkaku
  Islands, `XSR` Scarborough Reef, and `XXX` "Disputed Area(xxx)". `chn_admin2` has 365 features:
  358 prefecture-level units plus the same 7.
- The same `XAC`, `XAP` and `XXX` units are in the COD-AB IND file. Both files carry GAUL's
  disputed areas, not either country's claim, so the worldview layer (D8) has to assign them.
- `adm1_srcid` values (2531 to 2561) and `adm2_srcid` values (e.g. 124748 for Anqing) are FAO GAUL
  unit codes, and the disputed units carry GAUL admin 0 codes (224, 226, 262, ...). That confirms
  the dataset is FAO GAUL's China. The licensor chain is FAO (GAUL 2024, CC BY 4.0) to OCHA
  (COD-AB, CC BY 3.0 IGO). Which national data GAUL's China was built from is still not stated.
- Point checks: Shenzhen falls in Shenzhen (Guangdong); Hong Kong and Taipei fall in no unit
  (neither HK, MO nor TW is in the file); Woody Island falls in `XPI`; Itu Aba falls in none
  (outside the island polygons).
- Names: English only (`lang` `en`, `adm*_name1..3` empty). Chinese names have to come from Wikidata
  (P442 codes) or the MCA code list, joined by name or by GAUL code. That join is part of the `chn`
  build.

## Hong Kong (`hkg`)

Every official boundary dataset of Hong Kong is published by the HKSAR Government on DATA.GOV.HK and
the CSDI Portal:

| Dataset | Provider | Units | Where |
|---|---|---|---|
| District boundary | Home Affairs Department | 18 districts (en, zh-Hant) | data.gov.hk `hk-had-json1-hong-kong-administrative-boundaries`: `https://www.had.gov.hk/psi/hong-kong-administrative-boundaries/hksar_18_district_boundary.json` (also GML; modified 2025-11-14) |
| 2021 Population Census: District Council Districts, Constituency Areas, Large/Small Subunit Groups | Census and Statistics Department | 18 / 452 / ... with population | CSDI `censtatd_rcd_1635932856094_19982`, `censtatd_rcd_1635933003339_9920`, ... |
| District Council Ordinary Election constituency boundaries (1999 to 2019) and the 2023 geographical constituencies | Electoral Affairs Commission | 452 DCCAs (2019); 44 constituencies (2023) | `https://www.eac.hk/datagovhk/dc2019/DCCA2019_Shapefile.zip` etc. |
| Tertiary Planning Units and subunits | Planning Department | ~290 TPUs | CSDI `pland_rcd_1634022783366_65050`, `pland_rcd_1637289585582_55577` |
| Boundaries of New Towns; village and market town boundaries (rural elections) | PlanD, HAD | - | data.gov.hk |

All of these fall under the portal terms analysed in `licences/LicenseRef-HKSAR-Open-Data-Terms.md`.
Those terms allow commercial and non-commercial "browse, download, distribute, reproduce, hyperlink
to, and print", on condition of attribution, acknowledging the Government's IP, and **indemnifying
the Government** against third-party infringement claims arising from use or distribution. They
grant **no right to adapt**. Under placewise#28, that makes the family `restricted`, so the source is
refused. Nothing is registered or archived.

The alternatives: COD-AB, GAUL 2024 ("China, Hong Kong SAR: Administrative boundaries not
available") and geoBoundaries have no Hong Kong subdivisions. OSM has the 18 districts (ODbL).

**Decision for the maintainer** (detailed in the licence analysis): keep the refusal (HK at territory
level, districts only in `hkg-sa`); accept an infringement-only indemnity as an amendment to the
policy; or ask the Digital Policy Office for permission. The preferred level when a source is
cleared: the 18 districts (HAD) as admin 1, and the 2021 census DCCAs as admin 2. Census DCCAs carry
population, which the coverage metrics (#6) can use. The 2019 DCCAs were abolished for elections in
2023, but the 2021 census still reports by them.

## Macao (`mac`)

There is no licensable boundary of Macao's seven parishes (freguesias: Nossa Senhora de Fátima,
Santo António, São Lázaro, São Lourenço, Sé, Nossa Senhora do Carmo (Taipa) and São Francisco
Xavier (Coloane)), the Cotai reclaimed area, or DSEC's statistical zones:

- DATA.GOV.MO lists 1,377 datasets (catalogue export, 2026-12-15). None is flagged geospatial
  (是否地理空間數據 = 是), and none is from DSCC. The parish figures there are tables, e.g. DSSCU's
  堂區土地面積 (land area by parish, XLSX). 1,370 datasets are "完全開放" (fully open) and 6 need
  registration. The platform publishes no data licence text: its 注冊條款 is a privacy policy.
- DSCC (地圖繪製暨地籍局, now merged into the Land and Public Works Bureau, DSSCU) sells 1:1000 and
  1:5000 SHP maps on media ("1:1000 Shapefile光碟", dscc.gov.mo). Its parish map is a thematic
  map, not open data.
- The Macao online map (webmap.gis.gov.mo, ArcGIS 10.61) exposes base maps and POI layers, with no
  parish layer and no reuse licence. Statistical-zone data there is credited to DSEC.
- COD-AB, GAUL 2024 ("China, Macao SAR: Administrative boundaries not available") and
  geoBoundaries have nothing for Macao.
- OSM has the parishes (ODbL): `-sa` only.

The parish limits are fixed in law (Decreto-Lei n.º 26/91/M and later amendments). Macao's
copyright law excludes official texts. Drawing the seven parishes by hand from the legal
descriptions over a public-domain base would be a curated, CC BY 4.0 dataset of placewise-data's
own. That is possible but laborious, and it needs a decision (D7 register). The recorded gap: `mac`
subdivisions are not shipped in attribution-only packs.

## Boundaries between the packs

placewise#24 needs Shenzhen–Hong Kong and Zhuhai–Macao to agree. With the choices above, the
boundary between `chn` and `hkg`/`mac` comes from COD-AB's CHN outline on one side and Natural
Earth's HKG/MAC on the other, unless the HK source is cleared. The tolerance check should run when
the packs are built. COD-AB's admin 0 follows GAUL, and GAUL treats Hong Kong and Macao as
separate admin 0 units, so they should not overlap. Taiwan is absent from the COD-AB CHN admin 1
(31 units), which matches the default `de_facto` view. The CN view's merge comes from worldview data
(D8), not from these files.

## Second pass: every option measured (data#9, 2026-12-16)

Shares of each place's people (and land) answered, measured with packbuild coverage's definitions
(GHS-POP 2 km cells, de facto countries): `coverage/computed/admin2-sources.md` for the
attribution-only, blocked and refused candidates, `coverage/computed/osm-sa-study.md` for
OpenStreetMap, `coverage/computed/2026.11.1.md` for Natural Earth.

### Mainland China

| Option | Level | Licence, state | People | Land | Local names |
|---|---|---|---|---|---|
| Natural Earth admin 1 (world pack) | provinces (31) | public domain, **shipped** | 100.0% (admin 1) | 99.9% | via the names packs |
| OCHA COD-AB CHN (`ocha-cod-ab`) | prefecture level (358) | CC BY 3.0 IGO, **shipping with a provenance caveat** (FAO provenance; decided 2026-12-16) | 98.8% | 98.7% | 0% (English only) |
| geoBoundaries CHN ADM2 (`geoboundaries-chn`) | county level (2,391, c. 2002) | stated PDDL, **refused** (NGCC data relabelled by a blog); archived for this measurement only | 99.0% | 99.0% | 0% (pinyin) |
| geoBoundaries CHN ADM3 | county level (2,867, OSM 2017) | ODbL | not fetched: an older copy of the OSM data below | | |
| OpenStreetMap (`openstreetmap` `chn`, 2026-12) | prefecture (admin_level 5) / county (6) | ODbL, `-sa` only | 87.3% / 96.5%; as placewise admin 2, 97.8% | | 97.8% |

**The mainland answer**: provinces are licensable and shipped. The prefecture level is licensable
only through COD-AB CHN, which the maintainer signed off on 2026-12-16 with a provenance caveat (above);
it alone moves the world's admin 2 share from 75.7% to 93.7% of people. The county level has
**no licensable source**: the only current county polygons are OpenStreetMap's (`chn-sa`, if D10
accepts it) and NGCC's (restricted); geoBoundaries' county file is NGCC's own data under a
third party's dedication and is refused. County names, codes and seats remain available from
Wikidata (CC0) for names packs.

### Hong Kong and Macao: a wider search for attribution-only sources

Searched on 2026-12-15/16 beyond DATA.GOV.HK and CSDI:

| Candidate | Licence as stated | Geometry from | Verdict |
|---|---|---|---|
| Who's On First `whosonfirst-data-admin-hk` (18 regions) | CC0 / "CC-BY (equivalent)" | main geometry `src:geom: hk-gov` (DATA.GOV.HK); alternative `quattroshapes` = Natural Earth | refused (DATA.GOV.HK terms); the alternative adds nothing to Natural Earth |
| Who's On First `whosonfirst-data-admin-mo` | as above | 1 region and 8 localities from Natural Earth; no parishes | nothing new |
| Wikimedia Commons `Data:Hong Kong S.A.R./<district>.map` (Wikidata P3896) | CC0 | "Created from the Natural Earth Admin1 Polygons dataset" | the same as Natural Earth |
| Overture Maps divisions; Kontur Boundaries HK and Macau (HDX) | ODbL | OpenStreetMap | share-alike, like OSM itself |
| DSEC Statistical GIS, 2021 census (23 statistical districts; dsec.gov.mo/CensusGIS ArcGIS REST) | none found (`copyrightText` empty; disclaimer page 404) | DSEC | refused (unlicensed) |
| hkdce/dcca-boundaries (GitHub) | none | EAC via DATA.GOV.HK | refused |
| LandsD open data | points to the DATA.GOV.HK terms | - | refused |
| GADM MAC level 2 | non-commercial | GADM | refused |
| Zenodo, Dataverse, figshare | one HK TPU record "mixed licensing", geometry from PlanD via DATA.GOV.HK | - | refused |
| data.gov.mo terms | not retrievable (app shell; some datasets "register for using the data") | - | no licence found |

The DATA.GOV.HK terms are unchanged (v1.2, 26 May 2025: indemnity, no adaptation right).

**Hong Kong**: Natural Earth's 18 districts (public domain, 1:10m, already the world pack's admin 1
for HK, 100% of people) are the only attribution-free district geometry. Anything finer (DCCAs,
TPUs) or more precise needs either the HKSAR terms (refused) or OpenStreetMap: OSM's districts
answer 99.6% of Hong Kong's people (`hkg-sa`). **Macao**: no attribution-only subdivision exists
anywhere; OSM's parishes answer 99.1% of its people (`mac-sa`). So, as G1 tentatively set: HK and
MO at Natural Earth level in attribution-only packs, **OSM `-sa` the fallback** for anything finer.
(geoBoundaries' refused China ADM2 also draws HK and MO as units, answering 80% and 62% of their
people; it is not usable either.)
