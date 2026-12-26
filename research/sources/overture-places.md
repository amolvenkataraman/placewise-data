---
updates: monthly
---

# overture-places: Overture Maps Foundation, Places theme

Draft of 2026-12-25; the maintainer has not approved it.

## What it is

Publisher: Overture Maps Foundation. The Places theme is about 88 million points (businesses, schools,
hospitals, landmarks), each with an address text, from twelve providers. The guide says Meta gives "the large
majority of place records", then BrightQuery, Microsoft and Foursquare. Release 2026-12-16.0.

## Where it comes from

- Guide: https://docs.overturemaps.org/guides/places/
- Licences and attribution: https://docs.overturemaps.org/attribution/
- Files: https://overturemaps-us-west-2.s3.amazonaws.com/release/2026-12-16.0/theme=places/ (GeoParquet, 13 GB).
  packbuild reads them in place: a few columns of one country's rows. Each row's `sources` gives its
  dataset and licence.

docs.overturemaps.org could not be opened from the build machine. The quotes below are from the same two pages'
sources in Overture's own repository (read 2026-12-25):

- https://github.com/OvertureMaps/docs/blob/main/docs/guides/places/index.mdx
- https://github.com/OvertureMaps/docs/blob/main/docs/attribution.mdx
- https://github.com/OvertureMaps/docs/blob/main/docs/_generated_attribution.mdx

## Terms

Registry licence id: `CDLA-Permissive-2.0` ([analysis](../licences/CDLA-Permissive-2.0.md)), for the rows
placewise reads. The guide says of the theme:

> The theme is published under the CDLA Permissive 2.0 and Apache 2.0 licenses. It contains no
> OpenStreetMap data and carries none of the share-alike obligations of the Open Database License (ODbL).

The attribution page's Places section, by provider:

| Provider | Licence as stated | Read by placewise |
|---|---|---|
| Meta, Microsoft, PinMeTo, Krick, RenderSEO, DAC, BrightQuery, Birdeye, Uberall, OpenTravel Alliance | "Available under CDLA Permissive 2.0" | yes |
| Foursquare | "Copyright 2024 Foursquare Labs, Inc. All rights reserved. Available under Apache 2.0", with a NOTICE.txt | no: Apache 2.0 has no analysis |
| AllThePlaces | "Available under CC0 1.0" | no: its own licence list gives some of its spiders other terms |

CDLA-Permissive-2.0 has one condition, section 2.1: whoever shares the data "makes available the text of
this agreement with the shared Data". Section 3.1 puts no condition on "Results", which are "any outcome
obtained by computational analysis of Data". A drawn border is such a result and no row reaches a pack, so
the text is arguably not owed. Placewise takes the careful reading and carries it.

Overture asks for a citation only in publications ("you may choose to add"): `Overture Maps Foundation,
overturemaps.org`, with the date of access. The registry's credit line has that and the main providers.

## Upstream

The providers' own business listings. Overture merges no attributes between them: the record of one provider
is promoted whole, so a row's stated licence covers all of its address text. The guide says the theme
has no OpenStreetMap data; packbuild also refuses any row whose dataset or licence names it.

## Coverage

Worldwide and uneven. Which countries have enough points to draw from is on the page about drawn borders in placewise.

## Quirks and how packbuild uses it

- Only `packbuild.drawn` puts anything derived from it in a pack: `municipalities` and `postal_areas`, every row with
  `method` = `derived` and its measured `accuracy`. An official border comes first where there is one.
- The localities are also a measure: `packbuild.municipal_borders check` compares official borders with what places
  write. Those numbers do not ship.
- A dataset or licence that `packbuild/drawn/sources/licences.py` does not list is refused, so a new provider
  waits until somebody has read its terms.
- Releases are monthly, and Overture keeps only recent ones on its bucket. A drawn pack can be built
  again only from its kept extract.

## Archived inputs

None yet: `sources.lock.json` has no entry. A release refuses a pack whose inputs are not locked, so the
extracts the drawn packs were made from need entries first.
