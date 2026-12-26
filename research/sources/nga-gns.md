---
updates: unknown
---

# nga-gns: GEOnet Names Server (GNS), US National Geospatial-Intelligence Agency

## What it is

The US government's database of foreign geographic names approved by the US Board on Geographic
Names (BGN), maintained by NGA: about 13 million names of 11 million features outside the United
States, each with a name type (N approved, C conventional, V variant, D not verified, H historic,
NS and VS non-Roman script), language code, the romanisation system used, feature class and code,
first-order division and coordinates. Distributed as tab-delimited files per country and for the
whole world.

## Where it comes from

- Home: https://geonames.nga.mil/geonames/GNSHome/welcome.html
- Download (`whole_world`): https://geonames.nga.mil/geonames/GNSData/fc_files/Whole_World.7z

**Not archived.** On 2026-12-15 `geonames.nga.mil` did not resolve through the build machine's
resolver, and its published addresses (214.28.170.26, 214.28.171.26, from 1.1.1.1) reset the TLS
connection; `python -m packbuild.sources fetch nga-gns` failed with `Connection reset by peer`. The
lockfile entry stays `archived: false`. Download it by hand from a network NGA serves and run
`python -m packbuild.sources add nga-gns whole_world <file>`.

## Terms

Registry licence id: `LicenseRef-public-domain`, basis: 17 U.S.C. 105 (NGA is a federal agency; the
names are compiled by NGA and the BGN, both federal). The GNS home page asks for this credit under
"GNS Downloadable Files" (quoted from the page as indexed by a web search on 2026-12-15; the page
itself could not be fetched from the build machine):

> Toponymic information is based on the Geographic Names Database, containing official standard
> names approved by the United States Board on Geographic Names and maintained by the National
> Geospatial-Intelligence Agency.

The registry credit adds NGA's notice that its name, initials and seal are protected by 10 U.S.C.
425 (a trademark-like protection of the insignia, not a condition on the data). Both should be
re-checked against the live page when it is reachable.

## Coverage

Every country but the United States (whose names are the USGS GNIS's), Antarctica and undersea
features separately. Names in the local language and script (NS) where BGN has them, with a BGN or
BGN/PCGN romanisation (N); English conventional names (C) for major features.

## Quirks and how packbuild uses it

Planned for the names prototype (placewise#14) as the ranking's fallback after GeoNames: approved
names as `official`, non-Roman-script names with their language code, romanised names as
transliterations, conventional names as `en`. Not read yet: there is no archived copy and no
reader.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `whole_world/Whole_World.7z` | - | - | - | no |
<!-- lock:end -->
