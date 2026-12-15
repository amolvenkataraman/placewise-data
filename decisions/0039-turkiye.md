---
id: "0039"
title: Türkiye
status: proposed
places:
  - iso:TR
views: [de_facto]
labels:
  de_facto: "Türkiye"
focus: {lat: 39.0, lon: 35.2, zoom: 5}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0039: Türkiye

## Question

What is `iso:TR`'s default English label: Türkiye or Turkey?

## Places affected

- `iso:TR`. Sandbox: naming questions.

## Current behaviour

"Türkiye" (placewise `COUNTRIES`, following ISO's 2022 change, replacing Natural Earth's `NAME_EN` "Turkey"; aliases "Turkey", "Republic of Turkey", "Republic of Türkiye").

## Options considered

1. **"Türkiye"** (proposed): CLDR `en` default, UN M49, ISO 3166-1, the government's requested English name since 2022.
2. **"Turkey"**: CLDR's variant; still the more common form in general English text and in Natural Earth.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `TR` "Türkiye", `TR-alt-variant` "Turkey".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 792 "Türkiye".
- The UN's own notice of the change (2022) could not be fetched (un.org returned 403); M49 above
  shows the result.
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `TUR` `NAME` and `NAME_EN` "Turkey", `FORMAL_EN` "Republic of Turkey".

## Rule chosen

[0001](0001-default-english-labels.md) rule 1.

## Rationale

CLDR's default, the UN and ISO all use "Türkiye", and so does placewise today. The maintainer's "standard usage" principle could argue for "Turkey", which remains common in English prose; but the locked rule takes CLDR's default unless it carries a descriptor, and "Türkiye" is a name, not a descriptor. "Turkey" stays an alias, and search folds "ü" so "Turkiye" matches too.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | n/a | n/a | Türkiye | n/a |

## Open questions

- "Türkiye" (CLDR, proposed) or an override to "Turkey" (common usage)? Proposed: no override.
