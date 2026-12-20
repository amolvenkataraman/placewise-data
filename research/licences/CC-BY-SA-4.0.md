---
id: CC-BY-SA-4.0
family: share-alike
verdict: accepted
---

# CC-BY-SA-4.0: Creative Commons Attribution-ShareAlike 4.0 International

Accepted for `-sa` packs only (placewise#28; `placewise.constants.licences.SHARE_ALIKE`).

## Text

- Canonical URL: https://creativecommons.org/licenses/by-sa/4.0/legalcode (retrieved 2026-12-15).
- Publisher: Creative Commons. SPDX id `CC-BY-SA-4.0`.
- Covers copyright and "Similar Rights", including sui generis database rights (section 4).

## Conditions

Attribution, section 3(a)(1):

> If You Share the Licensed Material (including in modified form), You must:
> A. retain the following if it is supplied by the Licensor with the Licensed Material:
> i. identification of the creator(s) of the Licensed Material and any others designated to
> receive attribution, in any reasonable manner requested by the Licensor (including by pseudonym
> if designated);
> ii. a copyright notice;
> iii. a notice that refers to this Public License;
> iv. a notice that refers to the disclaimer of warranties;
> v. a URI or hyperlink to the Licensed Material to the extent reasonably practicable;
> B. indicate if You modified the Licensed Material and retain an indication of any previous
> modifications; and
> C. indicate the Licensed Material is licensed under this Public License, and include the text
> of, or the URI or hyperlink to, this Public License.

https://creativecommons.org/licenses/by-sa/4.0/legalcode (retrieved 2026-12-15)

Share-alike, section 3(b):

> In addition to the conditions in Section 3(a), if You Share Adapted Material You produce, the
> following conditions also apply.
> 1. The Adapter's License You apply must be a Creative Commons license with the same License
> Elements, this version or later, or a BY-SA Compatible License.
> 2. You must include the text of, or the URI or hyperlink to, the Adapter's License You apply. You
> may satisfy this condition in any reasonable manner based on the medium, means, and context in
> which You Share Adapted Material.
> 3. You may not offer or impose any additional or different terms or conditions on, or apply any
> Effective Technological Measures to, Adapted Material that restrict exercise of the rights
> granted under the Adapter's License You apply.

Databases, section 4(b):

> if You include all or a substantial portion of the database contents in a database in which You
> have Sui Generis Database Rights, then the database in which You have Sui Generis Database Rights
> (but not its individual contents) is Adapted Material, including for purposes of Section 3(b);

https://creativecommons.org/licenses/by-sa/4.0/legalcode (retrieved 2026-12-15)

"BY-SA Compatible License" is defined (1(c)) as "a license listed at
creativecommons.org/compatiblelicenses, approved by Creative Commons as essentially the equivalent
of this Public License." ODbL is not on that list.

## Attribution-only?

No. Attribution (3(a)) is joined by share-alike (3(b)).

## Share-alike?

Yes. A pack that adapts CC BY-SA 4.0 material (simplifies, merges, re-encodes it), or that includes
a substantial portion of a CC BY-SA database in a database of its own, is Adapted Material and must
be licensed under CC BY-SA 4.0 or later (or a listed compatible licence), with no extra
restricting terms or DRM.

## Other conditions

None beyond the standard CC 4.0 terms: no downstream restrictions or Effective Technological
Measures (2(a)(5)(C)), no implied endorsement (2(a)(6)), and removal of attribution on the
licensor's request (3(a)(3)). Breach terminates the licence, with automatic reinstatement if cured
within 30 days of discovery (6(b)).

## Required notice

Every `-sa` pack that contains CC BY-SA 4.0 material must say, in ATTRIBUTION.md:

```
<creator(s) and others designated for attribution>, "<title of the material>", <URI of the
material>, <copyright notice if supplied>. Licensed under Creative Commons Attribution-ShareAlike
4.0 International (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/legalcode
Modified by placewise (simplified, reprojected, re-encoded); previous modifications as noted by the
source.
This pack, as Adapted Material, is licensed under CC BY-SA 4.0:
https://creativecommons.org/licenses/by-sa/4.0/legalcode
The material is provided as-is; see the disclaimer of warranties in the licence (section 5) and
DISCLAIMER.md.
```

The disclaimer reference satisfies 3(a)(1)(A)(iv).

## Compatibility

- Attribution-only packs: no. CC BY-SA adaptations cannot be offered under attribution-only terms.
- `-sa` packs: yes; the pack (or at least the layer that adapts the material) must be under CC
  BY-SA 4.0. CC BY-SA 4.0 and ODbL 1.0 are not compatible with each other (neither lists the other),
  so a `-sa` pack must not merge the two into one database. Either keep a single share-alike
  licence per pack, or keep the CC BY-SA and ODbL layers as separate, unmerged databases each
  carrying its own licence.

## Verdict and reasoning

Accepted, family `share-alike`, for `-sa` packs only. Commercial use and redistribution are
allowed, but adaptations must stay under CC BY-SA 4.0, so it cannot enter attribution-only packs.

## Sources using it

None yet in the source registry. Candidates: Wikidata-adjacent and Wikipedia-derived text is CC
BY-SA (Wikidata itself is CC0); some national and community gazetteers and boundary sets are
published under CC BY-SA 4.0. packbuild/docs/packs.md mentions "the share-alike
timezone-boundary-builder data" (which placewise avoids); that project's releases are ODbL, not CC
BY-SA, so it would belong under `ODbL-1.0`.
