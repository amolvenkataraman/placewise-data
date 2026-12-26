---
updates: irregular
---

# naturalearth: Natural Earth 1:10m Cultural Vectors

## What it is

Natural Earth, a public-domain map dataset made by volunteers (primary authors Tom Patterson and
Nathaniel Vaughn Kelso) and supported by NACIS. placewise uses three layers of the 1:10m cultural
vectors: admin-0 countries, admin-1 states and provinces, and admin-0 disputed areas. The current
release is 5.1.2 (GitHub release v5.1.2, published 2022-05-13); the GitHub master branch's
`VERSION` file reads `5.2.0-pre`, so a 5.2 release is in preparation.

## Where it comes from

- Landing page: https://www.naturalearthdata.com
- Terms: https://www.naturalearthdata.com/about/terms-of-use/
- Downloads packbuild uses (the NACIS CDN, unversioned URLs):
  - `countries`: https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_countries.zip
  - `admin1`: https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_1_states_provinces.zip
  - `disputed_areas`: https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_disputed_areas.zip

The CDN URLs carry no version. On 2026-12-15 the countries zip had `Last-Modified: Fri, 13 May
2022` (the 5.1.2 release). When 5.2 is published the same URLs will serve different files, so the
lockfile hash is what pins the edition.

## Terms

Registry licence id: `LicenseRef-public-domain`. Registry credit line: "Made with Natural Earth.
Free vector and raster map data @ naturalearthdata.com." The terms support both.

> All versions of Natural Earth raster + vector map data found on this website are in the public
> domain. You may use the maps in any manner, including modifying the content and design,
> electronic dissemination, and offset printing. The primary authors, Tom Patterson and Nathaniel
> Vaughn Kelso, and all other contributors renounce all financial claim to the maps and invites you
> to use them for personal, educational, and commercial purposes.
>
> No permission is needed to use Natural Earth. Crediting the authors is unnecessary.
>
> However, if you wish to cite the map data, simply use one of the following.
> Short text: Made with Natural Earth.
> Long text: Made with Natural Earth. Free vector and raster map data @ naturalearthdata.com.

https://www.naturalearthdata.com/about/terms-of-use/ (retrieved 2026-12-15)

> The authors provide Natural Earth as a public service and are not responsible for any problems
> relating to accuracy, content, design, and how it is used.

https://www.naturalearthdata.com/about/terms-of-use/ (retrieved 2026-12-15)

The same page lists third-party inputs that were licensed to Natural Earth (not to its users) "for
the sole purpose of creating a world base map": The Washington Post, EC JRC IES (Europe rivers and
lakes), XNR Productions (North American roads) and International Mapping Associates (time zones).
None of those feed the three cultural layers placewise uses. It also says names in more than 20
languages come from Wikidata, "which is under a CC0 (public domain) license".

The registry's credit line is the "long text" Natural Earth suggests; crediting is optional.

## Coverage

Whole world. Admin-0 (countries, dependencies, de facto units, with per-worldview columns) and
admin-1 (first-level subdivisions of every country) at 1:10m, plus 99 disputed-area polygons.
Vintage: release 5.1.2 (May 2022); borders as Natural Earth drew them then.

## Quirks and how packbuild uses it

From the registry (`sources/boundaries.json`, `countries.json`, `timezones.json`):

- Feeds `world/countries`, `world/admin1`, `world/worldviews`, `world/country_facts` (label point
  `LABEL_X`, `LABEL_Y` where GeoNames has no capital), `world/timezones` (the units' outlines), and
  in the India pack (`ind/states`, `ind/districts`, `ind/cities`, `ind/pincodes`) the de facto
  country polygons PIN areas are cut along.
- Borders are de facto; per-country `ADM0_A3_XX` and `FCLASS_XX` columns describe other worldviews
  and are kept for the worldview setting; the disputed-areas file is the world pack's worldviews
  layer.
- Text fields are NUL-padded.
- India pack: PIN areas follow India's official boundary; parts a neighbour administers
  (Gilgit-Baltistan, Pakistan-administered Kashmir, Aksai Chin, the Shaksgam valley, border slivers)
  are flagged `india_view_only`. Siachen Glacier, which Natural Earth gives to nobody, is not cut.
- Admin-1 English names come from Natural Earth's `name_en` unless placewise-data's curated
  `datasets/names/admin1.json` overrides them (see `placewise-names`).

## Names (placewise#14)

`sources/names.json` adds `populated_places` (`ne_10m_populated_places.zip`, 7,342 places, version
5.1.1 like the other files) to `countries` and `admin1`. The prototype reads the `NAME_<lang>`
columns (26 languages; `NAME_ZH` is tagged `zh-Hans`, `NAME_ZHT` `zh-Hant`) as kind `local`, and
admin-1's `name_local` with the tag of the country's first official language written in its script.
Countries join by `ISO_A2_EH`, admin-1 by `iso_3166_2`, populated places by `GEONAMESID`, else
`WIKIDATAID`, else by name within 25 km. Natural Earth's names are themselves taken from Wikidata
(its terms page), so they agree with Wikidata's labels most of the time by construction. The
populated places DBF has numeric fields that overflow (`**********`); the prototype reads it with a
tolerant reader (`packbuild/localnames/readers.py`).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `admin1/ne_10m_admin_1_states_provinces.zip` | 2026-12-15 | 14,909,524 | `efc59726337323058f9446210adc96673179cd344e053666ee3d28cb58ba2b05` | yes |
| `countries/ne_10m_admin_0_countries.zip` | 2026-12-15 | 4,930,492 | `ce1ac7036499a0edd641fbc093cd209a98f96a49d2eca8480aaacad35138a7f6` | yes |
| `disputed_areas/ne_10m_admin_0_disputed_areas.zip` | 2026-12-15 | 215,221 | `a250c1cf8ab68898399928a1fa1d5c242eb4de6335cb51a7f7a7f12a9f3c8438` | yes |
| `populated_places/ne_10m_populated_places.zip` | 2026-12-15 | 2,811,199 | `cd149186f03d2603e0410da399b980a4357d0ac32d3a2305a49ed3dffcc41d7b` | yes |
<!-- lock:end -->
