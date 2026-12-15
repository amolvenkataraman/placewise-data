---
id: "0003"
title: When `disputed` is set (India's unflagged holdings, and areas no view moves)
status: proposed
places:
  - "area:*"
  - area:Jammu and Kashmir
  - area:Arunachal Pradesh
  - area:Demchok
  - area:Near Om Parvat
  - area:Samdu Valleys
  - area:Tirpani Valleys
  - area:Bara Hotii Valleys
  - area:Junagadh and Manavadar
  - area:Abkhazia
  - area:South Ossetia
  - area:Transnistria
  - area:West of Essequibo River
  - area:Halayib Triangle
  - area:Abyei
views: [de_facto, CN, IN]
labels:
  de_facto: "every disputed area flagged, whoever holds it"
  CN: "Arunachal Pradesh: China / Tibet, flagged (was unflagged)"
  IN: "Arunachal Pradesh: India / Arunachal Pradesh, flagged"
focus: {lat: 27.08, lon: 93.61, zoom: 4}
points:
  - {name: "Arunachal Pradesh (Itanagar)", lat: 27.08, lon: 93.61}
  - {name: "Jammu and Kashmir (Srinagar)", lat: 34.0837, lon: 74.7973}
  - {name: "Demchok", lat: 32.887, lon: 79.318}
  - {name: "Samdu Valleys", lat: 32.0683, lon: 78.5873}
  - {name: "Tirpani Valleys", lat: 31.2541, lon: 79.1208}
  - {name: "Bara Hotii Valleys", lat: 30.7213, lon: 80.1167}
  - {name: "Near Om Parvat (Kalapani)", lat: 30.2167, lon: 80.99}
  - {name: "Junagadh and Manavadar (Junagadh)", lat: 21.5222, lon: 70.4579}
  - {name: "Abkhazia (Sukhumi)", lat: 43.0015, lon: 41.0234}
  - {name: "South Ossetia (Tskhinvali)", lat: 42.2257, lon: 43.9701}
  - {name: "Transnistria (Tiraspol)", lat: 46.8403, lon: 29.6433}
  - {name: "West of Essequibo River", lat: 6.0, lon: -59.5}
  - {name: "Halayib Triangle (Hala'ib)", lat: 22.22, lon: 36.64}
  - {name: "Abyei", lat: 9.596, lon: 28.436}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0003: When `disputed` is set

## Question

`Result.disputed` tells a caller that a point lies in contested ground. Should it be set for every
Natural Earth disputed area, whoever holds it and whatever view is applied? Today it is not, for
two reasons: India's holdings are exempt by policy (`UNFLAGGED_HOLDERS`), and an area that every
view gives to the same country carries no flag.

## Places affected

- `area:*`: all 99 Natural Earth disputed areas; listed above are those unflagged today.
- Quick-links: Kashmir, Arunachal, Kalapani/Lipulekh (India-held); Abkhazia/S. Ossetia,
  Transnistria, Essequibo, Hala'ib, Abyei (no view moves them).

## Current behaviour

- `UNFLAGGED_HOLDERS = frozenset({"IND"})`: "Disputed areas held by these units carry no
  `disputed` flag (owner policy: India-held areas are not reported as disputed; see
  docs/worldviews.md, open question)". Measured on the 2026.11 packs, this holds **even under a
  view that moves the area**: Itanagar under `CN` answers China with `disputed` unset.
- An area whose every view gives the same unit (or a Natural Earth unit that is not a country, so
  the lookup falls back to the country polygon) has no disagreement to report: Sukhumi (Abkhazia),
  Tiraspol (Transnistria), the Essequibo, Hala'ib and Abyei answer Georgia, Moldova, Guyana,
  Egypt and Sudan with `disputed` unset.
- Areas held by anyone else are flagged in every view (Gilgit, Muzaffarabad, Aksai Chin, Crimea,
  Kosovo, Western Sahara, Taiwan ...).

## Options considered

1. **Keep both exemptions**: India-held areas are never flagged, nor are areas no view moves.
   Asymmetric: Pakistan- and China-held parts of the same Kashmir dispute are flagged, India-held
   parts are not.
2. **Flag every Natural Earth disputed area, in every view** (chosen at G1). `disputed.claimants` lists
   the claimants Natural Earth's `NOTE_BRK` names even where no view column differs ("Admin. by
   Guyana; Claimed by Venezuela"), and `administered_by` the de facto holder.
3. **Flag only when the applied view's answer differs from de facto**: hides the dispute from
   default callers everywhere, which defeats the flag's purpose.

## Sources

- placewise `src/placewise/constants/worldviews.py` (`UNFLAGGED_HOLDERS`) and
  `docs/worldviews.md` ("`disputed`" section) at master `5fc97ae`; lookups against the 2026.11
  packs on 2026-12-15.
- Natural Earth 1:10m disputed areas, archived
  `naturalearth/2026-12-15/disputed_areas/ne_10m_admin_0_disputed_areas.zip` (SHA-256
  `a250c1cf8ab68898399928a1fa1d5c242eb4de6335cb51a7f7a7f12a9f3c8438`): `NOTE_BRK` per area,
  e.g. Arunachal Pradesh "Admin. by India; Claimed by China", Near Om Parvat "Admin. by India;
  Claimed by Nepal", Abkhazia "Self admin.; Claimed by Georgia", Transnistria "Self admin.;
  Claimed by Moldova", West of Essequibo River "Admin. by Guyana; Claimed by Venezuela", Halayib
  Triangle "Admin. by Egypt; Claimed by Sudan", Abyei "Admin. by Sudan; Claimed by South Sudan".

## Rule chosen

`disputed` is set for every point in a Natural Earth disputed area (and any area an entry here
adds), in every view, with the area's name in the applied view, its claimants and its de facto
administrator. The holder does not matter. `UNFLAGGED_HOLDERS` is retired.

## Rationale

The flag is a fact about the ground ("someone contests this"), not a judgement on who is right; a
neutral library reports it the same way for every holder. Flagging India-held Kashmir does not
change India's answer: under the `IN` view and de facto the country and admin-1 stay India and
Ladakh / Jammu and Kashmir / Arunachal Pradesh. The exemption was recorded as "owner policy" with
an open question; the maintainer settled it at gate G1 (2026-12-15, answer 2: "Flag every
disputed area regardless of holder"), retiring the India exception and `UNFLAGGED_HOLDERS`.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | unchanged | unchanged | unchanged | set in every disputed area |

## Open questions

- None. (Settled at G1: `UNFLAGGED_HOLDERS` is retired; placewise drops the table when the
  worldview tables move to data, amolvenkataraman/placewise-data#8.)
