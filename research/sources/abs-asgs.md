---
updates: annual
---

# abs-asgs: Australian Statistical Geography Standard (ASGS) Edition 3 boundaries, ABS

## What it is

Publisher: Australian Bureau of Statistics. ASGS Edition 3 (July 2021 to June 2026) digital
boundary files. The registry takes:

- Local Government Areas 2025 (`LGA_2025_AUST_GDA2020.zip`): the ABS approximation of gazetted
  local government areas, built from mesh blocks and updated yearly; about 550 units with ABS codes;
- States and Territories 2021 (`STE_2021_AUST_SHP_GDA2020.zip`).

## Where it comes from

https://www.abs.gov.au/statistics/standards/australian-statistical-geography-standard-asgs/edition-3-july-2021-june-2026/access-and-downloads/digital-boundary-files
(the older `.../asgs-edition-3/jul2021-jun2026/...` path redirects here). File URLs are below that
page, in the registry.

## Terms

Registry licence id: `CC-BY-4.0`. The download page, for each file:

> Access constraints: Copyright Commonwealth of Australia administered by the ABS. Unless otherwise
> noted, content is licensed under a Creative Commons Attribution 4.0 International licence.

(retrieved 2026-12-15)

CC BY 4.0 section 3(a)(1)(A)(ii) asks to keep "a copyright notice" the licensor supplies, so the
registry credit carries it (since 2026-12-15): "Australian Bureau of Statistics, ASGS Edition 3
digital boundary files (Local Government Areas 2025, States and Territories 2021), © Commonwealth
of Australia, CC BY 4.0".

## Coverage

Australia including Other Territories (Jervis Bay, Christmas Island, Cocos (Keeling) Islands,
Norfolk Island). Unincorporated areas appear as their own LGA-like units. Names are English.

## Quirks and how packbuild uses it

- Not built yet (placewise#25). The LGA is the admin 2.
- GDA2020 geographic (EPSG:7844). It is about 1.8 m from WGS84 (ITRF) in 2026, within the
  generalisation.
- The 2025 LGA zip holds Shapefile and GeoPackage.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `lga/LGA_2025_AUST_GDA2020.zip` | 2026-12-15 | 40,731,005 | `acc3015a0ac78ade978c41a2e4110269b5219b60d6a56cbb70393ae647f31b15` | yes |
| `ste/STE_2021_AUST_SHP_GDA2020.zip` | 2026-12-15 | 21,559,880 | `d9b7f735de6085b37414faf011f796dda3c7f768c55e9dce01f96e790f399a21` | yes |
<!-- lock:end -->
