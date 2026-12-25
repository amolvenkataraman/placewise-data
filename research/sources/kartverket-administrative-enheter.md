# kartverket-administrative-enheter: Administrative enheter 2024, Kartverket

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Kartverket, the Norwegian Mapping Authority. The borders of the 357 kommuner on 1 January 2024.

## Where it comes from

- Kartverket's catalogue: https://kartkatalog.geonorge.no (not opened: the network here refuses it)
- The file read is a copy on GitHub, robhop/fylker-og-kommuner at commit
  `ae8782500090144c2b74d6bb2a89365a7ff2236d` (2025-04-08), `Kommuner-L.geojson`, made from Kartverket's
  `Basisdata_0000_Norge_25833_Kommuner_FGDB`.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). Kartverket's terms,
https://www.kartverket.no/api-og-data/vilkar-for-bruk (read 2026-12-25), which ask for "© Kartverket" and a link to its site:

> Kartverkets gratisprodukt er lisensierte etter Creative Commons Navngivelse 4.0 international (CC BY 4.0).

The copy's README (read at that commit):

> Basert på Kartverkets data under CC BY 4.0
>
> Klippet etter kystlinje

The registry's credit names Kartverket and says that the borders were clipped to the coast and simplified.

## Upstream

Kartverket. That the copy is its data was checked: 357 kommuner and 15 fylker, the numbers of 1 January 2024; and at 99.99% of
37,224 places it names the same kommune as COD-AB's file.

## Coverage

Mainland Norway and its islands, clipped to the coast. Svalbard and Jan Mayen are not in it.

## Quirks and how packbuild uses it

- `nor-municipal` shows as towns only the kommuner that are one town; `nor-states` joins all into the 15 fylker.
- On the water the packs have no unit: 6.3% of the places tested, mostly quays, are outside the clipped borders and within
  those of COD-AB. The engine takes the nearest unit within 1 km.
- Kommuner with a Sámi or Kven name have all names in one field; packbuild shows the Norwegian one and keeps the rest.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `kommuner/Kommuner-L.geojson` | 2026-12-25 | 10,356,332 | `cbaa800120130c881c607f8834852b4b9abbea75d767bed795a5781b21cf736f` | yes |
<!-- lock:end -->
