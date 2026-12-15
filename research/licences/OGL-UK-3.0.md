---
id: OGL-UK-3.0
family: attribution
verdict: accepted
---

# OGL-UK-3.0: Open Government Licence v3.0

## Text

- Canonical URL: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
  (retrieved 2026-12-15). An automated fetcher got HTTP 403 from the site; a plain HTTP client got
  the page (HTTP 200), and the quotes below are from that copy.
- Publisher: The National Archives (UK). SPDX id `OGL-UK-3.0`.

## Conditions

Grant:

> The Licensor grants you a worldwide, royalty-free, perpetual, non-exclusive licence to use the
> Information subject to the conditions below.
>
> You are free to:
> - copy, publish, distribute and transmit the Information;
> - adapt the Information;
> - exploit the Information commercially and non-commercially for example, by combining it with
>   other Information, or by including it in your own product or application.

https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ (retrieved 2026-12-15)

The only condition ("You must (where you do any of the above)"):

> acknowledge the source of the Information in your product or application by including or
> linking to any attribution statement specified by the Information Provider(s) and, where
> possible, provide a link to this licence;
>
> If the Information Provider does not provide a specific attribution statement, you must use the
> following:
>
> Contains public sector information licensed under the Open Government Licence v3.0.
>
> If you are using Information from several Information Providers and listing multiple
> attributions is not practical in your product or application, you may include a URI or
> hyperlink to a resource that contains the required attribution statements.
>
> These are important conditions of this licence and if you fail to comply with them the rights
> granted to you under this licence, or any similar licence granted by the Licensor, will end
> automatically.

https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ (retrieved 2026-12-15)

Non-endorsement:

> This licence does not grant you any right to use the Information in a way that suggests any
> official status or that the Information Provider and/or Licensor endorse you or your use of the
> Information.

https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ (retrieved 2026-12-15)

## Attribution-only?

Yes. The single condition is to acknowledge the source with the provider's attribution statement
(or the default statement) and, where possible, link the licence. Non-endorsement is a limit on
the grant, not an extra act.

## Share-alike?

No. Adaptations may be licensed on any terms.

## Other conditions

None on the user. The licence has scope exemptions, which limit what it covers rather than adding
duties:

> This licence does not cover:
> - personal data in the Information;
> - Information that has not been accessed by way of publication or disclosure under information
>   access legislation (including the Freedom of Information Acts for the UK and Scotland) by or
>   with the consent of the Information Provider;
> - departmental or public sector organisation logos, crests and the Royal Arms except where they
>   form an integral part of a document or dataset;
> - military insignia;
> - third party rights the Information Provider is not authorised to license;
> - other intellectual property rights, including patents, trade marks, and design rights; and
> - identity documents such as the British Passport

https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ (retrieved 2026-12-15)

The "third party rights" exemption matters in practice: Ordnance Survey-derived products (for
example ONS boundary files) are released under OGL with an additional Ordnance Survey copyright
and database right statement, which the source record must copy. Governing law is that of the
Information Provider's principal place of business.

## Required notice

The pack's ATTRIBUTION.md must carry, per source:

```
<attribution statement exactly as specified by the Information Provider>
Licensed under the Open Government Licence v3.0:
https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
```

If the provider gives no statement, the mandated wording is:

```
Contains public sector information licensed under the Open Government Licence v3.0.
https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
```

For Ordnance Survey-derived data the provider's statement typically includes an OS line of the
form "Contains OS data © Crown copyright and database right <year>"; copy the exact text from the
dataset's own page into the source record and the credit line.

## Compatibility

- Attribution-only packs: yes. The licence itself says:

  > These terms are compatible with the Creative Commons Attribution License 4.0 and the Open Data
  > Commons Attribution License, both of which license copyright and database rights. This means
  > that when the Information is adapted and licensed under either of those licences, you
  > automatically satisfy the conditions of the OGL when you comply with the other licence.

  https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ (retrieved 2026-12-15)

- `-sa` packs: yes. Nothing stops OGL data being combined into an ODbL or CC BY-SA database, as
  long as the attribution statement travels with it.

## Verdict and reasoning

Accepted, family `attribution`. The only duty is the attribution statement plus a licence link
where possible; there is no share-alike, field-of-use, registration or redistribution limit.

## Sources using it

| Source id | Note |
|---|---|
| `ons-lad` | ONS Local Authority Districts (December 2025) UK BGC. ONS's licences page: "Digital boundary products and reference maps are supplied under the Open Government Licence", with the statements "Source: Office for National Statistics licensed under the Open Government Licence v.3.0" and "Contains OS data © Crown copyright and database right [year]" (https://www.ons.gov.uk/methodology/geography/licences, retrieved 2026-12-15) |

Other candidates: Ordnance Survey open products (Boundary-Line, Code-Point Open, OS Open Names).
