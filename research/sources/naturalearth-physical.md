---
updates: irregular
---

# naturalearth-physical: Natural Earth 1:10m Physical Vectors

## What it is

The physical vectors of Natural Earth (see `naturalearth.md` for the project), release 5.1.x:
marine polygons (`geography_marine_polys`), lakes, and river and lake centrelines, each with its
North America and Europe supplements. Current release 5.1.2 (GitHub, 2022-05-13); master's
`VERSION` reads `5.2.0-pre`.

## Where it comes from

- Landing page: https://www.naturalearthdata.com
- Terms: https://www.naturalearthdata.com/about/terms-of-use/
- Downloads packbuild uses (NACIS CDN, unversioned):
  - `marine`: https://naciscdn.org/naturalearth/10m/physical/ne_10m_geography_marine_polys.zip
  - `lakes`: https://naciscdn.org/naturalearth/10m/physical/ne_10m_lakes.zip
  - `lakes_north_america`: https://naciscdn.org/naturalearth/10m/physical/ne_10m_lakes_north_america.zip
  - `lakes_europe`: https://naciscdn.org/naturalearth/10m/physical/ne_10m_lakes_europe.zip
  - `rivers`: https://naciscdn.org/naturalearth/10m/physical/ne_10m_rivers_lake_centerlines.zip
  - `rivers_north_america`: https://naciscdn.org/naturalearth/10m/physical/ne_10m_rivers_north_america.zip
  - `rivers_europe`: https://naciscdn.org/naturalearth/10m/physical/ne_10m_rivers_europe.zip

On 2026-12-15 the marine zip had `Last-Modified: Fri, 13 May 2022` and the Europe lakes zip
`Wed, 08 Dec 2021`. The URLs carry no version; the lockfile hash pins the files.

## Terms

Registry licence id: `LicenseRef-public-domain`. Registry credit line: "Made with Natural Earth.
Free vector and raster map data @ naturalearthdata.com." The terms support both.

> All versions of Natural Earth raster + vector map data found on this website are in the public
> domain. You may use the maps in any manner, including modifying the content and design,
> electronic dissemination, and offset printing.
>
> No permission is needed to use Natural Earth. Crediting the authors is unnecessary.

https://www.naturalearthdata.com/about/terms-of-use/ (retrieved 2026-12-15)

> The author’s used river and lake data (for Europe only) from the European Commission, Joint
> Research Centre, Institute for Environment and Sustainability, here is their release: Natural
> Earth is hereby granted a non-exclusive license to use the data being provided by European
> Commission, Joint Research Centre, Institute for Environment and Sustainability (JRC IES) for the
> sole purpose of creating a world base map. The EC JRC IES makes no claims as to the completeness,
> accuracy or content of the data, [...]

https://www.naturalearthdata.com/about/terms-of-use/ (retrieved 2026-12-15)

> The authors’ used name data for more than 20 languages from Wikidata which is under a CC0 (public
> domain) license.

https://www.naturalearthdata.com/about/terms-of-use/ (retrieved 2026-12-15)

Point to note: the Europe river and lake geometry (`lakes_europe`, `rivers_europe`, and possibly
the European parts of the main files) derives from JRC IES data licensed to Natural Earth "for the
sole purpose of creating a world base map". Natural Earth nonetheless releases "all versions" of its
data into the public domain, and the JRC grant places no condition on Natural Earth's users. This is
not a condition on placewise, but the public-domain status of that part rests on Natural Earth's
own statement rather than on a JRC release to the public.

## Coverage

Whole world. 306 marine polygons (seas, gulfs, bays, straits and ocean halves, 271 with Wikidata
ids) covering the whole ocean; lakes and river centrelines at 1:10m, with denser supplements for
North America and Europe. Vintage: release 5.1.x (files dated December 2021 to May 2022).

## Quirks and how packbuild uses it

From the registry (`sources/water.json`):

- Feeds `world-water/marine`, `world-water/lakes` and `world-water/rivers`.
- Marine names are `name_en` (from Wikidata labels) except oceans and rivers, which keep `name`
  ("North Atlantic Ocean" where `name_en` says "Atlantic Ocean"); lakes keep `name`, which holds the
  generic ("Lake Ontario" where `name_en` says "Ontario").
- Unnamed features and lake centrelines are left out.
- `namealt` holds alternatives such as Persian Gulf / Arabian Gulf and Sea of Japan / East Sea,
  kept as aliases; per-worldview water names are not applied yet.
- These marine polygons replace the Marine Regions IHO Sea Areas, which are CC BY-NC-SA 4.0
  (non-commercial, refused; `marineregions-iho` is in `DENIED_SOURCES`).

## Names (placewise#14)

The prototype reads the `name_<lang>` columns of `marine`, `lakes` and `rivers` (`sources/names.json`)
and joins them to the water layers by `wikidataid`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `lakes/ne_10m_lakes.zip` | 2026-12-15 | 2,349,685 | `0803a06f9c3cb4671d89b68c48b142aad9366ba40f665245e12a913fbc61722a` | yes |
| `lakes_europe/ne_10m_lakes_europe.zip` | 2026-12-15 | 185,079 | `c0b1f0da4dce6af3b27c49b3ed11a664d801ff3d140ca5b9814e7e85a35c1de1` | yes |
| `lakes_north_america/ne_10m_lakes_north_america.zip` | 2026-12-15 | 671,964 | `96c824a2f2646ea8b16fe6711f7906ba690788a547f51e391654c8e94271ffba` | yes |
| `marine/ne_10m_geography_marine_polys.zip` | 2026-12-15 | 940,563 | `a2d3395904c41e718e02c3ec5bc988712164c524c236fad32d95d282ca303b2a` | yes |
| `rivers/ne_10m_rivers_lake_centerlines.zip` | 2026-12-15 | 2,079,507 | `ded71b01870855ccfe19b51f2ec14c9bb48fae23c0e9f3c11974d426433b5c38` | yes |
| `rivers_europe/ne_10m_rivers_europe.zip` | 2026-12-15 | 599,000 | `c730ccb4cbe21c1f03d006de4032a0dc69ade342de941d10aa1facab59019dbf` | yes |
| `rivers_north_america/ne_10m_rivers_north_america.zip` | 2026-12-15 | 3,216,024 | `7fbe85a2acbf1f3ef4361a16bb39677ad1ea86f888be1689f7a4caeafc7529e8` | yes |
<!-- lock:end -->
