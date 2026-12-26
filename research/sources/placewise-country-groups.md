---
updates: curated
---

# placewise-country-groups: placewise curated datasets, country groups

## What it is

Curated data made by the placewise project itself and kept in this repository (placewise-data):
country groups (continents, UN M49 regions and subregions, business regions, unions, currency
unions, alliances, trade agreements, treaty areas and other intergovernmental groups), each with
its name, aliases, kind, dated members (ISO 3166-1 alpha-2 codes), its own cited source and notes.
There is no raw upstream: the files are the source.

Files (in `datasets/country_groups/`): `geographic.json` and `legal.json`.

## Where it comes from

- Landing page: https://github.com/amolvenkataraman/placewise-data/tree/main/datasets
- Folder: `datasets/country_groups/` in the placewise-data repository.
- No download: packbuild reads the files from a placewise-data checkout beside the placewise
  repository, or from `$PACKBUILD_DATASETS` (`packbuild/datasets.py`).

**Pinning.** These files are pinned by placewise-data's git commit, not by a lockfile hash: the
package's copy is the placewise-data commit `packbuild.country_groups` was run against (at the time
of writing, `3037bfa`, 2026-12-15, on `main`). They have no entry in `sources.lock.json`, so the
archived-inputs table below stays empty.

**Date.** Having no download, this source has no retrieval date. It reaches no pack; were it in one,
a release would date it `edited`: the day, in UTC, of the last commit of this repository that
changed its folders, computed from git when the release is prepared, and it would be due for review
12 months later ([stale data](../../docs/stale-data.md)).

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "placewise curated datasets, CC BY 4.0".
Both match the repository's licence notice, which names `country_groups/`:

> The datasets in this folder (`regions/`, `names/`, `airports/`, `country_groups/`, `timezones/`
> and any added later) are curated by the placewise project and licensed under the Creative Commons
> Attribution 4.0 International licence (CC BY 4.0).

`datasets/LICENSE.md` in placewise-data (read 2026-12-15 at commit `3037bfa`)

Memberships are facts taken from the sources each group cites (the UN M49 standard, treaties,
the groups' own member lists); the dataset's selection, naming, aliases, dating and notes are the
curated work the licence covers.

## Coverage

At commit `3037bfa`: 56 geographic groups and 18 legal groups, memberships checked as of
2026-11-17.

## Quirks and how packbuild uses it

- `packbuild.country_groups` validates the files (every member a code in the package's full ISO
  3166-1 table) and writes `src/placewise/constants/countries/groups.py`, which ships in the
  placewise Python package and is read by `placewise.world.groups`. No data pack carries it, so the
  registry lists it only as `package: constants/countries/groups.py (generated)`.
- The reasoning behind single memberships (member notes, other sources) stays in the datasets; the
  generated module keeps each group's source and notes.

## Archived inputs

<!-- lock:begin -->
<!-- lock:end -->
