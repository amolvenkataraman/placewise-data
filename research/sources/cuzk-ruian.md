---
updates: unknown
---

# cuzk-ruian: RÚIAN, state data as a shapefile, ČÚZK

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: ČÚZK, the Czech land survey and land registry. The register's areas for the whole state: 6,258 obce, 77 okresy,
14 kraje and smaller units, on 24 December 2026.

## Where it comes from

- Index: https://services.cuzk.cz/shp/stat/ ("Vybraná data RÚIAN poskytovaná pro stát ve formátu SHP")
- File (S-JTSK, EPSG:5514): https://services.cuzk.cz/shp/stat/epsg-5514/1.zip, straight from the publisher
- The service writes it again every day: the locked file can't be downloaded again, so it must be kept.

## Terms

Registry licence id: `CC-BY-4.0` ([analysis](../licences/CC-BY-4.0.md)). ČÚZK's terms,
https://cuzk.gov.cz/Predpisy/Podminky-poskytovani-prostor-dat-a-sitovych-sluzeb/Podminky-poskytovani-prostorovych-dat-CUZK.aspx
(read 2026-12-25), which name "data vedená v Registru územní identifikace, adres a nemovitostí (RÚIAN)":

> Český úřad zeměměřický a katastrální (dále jen „ČÚZK“) poskytuje prostorová data spadající do kategorie otevřený dat
> (včetně metadat) bezúplatně na základě licence Creative Commons CC-BY 4.0.

## Upstream

The land registry itself. 6,258 obce, as many as in COD-AB's file of 2022; at 99.8% of 39,988 places both name the same obec.

## Coverage

All of Czechia, the military areas included.

## Quirks and how packbuild uses it

- `cze-municipal` shows the obce as towns (`OBCE_P`); `cze-states` joins them into kraje by `VUSC_KOD`.
- The same file has the okresy (`OKRESY_P`); no pack reads them yet.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `stat/1.zip` | 2026-12-25 | 252,713,220 | `38386bc3d9a303c93c81cf1b341581ffea45c7bf479b45a1e33584d678ca2578` | no |
<!-- lock:end -->
