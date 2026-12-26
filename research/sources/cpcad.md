---
updates: irregular
---

# cpcad: Canadian Protected and Conserved Areas Database (CPCAD), December 2025

## What it is

Publisher: Environment and Climate Change Canada (ECCC), Canadian Wildlife Service. Dataset:
Canadian Protected and Conserved Areas Database (CPCAD), December 2025 edition (the newest on
ECCC's CPCAD page on 2026-12-15). CPCAD is compiled by ECCC from data supplied by federal,
provincial, territorial and other reporting authorities, and covers protected areas in all IUCN
governance categories, other effective area-based conservation measures (OECMs) and recognised
Indigenous Protected and Conserved Areas.

## Where it comes from

Landing page: https://open.canada.ca/data/en/dataset/6c343726-1e92-451a-876a-76e17d398a1c (Open
Government Portal record). ECCC's own page:
https://www.canada.ca/en/environment-climate-change/services/national-wildlife-areas/protected-conserved-areas-database.html

Download URL packbuild uses:

| Key | URL |
|---|---|
| service | https://maps-cartes.ec.gc.ca/arcgis/rest/services/CWS_SCF/CPCAD/MapServer/0 |

The database itself is published as a File Geodatabase
(https://data-donnees.az.ec.gc.ca/data/species/protectrestore/canadian-protected-conserved-areas-database/Databases).

## Terms

Registry licence id: `OGL-Canada-2.0`. Registry credit: "Contains information licensed under the
Open Government Licence – Canada. Environment and Climate Change Canada, Canadian Protected and
Conserved Areas Database (CPCAD), December 2025." (The en dash, as in the licence's own statement,
replaced a hyphen on 2026-12-15.)

Portal record (CKAN API):

> license_title: Open Government Licence - Canada
> license_url: https://open.canada.ca/en/open-government-licence-canada

https://open.canada.ca/data/api/3/action/package_show?id=6c343726-1e92-451a-876a-76e17d398a1c
(retrieved 2026-12-15; record modified 2026-03-25). Its `attribution` field is empty.

The map service layer the build reads:

> Open Government Licence - Canada (http://open.canada.ca/en/open-government-licence-canada) / Licence du gouvernement ouvert - Canada (http://ouvert.canada.ca/fr/licence-du-gouvernement-ouv ert-canada)

https://maps-cartes.ec.gc.ca/arcgis/rest/services/CWS_SCF/CPCAD/MapServer/0?f=json,
`copyrightText` (retrieved 2026-12-15; the stray space in the French URL is in the source). The
service-level copyright text reads:

> CPCAD is compiled and managed by Environment and Climate Change Canada (ECCC), in collaboration with federal, provincial and territorial jurisdictions.

https://maps-cartes.ec.gc.ca/arcgis/rest/services/CWS_SCF/CPCAD/MapServer?f=json (retrieved
2026-12-15).

Open Government Licence - Canada, version 2.0, operative clauses:

> The Information Provider grants you a worldwide, royalty-free, perpetual, non-exclusive licence to use the Information, including for commercial purposes, subject to the terms below.
>
> You are free to:
> Copy, modify, publish, translate, adapt, distribute or otherwise use the Information in any medium, mode or format for any lawful purpose.
>
> You must, where you do any of the above:
> Acknowledge the source of the Information by including any attribution statement specified by the Information Provider(s) and, where possible, provide a link to this licence.
>
> If the Information Provider does not provide a specific attribution statement, or if you are using Information from several information providers and multiple attributions are not practical for your product or application, you must use the following attribution statement:
> Contains information licensed under the Open Government Licence – Canada.

> This licence does not grant you any right to use:
> Personal Information;
> third party rights the Information Provider is not authorized to license; [...]

https://open.canada.ca/en/open-government-licence-canada (retrieved 2026-12-15).

ECCC's CPCAD page names no licence; it offers the "December 2025 CPCAD file geodatabase" behind a
line "By clicking on any of the following download links, you agree to the following terms",
whose terms only concern GIS software and the REST services (canada.ca page above, retrieved
2026-12-15).

Assessment: the licence id is supported by the portal record and the layer's copyright text. The
credit uses the default OGL statement plus the provider, dataset and edition, which fits. One
residual point: CPCAD combines data from provincial, territorial, Indigenous, local and other
reporting authorities, while the OGL's licensor is the federal Crown and the licence excludes
"third party rights the Information Provider is not authorized to license". ECCC publishes the
whole database under the OGL and names no carve-out, so the licence is taken at face value; the
build further drops private, NGO and habitat-only designations (see below), which removes most
non-government contributions.

## Coverage

Canada, terrestrial and marine. The build keeps public protected areas (national, provincial and
territorial, regional and some municipal). Names as supplied by each authority, in English or
French. Edition December 2025.

## Quirks and how packbuild uses it

- Published as a File Geodatabase, so the build reads ECCC's map service of it in its native
  EPSG:3978 (NAD83 / Canada Atlas Lambert), generalised by the service to 10 m, and unprojects it
  (packbuild/projection.py; NAD83 used as WGS84).
- Only public protected areas are kept: private, NGO and habitat-only designations and OECMs are
  dropped (docs/parks.md).
- Ids are `cpcad:<PARENT_ID>`.
- CPCAD has no city parks apart from some municipal natural areas and British Columbia's
  municipal parks.
- The service always serves the current edition; the archived copy fixes which edition a pack
  used, and the credit's "December 2025" must change when the edition does.
- Feeds `can-parks/parks_national`, `can-parks/parks_state`, `can-parks/parks_regional`,
  `can-parks/parks_local`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `service/cpcad_2025` | 2026-12-15 | 100,285,354 | `e0c7b12e4ddf90a60e13f458ca53c2bd313f6d80355aab06449be9a99996aa3f` | yes |
<!-- lock:end -->
