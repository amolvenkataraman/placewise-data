---
updates: curated
---

# placewise-timezones: placewise curated datasets, time zones

## What it is

Curated data made by the placewise project itself and kept in this repository (placewise-data):
the IANA time zone of each country and admin-1 unit of the world pack, and of each US state,
county and Canadian province or census subdivision where a unit is split, with the source cited per
entry, plus a few hand-drawn areas (Eucla, the western Aleutians, research stations). There is no
raw upstream: the files are the source.

Files (in `datasets/timezones/`): `world.json` (258 country entries, 23 shapes), `usa.json`
(56 admin-1 entries, 3 shapes), `can.json` (13 admin-1 entries), counts at commit `bc2fa30`. Each
file names the tz database release it was checked against (`tzdb`) and its `sources`.

## Where it comes from

- Landing page: https://github.com/amolvenkataraman/placewise-data/tree/main/datasets
- Folder: `datasets/timezones/` in the placewise-data repository.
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

`datasets/LICENSE.md` in placewise-data (read 2026-12-15 at commit `bc2fa30`)

The entries cite the tz database (public domain), 49 CFR Part 71 (US time zone boundaries, a US
federal regulation, public domain) and the provincial acts that set Canada's zones; those are
sources of facts, not inputs packbuild downloads. The outlines in the packs are the units' own
boundaries, so the `timezones` layers are also credited to the boundary source (Natural Earth for
the world pack, the US and Canadian boundary sources for theirs). The hand-drawn shapes are
placewise's own work under the same CC BY 4.0 licence.

## Coverage

Every unit of the world pack's countries layer (Natural Earth admin-0: an IANA zone, null where
tzdb records none), admin-1 units where a country has several zones; US states and the counties of
split states; Canadian provinces and the census subdivisions of split provinces; hand-drawn areas
where no unit boundary fits.

## Quirks and how packbuild uses it

From the registry (`sources/timezones.json`) and packbuild's README:

- `packbuild.timezones` turns the files into the `timezones` polygon layer of the world pack
  (`world/countries`, `world/admin1` `tz` column, `world/timezones`), the US pack (`usa/counties`,
  `usa/timezones`) and the Canada pack (`can/csd`); the country layers answer before the world
  pack's coarser layer.
- Zone names are checked against the tz database at build time.

## Archived inputs

<!-- lock:begin -->
<!-- lock:end -->
