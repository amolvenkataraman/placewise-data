---
updates: irregular
---

# padus: Protected Areas Database of the United States (PAD-US) 4.1

## What it is

Publisher: U.S. Geological Survey (USGS), Gap Analysis Project (GAP). Dataset: Protected Areas
Database of the United States (PAD-US), edition 4.1, a USGS data release published 2025-03-31
(DOI https://doi.org/10.5066/P96WBCHS). PAD-US is the national inventory of public land and
voluntarily provided private protected areas, compiled from federal, state, local and
non-governmental data providers.

## Where it comes from

Landing page: https://www.sciencebase.gov/catalog/item/652d4fc5d34e44db0e2ee45e (ScienceBase
item "PAD-US 4.1 Full Inventory Database"). The release itself is a File Geodatabase
(`PADUS4_1Geodatabase.zip`) with FGDC metadata (`PADUS41_MetadataXML_FGDC.xml`).

Download URLs packbuild uses (USGS's own ArcGIS feature services of the same edition):

| Key | URL |
|---|---|
| fee | https://services.arcgis.com/v01gqwM5QqNysAAi/arcgis/rest/services/Fee_Managers_PADUS/FeatureServer/0 |
| proclamation | https://services.arcgis.com/v01gqwM5QqNysAAi/arcgis/rest/services/Proclamation_and_Other_Planning_Boundaries_PADUS/FeatureServer/0 |

The layers are named `PADUS4_1FeeManagers` and `PADUS4_1Proclamation`, and both give as their
copyright text the USGS citation of PAD-US 4.1 (service JSON, retrieved 2026-12-15).

## Terms

Registry licence id: `LicenseRef-public-domain`. Registry credit: "U.S. Geological Survey (USGS)
Gap Analysis Project (GAP), 2024, Protected Areas Database of the United States (PAD-US) 4.1:
U.S. Geological Survey data release, https://doi.org/10.5066/P96WBCHS".

The live ScienceBase page refused WebFetch (HTTP 403) on 2026-12-15; the same record was read
from ScienceBase's JSON form
(https://www.sciencebase.gov/catalog/item/652d4fc5d34e44db0e2ee45e?format=json) and its FGDC
metadata file.

ScienceBase "rights" field:

> Public Domain. Unless otherwise stated, all data, metadata and related materials are considered to satisfy the quality standards relative to the purpose for which the data were collected. Although these data and associated metadata have been reviewed for accuracy and completeness and approved for release by the U.S. Geological Survey (USGS), no warranty expressed or implied is made regarding the display or utility of the data for other purposes, nor on all computer systems, nor shall the act of distribution constitute any such warranty.

https://www.sciencebase.gov/catalog/item/652d4fc5d34e44db0e2ee45e?format=json (retrieved
2026-12-15).

FGDC metadata, access and use constraints:

> These data are in the public domain.

> The Digital Object Identifier https://doi.org/10.5066/P96WBCHS for PAD-US provides the persistent reference that should be used to obtain the data for use.
>
> The U.S. Geological Survey and all contributing data partners shall not be held liable for improper or incorrect use of the data described and (or) contained herein. [...] Furthermore, the database is released on condition that neither the USGS nor the U.S. Government shall be held liable for any damages resulting from its authorized or unauthorized use.
>
> Inappropriate uses include: Using PAD-US for applications or analyses associated with one agency or a particular unit (agencies are always the best and authoritative source of their land data and many publish updates more frequently than PAD-US). Using data to map small areas, typically requiring mapping resolution at scale finer than 1:24,000 [...] Representing boundaries as a legal representation for regulation or acquisition. [...]

(`accconst` and `useconst` of)
https://www.sciencebase.gov/catalog/file/get/652d4fc5d34e44db0e2ee45e?f=__disk__d8%2F5c%2F20%2Fd85c206a2f30b1d3cc3c85c4e0ac0cfd06370497
(PADUS41_MetadataXML_FGDC.xml, retrieved 2026-12-15).

The ArcGIS item of the Fee layer (a516f406610b42d8a755c25665324201) carries a no-warranty
disclaimer and points to the PAD-US Data Overview for "Terms of Use"; it adds no licence
condition.

Assessment: the licence id is supported: USGS releases the whole database, including the parts
contributed by states, local governments and NGOs, as "Public Domain". The credit is USGS's
requested citation, not a legal requirement. The "inappropriate uses" list is guidance, not a
licence term. One residual point: 17 U.S.C. 105 only covers federal works, so the public-domain
status of non-federal contributions rests on USGS's statement (and on providers having submitted
them for public release), not on the statute. The registry credit says "2024"; the ScienceBase
citation also says 2024, while the feature services' copyright text says 2025 and the
publication date is 2025-03-31. Either matches a USGS-supplied citation.

## Coverage

United States and territories. The build uses state parks, state and local conservation and
recreation areas, local parks (Fee layer) and national wildlife refuges (Proclamation layer).
English names as supplied by the managing agencies. Edition 4.1, data through 2025, published
2025-03-31.

## Quirks and how packbuild uses it

- PAD-US 4.1 ships as a File Geodatabase only, so the build reads USGS's own ArcGIS feature
  services of the same edition, in Web Mercator, generalised by the service to 10 m.
- Fee layer (`PADUS4_1FeeManagers`) for state parks, state and local conservation and recreation
  areas and local parks; Proclamation layer for national wildlife refuges.
- USGS: not for regulatory use, not finer than 1:24,000.
- PAD-US has no persistent unit ids; the build derives
  `pad-us:<state>:<designation type>:<name>:<geohash>` ids (docs/parks.md).
- Feeds `usa-parks/parks_state`, `usa-parks/parks_regional` and `usa-parks-local/parks_local`.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `fee/padus41_fee` | 2026-12-15 | 203,829,893 | `235a23018bb7818278b79aa2a27f83ab2acaf4814550bc6bcda00cdda40f158a` | yes |
| `proclamation/padus41_proclamation_nwr` | 2026-12-15 | 46,717,799 | `22c9e9c27f3f5ed1695cb2f59d1cca0cf9e4f027128a2ef46483d2c22cae7ad4` | yes |
<!-- lock:end -->
