---
id: "0015"
title: Kosovo
status: proposed
places:
  - iso:XK
  - area:Kosovo
  - iso:RS-KM
views: [de_facto, RU, GB]
labels:
  de_facto: "Kosovo / the district: Kosovo"
  RU: "Serbia / Kosovo-Metohija: Kosovo"
  GB: "Kosovo / the district: Kosovo (corrected from Serbia)"
focus: {lat: 42.6, lon: 20.9, zoom: 8}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0015: Kosovo

## Question

What is Kosovo called, which country does it answer by default and per view, and which admin-1
under the views that give it to Serbia?

## Places affected

- `iso:XK` (Natural Earth `KOS`, `ISO_A2_EH` "XK": a user-assigned code, not ISO's), `area:Kosovo`;
  under Serbia, `iso:RS-KM`. Quick-link: Kosovo.

## Current behaviour

- De facto (2026.11 packs, Pristina 42.66, 21.16): Kosovo / Priština, `disputed` "Kosovo".
- Natural Earth gives Serbia under RU ES CN IN NP **GB** PS MA AR VN ID GR UA: placewise answers
  Serbia / Priština (the Kosovar admin-1 under Serbia).

## Options considered

1. **"Kosovo"**, de facto Kosovo, Natural Earth's views (proposed), with Serbia's admin-1 under the
   views that give Serbia.
2. **"Kosovo (under UNSCR 1244)"**: the UN's and the EU's status-neutral designation; a footnote
   rather than a name, and not CLDR's.

## Sources

- Unicode CLDR 49 `en` territories (see [0001](0001-default-english-labels.md#sources)): `XK`
  "Kosovo". CLDR 49 `en` subdivisions: `rskm` "Kosovo-Metohija".
- Natural Earth 1:10m countries and disputed areas, archived (SHA-256 in 0001): `KOS` `TYPE`
  "Disputed", `FORMAL_EN` "Republic of Kosovo"; `ADM0_A3_XX` `SRB` in RU ES CN IN NP GB PS MA AR VN
  ID GR UA.
- UN Security Council resolution 1244 (1999), 10 June 1999,
  https://documents.un.org/api/symbol/access?s=S/RES/1244(1999)&l=en&t=pdf (retrieved
  2026-12-15): "Reaffirming the call in previous resolutions for substantial autonomy and
  meaningful self-administration for Kosovo".
- UK Parliament, Lords Hansard, written ministerial statement of 19 February 2008,
  https://publications.parliament.uk/pa/ld200708/ldhansrd/text/80219-wms0009.htm (found by search
  on 2026-12-15, not fetched): the Prime Minister wrote to Kosovo's President on 18 February 2008
  confirming the UK's recognition.

## Rule chosen

[0001](0001-default-english-labels.md) rule 1; de facto; views from Natural Earth, except where a
view's column contradicts that government's documented position (then the entry corrects it).

[0043](0043-default-assignment-of-disputed-areas.md): stable de facto control (Kosovo's own
administration since 1999, independence declared 2008), so de facto Kosovo. Outcome unchanged.

## Rationale

Kosovo governs itself and has its own (user-assigned) code in ISO-based systems; CLDR, placewise
and Natural Earth all call it "Kosovo". The views that do not recognise it answer Serbia, with
Serbia's own admin-1 ("Kosovo-Metohija" in CLDR) rather than a Kosovar municipality-level unit.
Natural Earth's `GB` column gives Serbia, but the United Kingdom recognised Kosovo on 18 February
2008; that column looks wrong and is corrected here.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Kosovo | the district (Priština ...) | Kosovo | set |
| RU ES CN IN NP PS MA AR VN ID GR UA | Serbia | Kosovo-Metohija (`iso:RS-KM`) | Kosovo | set |
| `GB` | Kosovo (corrected from Natural Earth's Serbia) | the district | Kosovo | set |

## Open questions

- Approve the `GB` correction (Natural Earth's column says Serbia)? If yes, report it upstream to
  Natural Earth.
