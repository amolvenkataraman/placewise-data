---
id: LicenseRef-UN-SALB-Terms-of-Use
family: non-commercial
verdict: refused
---

# LicenseRef-UN-SALB-Terms-of-Use

Terms of Use of the Second Administrative Level Boundaries (SALB) programme of the United Nations,
run by the Geospatial Information Section (OICT) and the Statistics Division (DESA). They govern
the "SALB Data": admin 1 and admin 2 codes, historical tables and geospatial data contributed by
the national mapping agencies of Member States. SPDX has no identifier for them.

## Text

- **Canonical text:** "TERMS OF USE", a one-page PDF linked from the SALB Methodology page:
  https://www.un.org/geospatial/sites/default/files/wysiwyg_uploads/docs_uploads/TermsOfUseSALB2021.pdf
  (retrieved 2026-12-15; PDF created 2021-06-02; SHA-256
  `aaac013743486c9f4be986e236fdba6b3a4ac0ff00921cecc171c42778544381`). The same text is reproduced
  at the end of the SALB Data Specifications,
  https://www.un.org/geospatial/sites/default/files/wysiwyg_uploads/docs_uploads/SALB_DataSpecifications.pdf
  (retrieved 2026-12-15).
- **Where it is linked:** https://www.un.org/geospatial/en/salb/methodology ("The use of the data
  are detailled in the Terms of Use"), retrieved 2026-12-15. https://salb.un.org/ and
  https://salb.un.org/en/terms-use both redirect to https://www.un.org/geospatial/en/salb.
- **Companion text:** "TERMS FOR THE CONTRIBUTION OF DATA",
  https://www.un.org/geospatial/sites/default/files/wysiwyg_uploads/docs_uploads/TermsOfContributionSALB2021.pdf
  (retrieved 2026-12-15), the terms under which national agencies give their data to the UN.
- **Site terms:** the footer of every SALB page links the UN website terms,
  https://www.un.org/en/about-us/terms-of-use (retrieved 2026-12-15). They are quoted under Other
  conditions; the SALB-specific terms are the operative ones for SALB Data.

**Fetch history.** An earlier attempt on 2026-12-15 (recorded in `research/sources/ocha-cod-ab.md`)
got HTTP 403 from un.org/geospatial. On the retry the same day, curl with a browser User-Agent got
HTTP 200 for every page and PDF above. No Wayback copy was needed.

## Conditions

All quotes from TermsOfUseSALB2021.pdf (retrieved 2026-12-15).

Who it is for:

> The SALB Data is provided free of charge to national governments, international organizations,
> international civil society organizations, as well as statisticians, geospatial experts and
> researchers, and the general public (hereinafter the "Users").

Ownership:

> Copyright of the SALB Data (including all codes, historical tables, and geospatial data) is
> vested in the United Nations.

The operative restrictions:

> Users are prohibited from changing the geometry or content of the SALB Data without consent of
> the Contributor.
> In addition to the Contributor, the United Nations shall also be recognized as the source of any
> data that derived from the SALB Data for use in products created by Users of the SALB Data. Users
> acknowledge that their right to access and use the SALB Data is revocable and non-transferable.
> If Users wish to use SALB as a basis for derived products, they may do so in adding attributes
> and aggregating original SALB data for their purpose but are required to credit the source and
> include the phrase "from SALB Data, United Nations" and name of respective Contributors' source as
> in the metadata.
> The SALB Data may be used for only non-commercial purposes.
> The United Nations reserves the right to deny any User access to the SALB Data or any portion
> thereof without notice at its sole discretion.

The contribution terms confirm that the non-commercial limit is the scope the national agencies
granted, not just a UN choice:

> Contributors to the SALB Data further agree on the use, reproduction, distribution, display,
> publication and dissemination of their data at no cost by Users for non-commercial purposes and in
> any form whatsoever, as a condition of such data being included in the SALB Data.

TermsOfContributionSALB2021.pdf (retrieved 2026-12-15)

## Attribution-only?

No. Besides the attribution phrase, the terms impose:

1. **Non-commercial use only** ("The SALB Data may be used for only non-commercial purposes").
2. **No changes to geometry or content** without the Contributor's consent. Derived products may
   only add attributes and aggregate. A pack simplifies, reprojects and clips geometry, which is a
   change to the geometry.
3. **Revocable, non-transferable right.** No right to sublicense or pass the data on; the UN can
   deny access at its discretion.

## Share-alike?

No.

## Other conditions

- **Registration:** none observed. The Methodology and Data pages and a country page
  (https://www.un.org/geospatial/en/data/ben, retrieved 2026-12-15) are public. Country pages
  offer the historical tables as direct `.xlsx` downloads without a login. The Benin page listed
  "Geospatial Datasets: No datasets currently available", so the geometry download path was not
  observed.
- **UN website terms** (https://www.un.org/en/about-us/terms-of-use, retrieved 2026-12-15) are
  stricter still for site materials in general:

  > The United Nations grants permission to Users to visit the Site and to download and copy the
  > information, documents and materials (collectively, "Materials") from the Site for the User's
  > personal, non-commercial use, without any right to resell or redistribute them or to compile or
  > create derivative works therefrom, subject to the terms and conditions outlined below, and also
  > subject to more specific restrictions that may apply to specific Material within this Site.

  and require an indemnity "As a condition of use of this Site". The SALB Terms of Use are the
  "more specific" terms for SALB Data; either way the result is non-commercial.
- Disclaimer on designations and frontiers, and preservation of UN privileges and immunities:
  statements by the UN, not conditions on the user.

## Required notice

If it were accepted: "from SALB Data, United Nations", with the Contributor named as in the
metadata, for example "Source: <Contributor>, from SALB Data, United Nations."

## Compatibility

- **Attribution-only packs:** no. Non-commercial and no-modification conditions.
- **`-sa` packs:** no. ODbL and CC BY-SA allow commercial use and modification downstream; SALB
  forbids both.

## Verdict and reasoning

Family `non-commercial`, verdict **refused**. The decisive clause is "The SALB Data may be used for
only non-commercial purposes." The prohibition on "changing the geometry or content of the SALB
Data without consent of the Contributor" and the revocable, non-transferable grant would each be
enough to refuse on their own (`no-derivatives` and `restricted`). placewise packs are meant for any
use, including commercial apps, so SALB Data cannot enter them.

**Consequence for COD-AB.** OCHA republishes the SALB-sourced country files under CC BY 3.0 IGO.
The SALB terms give users no right to relicense, and the contribution terms limit the national
agencies' grant to non-commercial use, so the CC BY label on those files cannot be relied on. The
COD-AB rows whose upstream is UN SALB stay excluded; the exclusion is now for a refused licence,
not for unread terms. `research/admin2-sources.md` and `research/sources/ocha-cod-ab.md` should be
updated to say so. A national source with its own open licence, or written permission from the
Contributor, is the only route for these countries.

## Sources using it

None. Candidates that would have used it, all now excluded:

| Candidate | Note |
|---|---|
| `ocha-cod-ab` country files with UN SALB upstream: ASM, BEN, BRN, CPV, EGY, GEO, GNB, JOR, MNP, NZL, PRI, TKM, UMI | metadata `source` column names UN SALB; not used |
| UN SALB direct downloads (un.org/geospatial/en/data/<iso3>) | not registered |
