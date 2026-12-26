---
updates: unknown
---

# act-limites-administratives: Limites administratives du Grand-Duché de Luxembourg, ACT

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Administration du cadastre et de la topographie (ACT), Luxembourg's land registry. The country, its cantons,
communes and cadastral sections; the file of 5 December 2026 has the 100 communes since the mergers of 1 September 2023.

## Where it comes from

- https://data.public.lu/en/datasets/limites-administratives-du-grand-duche-de-luxembourg/
- The file, straight from the publisher (EPSG:2169, `LIMADM_COMMUNES.shp` in it):
  https://download.data.public.lu/resources/limites-administratives-du-grand-duche-de-luxembourg/20261205-041955/limadmin-shp.zip
- The registry writes a new one every month, under a new address.

## Terms

Registry licence id: `CC0-1.0` ([analysis](../licences/CC0-1.0.md)). The dataset's page and the portal's API (read
2026-12-25) give its licence as "Creative Commons Zero (CC0)" (`cc-zero`).

## Upstream

The land registry itself.

## Coverage

All of Luxembourg. The two rivers it owns together with Germany are a layer of their own (`LIMADM_CONDOMINIUM`), not read.

## Quirks and how packbuild uses it

- `lux-municipal` shows the communes as towns, under their LAU 2 codes. "Redange/Attert" is shown as Redange.
- It takes the place of geoBoundaries' copy of 2018, whose borders were off by whole streets: of 30,899 places 85.5% name
  the commune that answers, 84.3% with the copy; 137 places of Bertrange answered Strassen.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `limadmin/limadmin-shp.zip` | 2026-12-25 | 9,910,000 | `08e2a65be377aac12a21fb656c30e196eb1e9d9a6b52ad8c4a7891f70b7ef5d4` | no |
<!-- lock:end -->
