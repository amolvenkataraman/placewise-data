---
id: OGL-Canada-2.0
family: attribution
verdict: accepted
---

# OGL-Canada-2.0

Open Government Licence - Canada, version 2.0. The Government of Canada's standard open data
licence, used on open.canada.ca for federal datasets, including those of NRCan and ECCC.

## Text

https://open.canada.ca/en/open-government-licence-canada (retrieved 2026-12-15). The page loaded
in the fetch tool, which confirmed the title, version 2.0, the attribution statement and the
exemptions. Scripted requests to it were rejected ("Request Rejected") or returned unrelated
content, so the verbatim quotes below come from the Wayback Machine copy
https://web.archive.org/web/20261211004404/https://open.canada.ca/en/open-government-licence-canada
(snapshot 2026-12-11, "Date modified: 2022-12-02"). SPDX lists the licence as `OGL-Canada-2.0`
(https://spdx.org/licenses/OGL-Canada-2.0.html).

## Conditions

The grant:

> The Information Provider grants you a worldwide, royalty-free, perpetual, non-exclusive licence
> to use the Information, including for commercial purposes, subject to the terms below.

> You are free to:
>
> Copy, modify, publish, translate, adapt, distribute or otherwise use the Information in any
> medium, mode or format for any lawful purpose.

The condition:

> You must, where you do any of the above:
>
> Acknowledge the source of the Information by including any attribution statement specified by
> the Information Provider(s) and, where possible, provide a link to this licence.
>
> If the Information Provider does not provide a specific attribution statement, or if you are
> using Information from several information providers and multiple attributions are not
> practical for your product or application, you must use the following attribution statement:
>
> Contains information licensed under the Open Government Licence – Canada.

> The terms of this licence are important, and if you fail to comply with any of them, the rights
> granted to you under this licence, or any similar licence granted by the Information Provider,
> will end automatically.

https://open.canada.ca/en/open-government-licence-canada (retrieved 2026-12-15, via the Wayback
copy named above)

## Attribution-only?

Yes. The one condition is to acknowledge the source (the provider's statement, or the default
statement) and to link the licence where possible.

## Share-alike?

No.

## Other conditions

> Non-endorsement
>
> This licence does not grant you any right to use the Information in a way that suggests any
> official status or that the Information Provider endorses you or your use of the Information.

> Exemptions
>
> This licence does not grant you any right to use:
>
> Personal Information;
>
> third party rights the Information Provider is not authorized to license;
>
> the names, crests, logos, or other official symbols of the Information Provider; and
>
> Information subject to other intellectual property rights, including patents, trade-marks and
> official marks.

> Versioning
>
> [...] The Information Provider may make changes to the terms of this licence from time to time
> and issue a new version of the licence. Your use of the Information will be governed by the
> terms of the licence in force as of the date you accessed the information.

https://open.canada.ca/en/open-government-licence-canada (retrieved 2026-12-15, via the Wayback
copy)

How these apply:

- **Non-endorsement** is allowed in the `attribution` family.
- **Exemptions** narrow what the licence covers rather than adding conditions on use. Place names
  and protected-area polygons are not personal information. Naming NRCan or ECCC in a credit line
  is not use of an "official symbol". Third-party rights would be a concern only if a dataset
  bundled data the Crown could not license, and neither source's record says so.
- **"For any lawful purpose"** is not a field-of-use limit. It is the ordinary limit of any grant.
- **Versioning** fixes the terms at the date of access. Each source record's retrieval date
  records which version applied.
- **Termination on breach** is standard. A missing attribution would end the grant, so the
  notice must actually be carried.
- Governing law is Ontario and Canada, which is not a condition.

## Required notice

Use the provider's own attribution statement where one is given. Otherwise, use the licence's
default statement verbatim. In both cases add the licence link. A pack's ATTRIBUTION.md carries,
for each source:

```
<source credit line from the registry>
Licence: Open Government Licence – Canada (version 2.0), https://open.canada.ca/en/open-government-licence-canada
```

The registry credit lines already open with the default statement:

- `nrcan-cgndb`: "Contains information licensed under the Open Government Licence – Canada
  (Canadian Geographical Names Database, Natural Resources Canada)."
- `cpcad`: "Contains information licensed under the Open Government Licence - Canada. Environment
  and Climate Change Canada, Canadian Protected and Conserved Areas Database (CPCAD), December
  2025."

Both are acceptable. `cpcad` uses a hyphen where the licence has an en dash ("Licence – Canada");
matching the licence's wording exactly is safer. Neither credit links the licence, and today's
`attribution.render_markdown` prints only `Licence: OGL-Canada-2.0` with no URL. The licence asks
for the link "where possible", and in a Markdown file it is possible, so the renderer should add
it.

## Compatibility

- **Attribution-only packs:** compatible. Nothing in OGL-Canada restricts the licence of a
  combined work beyond keeping the attribution.
- **`-sa` packs:** compatible. OGL-Canada material can go into an ODbL or CC BY-SA derivative as
  long as the attribution goes with it.

## Verdict and reasoning

Family `attribution`, verdict **accepted**. The only conditions are acknowledging the source with
a licence link and not implying endorsement. The exemptions limit scope, not use, and do not
touch the geographic data placewise takes.

## Sources using it

| Source id | Note |
|---|---|
| `nrcan-cgndb` | Canadian Geographical Names Database (NRCan) |
| `cpcad` | Canadian Protected and Conserved Areas Database (ECCC) |
