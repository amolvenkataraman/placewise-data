---
updates: continuous
---

# bag-woonplaats: Woonplaatsen of the BAG, Kadaster

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Kadaster (Cadastre, Land Registry and Mapping Agency), through PDOK. The Basisregistratie Adressen en
Gebouwen (BAG) is the Dutch register of addresses and buildings. A woonplaats is the place name of a Dutch
address; 2,503 of them cover the country.

## Where it comes from

- Service: https://service.pdok.nl/lv/bag/wfs/v2_0 (WFS, layer `bag:woonplaats`), read as GeoJSON in WGS 84,
  sorted by `identificatie`, in three pages of up to 1,000.

## Terms

Registry licence id: `CC0-1.0` ([analysis](../licences/CC0-1.0.md)). The service's capabilities (read 2026-12-25) give as
`AccessConstraints`:

> https://creativecommons.org/publicdomain/zero/1.0/deed.nl

and as `Fees` "none". The catalogue record on www.nationaalgeoregister.nl could not be opened from the build machine.

## Upstream

Each gemeente designates its woonplaatsen and their borders and enters them in the BAG; Kadaster keeps the
national copy. The capabilities name no other source.

## Coverage

The European Netherlands. Bonaire, Sint Eustatius and Saba are not in it.

## Quirks and how packbuild uses it

- `nld-municipal` shows the woonplaats as the town: Hoofddorp, not its gemeente Haarlemmermeer.
- The service is live and its data changes daily. The locked file is the three answers of 2026-12-25, one after
  another; the same requests give other bytes later, so the archived copy is the only one.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `woonplaats/bag-woonplaats-2026-12-25.json` | 2026-12-25 | 83,810,124 | `f66ccd4a2ffcb8dc40d4bd7ccdcaf1e90946c8d009629376412eb6db624d59cc` | yes |
<!-- lock:end -->
