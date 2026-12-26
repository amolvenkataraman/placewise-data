---
updates: annual
---

# bkg-vg250: Verwaltungsgebiete 1:250 000 (VG250), BKG

## What it is

Publisher: Bundesamt für Kartographie und Geodäsie (BKG), Federal Agency for Cartography and
Geodesy, Germany. Verwaltungsgebiete 1:250 000, "Ebenen" edition (one layer per level), "Stand
01.01.": the administrative units as of 1 January 2026, data update of 29.07.2026. Levels: Staat,
Länder (16), Regierungsbezirke, Kreise (about 400, including kreisfreie Städte) and Gemeinden
(about 10,800), with the Amtlicher Regionalschlüssel (ARS) and Amtlicher Gemeindeschlüssel (AGS).

## Where it comes from

Product page: https://gdz.bkg.bund.de/index.php/default/verwaltungsgebiete-1-250-000-ebenen-stand-01-01-vg250-ebenen-01-01.html.
Download folder: https://daten.gdz.bkg.bund.de/produkte/vg/vg250_ebenen_0101/aktuell/. The registry
uses `vg250_01-01.utm32s.gpkg.ebenen.zip` (GeoPackage, UTM32s; 70,630,747 bytes, Last-Modified
2026-07-21). An `.md5` sits beside each file.

## Terms

Registry licence id: `DL-DE-BY-2.0`. The product page:

> Die Daten werden geldleistungsfrei gemäß der Datenlizenz Deutschland Namensnennung 2.0 zur
> Verfügung gestellt.

and the Quellenvermerk (source note):

> © BKG (Jahr des letzten Datenbezugs) dl-de/by-2-0

with "BKG" and "dl-de/by-2-0" to be linked in web display. The upstream sources are listed at
https://sgx.geodatenzentrum.de/web_public/gdz/datenquellen/datenquellen_vg_nuts.pdf (product page
retrieved 2026-12-15). The registry credit is the source note for 2026, the dataset's name and
edition, its URI (the product page; dl-de/by-2-0 clause (2) 3 asks for "einen Verweis auf den
Datensatz (URI)", added 2026-12-15), plus "Daten geändert" for the simplification (clause (3)):
"© BKG (2026) dl-de/by-2-0 (www.govdata.de/dl-de/by-2-0), Verwaltungsgebiete 1:250 000 (VG250),
Stand 01.01.2026, https://gdz.bkg.bund.de/index.php/default/verwaltungsgebiete-1-250-000-ebenen-stand-01-01-vg250-ebenen-01-01.html;
Daten geändert".

## Coverage

Germany, complete, at 1:250,000. The ARS joins to Destatis tables. Names are German.

## Quirks and how packbuild uses it

- `deu-municipal` shows the Gemeinden as towns, and `deu-states` joins them into Länder. Read on 2026-12-25: the
  zip's own `nutzungsbedingungen_vg250.pdf` (19.08.2025) gives the same licence and source note, and
  `datenquellen_vg_nuts.pdf` names only Destatis and Eurostat, for codes. The note allows OpenStreetMap to use
  the data; nothing says the data comes from it.
- Kreise are the admin 2, Gemeinden the admin 3. The `GF` attribute
  separates land areas (GF 4) from water areas such as the Bodensee and the coastal waters (GF 2):
  use GF 4 for land lookups.
- The `aktuell` folder is overwritten by each new edition. The lockfile pins the bytes.
- UTM zone 32N, ETRS89 (EPSG:25832), which the build unprojects.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `vg250/vg250_01-01.utm32s.gpkg.ebenen.zip` | 2026-12-15 | 70,630,747 | `6b096eb4862b4eafda9294e425fb5a6d0e7773eb5815a4d4edc78b639ec2728f` | yes |
<!-- lock:end -->
