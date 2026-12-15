---
id: "0014"
title: Crimea (and the other Russian-occupied areas of Ukraine)
status: proposed
places:
  - area:Crimea
  - iso:UA-43
  - iso:UA-40
  - area:Donetsk People's Republic
  - area:Luhansk People's Republic
  - iso:UA-14
  - iso:UA-09
  - iso:UA-23
  - iso:UA-65
views: [de_facto, RU, UA]
labels:
  de_facto: "Crimea: Russia / Crimea; Donetsk, Luhansk, Zaporizhzhia, Kherson: Ukraine / the oblast"
  RU: "Crimea and the four oblasts: Russia"
  UA: "Crimea and the four oblasts: Ukraine"
focus: {lat: 44.952, lon: 34.102, zoom: 5}
points:
  - {name: "Crimea (Simferopol)", lat: 44.952, lon: 34.102}
  - {name: "Sevastopol", lat: 44.6, lon: 33.52}
  - {name: "Donetsk People's Republic (Donetsk)", lat: 48.0159, lon: 37.8028}
  - {name: "Luhansk People's Republic (Luhansk)", lat: 48.574, lon: 39.3078}
  - {name: "Zaporizhzhia, occupied (Melitopol)", lat: 46.8489, lon: 35.3675}
  - {name: "Kherson, occupied (Nova Kakhovka)", lat: 46.755, lon: 33.348}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0014: Crimea, and the other Russian-occupied areas of Ukraine

## Question

What do Crimea and Sevastopol answer by default and per view, and what do the areas of Donetsk,
Luhansk, Zaporizhzhia and Kherson oblasts occupied by Russia since 2022 answer, while placewise's
boundaries predate 2022? The two are the worked examples of
[0043](0043-default-assignment-of-disputed-areas.md).

## Places affected

- `area:Crimea` (Natural Earth "Crimea", `NAME_EN` "Crimean Peninsula"), admin-1 `iso:UA-43`
  (Autonomous Republic of Crimea) and `iso:UA-40` (Sevastopol); Natural Earth's 2014-era areas
  "Donetsk People's Republic" and "Luhansk People's Republic"; admin-1 `iso:UA-14` (Donetsk),
  `iso:UA-09` (Luhansk), `iso:UA-23` (Zaporizhzhia), `iso:UA-65` (Kherson). Quick-link: Crimea and
  occupied Ukraine.

## Current behaviour

- Crimea, de facto (2026.11 packs, Simferopol 44.95, 34.1): **Russia** / Crimea (`iso:UA-43`),
  `disputed` "Crimea"; `RU` the same. Every other view: Ukraine / Crimea. The `disputed` flag is
  also set because the admin-1 is coded for Ukraine while the point lies in Russia (the "Crimea's
  existing suppression of `iso:UA-43`" named in amolvenkataraman/placewise#20).
- Donetsk city (48.0, 37.8): **Ukraine** / Donets'k under every view, `disputed` not set: Natural
  Earth's "Donetsk People's Republic" area has `ADM0_A3` UKR (only `RU` gives its own unit, `C02`),
  and Natural Earth 5.1.1 (2022) draws no line for the occupation that followed February 2022.

## Options considered

1. **Crimea: de facto Russia, every view but RU Ukraine** (current, kept at G1), admin-1
   "Crimea" / "Sevastopol" under both.
2. **Crimea: de facto Ukraine**: contradicts the de facto rule (Russia has administered it since
   2014) and every other de facto answer placewise gives.
3. **Occupied areas beyond Crimea, de facto Russia**: needs a line of control under a licence
   placewise accepts and that is updated as the front moves; none is in the lockfile. Rejected at
   G1 on principle too: the dispute is fragile, so de facto leans to the longer claim (0043).
4. **Occupied areas beyond Crimea, de facto Ukraine, flagged; RU view Russia** (chosen at G1):
   keep the country, set `disputed` with claimant Russia and administrator "Russia (in part)"
   over the four oblasts Russia claims (whole admin-1 polygons, so no new geometry is needed);
   the RU view answers Russia there.

## Sources

- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Crimea `ADM0_A3` RUS, `NOTE_BRK` "Admin. by
  Russia; Claimed by Ukraine", `UKR` in all 30 views but RU; "Donetsk People's Republic" and
  "Luhansk People's Republic" `ADM0_A3` UKR, `NOTE_BRK` "Self admin.; Claimed by Ukraine", `C02` /
  `C03` under RU.
- UN General Assembly resolution 68/262, *Territorial integrity of Ukraine* (Distr. 1 April 2014),
  https://documents.un.org/api/symbol/access?s=A/RES/68/262&l=en&t=pdf (retrieved 2026-12-15): the
  referendum "on 16 March 2014, having no validity, cannot form the basis for any alteration of the
  status of the Autonomous Republic of Crimea".
- UN General Assembly resolution ES-11/4 (12 October 2022),
  https://documents.un.org/api/symbol/access?s=A/RES/ES-11/4&l=en&t=pdf (retrieved 2026-12-15,
  SHA-256 `5e4b62e23e16664cd3fef53772fdff452ab705aa7c0be6d0203c81250f92f1d6`): the four regions
  "in part, are or have been under the temporary military control of the Russian Federation".
- Unicode CLDR 49 `en` subdivisions (see 0001): `ua43` "Crimea", `ua40` "Sevastopol"; `ua14`
  "Donechchyna", `ua09` "Luhanshchyna", `ua23` "Zaporizhzhya", `ua65` "Khersonshchyna".
- Maintainer's answers to gate G1 (2026-12-15), answer 5.

## Rule chosen

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Crimea, Russia
since 2014); the longer claim for fragile disputes (the post-2022 areas, Ukraine). Views follow
Natural Earth, and the RU view answers Russia's claim to the four oblasts, which Natural Earth does
not draw. [0001](0001-default-english-labels.md) rule 3 for the admin-1 names ("Crimea",
"Sevastopol" under every view: Russia's "Republic of Crimea" is an alias) and rule 4 for the area
names: Natural Earth's "Donetsk People's Republic" and "Luhansk People's Republic" are a
claimant's state names, so the areas are shown as "Donetsk" and "Luhansk".

## Rationale

Crimea's answers are the existing ones: Russia has administered it without interruption since
2014 and the front has not reached it, so the dispute is stable and de facto answers the
administrator; 30 of Natural Earth's 31 views and the UN General Assembly hold it to be Ukraine,
and those views say so. The admin-1 keeps the ISO 3166-2:UA ids in every view because ISO
3166-2:RU has no code for it and ids are keys, not claims.

The areas occupied since 2022 are the opposite case: the front still moves, so the dispute is
fragile and de facto leans to the longer claim, Ukraine's (the oblasts were Ukraine's before
2022). The maintainer set this at G1 (answer 5). It also matches what placewise can draw: no
licensed, maintained line of control exists, but the four oblasts are whole admin-1 polygons, so
flagging them and answering Russia under RU needs no new geometry. Flagging the whole oblasts
(including the parts Ukraine holds) is right under [0003](0003-disputed-flag.md): Russia claims
all four in full, and the RU view moves all four.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Russia | Crimea / Sevastopol | Crimea | set |
| `RU` | Russia | Crimea / Sevastopol | Crimea | set |
| `UA` and every other view | Ukraine | Crimea / Sevastopol | Crimea | set |

Donetsk, Luhansk, Zaporizhzhia and Kherson oblasts (including Natural Earth's DPR/LPR areas):

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Ukraine | the oblast | Donetsk / Luhansk / Zaporizhzhia / Kherson | set (claimant Russia; administered in part by Russia) |
| `RU` | Russia | none ([0002](0002-views-and-admin1-under-a-view.md)) | as `de_facto` | set |
| `UA` and every other view | Ukraine | the oblast | as `de_facto` | set |

## Open questions

- Settled at G1: post-2022 areas Ukraine de facto, flagged; RU view Russia; Crimea Russia de facto.
- Changed by [0043](0043-default-assignment-of-disputed-areas.md)'s rule, so listed under "Needs a
  closer look": the RU view answers Russia for the **whole** of the four oblasts (Russia's claim,
  and the only form placewise can draw without a line of control), not only the occupied parts.
  Confirm, or answer Russia under RU only inside Natural Earth's DPR/LPR areas?
- The flagged areas' names: "Donetsk" / "Luhansk" / "Zaporizhzhia" / "Kherson" (proposed), while
  CLDR's admin-1 forms are "Donechchyna", "Luhanshchyna", "Zaporizhzhya", "Khersonshchyna" (a CLDR
  question for all Ukrainian oblasts under 0001 rule 3, not decided here).
