---
id: CDLA-Permissive-2.0
family: attribution
verdict: accepted
---

# CDLA-Permissive-2.0: Community Data License Agreement – Permissive – Version 2.0

## Text

- Canonical URL: https://cdla.dev/permissive-2-0/ (retrieved 2026-12-15).
- Publisher: Linux Foundation (Community Data License Agreement project). SPDX id
  `CDLA-Permissive-2.0`.

## Conditions

Grant, section 1.1:

> 1.1. A Data Recipient may use, modify, and share the Data made available by Data Provider(s)
> under this agreement if that Data Recipient follows the terms of this agreement.

The only condition, section 2.1:

> 2.1. A Data Recipient may share Data, with or without modifications, so long as the Data
> Recipient makes available the text of this agreement with the shared Data.

Results, section 3.1:

> 3.1. This agreement does not impose any restriction or obligations with respect to the use,
> modification, or sharing of Results.

with "Results" defined (5.4) as "any outcome obtained by computational analysis of Data, including
for example machine learning models and models' insights."

https://cdla.dev/permissive-2-0/ (retrieved 2026-12-15)

## Attribution-only?

Yes, and weaker than attribution: the single condition is to make the licence text available with
shared data. It does not require crediting the provider by name. That is a "keep a licence notice"
condition, which the README places in the `attribution` family.

## Share-alike?

No.

## Other conditions

None. Section 4 is a warranty disclaimer and liability limit. The agreement is framed as a
contract between provider and recipient ("Data Provider(s) and Data Recipient(s) agree as
follows"), which changes nothing for placewise.

## Required notice

The licence requires the *text* of the agreement, not only a link. A pack must ship it, for example
as a `LICENSES/CDLA-Permissive-2.0.txt` file next to ATTRIBUTION.md, and ATTRIBUTION.md should
say:

```
<dataset name>, <provider>, <URL>. Made available under the Community Data License Agreement –
Permissive – Version 2.0 (CDLA-Permissive-2.0): https://cdla.dev/permissive-2-0/
The full text of the agreement is included in this pack at <path to the licence text>.
```

Crediting the provider is not required but is placewise's practice for provenance.

## Compatibility

- Attribution-only packs: yes, provided the licence text file ships in the pack.
- `-sa` packs: yes, on the same basis.

## Verdict and reasoning

Accepted, family `attribution`. Use, modification and sharing are free; the only condition is to
make the agreement's text available with shared data.

## Sources using it

None yet. Candidate: the Overture Maps Foundation Places theme, released under
CDLA-Permissive-2.0. Other Overture themes carry other licences (some ODbL because they contain
OpenStreetMap data), so each theme's licence must be read separately.
