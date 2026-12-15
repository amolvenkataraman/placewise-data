---
id: "0037"
title: North Macedonia
status: proposed
places:
  - iso:MK
views: [de_facto]
labels:
  de_facto: "North Macedonia"
focus: {lat: 41.6, lon: 21.7, zoom: 7}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0037: North Macedonia

## Question

What is `iso:MK`'s default English label?

## Places affected

- `iso:MK`. Sandbox: naming questions.

## Current behaviour

"North Macedonia" (Natural Earth `NAME_EN` "North Macedonia"; placewise `COUNTRIES` "North Macedonia", alias "Macedonia").

## Options considered

1. **"North Macedonia"** (proposed): CLDR `en`, UN M49, the name both parties agreed in 2018.
2. **"Macedonia"**: the former short name; an alias only (Greece objected to it for 27 years, and it is also the name of a Greek region).

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `MK` "North Macedonia", no alternative forms.
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 807 "North Macedonia".
- *Final Agreement for the settlement of the differences as described in the United Nations
  Security Council resolutions 817 (1993) and 845 (1993) ...* (the Prespa Agreement), signed 17
  June 2018, UNTS registration No. 55707,
  https://treaties.un.org/doc/Publication/UNTS/No%20Volume/55707/Part/I-55707-0800000280544ac1.pdf
  (retrieved 2026-12-15; the English pages are scanned images, quoted from the French text): "Le
  nom officiel de la deuxième Partie est « République de Macédoine du Nord »".
- Natural Earth 1:10m countries, archived (SHA-256 in 0001): `MKD` `NAME_EN` "North Macedonia", `FORMAL_EN` "Republic of North Macedonia".

## Rule chosen

[0001](0001-default-english-labels.md) rule 1.

## Rationale

CLDR, the UN, Natural Earth and both governments concerned agree; no view-specific name is needed, since Greece, the party that objected to the old name, uses the new one under the agreement. Recorded because it was a naming dispute until 2019 and is a Sandbox quick-link question.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | n/a | n/a | North Macedonia | n/a |

## Open questions

- None.
