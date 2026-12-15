# lgd-directory: Local Government Directory (LGD), Ministry of Panchayati Raj

## What it is

Publisher: Ministry of Panchayati Raj (MoPR), Government of India; the site is built and run by
the National Informatics Centre (NIC). The Local Government Directory is the official register of
India's land regions (states, districts, sub-districts, villages), local governments (panchayats,
urban local bodies) and their codes, with reports linking villages and urban local bodies (ULBs)
to PIN codes. LGD describes itself as "A collaborative work initiative between Ministry of
Panchayati Raj (MoPR) and Office of the Registrar General of India (ORGI), Ministry of Home
Affairs (MHA)" (https://lgdirectory.gov.in/, retrieved 2026-12-15).

The build uses six reports: states, districts, sub-districts, urban local bodies, villages by PIN
code and ULBs by PIN code, in the October 2026 monthly archive (the newest daily CSV in it).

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

Registry licence id: `LicenseRef-GODL-India`. Registry credit: "Ministry of Panchayati Raj,
Government of India. Local Government Directory (lgdirectory.gov.in), as published on the Open
Government Data (OGD) Platform India (data.gov.in), under the Government Open Data Licence - India
(GODL), https://www.data.gov.in/Godl".

**Flag: the GODL claim rests on the data.gov.in copy, but the bytes come from lgdirectory.gov.in
by way of a third-party mirror.** The three layers, in turn:

### (a) lgdirectory.gov.in's own terms

The site does not name GODL or any open licence. Its copyright policy is the standard Government
of India website clause:

> Material featured on this site may be reproduced free of charge in any format or media without requiring specific permission. This is subject to the material being reproduced accurately and not being used in a derogatory manner or in a misleading context. Where the material is being published or issued to others, the source must be prominently acknowledged. However, the permission to reproduce this material doesn't extend to any material on this site, which is explicitly identified as being the copyright of a third party. Authorisation to reproduce such material must be obtained from the copyright holders concerned.

https://lgdirectory.gov.in/copyRightPolicy.do (retrieved 2026-12-15, live).

Its terms and conditions add a disclaimer and governing law:

> Though all efforts have been made to ensure the accuracy and currency of the content on this website, the same should not be constructed as a statement of law or used for any legal purposes. In case of any ambiguity or doubts, users are advised to verify/check with the State Departments and/or other source(s), and to obtain appropriate professional advice.

> These terms and conditions shall be governed by and constructed in accordance with the Indian Laws. Any dispute arising under the terms and conditions shall be subject to the jurisdiction of the courts of India.

https://lgdirectory.gov.in/termsconditions.do (retrieved 2026-12-15, live).

This permission is attribution-like (reproduce free of charge, accurately, not derogatory or
misleading, acknowledge the source). It says "reproduced", not adapted; it is not a formal
licence and has no termination or versioning terms. The site does not state terms for its
download section, which sits behind a captcha.

### (b) LGD on data.gov.in

data.gov.in has a catalogue "Local Government Directory (LGD)", contributor Ministry of Panchayati
Raj, "Released Under: National Data Sharing and Accessibility Policy (NDSAP)", published
22/07/2022, updated 05/05/2025 (Internet Archive copy of
https://www.data.gov.in/catalog/local-government-directory-lgd of 2025-05-05:
http://web.archive.org/web/20250505180942/https://www.data.gov.in/catalog/local-government-directory-lgd,
retrieved 2026-12-15). A web search on 2026-12-15 found resources in it named "Local Government
Directory (LGD) - States", "- Sub-Districts", "- Local Bodies", "- Villages" and "- Villages with
PIN Codes". The live pages return HTTP 403 to scripts and the Internet Archive holds no readable
copy of the resource pages, so I could not confirm which reports, which dates, or whether an
urban (ULB) PIN report and a districts resource are among them. The catalogue page itself names
NDSAP, not GODL; GODL comes from the site-wide footer:

> The content published on data.gov.in are owned by the respective Ministry/State/Department/Organization licensed under the Government Open Data License - India

(same archived page, footer). AIKosh (IndiaAI) also lists "Local Government Directory (LGD) -
States", with "LICENSE Open Government License, India"
(https://aikosh.indiaai.gov.in/home/datasets/details/local_government_directory_lgd_states.html,
retrieved 2026-12-15).

GODL itself (Gazette of India notification of 10 February 2017) is attribution-only plus
non-endorsement; see the indiapost-pincode-boundary doc for the operative clauses. Its
definition of "User" covers data "obtained directly from the data provider(s) or otherwise",
which helps a user who takes the same data from another copy, but only for data that the provider
has published under GODL.

### (c) The mirror's licence

The mirror repository's licence file is an Unlicense dedication limited to its own code:

> The following covers code in this repository which I have written.
> Anything which was copied and cannot be covered under this has an
> explicit license mentioned in the file or in its proximity.

https://github.com/ramSeraph/opendata/blob/master/UNLICENSE (retrieved 2026-12-15). The README
(https://github.com/ramSeraph/opendata/blob/master/README.md) and `lgd/README.md` describe code
"for pulling data from Local Government Directory" and state no licence for the data. The mirror's
data page says only "Public data collected from Indian government sources"
(https://ramseraph.github.io/opendata/lgd, retrieved 2026-12-15). The mirror claims no rights over
the data, so its terms neither add nor remove anything.

Assessment: the licence id is **only partly supported**. The rights in the bytes the build reads
come from lgdirectory.gov.in, whose own terms are the Government of India website copyright
policy (free reproduction with accuracy, no derogatory or misleading use, and acknowledgement),
not GODL. The same Ministry does publish LGD reports on data.gov.in, where the site-wide footer
puts them under GODL, but I could not confirm that every report the build uses (in particular the
ULB PIN report and districts) is among them, nor that the data.gov.in copies are current. Both
regimes are attribution-only in substance, so the pack's family does not change, but the
registry's credit says "as published on [...] data.gov.in", which is not where the bytes come
from. Options: (1) keep GODL and record that the identical reports are on data.gov.in, after
confirming each report there by hand; or (2) give the source its own licence id for the
lgdirectory.gov.in copyright policy (an attribution-family LicenseRef) and change the credit to
"Ministry of Panchayati Raj, Government of India, Local Government Directory
(https://lgdirectory.gov.in/), reproduced under its copyright policy". GODL's attribution
template (provider, year, data name, repository, version or date, URL) is not met by the
current credit either: it lacks the year, the report date and a URL of the data.

The mirror breaks the site's captchas to download; that is the mirror's conduct, not a licence
term, but it is worth knowing that the build depends on it.

## Coverage

India: all states and union territories, districts, sub-districts, urban local bodies, and the
village and ULB to PIN code tables. Names in English as LGD publishes them. Codes are LGD's.
Vintage: LGD daily reports as of the newest day in the October 2026 archive.

## Quirks and how packbuild uses it

- data.gov.in blocks scripted downloads, so the build reads the mirror's monthly 7z archives of
  the daily CSVs (one CSV per day; the newest day is read). The mirror adds nothing to the
  reports.
- Codes become ids: `lgd:state:<code>`, `lgd:district:<code>`, `lgd:ulb:<code>`.
- LGD's PIN tables are noisy (a PIN code listed for every ULB of a state is an office address,
  not membership), so the India pack's states, districts and cities are postal approximations:
  unions of the PIN areas LGD's tables put in each unit (packbuild/README.md, India pack).
- Also decides which city each neighbourhood point belongs to (its PIN area's city in the
  crosswalk).
- Feeds `ind/states`, `ind/districts`, `ind/cities`, `ind/pincodes`, `ind/neighbourhoods`.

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
