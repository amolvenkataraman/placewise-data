---
id: "0024"
title: Falkland Islands / Islas Malvinas (and South Georgia, South Sandwich Islands)
status: proposed
places:
  - iso:FK
  - area:Falkland Is.
  - iso:GS
  - area:S. Georgia
  - area:S. Sandwich Is.
  - iso:AR-V
views: [de_facto, AR, GB]
labels:
  de_facto: "Falkland Islands / Falkland Islands: Falkland Islands"
  AR: "Argentina / Tierra del Fuego: Malvinas Islands"
  GB: "Falkland Islands / Falkland Islands: Falkland Islands"
focus: {lat: -51.75, lon: -59.0, zoom: 6}
points:
  - {name: "Falkland Islands (Stanley)", lat: -51.6977, lon: -57.8517}
  - {name: "South Georgia (Grytviken)", lat: -54.2811, lon: -36.5092}
  - {name: "South Sandwich Islands", lat: -58.4367, lon: -26.3247}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0024: Falkland Islands / Islas Malvinas

## Question

What are the Falkland Islands called, by default and under the AR view, and what do they (and
South Georgia and the South Sandwich Islands) answer under AR?

## Places affected

- `iso:FK` (Natural Earth `FLK`), `area:Falkland Is.`; `iso:GS`, `area:S. Georgia`,
  `area:S. Sandwich Is.`; Argentina's admin-1 `iso:AR-V` (Tierra del Fuego, which Argentina's
  claim attaches them to). Quick-link: Falklands/Malvinas.

## Current behaviour

- De facto (2026.11 packs, Stanley -51.69, -57.86): Falkland Islands / Falkland Islands, `disputed`
  "Falkland Is.".
- `AR`: **Argentina** / Falkland Islands (the territory's own admin-1 under Argentina), with the
  English name.

## Options considered

Default name:
1. **"Falkland Islands"** (chosen at G1): CLDR `en` default, the administering power's and the
   islanders' name.
2. **"Falkland Islands (Malvinas)"**: UN M49 and UN usage; CLDR's variant is "Falkland Islands
   (Islas Malvinas)". A dual name, as for contested seas.

AR-view name:
3. **"Malvinas Islands"** (chosen at G1): the English form Argentina's government uses.
4. **"Islas Malvinas"**: the Spanish name, also used in English text.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `FK`
  "Falkland Islands", `FK-alt-variant` "Falkland Islands (Islas Malvinas)". CLDR 49 subdivisions:
  `arv` "Tierra del Fuego".
- UN Statistics Division, M49, https://unstats.un.org/unsd/methodology/m49/ (retrieved
  2026-12-15): 238 "Falkland Islands (Malvinas)".
- UN Special Committee on Decolonization, report for 2024 (A/79/23),
  https://documents.un.org/doc/undoc/gen/n24/203/12/pdf/n2420312.pdf (retrieved 2026-12-15):
  chapter "XII. Falkland Islands (Malvinas)".
- Consulate General of Argentina in New York, *The Question of the Malvinas Islands in the United
  Nations*, https://cnyor.cancilleria.gob.ar/en/node/4742 (retrieved 2026-12-15): "The Malvinas
  Islands case is one of the forms of colonialism that must be ended."
- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in 0001): `FLK` `NAME_LONG`
  "Falkland Islands / Malvinas", `NOTE_ADM0` "U.K."; areas Falkland Is., S. Georgia, S. Sandwich
  Is. `NOTE_BRK` "Admin. by U.K.; Claimed by Argentina", `ARG` under AR only.

## Rule chosen

[0001](0001-default-english-labels.md) rule 1 (CLDR `en` default) and rule 7 (the view's
government's official geographic name under its view, G1 answer 3, which names "Malvinas Islands"
as its example); rule 5 (islands take the administrator's name by default, G1 answer 4). Islands
are not water bodies: the dual-name rule (6) does not apply.
[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (British
administration since 1833, restored in 1982), so de facto the Falkland Islands.

## Rationale

CLDR's default is the name used by the islands' administration and population and by nearly all
English text; the Argentine name is shown to callers who ask for Argentina's view, in the English
form Argentina's government uses, and is an alias everywhere. Under AR, the admin-1 is the
Argentine province the claim attaches the islands to.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Falkland Islands | Falkland Islands | Falkland Islands | set |
| `AR` | Argentina | Tierra del Fuego (`iso:AR-V`) | Malvinas Islands | set |

South Georgia and the South Sandwich Islands: de facto `iso:GS`, CLDR name "South Georgia & South
Sandwich Islands" normalised by 0001 to "South Georgia and South Sandwich Islands"; under AR:
Argentina / Tierra del Fuego, names "South Georgia" / "South Sandwich Islands" (Argentina's
"Georgias del Sur" / "Sandwich del Sur" as aliases).

## Open questions

- Default and AR-view labels: settled at G1 ("Falkland Islands"; AR "Malvinas Islands").
- AR-view admin-1 Tierra del Fuego: proposed from Argentina's provincial law; that law was not
  fetched for this batch. Cite before approval, or answer none?
