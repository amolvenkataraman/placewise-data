---
updates: multiyear
---

# statcan-fsa-2021: Statistics Canada 2021 Census Forward Sortation Area boundary file

## What it is

Publisher: Statistics Canada. Product: Census Forward Sortation Area Boundary File, Census year
2021, catalogue 92-179-X (released 2022-09-21; titled "Forward Sortation Area Boundary File"
before that date), cartographic type, English edition; reference guide 92-179-G. Reference date
January 1, 2021. 1,643 census forward sortation areas (CFSAs), the first three characters of
the postal code, derived from postal codes reported on 2021 Census questionnaires.

## Where it comes from

Landing page: https://www150.statcan.gc.ca/n1/en/catalogue/92-179-X

Download URLs packbuild uses:

| Key | URL |
|---|---|
| fsa | https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/files-fichiers/lfsa000b21a_e.zip |
| service | https://geo.statcan.gc.ca/geo_wa/rest/services/2021/Cartographic_boundary_files/MapServer (layer `lfsa000b21s_e`) |

Both www12 and www150.statcan.gc.ca answered scripts with HTTP 403 (browser check) on
2026-12-15, so the catalogue page and reference guide were read from Internet Archive copies.

The zips are fetched by packbuild's headless browser (`packbuild.browser`, recipe `statcan`, named
by each lockfile entry), which opens the boundary files' download page before following a file's
link. On 2026-12-15 www12 showed that browser Cloudflare Turnstile's "Verify you are human" box,
on a challenge page saying "We are validating your web browser". That is a human check, and the
recipe stops there by design, so the zips still need a person: download them in a browser and run
`uv run python -m packbuild.sources add`.

## Terms

Registry licence id: `LicenseRef-StatCan-Open-Licence`. Registry credit: "Adapted from
Statistics Canada, 2021 Census Forward Sortation Area Boundary File, reference date January 1,
2021. This does not constitute an endorsement by Statistics Canada of this product. This data
includes information copied with permission from Canada Post Corporation. Postal code is an
official mark of Canada Post."

The reference guide's acknowledgements and copyright notice:

> © This data includes information copied with permission from Canada Post Corporation (Canada Post).
> OM Postal code is an official mark of Canada Post.

> © His Majesty the King in Right of Canada, as represented by the Minister of Industry, 2022
> Use of this publication is governed by the Statistics Canada Open Licence Agreement .

> This data product is provided 'as-is,' and Statistics Canada makes no warranty, either express or implied, including but not limited to, warranties of merchantability and fitness for a particular purpose. In no event will Statistics Canada be liable for any direct, special, indirect, consequential or other damages, however caused.

https://www150.statcan.gc.ca/n1/pub/92-179-g/92-179-g2021001-eng.htm, read from
http://web.archive.org/web/20260608080535/https://www150.statcan.gc.ca/n1/pub/92-179-g/92-179-g2021001-eng.htm
(retrieved 2026-12-15).

The catalogue page (http://web.archive.org/web/20261113041924/https://www150.statcan.gc.ca/n1/en/catalogue/92-179-X,
retrieved 2026-12-15) lists "Census Forward Sortation Area Boundary File, Census year 2021,
September 21, 2022" and carries no separate licence text.

Statistics Canada Open Licence (date modified 2025-07-10), operative clauses:

> "Information" means the compilation of non-confidential results from any Statistics Canada activities, including data files, databases, public use microdata files, publications, tables, graphs, maps, reports and text for which Statistics Canada is the owner or a licensee of all intellectual property rights and made available to you in accordance with this licence [...]

> Subject to this licence, Statistics Canada grants you a worldwide, royalty-free, non-exclusive licence to:
> use, reproduce, publish, freely distribute, or sell the Information;
> use, reproduce, publish, freely distribute, or sell Value-added Products; and,
> sublicence any or all such rights, under terms consistent with this licence.

> (b) Where any Information is contained within a Value-added Product, you shall include on such Value-added Product the following notice:
> Adapted from Statistics Canada, name of product, reference date. This does not constitute an endorsement by Statistics Canada of this product.

> Intellectual property rights that third parties may have in the Information shall remain their property.

https://www.statcan.gc.ca/en/terms-conditions/open-licence (retrieved 2026-12-15, live).

The `service` route's metadata names the Open Government Licence - Canada (see
statcan-boundaries-2021); OGL-Canada 2.0 exempts "Information subject to other intellectual
property rights, including patents, trade-marks and official marks"
(https://open.canada.ca/en/open-government-licence-canada, retrieved 2026-12-15).

Assessment: the licence id is supported: StatCan says use of the product is governed by its Open
Licence, and the credit carries both the Value-added Product notice and the Canada Post notice
from the guide. Two points to keep in view:

- Canada Post material. The licence covers only material for which StatCan is "the owner or a
  licensee of all intellectual property rights", and leaves third-party rights with the third
  party. StatCan publishes the file under its licence with Canada Post's notice, which reads as
  StatCan having the needed permission; the terms of that permission are not public. The pack
  carries the boundaries and the three-character FSA codes, not Canada Post's six-character
  postal codes or its delivery FSAs, so the exposure is small, but it is a reliance on StatCan's
  statement rather than on a licence text from Canada Post.
- "Postal code" is a Canada Post official mark. The pack uses FSA codes as identifiers and the
  term descriptively; it should not use the mark as a product name or brand.

## Coverage

Canada: 1,643 census FSAs. Reference date 2021-01-01; postal codes as reported in the May 2021
census and valid at Canada Post in the six months before. English edition (codes are
language-neutral).

## Quirks and how packbuild uses it

- Each dissemination area is assigned one FSA, so boundaries follow dissemination areas and can
  differ from Canada Post's delivery FSAs; the guide says they are based on postal codes respondents
  reported, not those Canada Post assigned to the address.
- Full six-character postal codes and their locations are Canada Post data, not open data, and
  are not used anywhere in placewise.
- Same projection (EPSG:3347, unprojected; NAD83 used as WGS84), simplification and browser-check
  notes as statcan-boundaries-2021; the service route is layer `lfsa000b21s_e` of the same map
  service.
- FSA populations come from table 98-10-0019-01 (statcan-population-2021).
- Feeds `can/fsa`.

## Coastal points (2026-12-17)

The build reads `lfsa000b21s_e` from the map service by default, as 2026.11.1 did; the exact
cartographic zip lost 2,533 coastal points' FSAs in the 2026.12 dry run. The digital boundary file
(`lfsa000a21s_e`, archived locally, not locked) and the other ways weighed:
statcan-boundaries-2021.md, "Coastal points: which boundary files".

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `fsa/lfsa000b21a_e.zip` | 2026-12-15 | 162,038,215 | `9fd2b6adf66e5716d06f91ebdcdb5d8a4e8b9eeb520f8b4285030d34319959db` | yes |
| `service/lfsa000b21s_e` | 2026-12-15 | 384,845,208 | `eafe87491b832b859477ef3f02c35e90543930f742398b27af5c250dac65025c` | yes |
<!-- lock:end -->
