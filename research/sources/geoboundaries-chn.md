---
updates: unknown
---

# geoboundaries-chn: geoBoundaries gbOpen China ADM2 (county level, stated PDDL)

## What it is

geoBoundaries gbOpen China ADM2: 2,391 county-level units (`shapeName` in pinyin), year represented
2017, source "National Administration of Surveying, Mapping and Geoinformation of China,
Revolutionary GIS". Archived on 2026-12-16 only to **measure** it beside the other mainland China
candidates (placewise#24, `research/china-family.md`). It is never read by a pack.

## Where it comes from

`https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/CHN/ADM2/geoBoundaries-CHN-ADM2-all.zip`.
geoBoundaries' `boundarySourceURL` is a GitHub copy of `中国县界.shp`
(github.com/justinelliotmeyers/-1_400-), i.e. NGCC's 1:4M national data of the early 2000s.

## Terms

Registry licence id: `PDDL-1.0`, as geoBoundaries states it ("Open Data Commons Public Domain
Dedication and License (PDDL) v1.0"; `licenseSource`:
https://revolutionarygis.wordpress.com/2014/01/18/china-prefecture-shapefile-and-china-province-shapefile/).
That dedication is a blog's, not NGCC's: a third party cannot dedicate data it does not own, and
NGCC's terms forbid redistribution and provision abroad (`research/china-family.md`). So the
lockfile entry is **publish-blocked** with the decision "evaluation input only".

## Coverage

Measured by `python -m packbuild.admin2` as class `refused` (`coverage/computed/admin2-sources.md`).
Its units are older than today's (hundreds of county-to-district changes since 2002), so it is also
a poor reference.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `chn_adm2/geoBoundaries-CHN-ADM2-all.zip` | 2026-12-16 | 9,919,937 | `1f4101a7c73da0a807ea4a2b16312c24c97b868244efbe83c37dcfff02a13b1b` | yes |
<!-- lock:end -->
