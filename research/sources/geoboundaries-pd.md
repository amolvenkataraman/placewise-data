# geoboundaries-pd: geoBoundaries gbOpen, boundaries stated to be in the public domain

## What it is

geoBoundaries gbOpen ADM2 files (build of 2 November 2026) whose `boundaryLicense` is "Public
Domain" **and** whose upstream makes that credible:

| Key | Country | Units | Upstream | Basis |
|---|---|---|---|---|
| `pri_adm2` | Puerto Rico | 78 municipios | US Census Bureau, MAF/TIGER (2021) | 17 U.S.C. 105 |
| `gum_adm2` | Guam | 19 villages | US Census Bureau, MAF/TIGER (2021) | 17 U.S.C. 105 |
| `mnp_adm2` | Northern Mariana Islands | 4 municipalities | US Census Bureau, MAF/TIGER (2021) | 17 U.S.C. 105 |
| `ben_adm2` | Benin | 77 communes | Stanford EarthWorks `stanford-rq343zx0554` (Map Maker Ltd., 2007) | stated public domain by the repository |
| `lux_adm3` | Luxembourg | 102 communes | Administration du cadastre et de la topographie (2018) | stated public domain by geoBoundaries; the INSPIRE record says CC0 1.0 (second hand) |

Luxembourg (2026-12-25; the maintainer has not approved it) is read from geoBoundaries' GitHub repository at commit
`8ce2700661a28ee944350e2b329bbabb58d2ff83`. data.public.lu, where the land registry publishes, could not be opened.

## Where it comes from

`https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/<ISO>/ADM2/geoBoundaries-<ISO>-ADM2-all.zip`.

## Terms

Registry licence id: `LicenseRef-public-domain` (`licences/LicenseRef-public-domain.md`, accepted).
The US territories' files are US Census Bureau works, outside copyright under 17 U.S.C. 105
(geoBoundaries `licenseSource`: https://www.census.gov/about/policies/open-gov/open-data.html).
Benin's file is stated public domain by geoBoundaries from the Stanford EarthWorks record; the
weakest of the four, kept with this caveat (maintainer, 2026-12-20).

Not registered, with the reason: public-domain or CC0 claims whose upstream is Wikipedia, Wikimedia
Commons, Pixabay or geoBoundaries itself (El Salvador's ADM2 is traced from
`File:El_Salvador_municipalities.png`; also DZA, JOR, GEO, SUR, BLZ, ISR, PAK, UKR ...): the
dedication covers a drawing, not a verified boundary.

## Coverage

Measured by `python -m packbuild.admin2` (`coverage/computed/admin2-sources.md`). For the US
territories the shipped `usa/counties` layer (US Census) already answers; these files matter only
if the territories get packs of their own.

## Quirks and how packbuild uses it

- `lux-municipal` reads Luxembourg; no pack reads the others yet. Names are `shapeName` only. Seven of Luxembourg's are
  misspelt or outdated and are put right in its record.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `ben_adm2/geoBoundaries-BEN-ADM2-all.zip` | 2026-12-16 | 375,171 | `b53551916e1ba15284d5402d7c5ff76736df9ea24811695d9937094992839449` | yes |
| `gum_adm2/geoBoundaries-GUM-ADM2-all.zip` | 2026-12-16 | 105,396 | `843eceb3317c2c06710cced72eb233cb4af201ecc9348168f3e8d7b895804a94` | yes |
| `lux_adm3/geoBoundaries-LUX-ADM3.geojson` | 2026-12-25 | 8,504,488 | `3ecac056a45e1a43c597f94e7ba725da31e111b112ecfdb2530b409fc01e6362` | yes |
| `mnp_adm2/geoBoundaries-MNP-ADM2-all.zip` | 2026-12-16 | 91,782 | `ce6cf91f2d6f1fe72080c3781ec46dbbcc8e36dfa43517c535528a96ee09e2fc` | yes |
| `pri_adm2/geoBoundaries-PRI-ADM2-all.zip` | 2026-12-16 | 587,561 | `d4126ca73801397902e0ba9598ef37a2370c9c284f288f72185ccc692232b3d0` | yes |
<!-- lock:end -->
