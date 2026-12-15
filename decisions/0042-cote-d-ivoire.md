---
id: "0042"
title: Côte d'Ivoire
status: proposed
places:
  - iso:CI
views: [de_facto]
labels:
  de_facto: "Côte d'Ivoire"
focus: {lat: 7.5, lon: -5.5, zoom: 6}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0042: Côte d'Ivoire

## Question

What is `iso:CI`'s default English label, and with which apostrophe?

## Places affected

- `iso:CI`. Sandbox: naming questions.

## Current behaviour

"Côte d'Ivoire" with an ASCII apostrophe (placewise `COUNTRIES`, replacing Natural Earth's `NAME_EN` "Ivory Coast"; alias "Ivory Coast").

## Options considered

1. **"Côte d’Ivoire"** with U+2019 (CLDR verbatim, UN M49).
2. **"Côte d'Ivoire"** with U+0027 (proposed: today's label; what users type).
3. **"Ivory Coast"**: CLDR's variant and common English; the government asks for the French name in every language.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `CI` "Côte d’Ivoire" (U+2019), `CI-alt-variant` "Ivory Coast".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 384 "Côte d’Ivoire" (U+2019).
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `CIV` `NAME` "Côte d'Ivoire" (U+0027), `NAME_EN` "Ivory Coast", `FORMAL_EN` "Republic of Ivory Coast".

## Rule chosen

[0001](0001-default-english-labels.md) rule 1, with typographic apostrophes in CLDR strings folded to U+0027 (a mechanical normalisation like rule 1's "&" and "St.").

## Rationale

The name is not in question; the character is. placewise's labels and the other names in its packs use the ASCII apostrophe, and a label that differs from what users type invites mismatches in exact comparisons, even though search folds both. Folding is mechanical and reversible, so it belongs in the rule rather than in an override row.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | n/a | n/a | Côte d'Ivoire | n/a |

## Open questions

- Fold U+2019 to U+0027 in CLDR names (proposed), or keep CLDR's character? If folded, 0001 rule 1 gains a third normalisation. `CI` is the only CLDR 49 `en` territory name containing U+2019.
