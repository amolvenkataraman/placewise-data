---
updates: irregular
---

# qrank: QRank

## What it is

QRank, a ranking of Wikidata items by their page views over the past 52 weeks, summed across
Wikimedia projects (Wikipedia, Wikivoyage, Wikibooks, Wikiquote and others). Computed and
published by Sascha Brawer on Wikimedia's Toolforge. Each build is a dated version; placewise
pins version 2026-12-13 (`qrank-20261213.csv.gz`, 126,315,394 bytes, SHA-256
`c87bacaf2681630846a87ae45bc3d6bdddb4903a29cbbaad23182160efc08881` as listed in that version's
`datapackage.json`). It pinned version 2026-11-15 (`qrank-20261115.csv.gz`, 125,969,489 bytes,
SHA-256 `b7e8e69a73e267498cbead148a802d5aaf6c7fb3bb100a890b85da12a8755c33`) until that file went
upstream (below).

## Where it comes from

- Landing page: https://qrank.toolforge.org
- Documentation: https://github.com/brawer/wikidata-qrank (README, `doc/downloads.md`)
- Download packbuild uses: `qrank`: https://qrank.toolforge.org/download/qrank-20261213.csv.gz
- Current data package: https://qrank.toolforge.org/download/datapackage.json

**The old pin's URL is dead.** On 2026-12-15 `qrank-20261115.csv.gz` returned HTTP 404 (as did the
2026-11-22, 2026-11-29 and 2026-11-08 names); `qrank-20261206.csv.gz` and `qrank-20261213.csv.gz`
returned 200. The current `datapackage.json` lists only version 2026-12-13
(`qrank-20261213.csv.gz`, 126,315,394 bytes, SHA-256
`c87bacaf2681630846a87ae45bc3d6bdddb4903a29cbbaad23182160efc08881`). QRank's documentation says:

> If a new build was published between steps 1 and 2, the dated file still exists for a while,
> because the server keeps the three most recent versions.

https://github.com/brawer/wikidata-qrank/blob/main/doc/downloads.md (retrieved 2026-12-15)

> We keep every BOM indefinitely, so the dated URL keeps working. If your provenance needs to
> outlive this project's hosting, also archive a copy next to your output.

https://github.com/brawer/wikidata-qrank/blob/main/doc/downloads.md (retrieved 2026-12-15; "BOM"
here is the bill of materials, `qrank-<date>.cdx.json`, not the data file)

No archive held the 2026-11-15 file either, so on 2026-12-15 the pin moved to 2026-12-13 (the
maintainer approved it). The file was fetched with a plain GET, no browser needed, and its bytes
match the SHA-256 and size in `datapackage.json`. The ranks are a newer 52-week window, so notable
places' ranks, and which places pass the floors, may shift at the next world-notable build; the
golden diff shows by how much. The next pin will go the same way within weeks: archive the file
on the day the pin moves.

## Terms

Registry licence id: `CC0-1.0`. Registry credit line: "QRank (qrank.toolforge.org), CC0". The
terms support both.

> The QRank data is dedicated to the Public Domain via Creative Commons Zero 1.0. To the extent
> possible under law, we have waived all copyright and related or neighboring rights to this work.
> This work is published from Switzerland, using infrastructure of the Wikimedia Foundation in the
> United States.

https://qrank.toolforge.org/ (retrieved 2026-12-15)

> *Data:* Like Wikidata, the QRank data is dedicated to the Public domain via CC0-1.0.

https://github.com/brawer/wikidata-qrank/blob/main/README.md (retrieved 2026-12-15; the code is
MIT-licensed, not used by placewise)

The current `datapackage.json` declares `"licenses": [{"name": "CC0-1.0", ...}]` (retrieved
2026-12-15). Its listed inputs are the Wikimedia database dumps, Wikimedia pageviews and OSMViews;
per `doc/downloads.md` the `qrank-<date>.csv.gz` file is derived from the item-signals table's
`pageviews_52w` column only (OSMViews feeds another column of that table), so the CSV placewise
reads is page views only.

## Coverage

Every Wikidata item with at least one page view in the 52 weeks before the version date
(here, the 52 weeks before 15 November 2026), as two columns: `Entity` (Q-id) and `QRank`
(page views), sorted by decreasing QRank.

## Quirks and how packbuild uses it

From the registry (`sources/notable.json`):

- Feeds `world-notable/notable`: the page-view count ranks the Wikidata candidates of each kind
  (`packbuild/sources/notable/rank.py`; per packbuild's README, a floor of 1,000 page views a
  year, 200 in India, the US and Canada, then the most famous per 16 km cell and kind).
- QRank keeps only its newest files, so the dated URL disappears within weeks: rebuilds read the
  cached copy; to move on, bump the date in the registry and re-lock.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `qrank/qrank-20261213.csv.gz` | 2026-12-15 | 126,315,394 | `c87bacaf2681630846a87ae45bc3d6bdddb4903a29cbbaad23182160efc08881` | yes |
<!-- lock:end -->
