---
id: ODbL-1.0
family: share-alike
verdict: accepted
---

# ODbL-1.0: Open Data Commons Open Database License v1.0

Accepted for `-sa` packs only (placewise#28; `placewise.constants.licences.SHARE_ALIKE` and
`NEEDS_DERIVED_DATABASE`).

## Text

- Canonical URL: https://opendatacommons.org/licenses/odbl/1-0/ (retrieved 2026-12-15).
- Publisher: Open Data Commons (Open Knowledge Foundation). SPDX id `ODbL-1.0`.
- Covers copyright in the database and the sui generis database right, and is a contract. It does
  not cover individual contents; OpenStreetMap pairs it with the Database Contents License (DbCL)
  for those.

## Conditions

Notices when conveying the database, section 4.2:

> 4.2 Notices. If You Publicly Convey this Database, any Derivative Database, or the Database as
> part of a Collective Database, then You must:
> a. Do so only under the terms of this License or another license permitted under Section 4.4;
> b. Include a copy of this License (or, as applicable, a license permitted under Section 4.4) or
> its Uniform Resource Identifier (URI) with the Database or Derivative Database, including both
> in the Database or Derivative Database and in any relevant documentation; and
> c. Keep intact any copyright or Database Right notices and notices that refer to this License.
> d. If it is not possible to put the required notices in a particular file due to its structure,
> then You must include the notices in a location (such as a relevant directory) where users would
> be likely to look for it.

Produced-work notice, section 4.3:

> 4.3 Notice for using output (Contents). Creating and Using a Produced Work does not require the
> notice in Section 4.2. However, if you Publicly Use a Produced Work, You must include a notice
> associated with the Produced Work reasonably calculated to make any Person that uses, views,
> accesses, interacts with, or is otherwise exposed to the Produced Work aware that Content was
> obtained from the Database, Derivative Database, or the Database as part of a Collective
> Database, and that it is available under this License.
>
> a. Example notice. The following text will satisfy notice under Section 4.3:
>
>     Contains information from DATABASE NAME, which is made available
>     here under the Open Database License (ODbL).
>
> DATABASE NAME should be replaced with the name of the Database and a hyperlink to the URI of the
> Database. "Open Database License" should contain a hyperlink to the URI of the text of this
> License. If hyperlinks are not possible, You should include the plain text of the required URI's
> with the above notice.

Share-alike, section 4.4:

> 4.4 Share alike.
> a. Any Derivative Database that You Publicly Use must be only under the terms of:
> i. This License;
> ii. A later version of this License similar in spirit to this License; or
> iii. A compatible license.
> [...]
> b. For the avoidance of doubt, Extraction or Re-utilisation of the whole or a Substantial part
> of the Contents into a new database is a Derivative Database and must comply with Section 4.4.
> c. Derivative Databases and Produced Works. A Derivative Database is Publicly Used and so must
> comply with Section 4.4. if a Produced Work created from the Derivative Database is Publicly
> Used.
> d. Share Alike and additional Contents. For the avoidance of doubt, You must not add Contents to
> Derivative Databases under Section 4.4 a that are incompatible with the rights granted under this
> License.

Derived-database offer, section 4.6:

> 4.6 Access to Derivative Databases. If You Publicly Use a Derivative Database or a Produced Work
> from a Derivative Database, You must also offer to recipients of the Derivative Database or
> Produced Work a copy in a machine readable form of:
> a. The entire Derivative Database; or
> b. A file containing all of the alterations made to the Database or the method of making the
> alterations to the Database (such as an algorithm), including any additional Contents, that make
> up all the differences between the Database and the Derivative Database.
>
> The Derivative Database (under a.) or alteration file (under b.) must be available at no more
> than a reasonable production cost for physical distributions and free of charge if distributed
> over the internet.

Technological measures, section 4.7(a):

> This License does not allow You to impose (except subject to Section 4.7 b.) any terms or any
> technological measures on the Database, a Derivative Database, or the whole or a Substantial part
> of the Contents that alter or restrict the terms of this License, or any rights granted under it,
> or have the effect or intent of restricting the ability of any person to exercise those rights.

https://opendatacommons.org/licenses/odbl/1-0/ (retrieved 2026-12-15)

Definitions relevant to placewise:

> "Derivative Database" – Means a database based upon the Database, and includes any translation,
> adaptation, arrangement, modification, or any other alteration of the Database or of a
> Substantial part of the Contents. This includes, but is not limited to, Extracting or
> Re-utilising the whole or a Substantial part of the Contents in a new Database.
>
> "Produced Work" – a work (such as an image, audiovisual material, text, or sounds) resulting from
> using the whole or a Substantial part of the Contents (via a search or other query) from this
> Database, a Derivative Database, or this Database as part of a Collective Database.

https://opendatacommons.org/licenses/odbl/1-0/ (retrieved 2026-12-15)

## Attribution-only?

No. Beyond notices (4.2, 4.3) it requires share-alike (4.4) and an offer of the derived database or
its recipe (4.6).

## Share-alike?

Yes. A placewise pack built from ODbL data is a Derivative Database (it extracts and alters a
substantial part of the contents), so the pack itself must be licensed under ODbL (or a later or
compatible licence), and no incompatible contents may be added to it (4.4(d)). Section 4.5(a)
lets a Collective Database hold the ODbL database unmodified next to independent databases under
other terms, but placewise packs merge and transform sources, so that exemption should not be
relied on. Hence the rule: ODbL data ships only in `-sa` packs.

## Other conditions

- Derived-database offer (4.6). Whoever publicly uses a Derivative Database (including by shipping
  a pack, or by running a service whose answers are Produced Works from the pack) must offer
  recipients the whole derived database or a machine-readable file or method describing all
  changes, free of charge over the internet. For placewise the cleanest compliance is that the
  `-sa` pack itself is the entire Derivative Database and is freely downloadable, plus the
  packbuild recipe (source code and the source lock) published alongside. Third parties who
  modify a `-sa` pack and redistribute it inherit the same duty; ATTRIBUTION.md should say so.
- No DRM or extra terms (4.7), except parallel distribution of an unrestricted copy (4.7(b)).
- No sub-licensing (4.8); each recipient gets the licence from the Licensor.

## Required notice

Every `-sa` pack's ATTRIBUTION.md must carry the licence of the pack itself and the produced-work
notice. For OpenStreetMap:

```
This pack is a Derivative Database of <DATABASE NAME> and is made available under the Open
Database License (ODbL) v1.0: https://opendatacommons.org/licenses/odbl/1-0/
Contains information from <DATABASE NAME> (<URL of the database>), which is made available here
under the Open Database License (ODbL).
<copyright or database-right notice of the database, verbatim>
The entire Derivative Database is this pack; the method used to make it is published at
<URL of the packbuild recipe and source lock>.
```

For OpenStreetMap specifically: DATABASE NAME is "OpenStreetMap", its URI is
https://www.openstreetmap.org/ and its notice is "© OpenStreetMap contributors"
(https://www.openstreetmap.org/copyright). Apps that show results from a `-sa` pack (Produced
Works) must carry the 4.3 notice where users see the output, e.g. "Contains information from
OpenStreetMap, which is made available here under the Open Database License (ODbL)."

## Compatibility

- Attribution-only packs: no. ODbL data cannot go into a pack offered under attribution-only terms.
- `-sa` packs: yes; the pack must be released under ODbL 1.0. Other sources merged into it must be
  under licences that allow relicensing as part of an ODbL database (public domain and
  attribution-family data generally do, with their notices retained). CC BY-SA 4.0 data and ODbL
  data cannot simply be merged into one database: each insists on its own licence for derivatives,
  and neither lists the other as compatible. A `-sa` pack should therefore draw on one share-alike
  licence, or keep ODbL and CC BY-SA layers as separate databases in a collection (4.5(a)).

## Verdict and reasoning

Accepted, family `share-alike`, for `-sa` packs only. The licence allows commercial use and
redistribution, but every derived database must stay under ODbL and be offered (or its recipe
offered) to recipients, so it cannot enter attribution-only packs.

## Sources using it

- `openstreetmap` (`../sources/openstreetmap.md`): country extracts, measured only, in no pack, for
  the OpenStreetMap study (data#10, `../osm-sa-study.md`), which sets out how a `-sa` pack meets
  each clause above.

Other candidates: geoBoundaries layers released under ODbL (India ADM2, per packbuild/README.md),
and Overture themes that include OSM-derived data.
