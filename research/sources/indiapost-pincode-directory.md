---
updates: monthly
---

# indiapost-pincode-directory: All India Pincode Directory (Department of Posts)

## What it is

Publisher: Department of Posts (India Post), Ministry of Communications, Government of India.
Dataset: "All India Pincode Directory", every post office with its PIN code, office type (HO, SO,
BO), delivery status, division, region, circle, district, state and, for most offices, a latitude
and longitude. The official file is the CSV download of the data.gov.in resource "All India
Pincode Directory till last month" (API resource 5c2f62fe-5afa-4119-a499-fec9d604d5bd), in the
catalogue "All India Pincode Directory (Through WebService)", granularity monthly, published
04/12/2020, reference URL https://www.indiapost.gov.in/vas/pages/findpincode.aspx.

## Where it comes from

Landing page: https://www.data.gov.in/catalog/all-india-pincode-directory

Download URL packbuild uses:

| Key | URL |
|---|---|
| directory_mirror | https://raw.githubusercontent.com/dropdevrahul/pincodes-india/d26206918dd2fb9f155bfba18de0421bd5fa0ca8/pincode.csv |

data.gov.in refuses scripted requests, and its API needs a free key, so the build fetches a copy
of the CSV taken from data.gov.in in May 2024 and pinned to a commit (2024-05-05, commit message
"feat: adds pincode.csv from official source of data.gov.in"; `pincode.csv`, 23,760,720 bytes at
that commit, per the GitHub API on 2026-12-15), or a manually downloaded current CSV
(`--pincode-directory`).

## Terms

Registry licence id: `LicenseRef-GODL-India`. Registry credit, GODL's section 5 statement filled in
(since 2026-12-15): "Department of Posts, Ministry of Communications, Government of India, 2020,
All India Pincode Directory (resource "All India Pincode Directory till last month", copy of May
2024), Open Government Data (OGD) Platform India, 04/12/2020,
https://www.data.gov.in/catalog/all-india-pincode-directory. Published under Government Open Data
License - India: https://www.data.gov.in/Godl". The year and date are the catalogue's "Published
On"; the version is the monthly resource's May 2024 copy the build reads.

### data.gov.in

The live pages answered HTTP 403 to scripts on 2026-12-15. Internet Archive copies:

- The catalogue page https://www.data.gov.in/catalog/all-india-pincode-directory (copies of
  2024-06-24 to 2024-09-21) renders its content client-side; the archived HTML shows only the
  title "All India Pincode Directory" and the site footer:

  > The content published on data.gov.in are owned by the respective Ministry/State/Department/Organization licensed under the Government Open Data License - India

  http://web.archive.org/web/20240921054230/https://www.data.gov.in/catalog/all-india-pincode-directory
  (retrieved 2026-12-15).

- The resource page, copy of 2025-06-26:

  > All India Pincode Directory till last month
  > Catalog : All India Pincode Directory (Through WebService)
  > Published On: 04/12/2020
  > Updated On 26/06/2025
  > Data is dynamically generated through API
  > Granularity: Monthly
  > Reference URL of Resource: https://www.indiapost.gov.in/vas/pages/findpincode.aspx

  http://web.archive.org/web/20250626150142/https://www.data.gov.in/resource/all-india-pincode-directory-till-last-month
  (retrieved 2026-12-15). The resource page has the same GODL footer and no licence line of its
  own. Archived copies after 2025-06-26 are all 403 pages.

### GODL

The operative clauses of the Government Open Data License - India (Gazette notification of
10 February 2017) are quoted in full in the indiapost-pincode-boundary doc. In short: a
worldwide, royalty-free, non-exclusive licence to use, adapt, publish and create derivative works
"for all lawful commercial and non-commercial purposes", on condition of attribution (provider,
source, licence and the DOI or URL of the data, in the section 5 template) and non-endorsement;
it covers users who obtain the data "directly from the data provider(s) or otherwise"; it excludes
personal information and data the provider is not authorised to license; and the provider may
withdraw it for a dataset that should not have been published (section 7(c)).
https://www.data.gov.in/sites/default/files/Gazette_Notification_OGDL.pdf, read from
http://web.archive.org/web/20260410130930/https://www.data.gov.in/sites/default/files/Gazette_Notification_OGDL.pdf
(retrieved 2026-12-15).

### The mirror's repository

The pinned repository (dropdevrahul/pincodes-india) **declares an MIT licence for the whole
repository**: GitHub reports `MIT`, and its `LICENSE` file, present at the pinned commit, begins

> MIT License
>
> Copyright (c) 2024 [the repository owner]
>
> Permission is hereby granted, free of charge, to any person obtaining a copy

https://github.com/dropdevrahul/pincodes-india/blob/d26206918dd2fb9f155bfba18de0421bd5fa0ca8/LICENSE
(retrieved 2026-12-15; owner's name elided here). The README says only:

> Collection of Pincode related data for Indian states as well as clients in several languages for the offical https://data.gov.in/resource/all-india-pincode-directory-till-last-month#api

https://github.com/dropdevrahul/pincodes-india/blob/d26206918dd2fb9f155bfba18de0421bd5fa0ca8/README.md
(retrieved 2026-12-15).

Assessment: the licence id is supported for the official data: the Department of Posts publishes
the directory on data.gov.in, whose footer puts all content under GODL. **Flag: the GODL claim
rests on the data.gov.in copy; the bytes come from a GitHub repository whose blanket MIT licence
nominally covers `pincode.csv`.** The repository owner holds no rights in the government data and
cannot relicense it, so the MIT notice adds nothing for the data (it would matter only for any
original contribution, of which a verbatim copy has none); placewise should rely on GODL and not
repeat the MIT notice. The copy's fidelity rests on the commit message and README; there is no
official checksum, and the copy is from May 2024, while data.gov.in's resource was updated monthly
until at least June 2025. A manually downloaded official CSV, hashed into the lockfile, would
remove both doubts. The credit gives GODL's template fields (year and date of publication, the
copy's month, and the catalogue URL of the data rather than the portal's).

## Coverage

India: every post office (head, sub and branch offices) with PIN code, office type, delivery
status, division, region, circle, district and state, and coordinates for most offices. District
and state names upper case, as published. Vintage: May 2024 (mirror copy).

## Quirks and how packbuild uses it

- Coordinates are WGS84; placeholder values (NA, 1/1, blanks) and points outside India's extent
  are dropped, not repaired.
- Districts and states are the Department of Posts' own assignment of each office.
- Gives each PIN code area its district and state (the boundary file has neither): the ones most
  of its offices are filed under; a PIN area without offices takes its neighbour's by longest
  shared border. Since 2026.12 these are the India pack's states and districts
  (`indiapost:district:<ISO 3166-2>:<slug>`), with curated names where the directory's are outdated
  (`research/ind-districts.md`); before, LGD's tables decided and the directory filled gaps. The
  district column also decides which PIN areas make up each curated region.
- The directory (May 2024) lacks 56 districts created since; their PIN areas stay with the
  district they came from (`research/ind-districts.md`).
- Packs up to 2026.11.1 also took neighbourhood points from it: post offices inside LGD cities.
- Feeds `ind/pincodes`, `ind/post_offices`, `ind/states`, `ind/districts`, `ind/regions`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `directory_mirror/pincode.csv` | 2026-12-15 | 23,760,720 | `84af12fa29adddedfa9addcf46546000d89d2e2899b2993dc88050fafc8861e2` | yes |
<!-- lock:end -->
