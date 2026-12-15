---
id: "0034"
title: Persian Gulf / Arabian Gulf
status: proposed
places:
  - water:Persian Gulf
views: [de_facto, SA]
labels:
  de_facto: "Persian Gulf (Arabian Gulf)"
  SA: "Arabian Gulf"
focus: {lat: 27.0, lon: 51.5, zoom: 5}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0034: Persian Gulf / Arabian Gulf

## Question

What is the gulf between the Arabian Peninsula and Iran called by default and per view?

## Places affected

- `water:Persian Gulf` (Natural Earth marine area). Quick-link: Europe, Middle East, Africa,
  Persian/Arabian Gulf.

## Current behaviour

"Persian Gulf" under every view (Natural Earth's marine-area name).

## Options considered

1. **Dual name by default, "Persian Gulf (Arabian Gulf)"; "Arabian Gulf" under the Arab views**
   (chosen at G1).
2. **"Persian Gulf" alone by default**: UN editorial practice, IHO S-23 (1953) and the US BGN; the
   name Arab coastal states reject.
3. **"The Gulf"**: the short form some governments and organisations use to avoid the dispute;
   ambiguous on a map (the Gulf of Oman, the Gulf of Aden, the Gulf of Mexico).

## Sources

- UN Secretariat editorial directive ST/CS/SER.A/29, *Use of the terms "Persian Gulf" and
  "Shatt al-Arab"* (10 January 1990),
  https://documents.un.org/api/symbol/access?s=ST/CS/SER.A/29&l=en&t=pdf (retrieved 2026-12-15):
  "The term 'Persian Gulf' is used ... as the standard geographical designation for the body of
  water lying between the Arabian Peninsula and the Islamic Republic of Iran".
- UN Secretariat editorial directive ST/CS/SER.A/29/Add.2, *Use of the term "Persian Gulf" -
  Addendum* (18 August 1994),
  https://documents.un.org/api/symbol/access?s=ST/CS/SER.A/29/Add.2&l=en&t=pdf (retrieved
  2026-12-15): "The full term 'Persian Gulf' should be used in every case instead of the shorter
  term 'Gulf'".
- UNGEGN resolution III/20 (see [0001](0001-default-english-labels.md#sources)): where countries
  sharing a feature do not agree, "the name used by each of the countries concerned will be
  accepted".
- IHO, *Historic Outcomes at 2026 Assembly* (4 May 2026), https://iho.int/en/historic-outcomes-at-2026-assembly-new-leadership-new-structures-and-global-standards
  (retrieved 2026-12-15): S-130 identifies sea areas by number, leaving names to each country.
- Natural Earth's views (see 0001): the Arab governments with a view are SA, EG, MA and PS.

## Rule chosen

[0001](0001-default-english-labels.md) rule 6 (dual names for water bodies whose coastal states
have long disagreed on the name, the most widely used English name first) and rule 7 (a view's
government's official geographic name under its view). G1 answer 4: "Persian Gulf (Arabian Gulf)"
is dual by default.

## Rationale

The name is contested between the coastal states on each side. "Persian Gulf" is the name of the
UN Secretariat, the 1953 IHO limits and most English references, so it comes first; the Arab
states' "Arabian Gulf" follows in parentheses, as UNGEGN III/20 asks when the states concerned do
not agree. Under the Arab governments' views the Arabian name alone is shown. There is no IR view in
Natural Earth; if one is added it shows "Persian Gulf".

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | n/a (water) | n/a | Persian Gulf (Arabian Gulf) | not set |
| `SA`, `EG`, `MA`, `PS` | n/a | n/a | Arabian Gulf | not set |

Views not listed answer as `de_facto`. Both names are aliases everywhere.

## Open questions

- Default name: settled at G1 (dual, "Persian Gulf (Arabian Gulf)").
- Which views count as "Arab views": SA, EG, MA, PS (proposed: Natural Earth's views whose
  government is a member of the Arab League). The PS view's government (the Palestinian Authority)
  is assumed to use "Arabian Gulf"; no source was fetched for it or for any Arab government's
  usage in this batch.
