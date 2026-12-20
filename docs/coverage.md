# Coverage

How much of the world, and of its people, the packs of a release answer. The map in the
[README](../README.md) is drawn from these reports.

| Share of the world's people (land) | 2026.11.1 | 2026.12 |
|---|---|---|
| country | 100.0% (99.9%) | 100.0% (99.9%) |
| state or province | 100.0% (99.9%) | 100.0% (99.8%) |
| county or district, with the `-sa` packs | 22.5% (16.2%) | 98.5% (95.0%) |
| municipality or other third level, with the `-sa` packs | 0.5% (7.1%) | 37.9% (19.5%) |
| city, town or village | 95.2% (41.3%) | 95.3% (41.3%) |
| postcode | 68.0% (40.6%) | 68.4% (40.6%) |

2026.12 is measured on its dry run and is replaced by the release's own figures. Without the opt-in
share-alike (`-sa`) packs, a county or district answers for 94.5% of people and a third level for
0.8%.

## The files

| File | What it is |
|---|---|
| `coverage/computed/<version>.json`, `.md` | every number measured on a release's packs, and its summary |
| `coverage/names/<version>.json` | names: match rates between sources, conflicts, coverage by language |
| `coverage/map.svg`, `map.md` | the README's map; how each level is decided, and a row per country |
| `coverage/map-library.svg` | the same map for a nearest-point library, modelled |
| `coverage/manual.csv` | the matrix people check by hand |
| `coverage/computed/admin2-sources.*` | which source answers each country's second level ([analysis](../research/admin2-sources.md)) |
| `coverage/computed/osm-sa-study.*` | what OpenStreetMap adds ([analysis](../research/osm-sa-study.md)) |
| `coverage/computed/ind-new-districts.json` | India's 56 newer districts ([analysis](../research/ind-new-districts-profile.md)) |

Everything but `manual.csv` is written by placewise's tools, never by hand. How to run them is in
its
[packbuild/docs/coverage.md](https://github.com/amolvenkataraman/placewise/blob/master/packbuild/docs/coverage.md).

## Reading a computed report

The world is cut into 2 x 2 km cells of the GHSL population grid (GHS-POP 2020). A cell's people and
land count where its centre falls. A **key** is a layer, a level and a name language: `admin2:*` is
any second-level unit, `admin1:en` a first-level one named in English, `locality:local` one named in
a language people use there ([`datasets/languages/`](../datasets/languages/)). Per country and key:

- `population_share`: the share of the country's people living where the packs answer the key;
- `area_share.land`: the same for its land;
- `features`: per layer, how many features have a name in a language, a population, a parent;
- `references`: how often the answer agrees with the US, Canadian and Indian packs' own states;
- `english_names`: places with an English name from a source, with a romanised one, or with neither.

De facto is reported in full; another worldview lists only the countries it changes. A share is null
where there is nothing to divide by: Vatican City holds no cell centre. Countries are ISO 3166-1
alpha-2, Natural Earth's code where there is none, and `-` for cells no country claims.

The formulas are in placewise's `packbuild/coverage/metrics.py`.

## Reading the manual matrix

One row per country, level, language and worldview. `status` is `none`, `partial`, `good` (from 90%
of the people) or `verified`. Rows are seeded from a report and say `seeded, unreviewed`. A reviewer
who checks a row puts their name and date in `review`; seeding again keeps those rows.

## The map and the targeted release

[`release.json`](../release.json) names the release this repository is being updated for:
`data_version`, `placewise_version` and `status` (`in progress`, `frozen` or `published`). The
README's banner and map, `coverage/map.svg`, `map-library.svg` and `map.md` are generated from it
and the newest computed report. After changing either, run from a placewise checkout beside this
one:

```
python3 -m packbuild.coverage map            # rewrites the maps, map.md and the README's blocks
python3 -m packbuild.coverage map --check    # what CI runs: fails if any is stale
```

and commit the results together. It needs no raw data and no dependencies.
