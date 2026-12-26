---
updates: annual
---

# dgt-caop: Carta Administrativa Oficial de Portugal 2025, Direção-Geral do Território

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Direção-Geral do Território (DGT), Portugal's mapping authority. The country's official administrative map, CAOP2025: the
308 municípios of 31 December 2025, approved on 28 January 2026 (Aviso n.º 3502/2026/2).

## Where it comes from

- DGT's page: https://www.dgterritorio.gov.pt/cartografia/cartografia-tematica/caop
- The files, straight from its services (GeoJSON, EPSG:3035), one each for the mainland, the central and eastern Azores, the
  western Azores and Madeira: layers `cont_municipios`, `raa_cen_ori_municipios`, `raa_oci_municipios` and `ram_municipios` of
  https://geo2.dgterritorio.gov.pt/geoserver. The registry has the four addresses.
- The services write the time into every answer, so the locked files can't be downloaded again and must be kept.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). The dataset's metadata,
read 2026-12-25 for the mainland (`198497815bf647ecaa990c34c42e932e`), the Azores (`d9ca5eef-9860-4f5b-99a8-10661208d727`)
and Madeira (`78aef3be-0232-43ad-9dd5-fcdce15da03f`) at https://snig.dgterritorio.gov.pt/rndg/srv/por/catalog.search, all three:

> Licença de utilização - CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/). Em qualquer utilização ou divulgação da
> informação, deve ser atribuída a respetiva autoria à Direção-Geral do Território (DGT), através da menção «Fonte:
> Direção-Geral do Território (DGT)», acompanhada da referência à licença CC BY 4.0 e da indicação de eventuais alterações
> efetuadas à informação.

The mainland's service says of itself: fees "No conditions apply", access constraints "None". The registry's credit has the words
asked for, the licence and what placewise changed.

## Upstream

DGT itself.

## Coverage

All of Portugal, the Azores and Madeira included, to the coast.

## Quirks and how packbuild uses it

- `prt-municipal` shows the municípios as towns; `prt-states` joins them into the 18 distritos and the two autonomous regions.
- Of 30,000 places 94.6% name the town that answers, against 63.1% with data 2026.12.1.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `municipios (the four answers, one after another)` | 2026-12-25 | 44,662,635 | `a9e3432a453c1ccda5d0f69f0dd74ddc3230ec6096c4bb412c3dda4415c2aee2` | no |
<!-- lock:end -->
