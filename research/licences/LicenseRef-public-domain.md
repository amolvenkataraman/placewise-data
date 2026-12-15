---
id: LicenseRef-public-domain
family: public-domain
verdict: accepted
---

# LicenseRef-public-domain

An umbrella id, not a licence. placewise uses it for sources that carry no copyright conditions
at all, because either a statute puts them outside copyright or the publisher has dedicated them
to the public domain. SPDX has no identifier for "public domain", so placewise uses a
`LicenseRef-`. Since there is no single text, each source's own record (`sources/<source-id>.md`)
must name and quote its basis. This analysis states what qualifies.

## Text

There is no canonical text. The two accepted bases, with the texts behind the current sources:

1. **Statute: works of the US federal government.** 17 U.S.C. 105,
   https://www.law.cornell.edu/uscode/text/17/105 (retrieved 2026-12-15), with the definition in
   17 U.S.C. 101, https://www.law.cornell.edu/uscode/text/17/101 (retrieved 2026-12-15).
2. **Publisher's dedication.** A statement by the rights holder that the data is in the public
   domain, with no conditions attached:
   - Natural Earth: https://www.naturalearthdata.com/about/terms-of-use/ (retrieved 2026-12-15).
     The live page refused a scripted request (HTTP 406, mod_security). The quotes below come from
     the Wayback Machine copy
     https://web.archive.org/web/20261213153856/https://www.naturalearthdata.com/about/terms-of-use/
     (snapshot 2026-12-13).
   - OurAirports: https://ourairports.com/data/ (retrieved 2026-12-15).

3. **Other statutes and statements** (proposed with the names sources, placewise#14; for the
   maintainer to confirm): a non-US statute that makes a government's published works free to use
   without permission, together with the publisher's own statement that its use is unrestricted:
   - Republic of Korea Copyright Act, article 24-2 (free use of public works), with data.go.kr's
     "이용허락범위 제한 없음" (`molit-legal-dong`).
   - A publisher that states it claims no copyright and lets anyone distribute the data freely
     counts as a dedication (`japanpost-ken-all-rome`: 「著作権を主張しません。自由に配布していただいて結構です。」).

A formal dedication instrument such as CC0 or PDDL has its own id (`CC0-1.0`, `PDDL-1.0`) and
its own analysis. This umbrella is only for sources with no instrument.

## Conditions

None. The bases say so as follows.

US federal works:

> Copyright protection under this title is not available for any work of the United States
> Government, but the United States Government is not precluded from receiving and holding
> copyrights transferred to it by assignment, bequest, or otherwise.

17 U.S.C. 105(a), https://www.law.cornell.edu/uscode/text/17/105 (retrieved 2026-12-15)

> A "work of the United States Government" is a work prepared by an officer or employee of the
> United States Government as part of that person's official duties.

17 U.S.C. 101, https://www.law.cornell.edu/uscode/text/17/101 (retrieved 2026-12-15)

Natural Earth:

> All versions of Natural Earth raster + vector map data found on this website are in the public
> domain. You may use the maps in any manner, including modifying the content and design,
> electronic dissemination, and offset printing.

> No permission is needed to use Natural Earth. Crediting the authors is unnecessary.

https://www.naturalearthdata.com/about/terms-of-use/ (retrieved 2026-12-15, via the Wayback copy
named above)

OurAirports:

> All data is released to the Public Domain, and comes with no guarantee of accuracy or fitness
> for use.

> We'd love you to give us credit, like we give credit to our sources, but you're not required to.

https://ourairports.com/data/ (retrieved 2026-12-15)

## Attribution-only?

There are no conditions, not even attribution. Natural Earth and OurAirports both say outright
that credit is not required. Federal works carry no copyright under US law, so there is nothing
for a licence to condition.

## Share-alike?

No.

## Other conditions

There are none from the bases themselves. A source qualifies for this id only if all of the
following hold, and its source record must show each one:

- **A named basis.** The record quotes either the statute together with the fact that makes it
  apply (the publisher is a federal agency, and the data was produced by its staff in their
  official duties), or the publisher's own public-domain statement, with URL and retrieval date.
  "Free to download", "open data" or a missing licence are not a basis. A source with no
  statement at all gets family `none` and is refused.
- **No attached conditions.** The terms page adds no condition: no required credit, no
  non-commercial clause, no registration. A *requested* credit (Natural Earth's suggested text,
  OurAirports' "we'd love you to give us credit") is not a condition. A *required* credit moves the
  source to the `attribution` family and to a real licence id.
- **The statute covers this data.** 17 U.S.C. 105 covers only works made by federal officers or
  employees. It does not cover data made by contractors, grantees, states or other partners unless
  that data was itself released without conditions. This matters for aggregated products. PAD-US
  (USGS) compiles data from federal, state, local and non-governmental providers, so its record
  must quote the USGS data release's own use statement rather than rely on section 105 alone.
  Census Bureau, NPS and USFS boundary products are made by the agencies themselves.
- **Outside the United States.** Section 105 is a rule of US copyright law. The US government
  takes the view that it may hold copyright in its works in other countries. No federal publisher
  used here asserts such rights, and agency data pages generally describe their data as public
  domain without territorial limits. The residual risk is low and is accepted, but each source
  record should quote the agency's own public-domain or use statement where one exists.
- **Third-party inputs.** A dedication covers only what the publisher owns. Natural Earth's terms
  page lists data it received under non-exclusive licences "for the sole purpose of creating a
  world base map" (The Washington Post, EC JRC, XNR Productions, International Mapping Associates).
  It states the finished product is public domain, and placewise relies on that statement. Its
  name data comes from Wikidata (CC0).
- **Trademarks and insignia.** Public-domain status does not license agency names, logos or seals.
  Packs carry names in credit lines only, which is factual use.
- **No warranty.** All the bases disclaim accuracy ("no guarantee of accuracy or fitness for use";
  Natural Earth's authors "are not responsible for any problems relating to accuracy"). This is
  not a condition. placewise's DISCLAIMER.md covers it.

## Required notice

No notice is required. As a courtesy and for provenance, a pack's ATTRIBUTION.md carries each
source's credit line from the registry, and the licence column shows this id. The text for each
source is:

```
<source credit line from the registry>
Licence: Public domain (<basis>), no conditions.
```

`<basis>` is either `17 U.S.C. 105, a work of the US federal government` or
`dedicated to the public domain by the publisher, <terms URL>`. For example:

```
U.S. Census Bureau (census.gov), public domain
Licence: Public domain (17 U.S.C. 105, a work of the US federal government), no conditions.

Made with Natural Earth. Free vector and raster map data @ naturalearthdata.com.
Licence: Public domain (dedicated to the public domain by the publisher, https://www.naturalearthdata.com/about/terms-of-use/), no conditions.
```

`attribution.render_markdown` prints the credit line and "Public domain (no copyright
conditions)" for these sources, and its Licences section says that each source's record cites its
basis. It does not print the basis per source; adding it would help readers but nothing requires
it. The Natural Earth credit line in the registry is the publisher's own suggested "long text"
and is correct.

## Compatibility

- **Attribution-only packs:** fully compatible. Public-domain material can be combined with
  anything, and the combined pack takes the conditions of its other inputs.
- **`-sa` packs:** fully compatible. Public-domain material can sit in an ODbL or CC BY-SA
  derivative.

## Verdict and reasoning

Family `public-domain`, verdict **accepted** (placewise#28: `public-domain` is accepted once this
analysis exists). This acceptance covers the umbrella only. Each source using this id must, in
its own record, quote a basis that meets the tests under "Other conditions". The gate should treat
a source whose record has no quoted basis as failing.

## Sources using it

| Source id | Basis | Note |
|---|---|---|
| `uscensus` | 17 U.S.C. 105 (US Census Bureau) | |
| `nps-boundaries` | 17 U.S.C. 105 (National Park Service) | |
| `usfs-forests` | 17 U.S.C. 105 (USDA Forest Service) | |
| `padus` | 17 U.S.C. 105, plus the USGS data release's own statement | aggregated from non-federal providers too; its record must quote the release's terms |
| `naturalearth` | publisher dedication | |
| `naturalearth-physical` | publisher dedication | same terms page as `naturalearth` |
| `ourairports` | publisher dedication | |
| `lsib` | 17 U.S.C. 105 (U.S. Department of State); metadata use limitation `other-pd` | the US official view of international boundaries |
| `nga-gns` | 17 U.S.C. 105 (National Geospatial-Intelligence Agency, US Board on Geographic Names) | requested credit line; not archived yet |
| `japanpost-ken-all-rome` | publisher statement (Japan Post claims no copyright in the postal code data) | basis 3, to confirm |
| `molit-legal-dong` | Korea Copyright Act art. 24-2 with data.go.kr's "no restriction" label | basis 3, to confirm |
