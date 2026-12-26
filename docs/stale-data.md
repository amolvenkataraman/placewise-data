# Stale data

Data goes stale: towns merge, borders move, airports open, and a publisher puts out a new edition.
This page says how placewise dates each source, when a source is due for review, what a release
does about one past it, and what happens when a publisher is down. It states what the code does;
what is planned and not built yet is marked **Not yet**.

The code is placewise's
[packbuild/freshness.py](https://github.com/amolvenkataraman/placewise/blob/master/packbuild/freshness.py);
the check is the `review` row of the
[release's quality gate](https://github.com/amolvenkataraman/placewise/blob/master/packbuild/docs/release.md).

## The day a source's data is of

| Source | Its day | What the day means |
|---|---|---|
| downloaded (in [`sources.lock.json`](../sources.lock.json)) | `retrieved`: the newest `retrieved` of its locked inputs | the day its bytes were downloaded, not the day the publisher made them; the edition itself is named in its [record](../research/README.md) |
| placewise's own (`placewise-names`, `-regions`, `-timezones`, `-worldviews`, `-country-groups`) | `edited`: the day, in UTC, of the last commit of this repository that changed its folders of `datasets/` | the day it last changed, as of the commit a release is built from. Nobody downloads it, so it has no retrieval date |

`edited` is computed when a release is prepared, from git, so nobody types it. It is unknown (empty)
outside a git checkout, and while those folders have uncommitted changes; a release is not
published from such a checkout anyway. The folders of each source are `packbuild.datasets.OWN`:

| Source | Folders |
|---|---|
| `placewise-names` | `names/`, `airports/` |
| `placewise-regions` | `regions/` |
| `placewise-timezones` | `timezones/` |
| `placewise-worldviews` | `worldviews/` |
| `placewise-country-groups` | `country_groups/` (only in the Python package, in no pack) |

`datasets/languages/` has no source id: it decides which names a pack shows, and no pack credits it,
so it has no date in a release.

## How often each upstream publishes

Each source's record, [`research/sources/<id>.md`](../research/README.md), starts with front
matter saying how often its upstream publishes, as the record's own text supports it:

```
---
updates: annual
---
```

| `updates` | Meaning | Reviewed after |
|---|---|---|
| `continuous` | a live database or service, edited all the time (OpenStreetMap, Wikidata) | 3 months |
| `daily`, `weekly`, `monthly`, `quarterly` | a new dump or edition on that cycle | 3 months |
| `semiannual` | twice a year | 6 months |
| `annual` | once a year; also an edition named by its year or its 1 January | 12 months |
| `multiyear` | a fixed cycle longer than a year: a census every 5 or 10 years | 12 months |
| `irregular` | new editions, at no stated interval (Natural Earth) | 12 months |
| `unknown` | the record gives no basis: one dated file, nothing on updates | 12 months |
| `curated` | placewise's own data, and only it | 12 months |

The span is the upstream's own cycle, but no shorter than 3 months, since a release a month cannot
refresh daily data each time, and no longer than 12, so that every source is looked at once a year.
Where a record doesn't say how often its upstream publishes, it says `unknown`; nobody guesses.
`python -m packbuild.sources check` refuses a record without `updates`, with a word not in the table,
or `curated` on a source that isn't placewise's own.

## The review day

A source's `review_by` is the latest of its `retrieved`, `edited` and `reviewed` days, plus the span
its `updates` gives. By then a maintainer looks at the upstream for newer data, and does one of:

1. **Refresh it.** Download it again and lock the new copy ([refreshing a source](sources.md#refreshing-a-source)).
   New bytes are reviewed like any change to the lockfile. The same bytes on a new day move its
   `retrieved` to that day.
2. **Record the review.** When the upstream has nothing newer, add the day to the record's front
   matter, with a line in the record saying what was checked:

   ```
   ---
   updates: multiyear
   reviewed: 2027-11-20
   ---
   ```

3. **List it as a known gap.** When the data is known to be behind and can't be refreshed (the
   publisher is down, or the new edition needs work first), add a `known-gaps.pkl` entry that excuses
   `review: <source id>` with the reason. Once the source is refreshed, the excuse no longer finds
   anything, and the release is refused until the entry is gone.

A source with no day (no locked input, or placewise's own data outside a checkout) has no review day.

## What a release does

`packbuild.release` writes every source's days into the release's coverage report,
`coverage-<version>.json`. The `review` check of the quality gate reads that report and refuses to
publish while a source of the release is past its review day, unless `known-gaps.pkl` excuses it. A
source is never dropped from a release for its age alone: being past review stops the release until
someone acts, and dropping a source is a maintainer's decision like any other change of source.

**Not yet:** an excuse in `known-gaps.pkl` has no end date, so a source can stay listed as behind
for as long as nobody removes it. There is no age past which a source is dropped by itself.

## When an upstream is down or withdrawn

The last data we had is kept, and the gap is said where users see it:

- The archive keeps every copy ever downloaded, and builds read only locked bytes, so a publisher
  that is down or has withdrawn a file doesn't stop a build: the locked copy is still there.
- When a source was never archived and its publisher is down, its pack can be carried over from
  the last release that had it, read from that release's published file against its locked hash.
  This is done source by source, not by itself: so far only Europe's park outlines, carried over
  from 2026.11.1 because the European Environment Agency's server has answered 503 since 2026-12-15
  (`packbuild.parks eur --from-pack`; decision 0071, proposed;
  [#13](https://github.com/amolvenkataraman/placewise-data/issues/13)). The
  [known gaps](known-gaps.md) say so.
- Dropping or replacing a source is a choice of source, which the [decision
  register](../decisions/README.md) records.

**Not yet:** a carried-over pack's locked input is placewise's own published file, so its
`retrieved` is the day that file was downloaded (2026-12-25 for `eur-parks-2026.11.1`), not the day
the agency's data in it was. Until the date of the data inside is recorded, the
[record](../research/sources/eea-natda.md) is where to read it.

## What users see

- **The Sandbox**, Data tab, Sources: each source's day and what it is (retrieved or edited), its
  review day (how often it publishes, on hover), and "overdue" once the review day has passed. The page compares
  the day with the viewer's own date, so an older release shows its sources going overdue.
- **The release's coverage report**, `coverage-<version>.json` (listed in `index-v3.json` under
  `files`): per source, `retrieved`, `edited` (placewise's own data only), `reviewed` (when its record
  has one), `updates`, `review_by` and the packs it is in.
- **This repository**: `sources.lock.json` for every download's day, and each source's record for
  its edition, how often it publishes and its last review.

**Not yet:** the library itself (`placewise.attribution`, a pack's manifest, `index-v3.json`'s
`sources`) carries no dates; an application that wants them reads the coverage report.
