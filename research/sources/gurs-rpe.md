---
updates: unknown
---

# gurs-rpe: Register prostorskih enot, GURS

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: GURS, the Surveying and Mapping Authority of Slovenia. The register of spatial units: 212 občine, with 6,035
settlements and smaller units.

## Where it comes from

- GURS's portal: https://www.e-prostor.gov.si
- GURS's own service, layer `SI.GURS.RPE:OBCINE`: https://ipi.eprostor.gov.si/wfs-si-gurs-rpe/wfs
- The file read is a copy on GitHub, stefanb/gurs-rpe at commit `8e3f906d072182e7e87222d912f3511b45262d63`
  (2026-12-20), `data/OBCINE.geojson`. The project takes GURS's shapefiles every week and converts them.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). GURS's own general terms,
https://www.e-prostor.gov.si/fileadmin/struktura/Preberi_me.docx (read 2026-12-25):

> Podatki Geodetske uprave Republike Slovenije (GURS) imajo status informacij javnega značaja in so na voljo pod pogoji
> mednarodne licence Creative Commons 4.0. (priznanje avtorstva).

At every publication the source must be named as "Geodetska uprava Republike Slovenije, vrsta podatka in čas, na katerega se
podatki nanašajo oziroma datum stanja zbirke podatkov" (the authority, the kind of data, and its date). The registry's credit
does so.

## Upstream

The copy is GURS's data: compared on 2026-12-25 with the answer of GURS's own service, all 212 občine have the same borders.
GURS keeps the register. 212 občine with the numbers 1 to 213 (145 is not used), the ISO 3166-2 codes of Slovenia.

## Coverage

All of Slovenia.

## Quirks and how packbuild uses it

- `svn-municipal` shows the občine as towns; `svn-states` has the same as admin 1.
- Settlements (naselja) are not used as towns: people write the občina's or the post town's name, and the settlement would be
  right for only 62.0% of the places, against 94.8%.
- The občina's sea is not in its outline.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `obcine/OBCINE.geojson` | 2026-12-25 | 14,034,960 | `0c71e5e5a0c922d3e1f3c98fc2f8d4f5b6fc1218718fe11d12104ab0e6193b0e` | no |
<!-- lock:end -->
