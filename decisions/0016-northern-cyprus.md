---
id: "0016"
title: Northern Cyprus and the UN buffer zone
status: proposed
places:
  - ne:CYN
  - area:N. Cyprus
  - area:Cyprus U.N. Buffer Zone
  - iso:CY
views: [de_facto, TR, GB]
labels:
  de_facto: "Northern Cyprus / Northern Cyprus: Northern Cyprus"
  TR: "Northern Cyprus / Northern Cyprus: Northern Cyprus"
  GB: "Cyprus: Northern Cyprus"
focus: {lat: 35.2, lon: 33.5, zoom: 8}
points:
  - {name: "Northern Cyprus (North Nicosia)", lat: 35.2, lon: 33.5}
  - {name: "Cyprus U.N. Buffer Zone", lat: 35.1205, lon: 33.2816}
  - {name: "Republic of Cyprus (Limassol)", lat: 34.68, lon: 33.04}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0016: Northern Cyprus and the UN buffer zone

## Question

What does placewise call the self-administered north of Cyprus, which country does it answer by
default and per view, and what about the UN buffer zone (the Green Line)?

## Places affected

- `ne:CYN` (Natural Earth's unit "N. Cyprus", no ISO code), `area:N. Cyprus`,
  `area:Cyprus U.N. Buffer Zone` (`CNM`), `iso:CY`. Quick-link: Cyprus Green Line.

## Current behaviour

- De facto (2026.11 packs, North Nicosia 35.2, 33.36): country **"Turkish Republic of Northern
  Cyprus"** (Natural Earth's `NAME_EN`; no ISO code, so no ISO short name replaces it), admin-1
  "Northern Cyprus", `disputed` "N. Cyprus". Under `TR` the same.
- Every other view: Cyprus.

## Options considered

1. **"Northern Cyprus"** as the unit's name (proposed): Natural Earth's `NAME_LONG`, a geographic
   descriptor used by most English references.
2. **"Turkish Republic of Northern Cyprus"** (current): the self-proclaimed state's formal name,
   recognised by Türkiye alone; using it as a default label takes a position that the default view
   should not take.
3. **"Turkish-occupied Cyprus"** / **"occupied areas"**: the Republic of Cyprus's terms; a claim
   in the other direction.

## Sources

- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): unit `CYN`, `NAME` "N. Cyprus", `NAME_LONG`
  "Northern Cyprus", `NAME_EN` and `FORMAL_EN` "Turkish Republic of Northern Cyprus", `NOTE_ADM0`
  "Self admin.", `NOTE_BRK` "Self admin.; Claimed by Cyprus"; `ADM0_A3_XX` = `CYP` in every view but
  TR. Buffer zone unit `CNM` ("Cyprus U.N. Buffer Zone"), `CYP` in every view including TR.
- UN Security Council resolution 541 (1983), 18 November 1983,
  https://documents.un.org/api/symbol/access?s=S/RES/541(1983)&l=en&t=pdf (retrieved 2026-12-15):
  "Considers the declaration referred to above as legally invalid and calls for its withdrawal";
  the attempt to create a "Turkish Republic of Northern Cyprus" "is invalid".
- Unicode CLDR 49 `en` (see 0001): `CY` "Cyprus"; CLDR has no code for Northern Cyprus.

## Rule chosen

[0001](0001-default-english-labels.md) rule 2b (a unit with no CLDR code gets a curated name) and
rule 4 (a geographic descriptor where the formal name is itself a claim).

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (the north's
administration since 1974), so de facto Northern Cyprus. Outcome unchanged.

## Rationale

De facto, the north is administered separately from the Republic of Cyprus, which is why Natural
Earth's default (and placewise's) draws it as its own unit; that is kept. What changes is the
label: the formal name of an entity recognised by one state is a position, while "Northern
Cyprus" describes the place and is the common English name.
The formal name stays an alias. The buffer zone is Cyprus in every Natural Earth view; placewise
answers it as Cyprus with `disputed` set ("Cyprus U.N. Buffer Zone").

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Northern Cyprus (`ne:CYN`) | Northern Cyprus (Natural Earth's one admin-1 polygon, as today) | Northern Cyprus | set |
| `TR` | Northern Cyprus | Northern Cyprus | Northern Cyprus | set |
| every other view | Cyprus | none ([0002](0002-views-and-admin1-under-a-view.md)) | Northern Cyprus | set |

## Open questions

- Under the 30 views that give Cyprus, which Cypriot admin-1 (district: Nicosia, Kyrenia,
  Famagusta) should the north answer? Natural Earth's admin-1 has a single "Northern Cyprus"
  polygon; proposed none until a district source is sourced (amolvenkataraman/placewise-data#9).
