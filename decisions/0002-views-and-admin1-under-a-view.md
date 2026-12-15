---
id: "0002"
title: Which views exist, and the admin-1 a view answers when it moves an area
status: proposed
places:
  - "*"
views: [de_facto, CN, JP]
labels:
  de_facto: "31 Natural Earth views; a view that moves an area answers its own admin-1 or none"
  CN: "Golan: Syria / Quneitra (was Syria / HaZafon)"
  JP: "Southern Kurils: Japan / Hokkaido (was Japan / Sakhalin)"
focus: {lat: 32.99, lon: 35.69, zoom: 2}
points:
  - {name: "Golan Heights (Katzrin)", lat: 32.99, lon: 35.69}
  - {name: "Southern Kurils (Yuzhno-Kurilsk)", lat: 44.03, lon: 145.86}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0002: Views, and the admin-1 a view answers when it moves an area

## Question

Which worldviews does placewise offer, where does each view's data come from, and when a view puts
an area in another country than the de facto one, which admin-1 does it answer?

## Places affected

- `*`: every Natural Earth disputed area and every unit whose views disagree.

## Current behaviour

- Views come from Natural Earth's `ADM0_A3_XX` columns, 31 of them: US FR RU ES CN TW IN NP PK
  DE GB BR IL PS SA EG MA PT AR JP **KO** VN TR ID PL GR IT NL SE BD UA. South Korea's view is
  `KO` in Natural Earth, not `KR`.
- Natural Earth also has `ADM0_A3_UN` and `ADM0_A3_WB` columns, but in the archived 5.1.1 files
  both are `-99` on every row of the countries and disputed-areas layers: **Natural Earth carries
  no UN or World Bank view**, so placewise cannot offer `UN` from Natural Earth
  (amolvenkataraman/placewise-data#8 asked to verify this).
- When a view moves an area, admin-1 is the polygon under the point unless `VIEW_ADMIN1` names one.
  `docs/worldviews.md` says an admin-1 "belongs to another country than the one the view reports"
  is dropped, but measured on the 2026.11 packs it is not, in several quick-links:

  | Point | View | Country | Admin-1 answered |
  |---|---|---|---|
  | Golan Heights (33.0, 35.75) | CN | Syria | `iso:IL-Z` HaZafon (Israel's Northern District) |
  | Uotsuri-shima (25.745, 123.475) | CN | China | `iso:JP-47` Okinawa |
  | Iturup (45.0, 147.8) | JP | Japan | `iso:RU-SAK` Sakhalin |
  | Itanagar (27.08, 93.6) | CN | China | `iso:IN-AR` Arunachal Pradesh |

## Options considered

1. **Keep the polygon's admin-1**: what placewise does; gives a country and an admin-1 of two
   different countries in one answer.
2. **No admin-1** when the polygon's admin-1 belongs to another country than the view's answer,
   unless the view's table names one (proposed; what the docs already promise).
3. **Always fill in the claimant's admin-1**: needs a curated assignment for every area and view
   (a data task for #8, done area by area in the entries of this register).

## Sources

- Natural Earth 1:10m admin-0 countries and disputed areas, archived
  `naturalearth/2026-12-15/countries/ne_10m_admin_0_countries.zip` (SHA-256
  `ce1ac7036499a0edd641fbc093cd209a98f96a49d2eca8480aaacad35138a7f6`) and
  `naturalearth/2026-12-15/disputed_areas/ne_10m_admin_0_disputed_areas.zip` (SHA-256
  `a250c1cf8ab68898399928a1fa1d5c242eb4de6335cb51a7f7a7f12a9f3c8438`): column list and the
  `-99` values of `ADM0_A3_UN` and `ADM0_A3_WB` read from the `.dbf` files.
- placewise `docs/worldviews.md` and `src/placewise/constants/worldviews.py` at placewise master
  `5fc97ae`; lookups run against the installed 2026.11 packs on 2026-12-15.

## Rule chosen

1. The views are Natural Earth's 31 points of view, under Natural Earth's codes (`KO` included;
   `KR` may be accepted as an alias of `KO` by the API, which is a code question, not a data one).
   No `UN` view is offered from Natural Earth. Names-only views (a view whose only differences are
   names, e.g. the US view's "Gulf of America") use the same codes and need no Natural Earth column.
2. When a view answers another country than the polygon's, the admin-1 is the one the view's entry
   in this register names; if none, **no admin-1** (never an admin-1 of another country).
3. Each entry below that moves an area under a view gives that view's admin-1, or says "none".

## Rationale

An answer of "Syria / HaZafon" or "Japan / Sakhalin" is wrong under every reading: neither
claimant would write it. Dropping the admin-1 is honest and costs nothing; naming the claimant's
admin-1 is better and is done entry by entry where the claimant's subdivision is clear.

## Per-view answers

Not applicable: the rule applies to every area; the entries give the admin-1 per view.

## Open questions

- A `UN` view: no UN boundary dataset under a licence placewise accepts has been found yet (not
  researched in this batch; amolvenkataraman/placewise-data#9). Drop the idea for 0.3.0, or build a `UN` view by hand from UN practice (member states only, Kosovo in Serbia per
  resolution 1244, Western Sahara as a non-self-governing territory ...)? Proposed: drop for 0.3.0.
