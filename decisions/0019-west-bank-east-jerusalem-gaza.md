---
id: "0019"
title: West Bank, East Jerusalem and Gaza
status: proposed
places:
  - iso:PS
  - area:West Bank
  - area:Gaza
  - area:East Jerusalem
  - area:No Man's Land (Jerusalem)
  - area:No Man's Land (Fort Latrun)
  - area:Mount Scopus
  - area:Israel
views: [de_facto, PS, PK, IL]
labels:
  de_facto: "West Bank, Gaza: Palestine; East Jerusalem: Israel / Jerusalem District"
  PS: "West Bank, Gaza, East Jerusalem: Palestine"
  PK: "Palestine, including Natural Earth's area \"Israel\""
  IL: "West Bank, Gaza: Palestine; East Jerusalem: Israel / Jerusalem District"
focus: {lat: 31.795, lon: 35.232, zoom: 7}
points:
  - {name: "East Jerusalem (Sheikh Jarrah)", lat: 31.795, lon: 35.232}
  - {name: "West Bank (Ramallah)", lat: 31.9038, lon: 35.2034}
  - {name: "Gaza (Gaza City)", lat: 31.5017, lon: 34.4668}
  - {name: "No Man's Land (Jerusalem)", lat: 31.7673, lon: 35.2292}
  - {name: "No Man's Land (Fort Latrun)", lat: 31.8678, lon: 35.0155}
  - {name: "Mount Scopus", lat: 31.7935, lon: 35.2462}
  - {name: "Natural Earth's area \"Israel\" (Tel Aviv)", lat: 32.0853, lon: 34.7818}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0019: West Bank, East Jerusalem and Gaza

## Question

What do the West Bank, Gaza and East Jerusalem answer by default and per view? (The country's
name is [0020](0020-palestine-name.md).)

## Places affected

- `iso:PS` (Natural Earth `PSX`), `area:West Bank`, `area:Gaza`, `area:East Jerusalem`, the
  Jerusalem no man's land, Latrun and Mount Scopus areas, and Natural Earth's area "Israel" (which
  PK SA ID BD give to Palestine). Quick-link: Golan / West Bank / East Jerusalem / Gaza.

## Current behaviour

- De facto (2026.11 packs): Ramallah → Palestine / West Bank; Gaza → Palestine / Gaza Strip; East
  Jerusalem (31.78, 35.235) → **Israel** / Jerusalem, `disputed` "East Jerusalem". The West Bank and
  Gaza points carry no `disputed` flag.
- `PK`, `PS`, `SA`, `ID`, `BD` (Natural Earth `PSX` for East Jerusalem): Palestine / Jerusalem
  (the Israeli district under Palestine). Under PK, SA and BD, Natural Earth also gives `PSX` for
  its whole "Israel" area.

## Options considered

1. **De facto as Natural Earth draws it** (proposed): West Bank and Gaza in Palestine, East
   Jerusalem in Israel (Israel administers it as part of its Jerusalem District); the views that
   give Palestine answer Palestine with no admin-1 (0002).
2. **De facto Israel for Area C of the West Bank**: closer to who administers the ground, but
   Natural Earth's 1:10m data has no Oslo-area polygons; not possible without a new source.
3. **East Jerusalem de facto Palestine**: contradicts who administers it.

## Sources

- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): `PSX` `NAME` "Palestine", `FORMAL_EN` "West Bank
  and Gaza", `SOVEREIGNT` "Israel", `TYPE` "Indeterminate"; areas West Bank and Gaza `ADM0_A3`
  PSX (UN and WB columns only differ); East Jerusalem, No Man's Land (Jerusalem), No Man's Land
  (Fort Latrun) `ADM0_A3` ISR, `NOTE_BRK` "Admin. By Israel; Claimed by Palestine", `PSX` in PK PS
  SA ID BD; Mount Scopus `PSX` in PK ID BD; area "Israel" `PSX` in PK SA ID BD.
- UN General Assembly resolution 67/19 (29 November 2012),
  https://documents.un.org/api/symbol/access?s=A/RES/67/19&l=en&t=pdf (retrieved 2026-12-15):
  "Decides to accord to Palestine non-member observer State status in the United Nations".

## Rule chosen

De facto as Natural Earth draws it; Natural Earth's views; [0002](0002-views-and-admin1-under-a-view.md);
[0003](0003-disputed-flag.md) (West Bank and Gaza are Natural Earth disputed areas, so they are
flagged).

[0043](0043-default-assignment-of-disputed-areas.md): the West Bank and East Jerusalem are stable
(the 1967 line of control; Palestinian administration of Areas A and B since the 1990s); Gaza is
fragile since 2023, and Palestine is the only claimant of sovereignty there, so the longer claim
gives Palestine too. Outcome unchanged.

## Rationale

Natural Earth's de facto drawing is the most defensible answer available at 1:10m: the West Bank
and Gaza as Palestine, East Jerusalem as Israel, which administers it. Under the views that give
the whole of Israel to Palestine (PK SA BD, Natural Earth's area "Israel"), placewise follows
Natural Earth but answers no admin-1, since it has no Palestinian subdivision for that ground.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | West Bank, Gaza: Palestine; East Jerusalem: Israel | West Bank / Gaza Strip; Jerusalem District | West Bank / Gaza / East Jerusalem | set |
| `PS`, `ID` | Palestine for East Jerusalem too | none for East Jerusalem | as above | set |
| `PK`, `SA`, `BD` | Palestine, including Natural Earth's area "Israel" | none outside West Bank and Gaza | as above | set |

## Open questions

- Natural Earth draws the West Bank and Gaza as `PSX` de facto, though Israel controls Area C and
  the situation in Gaza since 2023 is not reflected in any 1:10m source. Accept Natural Earth's
  line for 0.3.0 (proposed)?
- The `disputed` flag for the whole West Bank and Gaza follows from 0003; confirm.
