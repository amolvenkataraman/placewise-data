---
id: "0038"
title: Czechia
status: proposed
places:
  - iso:CZ
views: [de_facto]
labels:
  de_facto: "Czechia"
focus: {lat: 49.8, lon: 15.5, zoom: 6}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0038: Czechia

## Question

What is `iso:CZ`'s default English label: Czechia or Czech Republic?

## Places affected

- `iso:CZ`. Sandbox: naming questions.

## Current behaviour

"Czechia" (placewise `COUNTRIES`, replacing Natural Earth's `NAME_EN` "Czech Republic"; alias "Czech Republic").

## Options considered

1. **"Czechia"** (proposed): CLDR `en`, UN M49, the short name the Czech government registered with the UN in 2016.
2. **"Czech Republic"**: CLDR's variant and the formal name; still common in English.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `CZ` "Czechia", `CZ-alt-variant` "Czech Republic".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 203 "Czechia".
- Ministry of Foreign Affairs of the Czech Republic, *Short country name "Česko"/"Czechia" to be
  entered in UN databases* (21 April 2016),
  https://mzv.gov.cz/jnp/en/issues_and_press/factsheets/x2016_04_21_the_completion_of_translations_of_the.html
  (retrieved 2026-12-15): "it will be entered in the UN databases of country names."
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `CZE` `NAME` "Czechia", `NAME_EN` "Czech Republic".

## Rule chosen

[0001](0001-default-english-labels.md) rule 1.

## Rationale

CLDR's default is the country's own registered short name, and today's label already. "Czech Republic" stays an alias.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | n/a | n/a | Czechia | n/a |

## Open questions

- None.
