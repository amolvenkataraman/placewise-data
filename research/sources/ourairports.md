---
updates: daily
---

# ourairports: OurAirports

## What it is

OurAirports, a community-edited database of airports, runways and navaids founded and maintained
by David Megginson. The data dump is regenerated nightly and has no versions.

## Where it comes from

- Landing page: https://ourairports.com/data/
- Download packbuild uses: `airports`: https://davidmegginson.github.io/ourairports-data/airports.csv
- The files live in the GitHub repository `davidmegginson/ourairports-data` (since 3 November 2021),
  served through GitHub Pages. On 2026-12-15 `airports.csv` had `Last-Modified: Tue, 15 Dec 2026
  02:53:51 GMT` (12.8 MB); it changes daily under the same URL, so the lockfile hash pins it.

## Terms

Registry licence id: `LicenseRef-public-domain`. Registry credit line: "OurAirports
(ourairports.com), public domain". The terms support both.

> All data is released to the Public Domain, and comes with no guarantee of accuracy or fitness for use.

https://ourairports.com/data/ (retrieved 2026-12-15)

> We'd love you to give us credit, like we give credit to our sources, but you're not required to.
> You can even use them to set up your own, competing airport web site if you'd like!

https://ourairports.com/data/ (retrieved 2026-12-15)

> Effective 3 November 2021, the download files are stored on GitHub, in the repository
> davidmegginson/ourairports-data.

https://ourairports.com/data/ (retrieved 2026-12-15)

The GitHub repository's licence metadata is `Unlicense` (GitHub API for
`davidmegginson/ourairports-data`, retrieved 2026-12-15), itself a public-domain dedication with a
fallback permissive licence, consistent with the data page. Credit is requested but optional.

## Coverage

Worldwide: every airport, heliport, seaplane base and closed field users have entered, with type
(large, medium, small, ...), coordinates, ISO country and region, municipality, scheduled-service
flag, and ICAO, IATA and local codes. Vintage: the nightly dump of the build date.

## Quirks and how packbuild uses it

From the registry (`sources/airports.json`):

- Feeds `world/airports`. The world pack keeps large and medium airports plus small ones with
  scheduled service.
- OurAirports' `municipality` is the town an airport sits in, not the city it serves; placewise's
  curated `datasets/airports/served.json` (registry id `placewise-names`) supplies the served city
  (YYZ answers Toronto, not Mississauga).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `airports/airports.csv` | 2026-12-15 | 12,782,154 | `e6939b1ccde0e11bd577429408457b33a5cb874c51a09d78efebf0b3c6530fed` | yes |
<!-- lock:end -->
