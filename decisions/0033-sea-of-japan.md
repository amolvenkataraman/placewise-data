---
id: "0033"
title: Sea of Japan / East Sea
status: proposed
places:
  - water:Sea of Japan
views: [de_facto, JP, KO]
labels:
  de_facto: "Sea of Japan (East Sea)"
  JP: "Sea of Japan"
  KO: "East Sea"
focus: {lat: 40.0, lon: 135.0, zoom: 4}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0033: Sea of Japan / East Sea

## Question

What is the sea between Japan and the Korean Peninsula called by default and per view?

## Places affected

- `water:Sea of Japan` (Natural Earth marine area). Quick-link: China, SARs, Taiwan and seas.

## Current behaviour

"Sea of Japan" under every view (Natural Earth's marine-area name).

## Options considered

1. **"Sea of Japan (East Sea)" by default; "Sea of Japan" under JP; "East Sea" under KO**
   (chosen at G1; the example the maintainer's policy gives).
2. **"Sea of Japan" alone**: IHO S-23 (1953), the US BGN, Japan's position.
3. **"East Sea / Sea of Japan"** or **"Sea of Japan / East Sea"** with a slash: the concurrent-use
   form Korea advocates; same content as option 1, different typography.

## Sources

- IHO, *Historic Outcomes at 2026 Assembly* (4 May 2026),
  https://iho.int/en/historic-outcomes-at-2026-assembly-new-leadership-new-structures-and-global-standards
  (retrieved 2026-12-15): the Assembly adopted S-130, "a system of unique numerical identifiers for
  oceans and seas, instead of names", which "will enable countries to then use their name of choice
  in their national products and services". S-23 (1953, "Sea of Japan") is no longer the standard
  that names seas; S-130 names none.
- UNGEGN resolution III/20 (see [0001](0001-default-english-labels.md#sources)): where countries
  sharing a feature do not agree, "the name used by each of the countries concerned will be
  accepted".
- Congressional Research Service, IF12881 (version of 2026-09-15),
  https://www.everycrsreport.com/files/2026-09-15_IF12881_33a0b7107aae44ec76d668b3de4a39b87d5227a4.html
  (retrieved 2026-12-15; secondary): "Sea of Japan" is the BGN's standard name; the Republic of
  Korea calls it the "East Sea".
- Ministry of Foreign Affairs of the Republic of Korea, *East Sea*,
  https://www.mofa.go.kr/eng/wpge/m_5435/contents.do (retrieved 2026-12-15): "Korea is of the view
  that both "East Sea" and "Sea of Japan" should be used concurrently following the established
  general rule of international cartography."
- Government of Japan, *We Are Tomodachi* (Spring 2019), *"Sea of Japan," The One and Only
  Internationally Established Name*, https://japan.go.jp/tomodachi/2019/spring2019/sea_of_japan.html
  (retrieved 2026-12-15; MOFA's own page refused automated fetches): "The name "Sea of Japan" is the
  only internationally established name for the sea area concerned."

## Rule chosen

[0001](0001-default-english-labels.md) rule 6: a dual name for a water body whose coastal states
have long disagreed on its name, the most widely used English name first; each view's
government's name alone under its view. G1 answer 4: "Sea of Japan (East Sea)" is dual by
default.

## Rationale

The maintainer's locked policy uses this sea as its example of a dual name. "Sea of Japan" comes
first as the name of the 1953 IHO limits, the US BGN and most English atlases; "East Sea" follows,
as UNGEGN III/20 asks when the states concerned do not agree. With S-130, the IHO itself leaves the
name to each country, so neither name has an international standard behind it any more. North
Korea's name ("East Sea of Korea") would apply under a KP view, which Natural Earth does not have.

## Per-view answers

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | n/a (water) | n/a | Sea of Japan (East Sea) | not set |
| `JP` | n/a | n/a | Sea of Japan | not set |
| `KO` | n/a | n/a | East Sea | not set |

Views not listed answer as `de_facto`. Both names are aliases everywhere.

## Open questions

- None. (Settled at G1: dual by default, written with parentheses as the maintainer's answer
  writes it.)
