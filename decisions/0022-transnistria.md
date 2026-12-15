---
id: "0022"
title: Transnistria
status: proposed
places:
  - area:Transnistria
  - iso:MD-SN
views: [de_facto, RU]
labels:
  de_facto: "Moldova / the polygon's: Transnistria"
  RU: "Moldova / the polygon's: Transnistria"
focus: {lat: 47.2, lon: 29.4, zoom: 8}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0022: Transnistria

## Question

What does Transnistria (the self-administered left bank of the Dniester) answer?

## Places affected

- `area:Transnistria`, admin-1 `iso:MD-SN`. Quick-link: Transnistria.

## Current behaviour

- Every view (2026.11 packs, Tiraspol 46.84, 29.63): Moldova / **Bender** (the point falls in
  Natural Earth's Bender admin-1 polygon), `disputed` **not set**: Natural Earth's area has
  `ADM0_A3` MDA in every view, so no view disagrees ([0003](0003-disputed-flag.md)).

## Options considered

1. **Moldova, flagged** (proposed): country Moldova in every view, as Natural Earth and every
   government (Russia included) have it; `disputed` set, administrator "self-administered".
2. **A de facto unit "Transnistria"**: Natural Earth's default does not draw one (unlike Northern
   Cyprus or Somaliland), and no state recognises it.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Transnistria `ADM0_A3` MDA, `NOTE_BRK` "Self
  admin.; Claimed by Moldova"; no view differs.
- OSCE Mission to Moldova, https://moldova.osce.org/mission-to-moldova (retrieved 2026-12-15): the
  mission's mandate is "to facilitate the achievement of a lasting, comprehensive political
  settlement of the Transdniestrian conflict".
- Unicode CLDR 49 `en` subdivisions (see 0001): `mdsn` "Transnistria" (Moldova's
  administrative-territorial units of the left bank of the Dniester).

## Rule chosen

Natural Earth's de facto country; [0003](0003-disputed-flag.md) for the flag;
[0001](0001-default-english-labels.md) rule 3 for the admin-1 name.

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Transnistria's own
administration since 1992); placewise has no Transnistria unit (Natural Earth draws none), so the
country falls back to the recognised claimant, Moldova, flagged. Outcome unchanged.

## Rationale

placewise follows Natural Earth's de facto drawing, which keeps Transnistria in Moldova; the flag
tells the caller the ground is not under Moldova's control. Natural Earth's admin-1 splits the area
into Moldovan districts and Bender; the CLDR subdivision "Transnistria" (`MD-SN`) is the unit
Moldova itself uses for the left bank.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| every view | Moldova | as Natural Earth's polygon (Bender, `MD-SN` ...) | Transnistria | set |

## Open questions

- Consistency with Northern Cyprus and Somaliland, which Natural Earth draws as de facto units: keep
  Natural Earth's distinction (proposed), or make all self-administered areas de facto units?
