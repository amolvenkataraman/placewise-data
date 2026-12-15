---
id: LicenseRef-StatCan-Open-Licence
family: attribution
verdict: accepted
---

# LicenseRef-StatCan-Open-Licence

Statistics Canada Open Licence. Statistics Canada's own licence for its data products, separate
from the Open Government Licence - Canada. It covers census boundary files and census tables.
SPDX has no identifier for it.

## Text

https://www.statcan.gc.ca/en/terms-conditions/open-licence (retrieved 2026-12-15; the page says
"Date modified: 2025-07-10").

## Conditions

The grant:

> Subject to this licence, Statistics Canada grants you a worldwide, royalty-free, non-exclusive
> licence to:
>
> use, reproduce, publish, freely distribute, or sell the Information;
>
> use, reproduce, publish, freely distribute, or sell Value-added Products; and,
>
> sublicence any or all such rights, under terms consistent with this licence.

The conditions attached to the grant:

> In doing any of the above, you shall:
>
> reproduce the Information accurately;
>
> not use the Information in a way that suggests that Statistics Canada endorses you or your use
> of the Information;
>
> not misrepresent the Information or its source;
>
> use the Information in a manner that does not breach or infringe any applicable laws;
>
> not merge or link the Information with any other databases for the purpose of attempting to
> identify an individual person, business or organization;
>
> not present the Information in such a manner that gives the appearance that you may have
> received, or had access to, information held by Statistics Canada about any identifiable
> individual person, business or organization; and
>
> not disassemble, decompile or in any way attempt to reverse engineer any software provided as
> part of the Information.

The notices:

> Acknowledgment of Source
>
> (a) You shall include and maintain the following notice on all licensed rights of the
> Information:
>
> Source: Statistics Canada, name of product, reference date. Reproduced and distributed on an "as
> is" basis with the permission of Statistics Canada.
>
> (b) Where any Information is contained within a Value-added Product, you shall include on such
> Value-added Product the following notice:
>
> Adapted from Statistics Canada, name of product, reference date. This does not constitute an
> endorsement by Statistics Canada of this product.

The definition that decides which notice applies:

> "Value-added Products" means any products you have produced by adapting or incorporating the
> Information, in whole or in part, in accordance with this licence.

All quotes: https://www.statcan.gc.ca/en/terms-conditions/open-licence (retrieved 2026-12-15)

## Attribution-only?

Close to it, but not purely. The core conditions are the mandated notice and non-endorsement. The
list also contains integrity and privacy conditions:

- "reproduce the Information accurately" and "not misrepresent the Information or its source".
  These protect the integrity of the attribution. Earlier versions of the UK Open Government
  Licence (1.0 and 2.0) had conditions of the same kind and are generally treated as attribution
  licences (not re-checked here). They do not stop adaptation, which the licence expressly allows through Value-added Products. Read
  together, they forbid passing off altered figures as Statistics Canada's. placewise meets this
  by using the "Adapted from" notice on everything it changes.
- "use ... in a manner that does not breach ... any applicable laws". This restates the law and
  adds no obligation of its own.
- No re-identification, and no presenting data as if it came from confidential records. These
  privacy conditions only bite on a use placewise never makes: boundaries and aggregate population
  counts contain no records about individuals.
- No reverse engineering of software. placewise takes no Statistics Canada software.

None of these limits who may use the data or for what purpose in a way that affects a geocoder.
Commercial use, redistribution, sale and sublicensing are all granted. They are treated as
non-misrepresentation conditions within the `attribution` family. A stricter reading would call
the re-identification clause a field-of-use limit, which would make the family `restricted`. This
analysis does not take that reading, because the clause forbids only an unlawful-in-spirit
purpose that no placewise use can reach. A reviewer should confirm this call.

## Share-alike?

No. Value-added Products belong to their maker ("Intellectual property rights ... in Value-added
Products, shall vest in you"). Sublicensing must be "under terms consistent with this licence",
which means passing on the conditions above, not using the same licence for the whole product.

## Other conditions

> Advertising and Publicity
>
> You shall not include on any reproduction of the Information or any material relating to your
> Value-added Product, or elsewhere:
>
> (a) the name, crest, logos or other insignia or domain names of Statistics Canada or the
> official symbols of the Government of Canada, including the Canada wordmark, the Coat of Arms of
> Canada, and the flag symbol, without written authorization from the Treasury Board Secretariat.
> [...]
>
> (b) any annotation that may be interpreted as an endorsement by the Statistics Canada of the
> Value-added Product or that would imply that you have an exclusive distribution arrangement for
> any or all of the Information or that you have access to any confidential information or
> information not available to others.

> Statistics Canada may modify this licence at any time, and such modifications shall be
> effective immediately upon posting of the modified licence on the Statistics Canada website.
> Your use of the Information will be governed by the terms of the licence in force as of the date
> and time you accessed the Information.

> This licence is effective as of the date and time you access the Information and shall
> terminate automatically if you breach any of the terms of this licence.

https://www.statcan.gc.ca/en/terms-conditions/open-licence (retrieved 2026-12-15)

Notes:

- **(a) and the notice conflict on their face.** Clause (a) forbids "the name ... of Statistics
  Canada" without Treasury Board authorisation, but the required notice must name Statistics
  Canada. The sensible reading, and the usual one, is that (a) is about identity marks used as
  branding (logos, wordmark, crest, and the name used as a brand), and that the mandated notice is
  "contained" in the licence and therefore allowed. Packs use the name only inside the notice and
  credit lines, never as branding. A pack's README or app store listing must not say "Statistics
  Canada data" as a selling point or display StatCan's logo.
- **(b)** is non-endorsement. It also means placewise must not imply exclusive or privileged
  access.
- **Changes at any time.** Terms are fixed at the time of access, so each source record's
  retrieval date matters.
- **Canada Post notice.** The FSA boundary file (`statcan-fsa-2021`) carries an extra notice from
  its reference guide, which the registry's credit repeats: "This data includes information copied
  with permission from Canada Post Corporation. Postal code is an official mark of Canada Post."
  This comes from the product documentation, not the licence, and must also be carried.

## Required notice

Every placewise pack that contains Statistics Canada data adapts it (reprojected, simplified,
joined to other sources, attributes renamed), so notice (b) for Value-added Products applies, not
notice (a). The mandated wording is:

```
Adapted from Statistics Canada, <name of product>, <reference date>. This does not constitute an endorsement by Statistics Canada of this product.
```

A pack's ATTRIBUTION.md carries, for each source, the registry credit (which follows this form)
and the licence link:

```
Adapted from Statistics Canada, 2021 Census Boundary Files (cartographic), reference date January 1, 2021. This does not constitute an endorsement by Statistics Canada of this product.
Licence: Statistics Canada Open Licence, https://www.statcan.gc.ca/en/terms-conditions/open-licence

Adapted from Statistics Canada, Census of Population 2021, Population and dwelling counts (tables 98-10-0002-01, 98-10-0005-01 and 98-10-0019-01), reference date May 11, 2021. This does not constitute an endorsement by Statistics Canada of this product. This data includes information copied with permission from Canada Post Corporation. Postal code is an official mark of Canada Post Corporation.
Licence: Statistics Canada Open Licence, https://www.statcan.gc.ca/en/terms-conditions/open-licence

Adapted from Statistics Canada, 2021 Census Forward Sortation Area Boundary File, reference date January 1, 2021. This does not constitute an endorsement by Statistics Canada of this product. This data includes information copied with permission from Canada Post Corporation. Postal code is an official mark of Canada Post.
Licence: Statistics Canada Open Licence, https://www.statcan.gc.ca/en/terms-conditions/open-licence
```

If a pack ever shipped a StatCan file unchanged (same geometry and attributes), that file would
need notice (a) instead: "Source: Statistics Canada, <name of product>, <reference date>.
Reproduced and distributed on an "as is" basis with the permission of Statistics Canada."

The licence says the notice goes "on such Value-added Product". ATTRIBUTION.md is shipped inside
every pack, which meets this. Apps that display the data should show the same line or link to
ATTRIBUTION.md. The licence does not require a link to itself; `attribution.render_markdown`
prints one for every source.

The registry credit lines match the mandated form for all three sources (placewise's tests check
the form), and the two that carry Canada Post data (the FSA boundary file and table
98-10-0019-01) add Canada Post's notice, as the products themselves do.

## Compatibility

- **Attribution-only packs:** compatible. The pack's licence for placewise's own contribution
  must not contradict the conditions (no endorsement, no misrepresentation). A CC BY or similar
  licence for the pack, plus the notice, is consistent with this.
- **`-sa` packs:** compatible. Value-added Products can be licensed as their maker chooses, so
  StatCan-derived data can sit in an ODbL or CC BY-SA derivative with the notice. Sublicensing
  must be "under terms consistent with this licence". A share-alike licence that keeps the notice
  is consistent.

## Verdict and reasoning

Family `attribution`, verdict **accepted**. Use, redistribution, sale, adaptation and
sublicensing are all granted. The conditions are a mandated notice, non-endorsement,
non-misrepresentation, and privacy and reverse-engineering prohibitions that no placewise use
touches. The family call is a judgement: the licence has more listed conditions than CC BY or
OGL-Canada, and a strict reading of the README's `restricted` ("any other condition") could
catch the re-identification clause. This analysis treats that clause as a privacy safeguard
equivalent to OGL-Canada's personal-information exemption, not as a field-of-use limit.

## Sources using it

| Source id | Note |
|---|---|
| `statcan-boundaries-2021` | 2021 Census cartographic boundary files (provinces, CD, CSD, CMA) |
| `statcan-population-2021` | 2021 Census population and dwelling counts tables |
| `statcan-fsa-2021` | 2021 Census FSA boundary file; also needs Canada Post's notice |
