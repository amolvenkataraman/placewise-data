---
id: "0020"
title: Palestine (the country label)
status: proposed
places:
  - iso:PS
views: [de_facto]
labels:
  de_facto: "Palestine"
focus: {lat: 31.9, lon: 35.2, zoom: 7}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0020: Palestine (the country label)

## Question

What is the default English label of `iso:PS`?

## Places affected

- `iso:PS` (Natural Earth `PSX`). Quick-link: Golan / West Bank / East Jerusalem / Gaza.

## Current behaviour

"Palestine" (Natural Earth `NAME_EN` "Palestine"; placewise's ISO-derived `COUNTRIES` row is
"Palestine" with "Palestine, State of" and "the State of Palestine" as aliases).

## Options considered

1. **"Palestine"** (proposed): CLDR's `-alt-short`, ISO 3166-1's short name in natural order,
   Natural Earth, today's label.
2. **"Palestinian Territories"**: CLDR's default value; a status descriptor (territories, not a
   state) and the CLDR form that takes the clearer position of the two.
3. **"State of Palestine"**: UN M49 and UN usage since 2012; formal, and a position in the other
   direction.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `PS`
  "Palestinian Territories", `PS-alt-short` "Palestine".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 275 "State of Palestine".
- UN General Assembly resolution 67/19 (29 November 2012),
  https://documents.un.org/api/symbol/access?s=A/RES/67/19&l=en&t=pdf (retrieved 2026-12-15):
  "Decides to accord to Palestine non-member observer State status in the United Nations".
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `PSX` `NAME` and `NAME_EN`
  "Palestine".

## Rule chosen

[0001](0001-default-english-labels.md) rule 2a: CLDR's `-alt-short` form where the default carries a
status descriptor.

## Rationale

"Palestine" is the name; "Palestinian Territories" and "State of Palestine" each add a status, in
opposite directions. The short form is neutral between them, is already what placewise shows, and is
CLDR's own short form. Both long forms are aliases.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | n/a | n/a | Palestine | n/a |

No view-specific label is proposed (the IL view's government uses neither long form as a map
label; not researched further).

## Open questions

- None.
