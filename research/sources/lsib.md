---
updates: irregular
---

# lsib: Large Scale International Boundaries (LSIB), U.S. Department of State

## What it is

Publisher: Office of the Geographer and Global Issues, U.S. Department of State. LSIB is the
international land boundary lines and country polygons the US Government approves for its own use,
version 11.4, published 2025-02-24. The metadata says: "These data and generalized derivatives are
the only international boundary lines approved for U.S. Government use", and the lines "reflect
U.S. Government policy and thus not necessarily de facto control".

## Where it comes from

Metadata record:
https://geodata.state.gov/geonetwork/srv/api/records/3bdb81a0-c1b9-439a-a0b1-85dac30c59b2
(ISO 19139 XML read 2026-12-15). Downloads named there: `https://data.geodata.state.gov/LSIB.zip`
(124,239,650 bytes, Last-Modified 2025-09-12) and `https://data.geodata.state.gov/LSIB.gpkg`. The
registry uses the zip.

## Terms

Registry licence id: `LicenseRef-public-domain`. Basis: 17 U.S.C. 105 (a work of the US federal
government). The record's `useLimitation` code is `other-pd`, and its constraints read:

> Copyright Notice and Disclaimer While U.S. Government works prepared by employees of the U.S.
> Government as part of their official duties are not subject to Federal copyright protection (see
> 17 U.S.C. § 105), copyrighted material incorporated in U.S. Government works retains its copyright
> protection. The works on or made available through download from the U.S. Department of State's
> website may not be used in any manner that infringes any intellectual property rights or other
> proprietary rights held by any third party.

https://geodata.state.gov/geonetwork/srv/api/records/3bdb81a0-c1b9-439a-a0b1-85dac30c59b2/formatters/xml
(retrieved 2026-12-15)

Assessment: the public domain under 17 U.S.C. 105 applies to the State Department's own work, and
the warning about incorporated third-party material identifies no such material in LSIB. Accepted
as `public-domain`. data.gov lists the dataset's access level as "restricted public", but the
dataset itself is downloadable without registration.

## Coverage

World international land boundaries at large scale, with the US view of disputed sections (for
example lines the US does not recognise are attributed as such). No maritime boundaries and no
subdivisions. Coastlines are not part of the lines.

## Quirks and how packbuild uses it

- Not built yet. It is the candidate for the US official-boundary view (placewise#20,
  `world-views/usa`): it is larger scale than Natural Earth 1:10m, and its `ADM0_A3_US` choices
  should be compared against it.
- The zip holds a File Geodatabase with lines and polygons, plus style files.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `lsib/LSIB.zip` | 2026-12-15 | 124,239,650 | `1eb5af7e80fce60e48d27eba80ae81fd2b25c9cf59f4f4e2efc89c06ad57490a` | yes |
<!-- lock:end -->
