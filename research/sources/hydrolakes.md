---
updates: irregular
---

# hydrolakes: HydroLAKES v1.0

## What it is

HydroLAKES, a global database of lake and reservoir shoreline polygons (every lake of at least
10 ha, about 1.4 million), developed by Bernhard Lehner and Mathis Messager at McGill University
and distributed by HydroSHEDS. placewise uses version 1.0 (Technical Documentation Version 1.0,
December 2016). Citation: Messager, M.L., Lehner, B., Grill, G., Nedeva, I., Schmitt, O. (2016):
Estimating the volume and age of water stored in global lakes using a geo-statistical approach.
Nature Communications 7: 13603. doi:10.1038/ncomms13603.

## Where it comes from

- Landing page: https://www.hydrosheds.org/products/hydrolakes
- Technical documentation: https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf
- Download packbuild uses: `polygons`: https://data.hydrosheds.org/file/hydrolakes/HydroLAKES_polys_v10_shp.zip
  (820,295,132 bytes on 2026-12-15; packbuild reads only its start by HTTP range requests).

## Terms

Registry licence id: `CC-BY-4.0`. Registry credit line: "HydroLAKES: Messager, M.L., Lehner, B.,
Grill, G., Nedeva, I., Schmitt, O. (2016): [...] Nature Communications 7: 13603.
doi:10.1038/ncomms13603. Data at www.hydrosheds.org, CC BY 4.0". The terms support the id; the
redistribution request below is an extra, non-binding ask.

> The HydroLAKES database is licensed under a Creative Commons Attribution (CC-BY) 4.0
> International License. By downloading and using the data the user agrees to the terms and
> conditions of this license.

https://www.hydrosheds.org/products/hydrolakes (retrieved 2026-12-15)

> 4.1 License agreement
> The HydroLAKES database (version 1.a) is licensed under a Creative Commons Attribution 4.0
> International License. To view a copy of this license, please visit
> http://creativecommons.org/licenses/by/4.0/. By downloading and using the data the user agrees
> to the terms and conditions of this license. Notwithstanding this free license, we ask users to
> refrain from redistributing the data in whole in its original format on other websites without
> the explicit written permission from the authors. HydroLAKES is publicly available for download
> at http://www.hydrosheds.org. The copyright © of HydroLAKES is held by the authors, 2016, all
> rights reserved.

HydroLAKES Technical Documentation v1.0, section 4.1,
https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf (retrieved 2026-12-15)

> 4.4 Acknowledgement and citation
> We kindly ask users to cite HydroLAKES in any published material produced using the data. If
> possible, online links to the hosting website (http://www.hydrosheds.org) should be provided.
> [...]
> Citations and acknowledgements of the HydroLAKES data should be made as follows:
> Messager, M.L., Lehner, B., Grill, G., Nedeva, I., Schmitt, O. (2016): Estimating the volume and
> age of water stored in global lakes using a geo-statistical approach. Nature Communications:
> 13603. doi: 10.1038/ncomms13603. Data is available at www.hydrosheds.org.

HydroLAKES Technical Documentation v1.0, section 4.4 (retrieved 2026-12-15). Section 4.4 also
"kindly request[s]" co-authorship offers where HydroLAKES is crucial to research; not relevant to
placewise.

Reading of the terms:

- The licence is CC BY 4.0. The "refrain from redistributing the data in whole in its original
  format on other websites" sentence opens with "we ask" and follows "Notwithstanding this free
  license": a request, not a licence condition (CC BY 4.0 section 2(a)(1) grants sharing, and
  section 2(a)(5)(B) bars a licensor from imposing extra restrictions on recipients). placewise
  honours it anyway: the pack carries a filtered, simplified derivative in its own format (lakes of
  10 km² or more, about 1.2% of the lakes, outlines simplified to 30 m), and the raw zip is never
  published.
- "all rights reserved" sits oddly beside a CC BY grant; it reads as the copyright statement, with
  the CC BY licence as the grant.
- The licence clause names "version 1.a" while the documentation, file names and landing page say
  1.0; this looks like a typo, not a separate version.
- HydroLAKES differs from the HydroSHEDS v1 core products and HydroRIVERS, which are under a
  separate licence agreement with redistribution restrictions:

> The core products of HydroSHEDS v1 are freely available for scientific, educational and
> commercial use. The data are distributed under a specific license agreement that is included in
> the HydroSHEDS Technical Documentation. For all regulations regarding license grants, copyright,
> redistribution restrictions, required attributions, disclaimer of warranty, indemnification,
> liability, and waiver of damages, please refer to the license agreement.

https://www.hydrosheds.org/products/hydrosheds (retrieved 2026-12-15); the HydroRIVERS page says
it uses "the same license agreement as the HydroSHEDS core products". That is why `hydrorivers` is in
placewise's `DENIED_SOURCES` while `hydrolakes` is accepted.

- The site's Terms of Use (https://www.hydrosheds.org/terms-of-use, "Last updated May 2026",
  retrieved 2026-12-15) defer to each product's licence: "All data products come with specific
  license terms, specified on the product pages and technical documentation."

The registry credit line follows section 4.4's citation and adds the licence; it is complete.

## Coverage

Global, all lakes and reservoirs of at least 10 ha (1.43 million polygons), with pour points
co-registered to HydroSHEDS. Vintage: 2016 (sources from the 2000s and early 2010s). The Global Dam
Watch site says GDW reservoirs are integrated into "HydroLAKES (version 1.1)"; only v1.0 is
offered on the HydroLAKES page, and placewise uses v1.0.

## Quirks and how packbuild uses it

From the registry (`sources/water.json`):

- Feeds `world-water/lakes`: lakes of 10 km² or more, outlines simplified to 30 m.
- The build reads only the start of the 820 MB archive by HTTP range requests (records run largest
  first), about 220 MB in all (`packbuild/sources/water/ranged_zip.py`). The lockfile therefore
  pins what packbuild read, which may not be a hash of the whole archive.
- Names are joined from Natural Earth and Wikidata (`packbuild.sources.water.names`).
- HydroLAKES' `Country` field is the country of the outflow (Lake Ontario: United States), so it is
  not used; a lake's country comes from the world pack's polygons and the worldview.

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `polygons/HydroLAKES_polys_v10_shp.zip` | 2026-12-15 | 820,295,132 | `9ef63498569dd7ccd0b8d8852da026e009a75f42d293f00e483f3b9fcfe8e1f9` | yes |
<!-- lock:end -->
