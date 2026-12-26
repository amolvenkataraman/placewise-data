---
updates: unknown
---

# indiapost-pincode-boundary: All India Pincode Boundary (Department of Posts)

## What it is

Publisher: Department of Posts (India Post), Ministry of Communications, Government of India.
Dataset: "All India Pincode Boundary Geo JSON", the geofenced delivery post office PIN code
areas (19,312 polygons) published in 2025 with the "Know Your PIN Code" portal. data.gov.in
catalogue: "This will provide the Pincode boundary of Post offices in India in Geo.Json format",
contributor "Ministry of Communications Department of Posts", published and updated 09/05/2025.

## Where it comes from

Landing page: https://www.data.gov.in/catalog/all-india-pincode-boundary-geo-json

Download URL packbuild uses:

| Key | URL |
|---|---|
| boundary_mirror | https://raw.githubusercontent.com/iphils/geomap/6180dbf274ecefad92dbc6de01a6dd42ffcc3ae1/All_India_pincode_Boundary-19312.geojson |

The official catalogue page and its AIKosh copies
(https://aikosh.indiaai.gov.in/home/datasets/details/all_india_pincode_boundary_geo_json.html,
https://aikosh.indiaai.gov.in/home/datasets/details/delivery_post_office_pincode_boundary.html)
offer no file that can be fetched automatically: data.gov.in refuses scripted requests, and
AIKosh downloads go through a click-through. The build therefore fetches a copy of the official
file `All_India_pincode_Boundary-19312.geojson` from a GitHub repository, pinned to a commit
(90,323,809 bytes, git blob 6a73f2dfc85b9c7657b24c6523e8ca882cb4a8c7; the registry notes it is
byte-identical in three unrelated repositories), or a manually downloaded official copy
(`--pincode-boundaries`). The GitHub API confirms the blob id and size at the pinned commit
(2026-12-15).

## Terms

Registry licence id: `LicenseRef-GODL-India`. Registry credit, GODL's section 5 statement filled in
(since 2026-12-15): "Department of Posts, Ministry of Communications, Government of India, 2025,
All India Pincode Boundary Geo JSON, Open Government Data (OGD) Platform India, 09/05/2025,
https://www.data.gov.in/catalog/all-india-pincode-boundary-geo-json. Published under Government
Open Data License - India: https://www.data.gov.in/Godl".

### The data.gov.in catalogue page

data.gov.in answered HTTP 403 to scripts on 2026-12-15; the page was read from the Internet
Archive copy of 2026-04-09:
http://web.archive.org/web/20260409202352/https://www.data.gov.in/catalog/all-india-pincode-boundary-geo-json%0A
(retrieved 2026-12-15; an earlier copy of 2025-05-10 is the same). The page shows:

> Released Under: National Data Sharing and Accessibility Policy (NDSAP)
> Contributor: Ministry of Communications Department of Posts

and the site-wide footer:

> The content published on data.gov.in is owned by the respective Ministry/State/Department/Organization and licensed under the Government Open Data License - India

The catalogue entry itself names NDSAP; GODL comes from the footer, which applies it to all
content on the site. AIKosh lists the same dataset with "LICENSE Open Government License,
India" (AIKosh page above, retrieved 2026-12-15).

### GODL

https://www.data.gov.in/Godl answers HTTP 403 to scripts, and its archived copies render the
text client-side. The operative text was read from the Gazette notification the page is based
on: Gazette of India, Extraordinary, Part I Section 1, No. 42, 13 February 2017, Ministry of
Electronics and Information Technology notification F.No. 8(2)/2013-EG-I of 10 February 2017,
https://www.data.gov.in/sites/default/files/Gazette_Notification_OGDL.pdf, read from
http://web.archive.org/web/20260410130930/https://www.data.gov.in/sites/default/files/Gazette_Notification_OGDL.pdf
(retrieved 2026-12-15). Footnote markers are omitted from the quotes.

> all users are provided a worldwide, royalty-free, non-exclusive license to use, adapt, publish (either in original, or in adapted and/or derivative forms), translate, display, add value, and create derivative works (including products and services), for all lawful commercial and non-commercial purposes, and for the duration of existence of such rights over the data or information.

(section 3)

> a. Attribution: The user must acknowledge the provider, source, and license of data by explicitly publishing the attribution statement, including the DOI (Digital Object Identifier), or the URL (Uniform Resource Locator), or the URI (Uniform Resource Identifier) of the data concerned.
> b. Attribution of Multiple Data: If the user is using multiple data together and/or listing of sources of multiple data is not possible, the user may provide a link to a separate page/list that includes the attribution statements and specific URL/URI of all data used.
> c. Non-endorsement: The user must not indicate or suggest in any manner that the data provider(s) endorses their use and/or the user.

(section 4)

> Unless the user is citing the data using an internationally accepted data citation format, an attribution notice in the following format must be explicitly included:
> "[Name of Data Provider], [Year of Publication], [Name of Data], [Name of Data Repository/Website], [Version Number and/or Date of Publication (dd/mm)], [DOI / URL / URI]. Published under [Name of License]: [URL of License]."

(section 5)

> h. "User" means natural or legal persons, or body of persons corporate or incorporate, acquiring rights in the data (whether the data is obtained directly from the data provider(s) or otherwise) under this license.

(section 2)

> The license does not cover the following kinds of data: a. Personal Information; b. Data that the data provider(s) is not authorized to license, that is data that is non-shareable and/or sensitive; c. Names, crests, logos and other official symbols of the data provider(s); d. Data subject to other intellectual property rights, including patents, trade-marks and official marks; [...]

(section 6)

> c. Upon determination by the data provider(s) that a specific data set has been published that includes one or multiple kinds of data listed in section 6 of this document, the data provider(s) may terminate the applicability of the license for that data, and this termination will have the effect of revocation of all rights provided under Section 3 of this license, including but not limited to immediate retraction of the data set concerned from public access.

(section 7)

### The mirror's repository

The pinned repository (iphils/geomap) has no licence file; GitHub reports no licence. Its
README, titled "Simple scripts to decipher [India's Postal Codes](https://www.data.gov.in/catalog/all-india-pincode-boundary-geo-json)",
links the data.gov.in catalogue as the origin of the file and describes only its scripts; it
claims no licence over the data
(https://github.com/iphils/geomap/blob/6180dbf274ecefad92dbc6de01a6dd42ffcc3ae1/README.md,
retrieved 2026-12-15).

Assessment: the licence id is supported for the official file: the Department of Posts published
it on data.gov.in, whose footer puts all content under GODL, and AIKosh says the same. **Flag: the
GODL claim rests on the data.gov.in (and AIKosh) copy; the bytes come from a GitHub repository.**
That is acceptable because GODL covers users who obtain the data "directly from the data
provider(s) or otherwise" and the mirror claims nothing, provided the mirrored file is the
official one; the registry's identity argument (same blob in three unrelated repositories, file
name and feature count matching the catalogue) is circumstantial, since no official checksum is
published and data.gov.in could not be fetched to compare. A manually downloaded official copy,
hashed into the lockfile, would close this. The credit gives GODL's template fields, including the
year (2025), the date of publication (09/05/2025) and the catalogue URL of the data, so it meets
section 5. Section 7(c) lets the provider withdraw the licence for a dataset it
decides should not have been published; for boundary data touching India's borders that is a
real, if small, risk.

## Coverage

India: 19,312 delivery post office PIN code areas. GeoJSON in WGS84 longitude/latitude (CRS84);
properties Pincode, Office_Name, Division, Region, Circle. Published 2025. Boundaries follow
India's official view, as published by a Government of India body.

## Quirks and how packbuild uses it

- Text properties are padded with trailing spaces.
- The file carries no district or state; the build joins those from the All India Pincode
  Directory (indiapost-pincode-directory).
- The areas are delivery zones, not administrative units, and do not nest inside states or
  districts.
- India's states and districts, and its curated regions, are drawn as unions of PIN code areas
  (each area's district and state from the India Post directory, regions grouped by district or
  listed), unsimplified so they answer exactly as the PIN areas do; no district polygons are
  openly licensed. Packs up to 2026.11.1 drew LGD-keyed units and cities the same way.
- Feeds `ind/pincodes`, `ind/states`, `ind/districts`, `ind/regions`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `boundary_mirror/All_India_pincode_Boundary-19312.geojson` | 2026-12-15 | 90,323,809 | `fda259ea5e9a44ad992080f9edb9b21d81e4dc64d27a1812436943d956661947` | yes |
<!-- lock:end -->
