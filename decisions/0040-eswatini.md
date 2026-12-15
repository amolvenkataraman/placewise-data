---
id: "0040"
title: Eswatini
status: proposed
places:
  - iso:SZ
views: [de_facto]
labels:
  de_facto: "Eswatini"
focus: {lat: -26.5, lon: 31.5, zoom: 8}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0040: Eswatini

## Question

What is `iso:SZ`'s default English label: Eswatini, eSwatini or Swaziland?

## Places affected

- `iso:SZ`. Sandbox: naming questions.

## Current behaviour

"Eswatini" (placewise `COUNTRIES`; Natural Earth `NAME` "eSwatini", `NAME_EN` "Eswatini"; alias "Swaziland").

## Options considered

1. **"Eswatini"** (proposed): CLDR `en`, UN M49.
2. **"eSwatini"**: Natural Earth's capitalisation (the siSwati form).
3. **"Swaziland"**: the name before 2018; an alias.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `SZ` "Eswatini", `SZ-alt-variant` "Swaziland".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 748 "Eswatini".
- The UN's notice of the 2018 change could not be fetched (un.org returned 403).
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `SWZ` `NAME` "eSwatini", `NAME_EN` "Eswatini", `FORMAL_EN` "Kingdom of eSwatini".

## Rule chosen

[0001](0001-default-english-labels.md) rule 1.

## Rationale

CLDR and the UN agree, and the label is unchanged from today.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | n/a | n/a | Eswatini | n/a |

## Open questions

- None.
