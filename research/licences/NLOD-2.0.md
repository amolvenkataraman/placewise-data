---
id: NLOD-2.0
family: attribution
verdict: accepted
---

# NLOD-2.0: Norwegian Licence for Open Government Data 2.0

## Text

- Canonical URL (English): https://data.norge.no/nlod/en/2.0 (retrieved 2026-12-15). Latest
  version landing page: https://data.norge.no/nlod . The Norwegian text is at
  https://data.norge.no/nlod/no/2.0 (not quoted here).
- Publisher: Norwegian Digitalisation Agency (Digitaliseringsdirektoratet). SPDX id `NLOD-2.0`.
- The page interleaves the licence with explanatory "Comments"; only the licence text is quoted.

## Conditions

Grant, section 2:

> The licensee, subject to the limitations that follow from this licence, may use the information
> for any purpose and in all contexts, by:
> - copying the information and distributing the information to others,
> - modifying the information and/or combining the information with other information, and
> - copying and distributing such changed or combined information.
>
> This is a non-exclusive, free, perpetual and worldwide licence. The information may be used in
> any medium and format known today and/or which will become known in the future. The Licensee
> shall not sub-license or transfer this licence.

Attribution, section 5:

> The licensee shall attribute the licensor as specified by the licensor and include a reference
> to this licence. To the extent practically possible, the licensee shall provide a link to both
> this licence and the source of the information.
>
> If the licensor has not specified how attributions shall be made, the licensee shall normally
> state the following: «Contains data under the Norwegian licence for Open Government data (NLOD)
> distributed by [name of licensor]».
>
> If the licensor has specified that the information shall only be available under a specific
> version of this licence, cf. Section 10, the licensee shall also state this.
>
> If the information has been changed, the licensee must clearly indicate that changes have been
> made by the licensee.

Proper use, section 6:

> The licensee shall not use the information in a manner that appears misleading nor present the
> information in a distorted or incorrect manner.
>
> Neither the licensor's nor other contributors' names or trademarks must be used to support,
> recommend or market the licensee or any products or services using the information.

https://data.norge.no/nlod/en/2.0 (retrieved 2026-12-15)

## Attribution-only?

Yes. The duties are attribution (licensor's specified credit or the default sentence, a licence
reference, links where practical, a version statement if the licensor pins a version, and a
change notice) plus non-endorsement and the section 6 rule against misleading or distorted
presentation. The section 6 rule is a non-misrepresentation clause of the same kind as
non-endorsement; it does not limit purpose or field of use. Simplified boundaries labelled as
changed by placewise are not "distorted or incorrect" presentation.

The ban on sub-licensing does not stop redistribution: the grant expressly allows "copying and
distributing such changed or combined information", and each recipient takes the licence directly
by using the information (preface: "By using information made available under this licence, you
accept the terms").

## Share-alike?

No.

## Other conditions

- Section 3 exempts some information from the licence (personal data without a legal basis,
  confidential or security-classified material, third-party rights the licensor cannot license,
  trademarks, patents and design rights) and adds: "If the licensor has made available information
  not covered by the licence according to the above list, the licensee must cease all use of the
  information under the licence, and erase the information as soon as he or she becomes aware of or
  should have understood that the information is not covered by the licence." This is a scope
  rule, relevant only if a licensor publishes something it may not license; boundary and
  place-name data are not in the exempt classes.
- Section 4: breach revokes the licence immediately.
- Section 11: Norwegian law; the licensor's ordinary legal venue.

## Required notice

```
<attribution as specified by the licensor>, <dataset name>, <URL of the dataset>.
Licensed under the Norwegian Licence for Open Government Data (NLOD) 2.0:
https://data.norge.no/nlod/en/2.0
Changes have been made by placewise (simplified, reprojected, re-encoded).
```

If the licensor specifies no attribution, the mandated sentence is:

```
Contains data under the Norwegian licence for Open Government data (NLOD) distributed by <name of licensor>.
```

Add "NLOD version 2.0 only" if the licensor pins the version (section 5, third paragraph).

## Compatibility

- Attribution-only packs: yes. Section 9 lists licences "compatible by contract" under which an
  adapted or combined work may be distributed:

  > for all information: Open Government Licence (version 1.0, 2.0 and 3.0), Creative Commons
  > Attribution Licence (international version 4.0 and norwegian version 4.0),
  > [...] for those parts of the information which constitute databases: Open Data Commons
  > Attribution License (version 1.0).

  https://data.norge.no/nlod/en/2.0 (retrieved 2026-12-15)

- `-sa` packs: yes in practice; CC BY-SA and ODbL are not on the section 9 list, but section 9
  "does not prevent other licences from being compatible with this licence based on their content",
  and a share-alike pack that keeps the NLOD attribution and change notice meets every NLOD duty.

## Verdict and reasoning

Accepted, family `attribution`. Use for any purpose in all contexts, with attribution, a change
notice, non-endorsement and a non-misrepresentation rule; no share-alike or field-of-use limits.

## Sources using it

None yet. Candidates: Kartverket (Norwegian Mapping Authority) administrative units
(Administrative enheter: fylker, kommuner) and the Sentralt stedsnavnregister (SSR) place names,
published via Geonorge, which Kartverket releases under NLOD 2.0 or CC BY 4.0 depending on the
product (check each dataset's metadata record).
