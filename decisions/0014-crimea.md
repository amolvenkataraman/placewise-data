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
views: [de_facto, RU, "*"]
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0014: Crimea, and the other Russian-occupied areas of Ukraine

## Question

What do Crimea and Sevastopol answer by default and per view, and what do they and the other
Russian-occupied areas of Ukraine answer while placewise's boundaries predate 2022?

## Places affected

- `area:Crimea` (Natural Earth "Crimea", `NAME_EN` "Crimean Peninsula"), admin-1 `iso:UA-43`
  (Autonomous Republic of Crimea) and `iso:UA-40` (Sevastopol); Natural Earth's 2014-era areas
  "Donetsk People's Republic" and "Luhansk People's Republic". Quick-link: Crimea and occupied
  Ukraine.

## Current behaviour

- Crimea, de facto (2026.11 packs, Simferopol 44.95, 34.1): **Russia** / Crimea (`iso:UA-43`),
  `disputed` "Crimea"; `RU` the same. Every other view: Ukraine / Crimea. The `disputed` flag is
  also set because the admin-1 is coded for Ukraine while the point lies in Russia (the "Crimea's
  existing suppression of `iso:UA-43`" named in amolvenkataraman/placewise#20).
- Donetsk city (48.0, 37.8): **Ukraine** / Donets'k under every view, `disputed` not set: Natural
  Earth's "Donetsk People's Republic" area has `ADM0_A3` UKR (only `RU` gives its own unit, `C02`),
  and Natural Earth 5.1.1 (2022) draws no line for the occupation that followed February 2022.

## Options considered

1. **Crimea: de facto Russia, every view but RU Ukraine** (current, proposed to keep), admin-1
   "Crimea" / "Sevastopol" under both.
2. **Crimea: de facto Ukraine**: contradicts the de facto rule (Russia has administered it since
   2014) and every other de facto answer placewise gives.
3. **Occupied areas beyond Crimea, de facto Russia**: needs a line of control under a licence
   placewise accepts and that is updated as the front moves; none is in the lockfile.
4. **Occupied areas beyond Crimea, de facto Ukraine, flagged** (proposed until a source exists):
   keep the country, set `disputed` with administrator "Russia (occupied)" for Natural Earth's
   DPR/LPR areas.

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
- Unicode CLDR 49 `en` subdivisions (see 0001): `ua43` "Crimea", `ua40` "Sevastopol".

## Rule chosen

De facto is who administers the ground; views follow Natural Earth; [0001](0001-default-english-labels.md)
rule 3 for the admin-1 names ("Crimea", "Sevastopol" under every view: Russia's "Republic of
Crimea" is an alias).

## Rationale

Crimea's answers are the existing ones and match the rule used everywhere else: Russia holds it,
30 of Natural Earth's 31 views and the UN General Assembly hold it to be Ukraine. The admin-1 keeps
the ISO 3166-2:UA ids in every view because ISO 3166-2:RU has no code for it and ids are keys,
not claims. For the areas occupied since 2022, placewise has no licensed, maintained line, so it
cannot answer Russia there; it should at least flag the ground, which today it does not.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Russia | Crimea / Sevastopol | Crimea | set |
| `RU` | Russia | Crimea / Sevastopol | Crimea | set |
| every other view | Ukraine | Crimea / Sevastopol | Crimea | set |

DPR/LPR areas: Ukraine / the Ukrainian oblast under every view but RU (RU: Russia, no admin-1),
`disputed` set, administrator Russia.

## Open questions

- Occupied Ukraine beyond Crimea: accept "Ukraine, flagged" until a licensed line of control is
  found (amolvenkataraman/placewise-data#9), or answer Russia de facto inside Natural Earth's
  2014-era DPR/LPR areas only?
- Russia's 2022 claimed annexation of four oblasts: should the RU view answer Russia for the whole
  of Donetsk, Luhansk, Zaporizhzhia and Kherson oblasts (Russia's claim), which needs no new
  geometry (whole admin-1 polygons)? Proposed: yes, as a view-only assignment, if approved.
