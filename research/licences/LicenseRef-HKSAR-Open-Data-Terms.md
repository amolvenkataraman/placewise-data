---
id: LicenseRef-HKSAR-Open-Data-Terms
family: restricted
verdict: refused
---

# LicenseRef-HKSAR-Open-Data-Terms: Terms and Conditions of Use of DATA.GOV.HK and of the CSDI Portal

The HKSAR Government publishes open data under two portal terms with the same operative clauses:
DATA.GOV.HK (Digital Policy Office) and the Common Spatial Data Infrastructure (CSDI) Portal
(Development Bureau). Every Hong Kong boundary placewise wants (Home Affairs Department district
boundaries, Census and Statistics Department census boundaries, Electoral Affairs Commission
constituency areas, Planning Department tertiary planning units) is offered under them. This
analysis covers both; the two texts differ only in naming the portal. It is recorded as a refused
licence, pending the maintainer's decision below.

## Text

- DATA.GOV.HK: https://data.gov.hk/en/terms-and-conditions, "Version 1.2 (last updated on 26 May
  2025)" (retrieved 2026-12-15). A Chinese translation exists on the same site.
- CSDI Portal: https://portal.csdi.gov.hk/csdi-webpage/doc/TNC?lang=en (retrieved 2026-12-15). Its
  "Chinese text" clause: "In the event of any conflict or inconsistency between the English text and
  the Chinese translation of these Terms of Use, the English text shall prevail."
- No SPDX identifier; neither text is a standard licence.

## Conditions

The grant and its conditions, DATA.GOV.HK:

> You are allowed to browse, download, distribute, reproduce, hyperlink to, and print the Data for
> both commercial and non-commercial purposes on a free-of-charge basis on condition that:-
> you shall comply with the Terms of Use;
> you shall identify clearly the source of the Data and acknowledge the Government and the Relevant
> Organisations' ownership of the intellectual property rights in the Data and in all copies thereof
> including but not limited to paper copies, digital copies and copies placed on other websites;
> you shall indemnify the Government and the Relevant Organisations against any allegations or
> claims of infringement of the rights of any person and all costs, losses, damages and liabilities
> incurred by the Government and the Relevant Organisations, which in any case arise directly or
> indirectly in relation to your use, reproduction and/or distribution of the Data;
> you shall also give proper attribution to the Government, the Relevant Organisations and
> DATA.GOV.HK.

https://data.gov.hk/en/terms-and-conditions (retrieved 2026-12-15)

The CSDI Portal's grant is the same, with "you shall identify clearly the Government and the CSDI
Portal as the source of the Data" and without the last "proper attribution" item:

> You are allowed to browse, download, distribute, reproduce, hyperlink to and print the Data for
> both commercial and non-commercial purposes on a free-of-charge basis on the condition that:-
> [...] you shall indemnify the Government and the relevant organisations against any allegations or
> claims of infringement of the rights of any person and all costs, losses, damages and liabilities
> incurred by the Government and the relevant organisations, which in any case arise directly or
> indirectly in relation to your use, reproduction and/or distribution of the Data

https://portal.csdi.gov.hk/csdi-webpage/doc/TNC?lang=en (retrieved 2026-12-15)

"Data" includes "digital maps, text, graphics, drawings, diagrams, photographs, compilation of data"
(both texts). Ownership: "Unless otherwise indicated, the Government is the owner of the
intellectual property rights in all contents available on DATA.GOV.HK, including but not limited to
all Data." Revision: "The Terms of Use may be revised and/or amended from time to time by the
Government or the Relevant Organisations without prior notice to any person. Accessing or using or
linking to DATA.GOV.HK or using any Data after such amendments constitutes acceptance of such
amendments." Governing law: Hong Kong, submission to the Hong Kong courts (exclusive, for CSDI).

## Attribution-only?

No. Two conditions go beyond attribution and notices:

1. **Indemnity.** Indemnifying the Government against third-party infringement claims "in relation
   to your use, reproduction and/or distribution of the Data" is listed among the conditions of the
   grant, not as a separate liability clause. placewise and every app redistributing a pack would
   carry it. Compare Taiwan's OGDL 6.3 (`OGDL-Taiwan-1.0.md`), which restates tort liability for
   wrongful use and is not a condition of the grant.
2. **No adaptation right.** The rights granted are to "browse, download, distribute, reproduce,
   hyperlink to, and print". Neither text grants a right to adapt, modify or make derivative works.
   A pack reprojects, simplifies and re-encodes the boundaries. In the sense of the CC licences, that
   is adapted material. Whether Hong Kong copyright subsists in a boundary polygon set is arguable.
   The Government asserts it over "compilation of data", and the terms do not settle the point.

The source-identification and IP-acknowledgement conditions are notices, and would be acceptable on
their own.

## Share-alike?

No.

## Other conditions

- Unilateral revision with acceptance by continued use: no fixed version can be relied on. A pack
  built today is governed by whatever text applies when it is used.
- "You shall comply with the Terms of Use" makes the whole text a condition, including the
  disclaimer and governing-law clauses (unobjectionable in themselves).
- No sublicensing clause: a downstream user of a pack gets no rights from placewise, and must look to
  the portal's terms directly.

## Required notice

If it were accepted: "Source: <department>, Government of the Hong Kong Special Administrative
Region, via DATA.GOV.HK / the CSDI Portal (<dataset title>). Intellectual property rights in the
Data are owned by the Government of the HKSAR." Each dataset's own page may add wording; the EAC
datasets, for example, state that their mapping information is protected by copyright owned by the
Government.

## Compatibility

- Attribution-only packs: not on placewise's rule. The indemnity is a condition beyond
  attribution, and there is no express adaptation right.
- `-sa` packs: no. Neither condition is removed by share-alike. ODbL and CC BY-SA require
  downstream freedom that these terms do not grant.

## Verdict and reasoning

Family `restricted`, verdict **refused**. placewise#28 admits a licence whose only conditions are
attribution, notices or non-endorsement. These terms add an indemnity as a condition of the grant,
and they grant no right to adapt. Read strictly, that is "any other condition" (research/README.md),
so the gate refuses it.

**Decision for the maintainer.** Hong Kong has no other source of its districts (see
`research/china-family.md`: COD-AB, GAUL 2024 and geoBoundaries have nothing below the territory).
The options are:

1. Keep the refusal. HKG answers only at territory level from Natural Earth, plus the 18 districts
   in an OSM `-sa` pack if D10 decides for OSM.
2. Amend the policy to accept an indemnity limited to third-party infringement claims. This would
   take the view that HK copyright in a boundary set is thin and the risk low. Change this analysis
   to `attribution`, with the indemnity recorded as an accepted risk, and add the licence to
   `placewise.constants.licences`.
3. Ask the HKSAR Government (via DATA.GOV.HK's enquiry address) for permission to adapt and
   redistribute the boundary datasets, or for a statement that a recognised open licence applies.

## Sources using it

| Candidate | Provider | Download | Status |
|---|---|---|---|
| District boundary (18 districts) | Home Affairs Department | https://www.had.gov.hk/psi/hong-kong-administrative-boundaries/hksar_18_district_boundary.json (data.gov.hk `hk-had-json1-hong-kong-administrative-boundaries`, modified 2025-11-14) | not registered (refused) |
| 2021 Population Census, boundaries of District Council Districts / Constituency Areas (with population) | Census and Statistics Department | CSDI datasets `censtatd_rcd_1635932856094_19982`, `censtatd_rcd_1635933003339_9920` | not registered (refused) |
| 2019 District Council constituency areas (452) | Electoral Affairs Commission | https://www.eac.hk/datagovhk/dc2019/DCCA2019_Shapefile.zip | not registered (refused) |
| Tertiary Planning Units and subunits (2021 census) | Planning Department | CSDI `pland_rcd_1634022783366_65050` | not registered (refused) |

None of these is in placewise's registry. The gate refuses the licence, so nothing was archived.
