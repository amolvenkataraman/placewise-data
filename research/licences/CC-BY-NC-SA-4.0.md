---
id: CC-BY-NC-SA-4.0
family: non-commercial
verdict: refused
---

# CC-BY-NC-SA-4.0

Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International Public License. It is
recorded here as a refused licence. It is not in `placewise.constants.licences.KNOWN`, and the one
source placewise considered under it is in `DENIED_SOURCES`.

## Text

https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode (retrieved 2026-12-15). The quotes
below come from the plain-text form,
https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.txt (retrieved 2026-12-15).

## Conditions

The grant is limited to non-commercial purposes:

> a. reproduce and Share the Licensed Material, in whole or in part, for NonCommercial purposes
> only; and
>
> b. produce, reproduce, and Share Adapted Material for NonCommercial purposes only.

Section 2(a)(1)

> k. NonCommercial means not primarily intended for or directed towards commercial advantage or
> monetary compensation. For purposes of this Public License, the exchange of the Licensed
> Material for other material subject to Copyright and Similar Rights by digital file-sharing or
> similar means is NonCommercial provided there is no payment of monetary compensation in
> connection with the exchange.

Section 1(k)

Share-alike:

> In addition to the conditions in Section 3(a), if You Share Adapted Material You produce, the
> following conditions also apply.
>
> 1. The Adapter's License You apply must be a Creative Commons license with the same License
> Elements, this version or later, or a BY-NC-SA Compatible License.

Section 3(b)

For databases, the non-commercial limit also applies to extraction:

> a. for the avoidance of doubt, Section 2(a)(1) grants You the right to extract, reuse,
> reproduce, and Share all or a substantial portion of the contents of the database for
> NonCommercial purposes only;

Section 4(a)

The attribution conditions in section 3(a) are the same as in CC BY 4.0.

All quotes: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode (retrieved 2026-12-15)

## Attribution-only?

No. Attribution is required, but the licence also limits use to non-commercial purposes and
requires adaptations to be shared under BY-NC-SA.

## Share-alike?

Yes, and the share-alike licence must keep the NonCommercial element (section 3(b)(1)), so the
restriction passes to every adaptation.

## Other conditions

The non-commercial limit is the deciding condition. placewise's packs are meant for any use,
commercial included (docs/use-cases.md: bulk offline, mobile, self-hosted HTTP, browser). Every
other input is licensed for commercial use. A pack containing BY-NC-SA material could not be used
by a commercial app, and it would also have to carry the NC terms forward to the whole adapted
database (section 4(b) makes a database containing a substantial portion Adapted Material).

The same applies to using such data indirectly, for example to clean or name features from other
sources. The resulting database would be Adapted Material under section 4(b) whenever a
substantial portion of the contents is taken. This is why `DENIED_SOURCES` says denied sources
are "never shipped, never used to clean others".

## Required notice

Not applicable. placewise does not ship data under this licence, so no pack's ATTRIBUTION.md
carries a notice for it. If it were ever shipped, it would need the CC BY 4.0 notice elements plus
the licence name and URL (`Creative Commons Attribution-NonCommercial-ShareAlike 4.0
International (CC BY-NC-SA 4.0), https://creativecommons.org/licenses/by-nc-sa/4.0/`), and the
pack itself would have to be BY-NC-SA.

## Compatibility

- **Attribution-only packs:** incompatible. The non-commercial and share-alike terms would pass
  to the pack.
- **`-sa` packs:** incompatible. placewise's `-sa` packs are for ODbL and CC BY-SA material, which
  permit commercial use. BY-NC-SA is not one of the licences ODbL or CC BY-SA 4.0 accept for
  adaptations, and BY-NC-SA adaptations cannot be relicensed under either.

## Verdict and reasoning

Family `non-commercial`, verdict **refused** (placewise#28: `non-commercial` is always refused).
The licence forbids commercial use of the data and of anything adapted from it, which contradicts
placewise's purpose of offering packs for any use.

## Sources using it

| Source id | Status | Note |
|---|---|---|
| `marineregions-iho` | denied (`DENIED_SOURCES`) | Marine Regions (Flanders Marine Institute), IHO Sea Areas v3 (2018). Replaced by Natural Earth marine polygons (`naturalearth-physical`). |

**Note on the Marine Regions licence claim.** `constants/water.py` records that the IHO Sea Areas
download form states CC BY-NC-SA 4.0, while "the design page had it as CC BY". On 2026-12-15 the
public pages show only the site-wide position. https://www.marineregions.org/disclaimer.php says
"Marine Regions' products have been licensed under CC-BY since Maritime Boundaries version 11
(2019)". The site footer on https://www.marineregions.org/downloads.php and
https://www.marineregions.org/sources.php links CC BY 4.0. Neither page states a licence for the
IHO Sea Areas entry (retrieved 2026-12-15). The CC BY-NC-SA statement sits behind the download
form, which was not submitted here (no raw downloads). The refusal stands: the dataset-specific
statement at the point of download governs over a site footer. The `marineregions-iho` source record should
quote the download form's licence text from the maintainer's archived copy.
