---
updates: curated
---

# placewise-regions: placewise curated datasets, regions

## What it is

Curated data made by the placewise project itself and kept in this repository (placewise-data):
metro and vernacular regions (metro areas, planning regions, regions people name such as the Bay
Area or the Mumbai Metropolitan Region), each with its name, aliases, kind, a cited definition and
its member units (counties, census divisions, districts, or PIN areas listed outright). There is no raw upstream: the
files are the source.

Files (in `datasets/regions/`): `usa.json`, `can.json`, `ind.json`, and `gbr.json`.

## Where it comes from

- Landing page: https://github.com/amolvenkataraman/placewise-data/tree/main/datasets
- Folder: `datasets/regions/` in the placewise-data repository.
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

> Facts the datasets record (which counties a metro area takes in, what a planning body's region
> is) come from the public sources each entry cites in its `definition`. The polygons in the packs
> are unions of official boundaries, so they also carry the boundary source's own attribution (see
> ATTRIBUTION.md, generated with `placewise attribution`).

`datasets/LICENSE.md` in placewise-data (read 2026-12-15 at commit `bc2fa30`)

The data here is the membership lists and names; the outlines in the packs are unions of the
member units' boundaries, so a pack's `regions` layer is also credited to that pack's boundary
source.

## Coverage

At commit `bc2fa30`: United States 14 regions, Canada 7, India 5, United Kingdom 1.
`packbuild.regions` reads every file in the folder, so `gbr.json` feeds the location-text
constants (`regions.py`) only; the registry lists the `regions` layer of the
US, Canada and India packs (`usa/regions`, `can/regions`, `ind/regions`), there being no UK pack.

## Quirks and how packbuild uses it

From the registry (`sources/regions.json`) and packbuild's README:

- `packbuild.regions` turns the files into `src/placewise/constants/countries/regions.py` for
  location search; `packbuild/regions_layer.py` builds each country pack's `regions` polygon layer
  as the union of the region's `members`, which are features of the same pack. Every country
  builder calls it last.
- Region ids are stable (`region:<slug>`).
- India's regions name the India Post directory's districts (`districts`), or list their PIN areas
  outright where the definition names units below districts: the Mumbai Metropolitan Region lists
  the PIN areas whose post office is in its talukas (Wikipedia's taluka of each office's village).
  Packs up to 2026.11.1 took the MMR from LGD sub-districts (`lgd_units`, with the members checked against them), which the build no
  longer reads (`research/sources/lgd-directory.md`); the change added PIN 401204 (Vajreshwari,
  Bhiwandi taluka) and 402202 (Revdanda, Alibag taluka): 7,101 to 7,290 km².

## Archived inputs

<!-- lock:begin -->
<!-- lock:end -->
