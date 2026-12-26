---
updates: irregular
---

# ocha-cod-ab: OCHA Common Operational Datasets - Administrative Boundaries (COD-AB)

## What it is

Publisher: UN OCHA, on the Humanitarian Data Exchange (HDX). The COD-ABs are the administrative
boundaries that the humanitarian system agrees to use for one country. They are usually supplied by
a national agency (statistics office, mapping agency) and published by an OCHA office or a partner
(FAO, UNHCR, WFP, UNICEF), with P-codes. The ones used here are:

- **Global Subnational Administrative Boundaries** (`cod-ab-global`): admin 1 to 4 of 225 countries
  and territories, edge-matched so that neighbours meet without gaps or overlaps. Its admin 0
  follows FAO GAUL. Each level is a zipped File Geodatabase with polygons, lines and label points.
  Its metadata table names the source of each country. Where a country has no admin 2, its admin 1
  fills that level. Dataset date range on HDX: 1996-03-06 to 2026-12-07.
- **Country COD-ABs** (`cod-ab-<iso3>`): the same boundaries per country, not edge-matched, as
  Shapefile, GeoJSON, File Geodatabase and an XLSX gazetteer.

## Where it comes from

Landing page: https://data.humdata.org/dataset/cod-ab-global. Each country's page is
https://data.humdata.org/dataset/cod-ab-<iso3>. Metadata comes from the HDX CKAN API
(`package_search?q=name:cod-ab-*`, 232 datasets on 2026-12-15).

| Key | Dataset | Resource |
|---|---|---|
| `global_admin2` | cod-ab-global | `global_admin2.gdb.zip` (654,495,177 bytes on HDX) |
| `global_metadata` | cod-ab-global | `global_admin_boundaries_metadata_latest.csv` (per-country source, contributor, dates, counts) |
| `chn` | cod-ab-chn | `chn_admin_boundaries.shp.zip`: admin 1 31, admin 2 358 (2024-02-22) |
| `kor` | cod-ab-kor | `kor_admin_boundaries.shp.zip`: admin 1 17, admin 2 250 (2023-04-15) |
| `bra` | cod-ab-bra | `bra_admin_boundaries.shp.zip`: admin 1 27, admin 2 5,572 (IBGE, 2020-09-30) |
| `mex` | cod-ab-mex | `mex_admin_boundaries.shp.zip`: admin 1 32, admin 2 2,457 (INEGI, 2020-06-23) |
| `idn` | cod-ab-idn | `idn_admin_boundaries.shp.zip`: admin 1 34, admin 2 522, admin 3 7,069, admin 4 81,912 (BPS, 2020-04-08) |
| `ind` | cod-ab-ind | `ind_admin_boundaries.shp.zip`: admin 1 38, admin 2 701 (Survey of India via FAO, 2023-10-23) |
| `ukr` | cod-ab-ukr | `ukr_admin_boundaries.shp.zip`: oblasts 27, raions 139, hromadas 1,769 (Kartographia, 2025-09-01) |
| `pak` | cod-ab-pak | `pak_admin_boundaries.shp.zip`: admin 1 5, admin 2 32, admin 3 139, admin 4 520 (WFP, 2024-09-11) |

The URLs are HDX resource download links
(`https://data.humdata.org/dataset/<uuid>/resource/<uuid>/download/<file>`). They redirect to
HDX's file store. The registry has the exact ones.

## Terms

Registry licence id: `CC-BY-3.0-IGO`. Registry credit (since 2026-12-15, with the URIs of the works
that CC BY 3.0 IGO section 4(b) asks for): "OCHA, Common Operational Datasets - Administrative
Boundaries (COD-AB), Humanitarian Data Exchange: https://data.humdata.org/dataset/cod-ab-global
(global admin 2) and https://data.humdata.org/dataset/cod-ab-<ISO 3166-1 alpha-3 code> (each
country's file), CC BY 3.0 IGO; each country's original source is named in the dataset's
metadata."

Every dataset fetched here states, in its HDX metadata:

> license_id: cc-by-igo
> license_title: Creative Commons Attribution for Intergovernmental Organisations (CC BY-IGO)
> license_url: http://creativecommons.org/licenses/by/3.0/igo/legalcode

HDX CKAN API, https://data.humdata.org/api/3/action/package_search?q=name:cod-ab-* (retrieved
2026-12-15). Across all 232 COD-AB datasets: 229 CC BY-IGO, 2 CC BY, 1 "Other".

Assessment. OCHA, an IGO, is the licensor of what it publishes, and the licence is attribution-only
(see `licences/CC-BY-3.0-IGO.md`). OCHA's label cannot add rights that its upstream did not give.
The global metadata table names each country's upstream, and placewise reads it as follows:

- **GADM upstream** (20 countries: ALB, ATG, BES, BHS, BRB, CYM, ESH, GNQ, KNA, MSR, NIC, RUS, SLV,
  STP, SUR, TCA, TTO, VCT, VGB, VIR): GADM's licence forbids commercial use and redistribution
  (`gadm` is in `DENIED_SOURCES`). These are never used from COD-AB.
- **OpenStreetMap upstream** (7 countries: AND, BMU, DZA, IRN, MCO, MNE, SMR): ODbL, share-alike,
  so `-sa` packs only, and not through this source id.
- **UN SALB upstream** (13: ASM, BEN, BRN, CPV, EGY, GEO, GNB, JOR, MNP, NZL, PRI, TKM, UMI): the
  SALB terms of use allow non-commercial use only and forbid changing the geometry without the
  contributor's consent (`licences/LicenseRef-UN-SALB-Terms-of-Use.md`, refused). OCHA's label
  can't add rights SALB did not give, so these are never used from COD-AB.
- **"HDX COD-AB (OCHA)"** (CHN, CUB, GHA, JPN, MAR, TJK, UZB): contributed by FAO, with the
  methodology "Boundaries from HDX COD-AB (OCHA), published by Food and Agriculture Organization
  of the United Nations (FAO), edge-matched to the FAO GAUL admin 0 layer". FAO's GAUL 2024 in
  turn cites COD-AB for these countries ("China ... https://data.humdata.org/dataset/cod-ab-chn.
  Licence: CC BY-IGO", GAUL 2024 L2 metadata workbook). Neither names a national original. The
  dataset `cod-ab-chn` was first created on 2018-01-11 (`research/china-family.md`).
  **Release block (2026-12-15, lifted 2026-12-16).** On 2026-12-15 the maintainer blocked CHN,
  CUB, MAR and TJK from published packs until they had re-read the terms: `sources.lock.json`
  carried a `publish` block on `chn/chn_admin_boundaries.shp.zip` (whole file) and on
  `global_admin2/global_admin2.gdb.zip` (those four countries only).
  **Decision (maintainer, 2026-12-16, G2 round 1): ship them with a provenance caveat**, option
  (a) of `research/china-family.md`. placewise relies on OCHA's published CC BY 3.0 IGO licence,
  OCHA being an IGO and the licensor of a dataset it maintains, and records that the files name no
  national original: FAO contributed them, edge-matched to FAO GAUL, and China's geometry likely
  derives from NGCC data. Both blocks are removed (each entry's `note` cites this decision), and
  the caveat travels with the data:
  - the registry's `ocha-cod-ab` source record (placewise `src/placewise/sources/`) has a
    `caveat`, which ATTRIBUTION.md prints under the source and every pack holding one of the four
    countries carries in its manifest (`caveats`, keyed by source id). The text:

    > CHN, CUB, MAR and TJK: the upstream national source is not named by OCHA or FAO (FAO
    > contributed these files, edge-matched to FAO GAUL; China's likely derives from NGCC data);
    > licensed by OCHA under CC BY 3.0 IGO, on whose published licence placewise relies
    > (maintainer decision, 2026-12-16).

  - Not a Pkl record in `decisions/`: the register's schema is for contested places (each record
    needs places, a Sandbox focus and per-view answers, none of which a licence call has), and its
    release gate keys on whole lockfile entries, so a `proposed` record pinning `global_admin2`
    would hold back every one of the 149 countries built from that file, not these four. The
    decision lives here, in `china-family.md` and in the lockfile notes.
  - What it does not cover: GHA, JPN and UZB carry the same methodology line, but the decision
    named only the four, and the per-country table in `admin2-sources.md` takes JPN, GHA and UZB
    from national or geoBoundaries sources. They stay unsigned (placewise's
    `packbuild.admin2.candidates` keeps them in the `blocked` class).
  - If OCHA FISS (ocha-fis-data@un.org) or FAO ever names the upstream, or the upstream's own terms
    turn out to forbid redistribution, the decision is to be reopened.

## Coverage

225 countries and territories in the global set, 183 of them with an admin 2. There is nothing for
Hong Kong, Macao or Taiwan: COD-AB follows the UN's country list, where Taiwan is not separate.
The CHN admin 1 has 31 units (the mainland provinces). Names are in English, with local-language
names where the source gives them. The per-country table, with population and area covered, is in
`research/admin2-sources.md`.

## Quirks and how packbuild uses it

- It feeds the admin2 layers (placewise#25, `packbuild.admin2.packs`) and `chn`'s `admin2`
  layer, the prefecture level (placewise#24, `packbuild.china`), both from `global_admin2`.
  GAUL's disputed units there have their own `adm0_pcode` (`XAC`, `XAP`, `XPI`, `XSI`, `XSK`,
  `XSR`, `XXX`) at level 0, so a build that reads a country's level-2 units by its ISO code never
  takes them; the worldview tables (`datasets/worldviews/`, placewise#20) answer that ground.
- COD-AB IND was archived to test whether it carries India's official boundary. It does not: as archived, it splits Kashmir the GAUL way (Siachen, Azad Kashmir, Gilgit
  Baltistan, Jammu and Kashmir; no Ladakh) and carries GAUL's disputed units
  (`research/maritime-and-official-views.md`).
- The FAO-contributed files (CHN, IND, JPN, ...) are FAO GAUL. Their `srcid` values are GAUL unit
  codes, and they include GAUL's disputed units with `X..` P-codes (`XAC` Aksai Chin, `XAP`
  Arunachal Pradesh, `XPI` Paracel, `XSI` Spratly, `XSK` Senkaku, `XSR` Scarborough, `XXX`), in
  *both* claimants' files. The build must drop or assign them per worldview, never answer them as
  a subdivision of either country.
- Names are English only in the CHN, KOR and IND files (`lang` `en`).
- The global set is edge-matched to GAUL admin 0 and its coastline. Its admin 0 is FAO's view: GAUL
  draws "disputed" areas such as Aksai Chin and Jammu and Kashmir as their own units. Country
  datasets keep the source's own outline.
- P-codes are rebuilt as dotted three-digit codes (`CHN.001.002`). The source's own codes are kept as
  `srcid`, which is the field to join national codes on.
- UKR includes Crimea and Sevastopol as Ukrainian units (de jure). Its caveat notes the new
  hromada structure is not in force there.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `bra/bra_admin_boundaries.shp.zip` | 2026-12-15 | 21,768,378 | `aaf222be1c097dc6c77e069ddd59902a8695d25c260a1523678dc8ae3bc9d146` | yes |
| `chn/chn_admin_boundaries.shp.zip` | 2026-12-15 | 8,491,713 | `1f72f3fcfb7354bb8394d4058a7396ed33f1c03e819afb95ec356b9fc08b3eac` | yes |
| `global_admin2/global_admin2.gdb.zip` | 2026-12-15 | 654,495,177 | `bc464767e9221d5c42f18d364ead253fff61ca390815a6fb048f9416314ed118` | yes |
| `global_metadata/global_admin_boundaries_metadata_latest.csv` | 2026-12-15 | 176,112 | `fa1e17bdc96f636e6b07994f59a8784e6dd4435e3ed4a4b0cf161cf92e1d1e6d` | yes |
| `idn/idn_admin_boundaries.shp.zip` | 2026-12-15 | 465,866,351 | `9a24dd3499bc3465ef63783fe668960f0276c533155f1c3b6eeb9bd4f3e59574` | yes |
| `ind/ind_admin_boundaries.shp.zip` | 2026-12-15 | 57,168,611 | `6a3896b8620413d8c1e5a7fa07eaa1a5e013be7e3ceb641019e7544a38ec6013` | yes |
| `kor/kor_admin_boundaries.shp.zip` | 2026-12-15 | 8,143,572 | `8be9998331cd6426a28d685f5bce0f7ea12c8c226f074d91e99cc5ccabf5b1b8` | yes |
| `mex/mex_admin_boundaries.shp.zip` | 2026-12-15 | 74,076,675 | `54e0e7edebf2ee0da5173799d19b3c900839e7b276cbc93f64430909ba2f292f` | yes |
| `pak/pak_admin_boundaries.shp.zip` | 2026-12-15 | 15,787,033 | `a473c79e8c43be10bfc695fb278e2adc4d481078954b3f27a763387c76fa6b4e` | yes |
| `ukr/ukr_admin_boundaries.shp.zip` | 2026-12-15 | 37,965,781 | `4d5a79e8d310036e74acd76712a1ec72f0fc1d91fcd1a6ba3cdca813b5624bfc` | yes |
<!-- lock:end -->
