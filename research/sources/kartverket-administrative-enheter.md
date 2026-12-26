---
updates: unknown
---

# kartverket-administrative-enheter: Administrative enheter kommuner, Kartverket

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Kartverket, the Norwegian Mapping Authority. The borders of Norway's 357 kommuner, on 17 December 2026.

## Where it comes from

- Kartverket's download service, straight from the publisher (file geodatabase, EPSG:25833, layer `kommune`):
  https://nedlasting.geonorge.no/geonorge/Basisdata/Kommuner/FGDB/Basisdata_0000_Norge_25833_Kommuner_FGDB.zip
- The service writes it again and again under the same address, so the locked file can't be downloaded again and must be kept.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). Kartverket's terms,
https://www.kartverket.no/api-og-data/vilkar-for-bruk (read 2026-12-25), which ask for "© Kartverket" and a link to its site:

> Kartverkets gratisprodukt er lisensierte etter Creative Commons Navngivelse 4.0 international (CC BY 4.0).

## Upstream

Kartverket itself; it is the publisher and the file comes from its own service.

## Coverage

Norway out to the territorial limit, so a point on the water off a kommune's shore is in it. Svalbard and Jan Mayen are not in it.

## Quirks and how packbuild uses it

- `nor-municipal` shows as towns only the kommuner that are one town; `nor-states` joins all into the 15 fylker.
- It takes the place of a copy on GitHub (robhop/fylker-og-kommuner), whose author had clipped it to a coastline without
  saying whose. Of 30,000 places 69.65% name the town that answers, with either.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `kommuner/Basisdata_0000_Norge_25833_Kommuner_FGDB.zip` | 2026-12-25 | 9,459,460 | `7d6a1da6acee1b1983bfdef78375cba21a95296524eeac52b8e8967dd0eaba42` | no |
<!-- lock:end -->
