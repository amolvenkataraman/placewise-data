---
id: ODC-By-1.0
family: attribution
verdict: accepted
---

# ODC-By-1.0: Open Data Commons Attribution License v1.0

## Text

- Canonical URL: https://opendatacommons.org/licenses/by/1-0/ (retrieved 2026-12-15).
- Publisher: Open Data Commons (Open Knowledge Foundation). SPDX id `ODC-By-1.0`.
- Covers copyright in the database, the sui generis database right, and is also a contract (2.1).
  It does not cover copyright in individual contents (2.4).

## Conditions

Grant, section 3.1:

> Subject to the terms and conditions of this License, the Licensor grants to You a worldwide,
> royalty-free, non-exclusive, terminable (but only under Section 9) license to Use the Database
> for the duration of any applicable copyright and Database Rights. These rights explicitly
> include commercial use, and do not exclude any field of endeavour.

https://opendatacommons.org/licenses/by/1-0/ (retrieved 2026-12-15)

Notices when conveying the database, section 4.2:

> 4.2 Notices. If You Publicly Convey this Database, any Derivative Database, or the Database as
> part of a Collective Database, then You must:
> a. Do so only under the terms of this License;
> b. Include a copy of this License or its Uniform Resource Identifier (URI) with the Database or
> Derivative Database, including both in the Database or Derivative Database and in any relevant
> documentation;
> c. Keep intact any copyright or Database Right notices and notices that refer to this License;
> and
> d. If it is not possible to put the required notices in a particular file due to its structure,
> then You must include the notices in a location (such as a relevant directory) where users would
> be likely to look for it.

Notice for produced works, section 4.3:

> 4.3 Notice for using output (Contents). Creating and Using a Produced Work does not require the
> notice in Section 4.2. However, if you Publicly Use a Produced Work, You must include a notice
> associated with the Produced Work reasonably calculated to make any Person that uses, views,
> accesses, interacts with, or is otherwise exposed to the Produced Work aware that Content was
> obtained from the Database, Derivative Database, or the Database as part of a Collective
> Database, and that it is available under this License.
>
> a. Example notice. The following text will satisfy notice under Section 4.3:
>
>     Contains information from DATABASE NAME which is made available
>     under the ODC Attribution License.
>
> DATABASE NAME should be replaced with the name of the Database and a hyperlink to the location of
> the Database. "ODC Attribution License" should contain a hyperlink to the URI of the text of this
> License. If hyperlinks are not possible, You should include the plain text of the required URI's
> with the above notice.

No further restrictions, section 4.4:

> You may not sublicense the Database. Each time You communicate the Database, the whole or
> Substantial part of the Contents, or any Derivative Database to anyone else in any way, the
> Licensor offers to the recipient a license to the Database on the same terms and conditions as
> this License. [...] You may not impose any further restrictions on the exercise of the rights
> granted or affirmed under this License.

https://opendatacommons.org/licenses/by/1-0/ (retrieved 2026-12-15)

## Attribution-only?

Yes. The duties are notices: the licence (or its URI) with the database and its documentation,
retained copyright and database-right notices, and a notice on publicly used produced works.

One wording point to flag: 4.2(a) says a Derivative Database must be conveyed "only under the
terms of this License". Read with 4.4 (the Licensor, not the conveyor, offers the licence to each
recipient, and the conveyor may not add restrictions), this means the licensor's rights in the
derived database continue to reach recipients on ODC-By terms; it does not oblige placewise to
license its own additions under ODC-By. The licence has no clause like ODbL 4.4 (share-alike) or
4.6 (offer the derived database), and Open Data Commons presents it as the attribution-only
member of the family. placewise satisfies the strict reading anyway, because a pack adds no terms
that restrict the ODC-By data and ships the licence URI with it.

## Share-alike?

No (see the note above on 4.2(a)).

## Other conditions

None that restrict use. The licence does not cover patents or trade marks (2.3) or rights in
individual contents (2.4); it is a contract as well as a licence (2.1(c)); breach terminates it,
with reinstatement on cure (section 9).

## Required notice

In a pack's ATTRIBUTION.md (and in any file-level notice location under 4.2(d)):

```
Contains information from <DATABASE NAME> (<URL of the database>), which is made available under
the ODC Attribution License (ODC-By 1.0): https://opendatacommons.org/licenses/by/1-0/
<any copyright or database-right notice the database carries, verbatim>
```

The first line is the licence's own example notice (4.3(a)) with the URLs in plain text, as it
asks when hyperlinks are not possible.

## Compatibility

- Attribution-only packs: yes, provided the pack adds no terms that restrict the ODC-By data and
  carries the notice and licence URI.
- `-sa` packs: yes; ODC-By data can be combined into an ODbL database (ODbL keeps the notices).

## Verdict and reasoning

Accepted, family `attribution`. Commercial use and any field of endeavour are allowed; the
conditions are licence and source notices and not restricting recipients.

## Sources using it

None yet. No specific candidate is lined up; ODC-By appears on some open address and POI
collections and on datahub packages. Any candidate's licence statement must be read per dataset.
