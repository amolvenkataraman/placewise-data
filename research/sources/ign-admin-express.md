---
updates: annual
---

# ign-admin-express: ADMIN EXPRESS COG CARTO, IGN

## What it is

Publisher: Institut national de l'information géographique et forestière (IGN), France. ADMIN
EXPRESS is the administrative units of France. COG means the units of the Code officiel
géographique of 1 January of the edition year; CARTO is the generalised edition for maps. Edition
4.0, 2026-01-01, all of France including the overseas départements, in WGS84. Levels: régions,
départements (101), arrondissements, EPCI, communes (about 34,900), with INSEE codes.

## Where it comes from

Product pages: https://geoservices.ign.fr/adminexpress (now redirects to
https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_ADMIN-EXPRESS). Download service (Atom):
https://data.geopf.fr/telechargement/resource/ADMIN-EXPRESS-COG-CARTO. The resource
`ADMIN-EXPRESS-COG-CARTO_4-0__GPKG_WGS84G_FRA_2026-01-01` gives `editionDate` 2026-01-01, feed
updated 2026-07-01. The file is
https://data.geopf.fr/telechargement/download/ADMIN-EXPRESS-COG-CARTO/ADMIN-EXPRESS-COG-CARTO_4-0__GPKG_WGS84G_FRA_2026-01-01/ADMIN-EXPRESS-COG-CARTO_4-0__GPKG_WGS84G_FRA_2026-01-01.7z.

## Terms

Registry licence id: `etalab-2.0`. IGN's ISO 19139 metadata record for ADMIN EXPRESS states, as
the use constraint:

> Licence Ouverte / Open License (compatible ODC-BY, CC-BY 2.0)
> https://www.etalab.gouv.fr/wp-content/uploads/2018/11/open-licence.pdf

with access constraints "Pas de restriction d'accès public" and use limitation "Aucune contrainte".
https://data.geopf.fr/csw?service=CSW&version=2.0.2&request=GetRecordById&id=IGNF_ADMIN-EXPRESS&outputSchema=http://www.isotc211.org/2005/gmd&elementSetName=full
(retrieved 2026-12-15, read again 2026-12-25). The linked PDF is Etalab's Licence Ouverte; that URL is dated 2018, which
is version 2.0 (2017). The archive's own `LISEZ-MOI.pdf` (IGN, revised February 2022) says only
that "La plupart des produits sont gratuits et disponibles en licence ouverte". Its delivery
metadata (`LISEZ_MOI.txt`) has no licence text. Etalab 2.0 asks for the producer, the dataset and
the date of its last update, and suggests a link to the source (`licences/etalab-2.0.md`). The
registry credit, in the licence's example form since 2026-12-15: "IGN, ADMIN EXPRESS COG CARTO
4.0, édition 2026-01-01: original data downloaded from https://geoservices.ign.fr/adminexpress,
updated on 2026-01-01; transformed by placewise. Licence Ouverte / Open Licence 2.0 (Etalab)".

## Coverage

France, metropolitan and overseas (Guadeloupe, Martinique, Guyane, La Réunion, Mayotte), at the
generalised CARTO scale. Names are French.

## Quirks and how packbuild uses it

- Départements are the admin 2 (their codes include 2A and 2B for Corsica).
- `fra-municipal` shows the communes (34,877) as towns, and `fra-states` joins them into départements. Read again on
  2026-12-25: IGN's licence statement is unchanged, and its file has the locked SHA-256.
- A 7z archive holding a GeoPackage. packbuild already reads 7z for LGD.
- Overseas collectivités (Saint-Pierre-et-Miquelon, Saint-Barthélemy, Saint-Martin, French
  Polynesia, New Caledonia, Wallis and Futuna) are not in ADMIN EXPRESS.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `admin_express/ADMIN-EXPRESS-COG-CARTO_4-0__GPKG_WGS84G_FRA_2026-01-01.7z` | 2026-12-15 | 125,711,568 | `40269cb76a80c144a7b6ad247e122ccf911d10b039d07eb054ae93770b90de28` | yes |
<!-- lock:end -->
