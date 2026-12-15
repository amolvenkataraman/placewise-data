---
id: CC-BY-4.0
family: attribution
verdict: accepted
---

# CC-BY-4.0

Creative Commons Attribution 4.0 International Public License.

## Text

https://creativecommons.org/licenses/by/4.0/legalcode (retrieved 2026-12-15). The quotes below
come from the plain-text form, https://creativecommons.org/licenses/by/4.0/legalcode.txt
(retrieved 2026-12-15).

## Conditions

The grant covers sharing and adapting for any purpose, commercial use included:

> 1. Subject to the terms and conditions of this Public License, the Licensor hereby grants You a
> worldwide, royalty-free, non-sublicensable, non-exclusive, irrevocable license to exercise the
> Licensed Rights in the Licensed Material to:
>
> a. reproduce and Share the Licensed Material, in whole or in part; and
>
> b. produce, reproduce, and Share Adapted Material.

Section 2(a)(1)

The conditions are all in section 3(a), Attribution:

> 1. If You Share the Licensed Material (including in modified form), You must:
>
> a. retain the following if it is supplied by the Licensor with the Licensed Material:
>
> i. identification of the creator(s) of the Licensed Material and any others designated to
> receive attribution, in any reasonable manner requested by the Licensor (including by pseudonym
> if designated);
>
> ii. a copyright notice;
>
> iii. a notice that refers to this Public License;
>
> iv. a notice that refers to the disclaimer of warranties;
>
> v. a URI or hyperlink to the Licensed Material to the extent reasonably practicable;
>
> b. indicate if You modified the Licensed Material and retain an indication of any previous
> modifications; and
>
> c. indicate the Licensed Material is licensed under this Public License, and include the text
> of, or the URI or hyperlink to, this Public License.
>
> 2. You may satisfy the conditions in Section 3(a)(1) in any reasonable manner based on the
> medium, means, and context in which You Share the Licensed Material. For example, it may be
> reasonable to satisfy the conditions by providing a URI or hyperlink to a resource that includes
> the required information.
>
> 3. If requested by the Licensor, You must remove any of the information required by Section
> 3(a)(1)(A) to the extent reasonably practicable.
>
> 4. If You Share Adapted Material You produce, the Adapter's License You apply must not prevent
> recipients of the Adapted Material from complying with this Public License.

Section 3(a)

For databases, section 4 applies the same condition when a substantial portion is shared:

> c. You must comply with the conditions in Section 3(a) if You Share all or a substantial portion
> of the contents of the database.

Section 4(c)

All quotes: https://creativecommons.org/licenses/by/4.0/legalcode (retrieved 2026-12-15)

## Attribution-only?

Yes. The only conditions are attribution and notices: credit the creator, keep any copyright and
disclaimer notices, link the licence and the material, and say whether the material was modified.
There is also the no-downstream-restriction rule below, which protects the attribution regime
rather than adding a use restriction.

## Share-alike?

No. Section 3(a)(4) only requires that the licence placewise puts on an adaptation does not stop
recipients from complying with CC BY. Any licence that keeps the attribution satisfies this.

## Other conditions

> b. No downstream restrictions. You may not offer or impose any additional or different terms or
> conditions on, or apply any Effective Technological Measures to, the Licensed Material if doing
> so restricts exercise of the Licensed Rights by any recipient of the Licensed Material.

Section 2(a)(5)(B)

> 6. No endorsement. Nothing in this Public License constitutes or may be construed as permission
> to assert or imply that You are, or that Your use of the Licensed Material is, connected with, or
> sponsored, endorsed, or granted official status by, the Licensor or others designated to receive
> attribution as provided in Section 3(a)(1)(A)(i).

Section 2(a)(6)

https://creativecommons.org/licenses/by/4.0/legalcode (retrieved 2026-12-15)

What these mean for placewise:

- A pack must not be shipped encrypted or under terms that forbid redistribution of the CC BY
  material in it. Plain GeoPackage or Parquet files with an open licence meet this.
- Credit lines are factual and must not suggest that GeoNames, the JRC, the EEA and others endorse
  placewise. Non-endorsement is allowed in the `attribution` family.
- Patent and trademark rights are not licensed (section 2(b)(2)). Moral rights are waived only as
  far as needed to use the material (section 2(b)(1)).

## Required notice

Each CC BY source in a pack needs, in that pack's ATTRIBUTION.md:

1. the credit line exactly as the licensor asks for it (the registry's `credit`, which should copy
   the publisher's requested citation, including any copyright notice such as GHSL's
   "© European Union, 1995-2026");
2. a link to the source (the registry's `url`, or the DOI where the publisher gives one);
3. the licence name and URL;
4. a statement that the data was modified, because every pack filters, reprojects, simplifies or
   joins its inputs;
5. a reference to the disclaimer of warranties. The licence's own disclaimer is in its legal code,
   and placewise's DISCLAIMER.md sits beside ATTRIBUTION.md.

The exact text for each source:

```
<source credit line from the registry>
Source: <source url or DOI>
Licence: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/
Changes: placewise selected, reprojected, simplified and combined this data with other sources. The original is available at the source link above. Provided without warranty; see the licence's disclaimer and DISCLAIMER.md.
```

For placewise's own curated datasets, placewise is the licensor, so these conditions bind
downstream users and not placewise. The same block applies, with the source link pointing at
placewise-data's `datasets/` and the "Changes" line omitted when the data is shipped as it is.

**Status (2026-12-15).** `attribution.render_markdown` prints, for each source, its credit line,
the licence's name linked to its URL, and the website; its Licences section prints the "Changes"
statement (placewise selected, reprojected, simplified and combined the data; provided without
warranty, see DISCLAIMER.md) once for every CC BY 4.0 source, which meets 3(a)(1)(B) and (C).
Credits keep the publishers' copyright notices (GHSL's "© European Union, 1995-2026", ABS's
"© Commonwealth of Australia", GDW's statement) and GeoNames' credit carries the postal readme's
Royal Mail line. placewise's tests check that every CC BY 4.0 credit names the licence and that
these source-specific notices are present.

## Derived statistics (coverage reports)

`ghsl-pop` reaches no pack: placewise-data's `coverage/computed/<version>.json` publishes per-country
shares computed with it as a weight, and per-country population and land totals summed from it.
Totals summed from the grid reproduce, at country level, a small part of its contents, so the
reports are treated as Adapted Material and carry the same notice: each report's `inputs` and its
Markdown summary give the credit line, the DOI, the licence and its URL, and the change ("summed
into blocks; only per-country totals and shares published"). The repository's own CC BY 4.0
licence for its datasets passes the notice on (section 3(a)(4)).

## Compatibility

- **Attribution-only packs:** compatible. CC BY material can be combined with public-domain and
  other attribution-family data. The pack carries every source's notice.
- **`-sa` packs:** compatible. CC BY data can go into an ODbL or CC BY-SA derivative, since
  neither licence prevents recipients from seeing the CC BY attribution (section 3(a)(4)). The
  attribution must still travel with the `-sa` pack.

## Verdict and reasoning

Family `attribution`, verdict **accepted**. The only conditions are attribution, notices, a
statement of modifications and non-endorsement, which is what the `attribution` family covers.
The no-downstream-restrictions rule does not limit how placewise ships open packs.

## Sources using it

| Source id | Note |
|---|---|
| `geonames` | cities, alternate names; credit lacks a licence link |
| `ghsl` | GHS-SMOD; credit carries the EU copyright notice and DOI |
| `ghsl-pop` | GHS-POP; not in any pack: weights the coverage reports (below) |
| `hydrolakes` | publisher's requested paper citation |
| `gdw` | Global Dam Watch; publisher's requested citation |
| `eea-natda` | EEA nationally designated areas; DOI |
| `placewise-names` | placewise curated datasets (placewise is the licensor) |
| `placewise-regions` | placewise curated datasets (placewise is the licensor) |
| `placewise-timezones` | placewise curated datasets (placewise is the licensor) |
| `mlit-ksj-n03` | MLIT National Land Numerical Information N03 (Japan); page states "オープンデータ（CC_BY_4.0）" |
| `abs-asgs` | ABS ASGS Edition 3 boundaries (Australia) |
| `geoboundaries` | geoBoundaries gbOpen, ADM2 of the countries whose stated licence is CC BY 4.0 |
| `marineregions-eez` | Marine Regions maritime boundaries (CC BY since Maritime Boundaries v11, 2019) |
