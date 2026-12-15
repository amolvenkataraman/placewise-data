---
id: "0041"
title: Myanmar / Burma
status: proposed
places:
  - iso:MM
views: [de_facto]
labels:
  de_facto: "Myanmar"
focus: {lat: 21.0, lon: 96.0, zoom: 5}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0041: Myanmar / Burma

## Question

What is `iso:MM`'s default English label: Myanmar, Burma, or CLDR's "Myanmar (Burma)"? Does the US view say "Burma"?

## Places affected

- `iso:MM`. Sandbox: naming questions.

## Current behaviour

"Myanmar" (placewise `COUNTRIES` and Natural Earth `NAME_EN`; aliases "Republic of Myanmar", "Burma").

## Options considered

1. **"Myanmar"** (proposed): CLDR's `-alt-short`, UN M49, ISO 3166-1, Natural Earth, today's label.
2. **"Myanmar (Burma)"**: CLDR's default; a disambiguating gloss, not a name.
3. **"Burma"**: the US government's usage; a US-view name?

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `MM` "Myanmar (Burma)", `MM-alt-short` "Myanmar".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 104 "Myanmar".
- US Department of State, Office of the Historian, *Burma*, https://history.state.gov/countries/burma
  (retrieved 2026-12-15): the US government's country page uses "Burma" (the State Department's
  main site refused automated fetches).
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `MMR` `NAME_EN` "Myanmar", `FORMAL_EN` "Republic of the Union of Myanmar".

## Rule chosen

[0001](0001-default-english-labels.md) rule 2a (CLDR's `-alt-short` where the default carries a gloss); rule 7 limits view names to places a view's government contests or renamed.

## Rationale

"Myanmar" is the country's official English name, used by the UN, ISO and most references; CLDR's parenthesis is a pointer for readers who know the old name, which search gives through the alias. A US-view "Burma" is not proposed: it is a stylistic choice of one government for an uncontested country, and view names are reserved for contested places (0001 rule 6); allowing it would open every exonym preference of every view.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | n/a | n/a | Myanmar | n/a |

## Open questions

- US view "Burma" (not proposed)? G1 answer 3 lets a view use its government's official
  geographic name, but its examples are all places that government contests or renamed, and 0001
  rule 7 keeps that limit; "Burma" would widen it to a country the US neither contests nor renamed.
