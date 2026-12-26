---
updates: annual
---

# kadaster-bestuurlijke-gebieden: Bestuurlijke Gebieden 2026, Kadaster

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Kadaster, through PDOK. The borders of the Netherlands' 342 gemeenten, 12 provinces and the country in
2026, from the land registry (Basisregistratie Kadaster).

## Where it comes from

- Feed: https://service.pdok.nl/kadaster/brk-bestuurlijke-gebieden/atom/bestuurlijke_gebieden.xml (updated 2026-11-26)
- File: https://service.pdok.nl/kadaster/brk-bestuurlijke-gebieden/atom/downloads/BestuurlijkeGebieden_2026.gpkg
  (GeoPackage, EPSG:28992, last modified 2026-08-03)

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). The feed's `rights`, for the dataset and for each
format (read 2026-12-25):

> https://creativecommons.org/licenses/by/4.0/deed.nl

## Upstream

The land registry itself, which Kadaster keeps. The feed names no other source.

## Coverage

The European Netherlands. Bonaire, Sint Eustatius and Saba are not in it.

## Quirks and how packbuild uses it

- `nld-states` joins the gemeenten into provinces by `ligt_in_provincie_code`.
- It replaces a COD-AB file of 2020 for this, which names Kadaster too but reached OCHA through others.
- The feed also offers `Voorlopige_BestuurlijkeGebieden_2027`, provisional borders; not used.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `gebieden/BestuurlijkeGebieden_2026.gpkg` | 2026-12-25 | 14,495,744 | `1efa5bbed78bb5aa9d918d48bcabcd9a3c0e816671545e42cd68be057b8423e6` | yes |
<!-- lock:end -->
