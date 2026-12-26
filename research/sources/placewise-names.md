---
updates: curated
---

# placewise-names: placewise curated datasets, names and airports

## What it is

Curated data made by the placewise project itself and kept in this repository (placewise-data):
the names people use for places beyond each place's own name, India's official and former names,
English admin-1 names where Natural Earth's are wrong, and the city each major airport serves.
There is no raw upstream: the files are the source.

Files (in `datasets/`):

- `names/aliases.json`: names people type for places (IATA airport and metro codes, short forms,
  nicknames, former names with the year of the rename, exonyms), and GeoNames alternate names to
  drop; each code cites its OurAirports page and each former name a page on the rename.
- `names/ind.json`: Indian states, districts and urban local bodies keyed by kind, state (ISO
  3166-2:IN) and name: the name placewise shows, former names with the year of the rename and other
  spellings in use (the India Post directory's among them), each citing the notification or a page
  citing it; Local Government Directory (LGD) codes are kept only as references, the build reading
  no LGD since 2026.12 (`research/sources/lgd-directory.md`). Also cities LGD's PIN table did not
  draw (Bengaluru as the former BBMP area, Delhi's reunified corporation) and words that make a
  post-office name an institution (`not_neighbourhoods`), both kept for a cities layer the pack no
  longer has.
- `names/admin1.json`: English names of first-level subdivisions where Natural Earth's `name_en`
  is wrong or misleading.
- `names/hkg.json`: the Traditional Chinese (`zh-Hant-HK`) names of Hong Kong's 18 districts as
  the District Councils Ordinance (Cap. 547, Schedule 1) gives them, keyed by Natural Earth's
  admin-1 id; Natural Earth's `name_zht` is wrong or short for 5 of them. `en` is kept for
  reference only.
- `airports/served.json`: the city each major airport serves (YYZ -> Toronto, not Mississauga):
  every OurAirports large airport with an IATA code and the medium airports with scheduled service
  in India, the US and Canada.

## Where it comes from

- Landing page: https://github.com/amolvenkataraman/placewise-data/tree/main/datasets
- Folders: `datasets/names/` and `datasets/airports/` in the placewise-data repository.
- No download: packbuild reads the files from a placewise-data checkout beside the placewise
  repository, or from `$PACKBUILD_DATASETS` (`packbuild/datasets.py`).

**Pinning.** These files are pinned by placewise-data's git commit, not by a lockfile hash: a
pack's provenance for this source is the placewise-data commit it was built from (at the time of
writing, `bc2fa30`, 2026-11-19, on `main`). They have no entry in `sources.lock.json`, so the
archived-inputs table below stays empty.

**Date.** Having no download, this source has no retrieval date. A release dates it `edited`: the
day, in UTC, of the last commit of this repository that changed its folders, computed from git when
the release is prepared, and due for review 12 months later ([stale
data](../../docs/stale-data.md)).

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "placewise curated datasets, CC BY 4.0".
Both match the repository's licence notice:

> The datasets in this folder (`regions/`, `names/`, `airports/`, `country_groups/`, `timezones/`
> and any added later) are curated by the placewise project and licensed under the Creative Commons
> Attribution 4.0 International licence (CC BY 4.0).

> You may share and adapt them for any purpose, including commercially, as long as you give
> appropriate credit, link to the licence and say whether you made changes. Credit line:
>
> > placewise curated datasets, CC BY 4.0

`datasets/LICENSE.md` in placewise-data (read 2026-12-15 at commit `bc2fa30`)

The facts the entries record (that a city was renamed in a given year, which city an airport
serves) come from the public sources each entry cites. Airport codes are checked against
OurAirports (public domain) and names against GeoNames (CC BY 4.0, credited separately where its
data is used).

## Coverage

- Aliases: 198 entries, worldwide but weighted to the US, Canada and India.
- India: 111 units (4 states, 69 districts, 38 urban local bodies), 5 extra cities, 42
  institution words.
- Admin-1 English names: 5 corrections.
- Airports: 1,702 served-city entries.

(Counts at commit `bc2fa30`; India's at the ind-without-lgd merge.)

## Quirks and how packbuild uses it

From the registry (`sources/places.json`, `boundaries.json`) and packbuild's README:

- `world/cities`, `world/admin1` and `world/countries` alias columns, with GeoNames
  alternateNamesV2; historic names only where this dataset confirms them (`packbuild.world_aliases`).
- `world/admin1` English names from `names/admin1.json`, else Natural Earth's `name_en`.
- `world/airports` `served_city` from `airports/served.json`.
- The generated `src/placewise/constants/countries/city_aliases.py` in the placewise package.
- India pack (`ind/states`, `ind/districts`): names from `names/ind.json`
  (`packbuild.ind.names`); a directory district whose name, folded, is a curated district's name,
  former name or alias in the same state takes the curated name. Districts whose directory name is
  outdated: `research/ind-districts.md`.
- Hong Kong pack (`hkg/districts`): local names from `names/hkg.json` (`packbuild.china`).

## Archived inputs

<!-- lock:begin -->
<!-- lock:end -->
