---
updates: annual
---

# statbel-statistical-sectors: Statistical sectors of Belgium 2026, Statbel

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Statbel (Directorate-general Statistics - Statistics Belgium). 20,781 statistical sectors, the
smallest areas Statbel publishes for, covering all of Belgium on 1 January 2026. Each row carries its commune
(565), district, province and region, with NIS codes and Dutch, French and German names.

## Where it comes from

- Page: https://statbel.fgov.be/en/open-data/statistical-sectors-2026
- File (SQLite in a zip, Belgian Lambert 2008, EPSG:3812):
  https://statbel.fgov.be/sites/default/files/files/opendata/Statistische%20sectoren/sh_statbel_statistical_sectors_3812_20260101.sqlite.zip

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). https://statbel.fgov.be/en/open-data
(read 2026-12-25):

> Open data can be re-used for free. Yet, re-users are required to meet licence conditions. Statbel's open data
> are published under the Creative Commons Attribution 4.0 license (CC BY 4.0).

The zip also holds "Licence open data" (22 October 2015, in French and Dutch): free reuse, commercial use
included, on condition of naming the source and the date of the last update and of not suggesting official status.
It calls itself compatible with CC BY 4.0. The registry's credit names the source, the file's date
(2026-06-23) and what placewise changed.

A copy of one level is labelled ODbL elsewhere. Neither Statbel's open data page, this file's page nor the zip
mentions ODbL.

## Upstream

The file's readme: "The version of the municipality boundaries (1) is the one from 2026", "(1) by the General
Administration of Patrimonial Documentation of the FPS Finance", the federal land registry. Accuracy 1/10,000.
Statbel draws the sectors inside them. Nothing in the file or on its page names OpenStreetMap.

## Coverage

All of Belgium: 565 communes, 10 provinces and the Brussels region.

## Quirks and how packbuild uses it

- packbuild joins the sectors into communes (`bel-municipal`) and these into provinces (`bel-states`).
- The page's text still says the borders are those of 2025; the readme inside the zip says 2026.
- It replaces geoBoundaries' copy of 2018 (589 communes), which lay about 108 m off everywhere,
  as a missing change of datum would leave it. Asked at places, weighted by people, the town was right for 93.4%
  with that copy and 96.4% with this file; data 2026.12.1 has 67.2%.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `sectors/sh_statbel_statistical_sectors_3812_20260101.sqlite.zip` | 2026-12-25 | 38,213,276 | `0c5998f4df9408fb22ab4748983c1551e5db6e934395309d73cf1d088e3527a9` | yes |
<!-- lock:end -->
