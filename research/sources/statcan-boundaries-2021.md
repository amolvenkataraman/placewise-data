---
updates: multiyear
---

# statcan-boundaries-2021: Statistics Canada 2021 Census cartographic boundary files

## What it is

Publisher: Statistics Canada. Product: Boundary Files, Census year 2021, catalogue 92-160-X
(released 2021-11-17), cartographic type, English edition; reference guide 92-160-G (second
edition, released 2022-02-09). Reference date January 1, 2021. The build uses provinces and
territories, census divisions (CD), census subdivisions (CSD) and census metropolitan areas and
census agglomerations (CMA/CA).

Note: the 92-160-X catalogue page now also lists "Boundary Files, Census year 2026", released
2026-11-18. The 2021 edition is no longer the newest.

## Where it comes from

Landing page: https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm?year=21

Download URLs packbuild uses:

| Key | URL |
|---|---|
| provinces | https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/files-fichiers/lpr_000b21a_e.zip |
| cd | https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/files-fichiers/lcd_000b21a_e.zip |
| csd | https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/files-fichiers/lcsd000b21a_e.zip |
| cma | https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/files-fichiers/lcma000b21a_e.zip |
| service | https://geo.statcan.gc.ca/geo_wa/rest/services/2021/Cartographic_boundary_files/MapServer |

www12.statcan.gc.ca answers scripts with a browser check (HTTP 403 for the landing page and a
HEAD request for `lpr_000b21a_e.zip` on 2026-12-15). On the same day www150.statcan.gc.ca
catalogue and table pages also answered 403, while www.statcan.gc.ca did not. The pages below
were therefore read from Internet Archive copies, named where quoted.

The zips are fetched by packbuild's headless browser (`packbuild.browser`, recipe `statcan`, named
by each lockfile entry), which opens the boundary files' download page before following a file's
link. On 2026-12-15 www12 showed that browser Cloudflare Turnstile's "Verify you are human" box,
on a challenge page saying "We are validating your web browser". That is a human check, and the
recipe stops there by design, so the zips still need a person: download them in a browser and run
`uv run python -m packbuild.sources add`. The `lpr` and `lcma` copies archived from the Internet
Archive could not be compared with StatCan's own for the same reason.

## Terms

Registry licence id: `LicenseRef-StatCan-Open-Licence`. Registry credit: "Adapted from
Statistics Canada, 2021 Census Boundary Files (cartographic), reference date January 1, 2021.
This does not constitute an endorsement by Statistics Canada of this product."

The reference guide's copyright notice:

> © Her Majesty the Queen in Right of Canada as represented by the Minister of Industry, 2022
>
> Use of this publication is governed by the Statistics Canada Open Licence Agreement .

https://www150.statcan.gc.ca/n1/pub/92-160-g/92-160-g2021002-eng.htm, read from
http://web.archive.org/web/20260411104905/https://www150.statcan.gc.ca/n1/pub/92-160-g/92-160-g2021002-eng.htm
(retrieved 2026-12-15).

Statistics Canada Open Licence (date modified 2025-07-10), operative clauses:

> Subject to this licence, Statistics Canada grants you a worldwide, royalty-free, non-exclusive licence to:
> use, reproduce, publish, freely distribute, or sell the Information;
> use, reproduce, publish, freely distribute, or sell Value-added Products; and,
> sublicence any or all such rights, under terms consistent with this licence.
> In doing any of the above, you shall:
> reproduce the Information accurately;
> not use the Information in a way that suggests that Statistics Canada endorses you or your use of the Information;
> not misrepresent the Information or its source;
> use the Information in a manner that does not breach or infringe any applicable laws;
> not merge or link the Information with any other databases for the purpose of attempting to identify an individual person, business or organization; [...]

> (b) Where any Information is contained within a Value-added Product, you shall include on such Value-added Product the following notice:
> Adapted from Statistics Canada, name of product, reference date. This does not constitute an endorsement by Statistics Canada of this product.

> Intellectual property rights that third parties may have in the Information shall remain their property.

> This licence is effective as of the date and time you access the Information and shall terminate automatically if you breach any of the terms of this licence.

https://www.statcan.gc.ca/en/terms-conditions/open-licence (retrieved 2026-12-15, live).

StatCan's ArcGIS service of the same files (the `service` key) states a different, also
attribution-only licence in its metadata:

> Use Limitation: Open Government Licence - Canada (http://open.canada.ca/en/open-government-licence-canada);
> Access Constraints: License;
> Use Constraints: License;

https://geo.statcan.gc.ca/geo_wa/rest/services/2021/Cartographic_boundary_files/MapServer?f=json,
`serviceDescription` (retrieved 2026-12-15). The registry notes already record that the Open
Government Portal lists the same files under the Open Government Licence - Canada.

Assessment: the licence id is supported for the zips. The registry credit is exactly the
licence's Value-added Product notice filled in, which fits: the pack reprojects and simplifies
the boundaries. The conditions beyond attribution are the usual Crown-licence ones (accuracy, no
misrepresentation, no endorsement, no re-identification), none a field-of-use limit. If the build
reads the `service` route, those bytes come under OGL-Canada 2.0 per the service metadata; both
licences are attribution-only, and the StatCan notice used in the credit also satisfies OGL's
"attribution statement specified by the Information Provider".

## Coverage

Canada: 13 provinces and territories, census divisions, census subdivisions (municipalities and
equivalents), CMAs and CAs. Names are Statistics Canada's official forms, some bilingual
("Greater Sudbury / Grand Sudbury"). Reference date 2021-01-01.

## Quirks and how packbuild uses it

- Cartographic files: clipped to the shoreline (coastal water belongs to no area) but not
  generalised, with a vertex every few metres; the build simplifies them (Douglas-Peucker, 10 m,
  per feature).
- Published only in Statistics Canada Lambert (EPSG:3347, NAD83); the build unprojects to
  longitude/latitude and uses NAD83 as WGS84 (1-2 m apart in Canada).
- The zips (Shapefile) sit behind www12's browser check; the build reads StatCan's own ArcGIS
  REST service of the same 2021 cartographic files by default (`--via service`; layers
  `lpr_000b21s_e`, `lcd_000b21s_e`, `lcsd000b21s_e`, `lcma000b21s_e`, and statcan-fsa-2021's
  `lfsa000b21s_e`), as release 2026.11.1 did; `--via files` reads zips downloaded by hand.
- Population and dwelling counts come from statcan-population-2021, joined on DGUID.
- Feeds `can/provinces`, `can/cd`, `can/csd`, `can/cma`, `can/regions`; CSDs also feed the
  time zone layer.

## Coastal points: which boundary files (2026-12-17)

The 2026.12 dry run read the hand-downloaded cartographic zips (`--via files`, then packbuild.ca's
default) and lost Canada's coast against release 2026.11.1: "On the Davis Strait, 42 km SE of
Canada" for a point Nunavut's coast held in 2026.11.1, and the FSA of 2,533 points of the golden
corpus (2,526 of the `borders` set, 34 of `e2e`, 7 of `uniform`). 2026.11.1 was cartographic too,
read through the map service, which generalises the long coastal units (Nunavut, the NWT,
Labrador, the BC coast, the Hudson Bay shore) by 25 to 400 m (`maxAllowableOffset`, the page
sidecars' `generalised_m`), so their edges reach just past the shoreline; the zips' exact lines
end at it. Three ways were weighed:

- **A, chosen for 2026.12: the cartographic map service**, as 2026.11.1. packbuild.ca's default is
  `--via service` again. Answers on the coast and in open water are 2026.11.1's. The coast is
  covered only as far as the service's generalisation happens to reach (0 m on units it returns at
  full resolution).
- **B: the digital boundary files** (`000a`: StatCan's `Digital_boundary_files` map service,
  layers `lpr_000a21s_e`, `lcd_000a21s_e`, `lcsd000a21s_e`, `lcma000a21s_e`, `lfsa000a21s_e`;
  the zips are behind the same browser check), whose areas extend into the water around them.
  Fetched 2026-12-17 into the local archive (`2026-12-17/service/`, kept, not locked: no build
  reads them). As they are, they give 2,528 of the 2,533 points their FSA back (the other 5 are
  Quebec-Maine border points), but they cover open water far from land: of the 12,700 golden
  points around Canada that 2026.11.1 answers as open water, 4,842 became land (Hudson Bay at
  60 N 85 W "Nunavut", the Strait of Georgia "Vancouver", the St Lawrence estuary off Matane
  "Matane", the Gulf of Maine off Argyle "Argyle"), because the engine takes a point inside a
  Canadian unit where Natural Earth has no country to be on land. Usable only clipped to a band
  along the land (say 1 km of the cartographic lines), which needs polygon clipping packbuild
  doesn't have (no geometry library): worth revisiting for the next data release.
- **C: the cartographic files plus an engine rule**: a point within `SHORE_KM` (1 km) of a
  Canadian unit takes it for country, admin1 and postal (the rule already names localities so).
  An engine change in the country correction and the postal lookup that reaches the US units too;
  its golden effect is not measured.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `cd/lcd_000b21a_e.zip` | 2026-12-15 | 139,871,865 | `1b638cea73fbf8349ba908d86be678272b2abcc74240fb0dfd9daf7a28457ad0` | yes |
| `cma/lcma000b21a_e.zip` | 2026-12-15 | 13,397,176 | `a12dd39b3262edb48f9490b435d2f43b0327cc4af7d829f32aebae4d4b9f8fa0` | yes |
| `csd/lcsd000b21a_e.zip` | 2026-12-15 | 155,981,521 | `f98d955bff9a8151d002bb07c5fc50775b624d4f2f4052dbe05fe54d58f3bbe8` | yes |
| `provinces/lpr_000b21a_e.zip` | 2026-12-15 | 133,730,024 | `d28bbb15d7b49e3d1828755a5f1b4ebcee699ad70efe8b0f1b902d29ebffd20b` | yes |
| `service/lcd_000b21s_e` | 2026-12-15 | 351,235,556 | `b48397214824955f2fcc85287fef6d253d5071586cdb12495f04730ec357806c` | yes |
| `service/lcma000b21s_e` | 2026-12-15 | 56,531,287 | `05588b4ef929638f9fe357684b4185904b8e2c903e56cb6844dab6a9c844b596` | yes |
| `service/lcsd000b21s_e` | 2026-12-15 | 556,829,196 | `d6e2339f40da3ba9827bbc4e95d9497cec488f7ff6afd0861daf9c25bfc320ed` | yes |
| `service/lpr_000b21s_e` | 2026-12-15 | 40,277,850 | `d2536d165cde296aa03e27e81e78ac2bf9fd2ee4e4c29d6c3674492c65134a80` | yes |
<!-- lock:end -->
