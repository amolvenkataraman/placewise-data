---
updates: daily
---

# lgd-directory: Local Government Directory (LGD), Ministry of Panchayati Raj

## What it is

Publisher: Ministry of Panchayati Raj (MoPR), Government of India; the site is built and run by
the National Informatics Centre (NIC). The Local Government Directory is the official register of
India's land regions (states, districts, sub-districts, villages), local governments (panchayats,
urban local bodies) and their codes, with reports linking villages and urban local bodies (ULBs)
to PIN codes. LGD describes itself as "A collaborative work initiative between Ministry of
Panchayati Raj (MoPR) and Office of the Registrar General of India (ORGI), Ministry of Home
Affairs (MHA)" (https://lgdirectory.gov.in/, retrieved 2026-12-15).

Packs up to 2026.11.1 used six reports: states, districts, sub-districts, urban local bodies,
villages by PIN code and ULBs by PIN code, in the October 2026 monthly archive (the newest daily
CSV in it).

## Decision (2026-12-15): the ind pack no longer reads LGD

The licence is refused (below), and data.gov.in, whose copies GODL covers, could not be fetched or
compared. The maintainer chose to rebuild the India pack without LGD, from India Post's
directory (option C below, without H):

- **states**: the directory's state per PIN area, ids `iso:IN-KA` (ISO 3166-2:IN);
- **districts**: the directory's district per PIN area (the crosswalk's former rule 2), ids
  `indiapost:district:<ISO 3166-2>:<slug>`, with the curated names (`datasets/names/ind.json`, now
  keyed by kind, state and name; LGD codes stay as optional references); 733 districts against
  LGD's 786, the 56 the directory lacks and the 17 names it has outdated listed in
  `research/ind-districts.md`;
- **pincodes** and **post_offices**: kept, without the `lgd_district`, `lgd_subdistrict` and
  `city` columns;
- **regions**: rebuilt from PIN areas and districts; the Mumbai Metropolitan Region lists its PIN
  areas instead of LGD talukas, two more than before (`research/sources/placewise-regions.md`);
- **cities** and **neighbourhoods**: dropped, a known gap until an accepted source links urban
  local bodies to PIN areas (option A would). India's locality and city come from the world rules
  (GeoNames).

The ids change from `lgd:` (placewise 0.3.0, a breaking change: placewise `CHANGELOG.md`). The six
inputs stay archived and locked with `publish: blocked`; no build reads them, and
`packbuild.ind.lgd` stays for the compare tool below. Coverage of India's people (GHS-POP, de
facto, world and ind packs): admin2 99.6% and postal 99.6%, against 99.6% and 99.8% in
`coverage/computed/2026.11.1.json` (every pack).

## Where it comes from

Landing page: https://lgdirectory.gov.in/

Download URLs packbuild uses (all from a community mirror, not from a government site):

| Key | URL |
|---|---|
| states | https://github.com/ramSeraph/opendata/releases/download/lgd-archive-extra1/states.Oct2026.7z |
| districts | https://github.com/ramSeraph/opendata/releases/download/lgd-archive-extra1/districts.Oct2026.7z |
| subdistricts | https://github.com/ramSeraph/opendata/releases/download/lgd-archive-extra1/subdistricts.Oct2026.7z |
| urban_local_bodies | https://github.com/ramSeraph/opendata/releases/download/lgd-archive-extra1/urban_local_bodies.Oct2026.7z |
| pincode_villages | https://github.com/ramSeraph/opendata/releases/download/lgd-archive-extra1/pincode_villages.Oct2026.7z |
| pincode_urban | https://github.com/ramSeraph/opendata/releases/download/lgd-archive-extra1/pincode_urban.Oct2026.7z |

The mirror is the GitHub repository ramSeraph/opendata, release `lgd-archive-extra1` ("Local
Government Directory monthly archives Supplementary1", an extension of the `lgd-archive`
release). Its scraper (`lgd/` in the repository) downloads LGD's reports daily from
lgdirectory.gov.in; the README says it "Uses google tesseract to break the captchas" on the site.
All six October 2026 assets exist (published 2026-11-01); November 2026 assets also exist.

## Terms

Registry licence id: `LicenseRef-GODL-India`. Registry credit (until 2026-12-15): "Ministry of
Panchayati Raj, Government of India. Local Government Directory (lgdirectory.gov.in), as published
on the Open Government Data (OGD) Platform India (data.gov.in), under the Government Open Data
Licence - India (GODL), https://www.data.gov.in/Godl". Since then the credit is GODL's section 5
statement for the data.gov.in catalogue (year 2022, published 22/07/2022, the catalogue URL), so
that it is right once option A below is done, and **`sources.lock.json` blocks all six inputs from
any release** (`publish`, see the README) until the bytes are replaced or shown identical and the
maintainer signs off. Local builds still read them.

**Finding: the licence id does not match the bytes.** The build reads lgdirectory.gov.in's own
reports, scraped through a captcha by a third-party mirror. Those reports are under the Government
of India website copyright policy, which this repository analyses as
`LicenseRef-GoI-Website-Copyright-Policy` (family `restricted`, verdict **refused**: reproduction
only, no adaptation, "reproduced accurately" and "not [...] derogatory [...] or misleading"). GODL
(accepted) applies to the copies the same Ministry publishes on data.gov.in, which the build does
not read. Until the bytes come from, or are shown to equal, the data.gov.in resources, the
licence of `lgd-directory` is **not accepted**. The three layers follow, then what this means for
the India pack.

### (a) lgdirectory.gov.in's own terms

The site names no open licence. On 2026-12-15 it had no licence page, no data-reuse or API terms,
no hyperlinking policy and no separate disclaimer. Its footer and site map
(https://lgdirectory.gov.in/siteMap.do) link "Contact Us", "Site Map", "Privacy Policy",
"Copyright Policy" and "Terms And Conditions" only. Guessed URLs `hyperlinkingPolicy.do`,
`disclaimer.do`, `help.do`, `helpDesk.do` and `accessibility.do` returned the site's 404 page, and
so did `LGD_LETTER.pdf`, which the home page references. `dataRegister.do` ("Data Register")
serves an XLSX data-entry template for creating units, not terms.

The copyright policy is GIGW 2.0's sample statement word for word (guideline 3.1.2; see the
licence analysis):

> Material featured on this site may be reproduced free of charge in any format or media without requiring specific permission.
> This is subject to the material being reproduced accurately and not being used in a derogatory manner or in a misleading context.
> Where the material is being published or issued to others, the source must be prominently acknowledged. However, the permission to
> reproduce this material doesn't extend to any material on this site, which is explicitly identified as being the copyright of a
> third party. Authorisation to reproduce such material must be obtained from the copyright holders concerned.

https://lgdirectory.gov.in/copyRightPolicy.do (retrieved 2026-12-15, live, by curl with a browser
User-Agent and by WebFetch; same text)

The terms and conditions add a disclaimer, a limitation of liability and governing law:

> Though all efforts have been made to ensure the accuracy and currency of the content on this website, the same should not be
> constructed as a statement of law or used for any legal purposes. In case of any ambiguity or doubts, users are advised to
> verify/check with the State Departments and/or other source(s), and to obtain appropriate professional advice.
> Under no circumstances will this Department/Ministry be liable for any expense, loss or damage including, without limitation,
> indirect or consequential loss or damage, or any expense, loss or damage whatsoever arising from use, or loss of use, of data,
> arising out of or in connection with the use of this website.
> These terms and conditions shall be governed by and constructed in accordance with the Indian Laws. Any dispute arising under
> the terms and conditions shall be subject to the jurisdiction of the courts of India.

https://lgdirectory.gov.in/termsconditions.do (retrieved 2026-12-15, live)

The privacy policy forbids only "Unauthorised attempts to upload information or change
information on this service", which "may be punishable under the Indian IT Act"
(https://lgdirectory.gov.in/privacyPolicy.do, retrieved 2026-12-15). Every page's footer says:
"Contents on this website is owned, updated and managed by the Panchayats and State Panchayati Raj
Department as a part of e-Panchayat MMP of Ministry of Panchayati Raj."

The Download Directory (https://lgdirectory.gov.in/downloadDirectory.do, retrieved 2026-12-15)
offers PDF, HTML, XLS and ODT reports ("All States of India", "All Districts of India", "Pincode to
Village Mapping", "Pincode to Urban Mapping", and so on) behind an image or audio captcha. It
states no terms. LGD's About page puts the directory's purpose as to "provide the same info in
public domain" (https://lgdirectory.gov.in/aboutLGD.do, retrieved 2026-12-15). That describes
publication, not a licence. The web-service route is NIC's API gateway
(https://dev.napix.gov.in/nic/lgd/, linked from the home page as "NAPIX API Provider"). It did
not answer on 2026-12-15, and its listed consumers are government applications
(https://lgdirectory.gov.in/napixWebservicesConsume.do).

Classification: `LicenseRef-GoI-Website-Copyright-Policy`, refused. The permission is to
reproduce accurately. What the pack ships are adaptations: PIN-area polygons under LGD codes,
renamed units, merged cities. Read the same way as in the StatCan analysis, accuracy conditions
are acceptable only beside an express adaptation grant, and here there is none. Whether names,
codes and PIN mappings are protected at all under the Copyright Act (no database right; *Modak*'s
creativity test) is argued in the licence analysis. It is not relied on.

### (b) LGD on data.gov.in

The catalogue "Local Government Directory (LGD)" on data.gov.in:

> Released Under:
> National Data Sharing and Accessibility Policy
> (NDSAP)
> Contributor:
> Ministry of Panchayati Raj
> [...]
> Published On:
> 22/07/2022
> Updated On:
> 05/05/2025

with the site-wide footer:

> The content published on data.gov.in are owned by the respective
> Ministry/State/Department/Organization licensed under the
> Government Open Data License -
> India

(https://www.data.gov.in/catalog/local-government-directory-lgd, read from
http://web.archive.org/web/20250505180942/https://www.data.gov.in/catalog/local-government-directory-lgd,
retrieved 2026-12-15). NDSAP itself names no licence. Its para. 10 keeps the data "the property
of the agency/department/ ministry/ entity which collected them". GODL (2017) is the licence that
gives NDSAP data on data.gov.in a grant, through the footer.

Resources. The archived catalogue renders its resource list in JavaScript, so no copy shows it.
The Internet Archive's URL index has seven resource pages under the catalogue, all captured
2023-02-01:

- https://data.gov.in/resource/local-government-directory-lgd-states
- https://data.gov.in/resource/local-government-directory-lgd-districts
- https://data.gov.in/resource/local-government-directory-lgd-sub-districts
- https://data.gov.in/resource/local-government-directory-lgd-villages
- https://data.gov.in/resource/local-government-directory-lgd-local-bodies
- https://data.gov.in/resource/local-government-directory-lgd-villages-pin-codes
- https://data.gov.in/resource/local-government-directory-lgd-local-bodies-pin-codes

(http://web.archive.org/cdx/search/cdx?url=data.gov.in/resource/local-government-directory-lgd&matchType=prefix,
queried 2026-12-15). These correspond to all six reports the build reads. ULBs are a subset of
"Local Bodies", which also lists panchayats. The captured pages are JavaScript shells with no
metadata, so the field lists, dates and resource-level licence lines could not be read. A web
search on 2026-12-15 describes the villages-with-PIN resource as refreshed monthly, "on 1st day of
every month". AIKosh (IndiaAI) republishes the same resources, for example "Local Government
Directory (LGD) - States", "LGD with PIN Codes (Local Government Directory) - Villages" and "Local
Government Directory (LGD) - Urban with PIN Code". Each is shown with "LICENSE Open Government
License, India" and "updated 26 Nov 2026"
(https://aikosh.indiaai.gov.in/home/datasets/details/local_government_directory_lgd_states.html,
https://aikosh.indiaai.gov.in/home/datasets/details/local_government_directory_lgd_villages_with_pin_codes.html,
https://aikosh.indiaai.gov.in/home/datasets/details/local_government_directory_lgd_urban_with_pin_code.html,
retrieved 2026-12-15 by WebFetch). The urban page's description is a copy-paste error about the
PMEGP scheme.

GODL (accepted; `research/licences/LicenseRef-GODL-India.md`) grants use, adaptation and
derivative works, on condition of attribution in the section 5 template and non-endorsement. Its
"User" covers data obtained "directly from the data provider(s) or otherwise". That helps only for
data shown to be what the provider published under GODL. A daily lgdirectory.gov.in report of
31 October 2026 is not shown to be any data.gov.in resource's content.

### (c) The mirror's licence

The mirror repository's licence file is an Unlicense dedication limited to its own code:

> The following covers code in this repository which I have written.
> Anything which was copied and cannot be covered under this has an
> explicit license mentioned in the file or in its proximity.

https://github.com/ramSeraph/opendata/blob/master/UNLICENSE (retrieved 2026-12-15). GitHub reports
the repository licence as "Other" (`NOASSERTION`; GitHub API, retrieved 2026-12-15). The release's
description says only "Extension of [lgd-archive](https://github.com/ramSeraph/opendata/releases/tag/lgd-archive)"
and links a file listing (GitHub API, release `lgd-archive-extra1`, retrieved 2026-12-15). The
scraper's README:

> Contains code to scrape and parse data from Local Government Directory site - https://lgdirectory.gov.in
>
> Has code to to pull data from Download Directory Section and the Reports section. Can be extended to pull data from anywhere on that site.
>
> Uses google tesseract to break the captchas - https://tesseract-ocr.github.io/tessdoc/Home.html

https://github.com/ramSeraph/opendata/blob/master/lgd/README.md (retrieved 2026-12-15). The
mirror's data page says only "Public data collected from Indian government sources"
(https://ramseraph.github.io/opendata/lgd, retrieved 2026-12-15). The mirror claims no rights over
the data, so its terms neither add nor remove anything. The captcha breaking does not change the
copyright analysis, because the policy covers "material featured on this site" however it was
obtained. It is a provenance and supply risk: the build depends on a scraper that defeats the
site's access control, run by one person.

### Fetches that failed (2026-12-15)

- `www.data.gov.in`: HTTP 503 for the catalogue, `/Godl` and `/sites/default/files/NDSAP.pdf`.
  `data.gov.in`: connection refused. `api.data.gov.in`: connection refused. Resource pages: HTTP
  403 to WebFetch.
- Internet Archive: the CDX index answered "Temporarily Offline" on several attempts, and worked
  on retry. The 2023-02-01 resource captures are JavaScript shells. Captures of the villages-PIN
  resource from 2026-05-28 are 403 pages. The NDSAP.pdf capture of 2026-09-14 is a scan with no
  text layer, so the policy text was read from Annexure I of the NDSAP Implementation Guidelines
  2.1 (Wayback, 2024-09-12).
- `dev.napix.gov.in` (LGD API gateway): curl timed out after 40 s, and WebFetch got "No data for
  30s". No Wayback copy could be listed.
- https://directory.apisetu.gov.in/api-collection/lgd: JavaScript shell, no content.
- A copy of NDSAP on transdev.assam.gov.in timed out.
- copyright.gov.in failed TLS verification, so the Copyright Act was read from the Wayback copy of
  2026-11-23. indiankanoon.org answered 403. indiacode.nic.in returned an HTML page in place of
  the PDF.

## Coverage

India: all states and union territories, districts, sub-districts, urban local bodies, and the
village and ULB to PIN code tables. Names in English as LGD publishes them. Codes are LGD's.
Vintage: LGD daily reports as of the newest day in the October 2026 archive.

## Quirks and how packbuild uses it

How packs up to 2026.11.1 used it (no build reads it since 2026.12, above):

- data.gov.in blocks scripted downloads, so the build reads the mirror's monthly 7z archives of
  the daily CSVs (one CSV per day; the newest day is read). The mirror adds nothing to the
  reports.
- Codes become ids: `lgd:state:<code>`, `lgd:district:<code>`, `lgd:ulb:<code>`.
- LGD's PIN tables are noisy (a PIN code listed for every ULB of a state is an office address, not
  membership), so the India pack's states, districts and cities are postal approximations: unions of
  the PIN areas LGD's tables put in each unit (placewise `packbuild/docs/packs.md`, "India pack").
- Also decides which city each neighbourhood point belongs to (its PIN area's city in the
  crosswalk).
- Fed `ind/states`, `ind/districts`, `ind/cities`, `ind/pincodes`, `ind/neighbourhoods`.

## What the ind pack takes from LGD, and replacements

### What LGD contributes

Read from the placewise code (packbuild/ind/lgd.py, packbuild/india.py, packbuild/ind/layers.py,
packbuild/ind/crosswalk.py, packbuild/ind/names.py; registry entries `lgd-directory` in
src/placewise/sources/boundaries.json and places.json; packbuild/docs/packs.md, "India pack").

Inputs, six reports (newest daily CSV of the October 2026 archive; row counts of the 31 October
2026 files):

| Report | Columns used | Rows |
|---|---|---|
| states | State Code, State Name (In English), State Name (In Local), Census 2011 Code, State or UT | 36 |
| districts | State Code, District Code, District Name(In English), Census 2011 Code | 790 |
| subdistricts | State Code, District Code, Sub-district Code, Sub-district Name, Census 2011 Code | 7,099 |
| urban_local_bodies | State Code, Local Body Code, Local Body Name (In English), Local Body Name (In Local), Census 2011 Code | 5,050 |
| pincode_villages | District Code, SubDistrict Code, Pincode (villages counted per PIN, district and sub-district) | 672,600 |
| pincode_urban | Localbody Code, Localbody Type Name, Pincode | 7,307 |

What ends up in the pack:

- **`states`**: one row per LGD state. Id `lgd:state:<State Code>` (with `#india-view` rows),
  column `lgd`, `kind` (state or union territory, from LGD's "State or UT"), `iso` (ISO 3166-2,
  derived from LGD's English name), `name` (curated name, else LGD's) and `aliases`. The geometry is
  the union of the PIN areas whose crosswalk district lies in the state.
- **`districts`**: id `lgd:district:<District Code>`, columns `lgd`, `lgd_name` (LGD's English
  name), `census2011` (LGD's Census 2011 code), `state_code`, `name` (curated or LGD's) and
  `aliases`. The geometry is the union of the PIN areas the crosswalk puts in the district.
- **`cities`**: id `lgd:ulb:<Local Body Code>`, columns `lgd`, `official_name` (LGD's ULB name),
  `name` (LGD's name without type words, or curated), `type` (LGD's ULB type from the PIN table),
  `census2011`, `local_name` (LGD's local-language name), `members` (LGD codes), `state_code`,
  `district` and `aliases`. The geometry is the PIN areas LGD's `pincode_urban` lists for the ULB
  (rule "lgd"), extended by the neighbour and enclosure rules. LGD's village table decides which
  areas are rural.
- **`pincodes`**: per PIN area, `lgd_district`, `lgd_subdistrict` and `city` (`lgd:ulb:<code>`).
  These come from the crosswalk. Its first district rule is "the district (then sub-district) most
  of the PIN code's LGD villages are in", which answered for 17,143 areas against 2,039 for the
  India Post fallback (packbuild/docs/packs.md).
- **`neighbourhoods`**: a post office point is a neighbourhood only if its PIN area is in a city.
  It takes that city's id and names (`city_of_pin`, `city_names`), all from LGD.
- **`regions`**: datasets/regions/ind.json's `lgd_units` (`district:<code>`,
  `subdistrict:<code>`; Mumbai Metropolitan Region) are checked against the crosswalk's LGD
  district and sub-district per PIN area.
- **Curated data keyed by LGD codes**: datasets/names/ind.json (99 units, 5 cities) is keyed by LGD
  code, and `names.check(directory)` fails the build if a code or `lgd_name` no longer matches LGD.
- **Engine**: src/placewise/engine/naming/ind.py reads the `lgd` column for states, districts and
  cities. The tests and the e2e cases use `lgd:` ids.

What removing LGD breaks:

| Layer | Without LGD |
|---|---|
| `states` | Rebuildable from India Post's state per office (`state_code` already ISO), at the cost of the `lgd:state:` ids, `kind` and local names |
| `districts` | Rebuildable from India Post's district per office, which is already crosswalk rule 2. But the names are India Post's (upper case, May 2024, pre-rename forms such as Aurangabad and Osmanabad), not every LGD district has offices filed under it, and the ids, `census2011` and `lgd_name` go |
| sub-districts | Lost. Used only for regions' `lgd_units` (MMR's talukas) |
| `cities` | Lost. No accepted source gives ULBs with their PIN areas, so the layer cannot be drawn |
| `pincodes` | Loses `lgd_district`, `lgd_subdistrict` and `city` |
| `neighbourhoods` | Lost as defined: membership is "inside a city" |
| `regions` | District-based regions survive on India Post districts. `lgd_units` regions need sub-districts |

### Replacement options

| Option | Licence | Covers | Effort |
|---|---|---|---|
| **A. The same LGD reports from data.gov.in** (catalogue above: States, Districts, Sub-Districts, Villages, Local Bodies, Villages with PIN Codes, Local Bodies with PIN Codes; monthly) | GODL, accepted. Catalogue "Released Under: NDSAP", footer GODL; AIKosh copies "Open Government License, India" | Everything LGD provides today: the same Ministry, the same tables, the same codes | Low to moderate. data.gov.in refuses scripts, so the maintainer downloads by hand (or through the API with a key) and hashes into the lockfile. The headers may differ from the lgdirectory CSVs (lgd.py checks them). "Local Bodies" must be filtered to urban types. The credit changes to GODL's section 5 template. A variant: keep the mirror bytes but compare them once with a data.gov.in download of the same month. If the rows are identical, GODL's "or otherwise" covers them |
| B. Census of India 2011 (Village/Town-wise Primary Census Abstract on data.gov.in, one resource per district, for example https://www.data.gov.in/resource/villagetown-wise-primary-census-abstract-2011-thane-district-maharashtra) | GODL (data.gov.in footer). Not checked per resource | 2011 states, districts, sub-districts, villages and towns with Census 2011 codes. No PIN mapping, no ULB codes, 2011 units (about 640 districts; no Telangana or Ladakh; many districts created since) | High. About 640 resource downloads, a 2011-to-current concordance, and no city to PIN link |
| C. India Post directory (`indiapost-pincode-directory`, already in the pack) | GODL, accepted | State and district names per office. No codes, no sub-districts, no ULBs | Low for states and districts (the code path exists as crosswalk rule 2). Cities and neighbourhoods are lost |
| D. Natural Earth admin1 (`naturalearth`) | Public domain, accepted | States as de facto surveyed-ish polygons, ISO codes. No districts, no codes beyond ISO, no PINs | Low for states. The world pack already answers admin1 from it |
| E. Survey of India / Bhuvan | No licence (Bhuvan). SoI: account and order, "consultative, research and education" use (placewise `packbuild/docs/packs.md`, "India pack") | Official boundaries | Refused |
| F. OCHA COD-AB IND (`ocha-cod-ab`; FAO GAUL from Survey of India, 2023-10-23) | CC-BY-3.0-IGO, accepted | Admin 1 38, admin 2 701 polygons, English names, GAUL `srcid` codes. Not India's view (GAUL's Kashmir split and disputed units, `research/sources/ocha-cod-ab.md`). No LGD codes, no ULBs, no PINs | Moderate. Districts would be 701 against LGD's 790, and polygons, not PIN unions |
| G. geoBoundaries IND (`geoboundaries`) | ADM1 `LicenseRef-CC-BY-2.5-IN` (accepted); ADM2 ODbL (`-sa` packs only) | States in India's view (DataMeet); districts (2021) only under share-alike. No ULBs, no PINs | Moderate (ADM1). ADM2 is not usable in attribution packs |
| H. Wikidata (`wikidata`) | CC0, accepted | LGD codes as properties: P12747 LGD State or UT Code (36 items), P12746 LGD District Code (791), P12748 LGD Subdistrict Code (7,227), P12745 LGD Village Code (78,705, of which 20,925 also have a postal code P281), P6425 LGD local body code (7,720, mostly gram panchayats: 6,124; urban types only about 250: 90 municipal councils, 87 municipalities, 59 cantonment boards, 14 municipal corporations ...). Counts from the Wikidata Query Service, 2026-12-15 | Moderate for states, districts and sub-districts: it keeps the `lgd:` ids and names, with India Post or Wikidata village PINs as the crosswalk. Cities are mostly missing (about 250 of LGD's 5,050 ULBs) and village PIN coverage is about a quarter |

### Recommendation

**Option A.** It is the only option that keeps every layer, id and column as built today. The
Ministry already publishes the same seven tables on data.gov.in, where GODL grants adaptation. The
work is mostly logistics:

1. download the data.gov.in resources (or the AIKosh copies, after checking that they are
   identical) by hand;
2. record their resource URLs and dates in this record;
3. point the registry's downloads at the archived files, or keep the mirror after a row-for-row
   comparison with them;
4. replace the credit with GODL's section 5 statement.

Until then the registry's `LicenseRef-GODL-India` claim for `lgd-directory` is not supported, and
the honest licence id for the current bytes is `LicenseRef-GoI-Website-Copyright-Policy`, which
the gate refuses. If data.gov.in cannot be reached at all, the fallback is H plus C:

- Wikidata (CC0) gives LGD codes and names for states, districts and sub-districts;
- India Post (GODL) gives each PIN area's district;
- `cities` and `neighbourhoods` are dropped until an accepted ULB-to-PIN source exists.

### Option A: channels tried (2026-12-15)

Every legitimate channel to the GODL copies was tried from the build machine (a Canadian address)
on 2026-12-15, in this order. None gave any bytes, so nothing was archived, nothing was compared
and the six inputs stay `publish: blocked`. No anonymising proxy, VPN or scraping service was used,
and no identity was given to any form.

1. **data.gov.in, directly and in a headless browser.** `www.data.gov.in` is served by Akamai
   (`www.data.gov.in.edgesuite.net`). To curl it answered HTTP 503 with an edge error page
   (reference `#102.8cf32b17...`). To headless Chromium, through placewise's new `datagovin`
   recipe (packbuild/browser/datagovin.py), it answered HTTP 403 "Access Denied. You don't have
   permission to access [...] on this server" (reference `#18.8cf32b17...`) for the home page,
   the catalogue, all the resource pages tried
   (`/resource/local-government-directory-lgd-states`, `-villages`, `-local-bodies`) and
   `/datasets_webservices/datasets/7163843`. `data.gov.in` (164.100.61.218, .198) and
   `api.data.gov.in` refused TCP connections on ports 80 and 443. WebFetch (another network) also
   got HTTP 403 for the villages-with-PIN resource page. The Internet Archive's crawler got the
   same 403 (below), so the refusal is not only of Canadian addresses. It is a refusal of the
   network, not a human check. Nothing the recipe may do gets past it.
2. **The OGD API (api.data.gov.in).** The host refused the connection, so no key, sample or
   personal, could be tried. data.gov.in's sample key (prefix `579b464db66ec23bdd000001`, shown on
   its API pages for testing, as the R package datagovindia's documentation describes) returns
   10 records per call, so it cannot fetch a 672,600-row table. A search snippet of the
   villages-with-PIN resource page reports "API for this resource does not exist" with a "Request
   API" form, and the AIKosh entries point at data.gov.in's "datasets_webservices" pages. The API
   is therefore probably not a route at all, and a personal key would be needed if it were. Not
   verified, since the pages could not be read.
3. **Other official GODL channels.**
   - AIKosh (aikosh.indiaai.gov.in, reachable) lists seven LGD entries, licence "Open Government
     License, India", updated 2026-11-26. Each is a link, not a copy. Their records (the page's
     embedded API response) have `"dataset_source": "External"`, `"pull_source": "url"`, a
     `fileDownloadableUrl` and `filePath` of null and a size of 0, and point to data.gov.in:
     States `datasets_webservices/datasets/7163843`, Districts `7163847`, Sub-Districts `7163854`,
     Villages `7163864`, Local Bodies `7163872`, Villages with PIN `7246503`, Urban with PIN
     `7246652`. Its API (`aikosha-api.indiaai.gov.in`) answers "Forbidden" outside the page.
   - The Ministry of Panchayati Raj's LGD page (https://panchayat.gov.in/lgd/) links to
     lgdirectory.gov.in and to letters, a brochure and a manual. It has no data release. The
     ministry's "Consolidated LGD codes of panchayats" are documents under the website copyright
     policy, not GODL, and not these tables.
4. **Wayback Machine.** The CDX index (intermittently "Temporarily Offline", answered on retry)
   has, for the LGD resources:
   - resource pages of 2023-02-01 (JavaScript shells) and of 2026-05-28 (HTTP 403);
   - `datasets_webservices/datasets/7246652` of 2024-05-08 and 2025-05-06 (a shell, no metadata);
   - the catalogue of 2025-05-05 (catalogue nid 7166949, uuid
     `5aefd6b6-f0ed-4b11-aa87-a2f2f7277227`, "Catalog API not available"; no resource list);
   - the catalogue's resource list call, `backend/dmspublic/v1/resources?filters[catalog_reference]=7166949`
     (2023-02-01, HTTP 401);
   - the data files `files/ogdpv2dms/s3fs-public/datafile/lgd_villages.csv` and
     `files/ogd20/ogdpv2dms/s3fs-public/datafile/lgd_villages.csv` / `lgd_localbodies.csv`, captured
     2025-06-09: HTTP 403 on www, and a 302 to www on the bare host.

   There is no capture of any LGD data file's content. Those file paths are where data.gov.in keeps
   the files.

What we have is unchanged: the six mirror archives the pack was built from are in the raw archive
and in `sources.lock.json` (hashes below), so the India pack builds as before. They are blocked
only from release.

### Maintainer steps to lift the block

The block can only be lifted from a network www.data.gov.in serves, by a person, with their own
details in data.gov.in's download form. That form is why the recipe cannot do it.

1. In a normal browser on such a network, open each resource page and download its CSV:
   - https://www.data.gov.in/resource/local-government-directory-lgd-states
   - https://www.data.gov.in/resource/local-government-directory-lgd-districts
   - https://www.data.gov.in/resource/local-government-directory-lgd-sub-districts
   - https://www.data.gov.in/resource/local-government-directory-lgd-local-bodies
   - https://www.data.gov.in/resource/local-government-directory-lgd-villages-pin-codes
   - https://www.data.gov.in/resource/local-government-directory-lgd-local-bodies-pin-codes

   For each, note the page's "Updated On" date and the file's own URL (the download link).
2. Get the mirror's daily report of the same day. data.gov.in refreshes on the 1st of the month,
   so for an "Updated On" of 01/12/2026 that is `01Dec2026` in `<table>.Dec2026.7z`, released on
   the mirror (https://github.com/ramSeraph/opendata/releases/tag/lgd-archive-extra1) after the
   month ends. Until then, use the nearest day, `30Nov2026` in `<table>.Nov2026.7z`. Then, in
   placewise, once per table:

       python -m packbuild.ind.lgd.compare TABLE GODL.csv TABLE.Dec2026.7z --day 01Dec2026

   with TABLE = states, districts, subdistricts, urban_local_bodies (with the Local Bodies CSV),
   pincode_villages (with Villages with PIN) and pincode_urban (with Local Bodies with PIN). If the
   CSV's headers are spelt differently, add `--rename "<its header>=<LGD's header>"`. The command
   exits 0 only when the rows are identical over every column the build reads.
3. **If all six are identical**, this is option A's compare-once variant:
   - record here, per table, the resource URL, its "Updated On", the file URL, the CSV's SHA-256
     and the command's output;
   - in `sources.lock.json`, remove `publish` from the six `lgd-directory` entries;
   - write the decision as "LGD compare-once of <date>: the mirror's reports equal the data.gov.in
     GODL resources row for row (research/sources/lgd-directory.md)", in this record and in the
     commit message.

   The registry credit is already GODL's section 5 statement. Re-check its "(reports of
   31/10/2026)" against the compared day.
4. **If any differ**, the GODL bytes must replace the mirror's:
   - archive the CSVs: `python -m packbuild.sources add lgd-directory <download> <file> --url <the
     file URL>`, after pointing the registry downloads at those URLs;
   - teach `lgd.download` to read a CSV as well as a 7z;
   - cut "Local Bodies" to urban types;
   - run `lock`;
   - rebuild ind;
   - run the golden diff restricted to India points.

   `publish` then goes from those entries only.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `districts/districts.Oct2026.7z` | 2026-12-15 | 10,693 | `35549193df254ade7c54fe1b2d745f21862d75140cc07bca053860ac9966608c` | yes |
| `pincode_urban/pincode_urban.Oct2026.7z` | 2026-12-15 | 100,982 | `c70f710efc87016821138808040b973953317a1b6f0e3da08ce796da947cee13` | yes |
| `pincode_villages/pincode_villages.Oct2026.7z` | 2026-12-15 | 6,777,191 | `65f5c6b14ad7040a32fd5fe38898acc09d3717419e6a93c752c828fb44e8cc0d` | yes |
| `states/states.Oct2026.7z` | 2026-12-15 | 1,357 | `80612e43a91cc188fba253997d972c5821447e5f1690efab07d02d6431f0098d` | yes |
| `subdistricts/subdistricts.Oct2026.7z` | 2026-12-15 | 124,208 | `3c237767b529ba0537ff869ac6fb4414d5d2e2533ebd6b211af5451c1a08b16b` | yes |
| `urban_local_bodies/urban_local_bodies.Oct2026.7z` | 2026-12-15 | 79,706 | `7359f4aa6ee6e18d0ab568ab2818f1874120572737f73f10f72a9d5dc644dc58` | yes |
<!-- lock:end -->
