---
updates: curated
---

# placewise-worldviews: placewise curated datasets, worldviews

## What it is

Curated data made by the placewise project itself and kept in this repository (placewise-data):
per worldview, what placewise answers for contested places. That is the country, admin-1 and
admin-2 of Natural Earth's disputed areas, of admin-0 units a view merges or moves, and of
subdivisions a view moves on their own; the admin-1 units that exist only under a view; the names
that differ by view; and disputed islands and sea areas. There is no raw upstream: the files are
the source. Every entry names the decision of the register (`decisions/`) that governs it, and
nothing contested ships until that record is approved.

Files (in `datasets/worldviews/`): `areas.json`, `units.json`, `subdivisions.json`, `names.json`,
`maritime.json` and their JSON Schema `schema.json`; the format is `datasets/worldviews/README.md`.

## Where it comes from

- Landing page: https://github.com/amolvenkataraman/placewise-data/tree/main/datasets
- Folder: `datasets/worldviews/` in the placewise-data repository.
- No download: packbuild reads the files from a placewise-data checkout beside the placewise
  repository, or from `$PACKBUILD_DATASETS` (`packbuild/datasets.py`).

**Pinning.** These files are pinned by placewise-data's git commit, not by a lockfile hash: a
pack's provenance for this source is the placewise-data commit it was built from, which a
release's `build-manifest.json` records (`data.commit`; at the time of writing the folder was
last changed at `9082860`, 2026-12-16, on `main`). They have no entry in `sources.lock.json`, so
the archived-inputs table below stays empty.

**Date.** Having no download, this source has no retrieval date. A release dates it `edited`: the
day, in UTC, of the last commit of this repository that changed its folders, computed from git when
the release is prepared, and due for review 12 months later ([stale
data](../../docs/stale-data.md)).

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "placewise curated datasets, CC BY 4.0".
Both match the repository's licence notice, which names `worldviews/`:

> The datasets in this folder (`regions/`, `names/`, `airports/`, `country_groups/`, `timezones/`,
> `languages/`, `worldviews/` and any added later) are curated by the placewise project and
> licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0).

`datasets/LICENSE.md` in placewise-data (read 2026-12-16 at commit `9082860`)

The data here is the per-view answers, ids and names. The polygons they are applied to are the
packs' own (Natural Earth's countries, admin-1 and disputed areas; Marine Regions' EEZ v12 for
`maritime.json`, itself CC BY 4.0, Flanders Marine Institute), so those layers also carry their
boundary source's attribution (ATTRIBUTION.md, generated with `placewise attribution`).

## Coverage

At commit `9082860`: 99 disputed areas, 22 units, 8 subdivisions and 5 view-only admin-1 units,
17 names that differ by view and 29 island and sea disputes, over Natural Earth's 31 points of
view (`decisions/schema/Views.pkl`); `de_facto` is each entry itself.

## Quirks and how packbuild uses it

From the registry (`sources/boundaries.json`) and placewise's `packbuild.worldviews`:

- The registry lists it in `world/countries`, `world/admin1`, `world/worldviews`,
  `world-water/marine` and `world-water/lakes`: the packs carry the files as worldview tables
  (placewise `docs/pack-format.md`), and the engine has a built-in copy
  (`crates/placewise-engine/data/worldviews.pw`) for packs without them.
- `packbuild.worldviews` validates the files against the schema, the register's view codes and
  decision ids, each other, and (with the built packs) the packs' ids and Natural Earth's own
  columns; a release refuses a pack whose worldview records are not approved
  (`packbuild.decisions`), and placewise's release workflow gates the built-in copy the same way.
- The files make no official determination of any territory's status (`DISCLAIMER.md`).

## Archived inputs

<!-- lock:begin -->
<!-- lock:end -->
