---
id: "0043"
title: Who a disputed area belongs to by default (the rule every assignment entry applies)
status: proposed
places:
  - "area:*"
  - area:Crimea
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

# 0043: Who a disputed area belongs to by default

## Question

When two states claim an area, which one does placewise's default view (`de_facto`) answer? Until
now the register said "who holds the ground" ([0011](0011-siachen-glacier.md),
[0014](0014-crimea.md)), which gives no answer where the ground is changing hands or nobody
administers it in an ordinary way. This entry states the rule every assignment entry applies, as
the maintainer set it at gate G1.

## Places affected

- `area:*`: every Natural Earth disputed area, and any area an entry here adds.
- Worked examples: `area:Crimea` (Crimea and Sevastopol) and the parts of Donetsk (`iso:UA-14`),
  Luhansk (`iso:UA-09`), Zaporizhzhia (`iso:UA-23`) and Kherson (`iso:UA-65`) oblasts occupied by
  Russia since 2022, including Natural Earth's 2014-era areas "Donetsk People's Republic" and
  "Luhansk People's Republic". Quick-link: Crimea and occupied Ukraine.

## Current behaviour

- placewise's de facto view is Natural Earth's `ADM0_A3` column, with `DE_FACTO_UNITS` filling
  units Natural Earth leaves without a country ([0011](0011-siachen-glacier.md)). Neither says
  what to do where the line of control is still moving: Natural Earth 5.1.1 (2022) draws none for
  Ukraine after February 2022, so Donetsk city answers Ukraine, unflagged.
- The register's first draft (G1 batch) answered such cases one by one: Abyei with no country
  ([0027](0027-abyei.md)), Scarborough Shoal with no country ([0032](0032-south-china-sea-islands.md)),
  occupied Ukraine as an open question ([0014](0014-crimea.md)).

## Options considered

1. **Whoever holds the ground, always**: needs a maintained line of control under a licence
   placewise accepts wherever fighting moves it; none is in the lockfile (amolvenkataraman/placewise-data#9).
   Where nobody administers the area in an ordinary way it gives no answer at all.
2. **Who is involved / who is in the right**: a judgement on the merits that a neutral library
   cannot make, and the opposite of [0003](0003-disputed-flag.md)'s principle that the flag is a
   fact about the ground.
3. **Stable de facto control; the longer claim where the dispute is fragile** (the maintainer's
   rule, G1): as option 1 wherever control is settled, and where it is not, the claimant whose
   claim to the area is older, independent of who is fighting over it now.

## Sources

- Maintainer's answers to gate G1 (2026-12-15), answer 5: "Ongoing, fragile disputes lean to the
  entity with the longer claim, not to who is involved."
- UN General Assembly resolution 68/262, *Territorial integrity of Ukraine* (Distr. 1 April 2014),
  https://documents.un.org/api/symbol/access?s=A/RES/68/262&l=en&t=pdf (retrieved 2026-12-15).
- UN General Assembly resolution ES-11/4, *Territorial integrity of Ukraine: defending the
  principles of the Charter of the United Nations* (adopted 12 October 2022),
  https://documents.un.org/api/symbol/access?s=A/RES/ES-11/4&l=en&t=pdf (retrieved 2026-12-15,
  SHA-256 `5e4b62e23e16664cd3fef53772fdff452ab705aa7c0be6d0203c81250f92f1d6`): "the Donetsk,
  Kherson, Luhansk and Zaporizhzhia regions of Ukraine are areas that, in part, are or have been
  under the temporary military control of the Russian Federation"; the "attempted illegal
  annexation of these regions" has "no validity under international law".
- UN General Assembly resolution 65/308, *Admission of the Republic of South Sudan to membership in
  the United Nations* (14 July 2011),
  https://documents.un.org/api/symbol/access?s=A/RES/65/308&l=en&t=pdf (retrieved 2026-12-15,
  SHA-256 `c807206a68443e17d65cfc95fc997873d044a097a0e33901e98e3967bbcfc7b9`): the date from
  which South Sudan's claim to Abyei is a state's claim ([0027](0027-abyei.md)).
- Natural Earth 1:10m disputed areas, archived (SHA-256 in
  [0001](0001-default-english-labels.md#sources)): Crimea `ADM0_A3` RUS, "Admin. by Russia; Claimed
  by Ukraine"; "Donetsk People's Republic", "Luhansk People's Republic" `ADM0_A3` UKR.

## Rule chosen

**Stable de facto control; the longer claim for fragile disputes.**

1. **Stable dispute**: one claimant has administered the area continuously and the line of control
   around it is not moving. De facto answers that claimant, however recent or contested its title
   (Crimea, administered by Russia since 2014; Northern Cyprus since 1974; Kosovo since 1999).
2. **Fragile dispute**: the line of control is still moving (an active front), or no claimant
   administers the area in an ordinary, continuous way (an interim or contested administration,
   an international force). De facto answers the claimant with the **longer claim**: the state
   that claimed the area first and has kept claiming it, usually the one that held it before the
   current dispute began. Who is fighting, who holds most of it this month, and who is in the right
   do not enter.
3. **No answer**: where the claims cannot be ordered from the sources (competing historical claims
   of comparable age) or nobody claims the area, de facto answers no country.
4. **In every case** the area is flagged ([0003](0003-disputed-flag.md)) with its claimants and its
   administrator(s), and the views answer as Natural Earth's columns say
   ([0002](0002-views-and-admin1-under-a-view.md)), except where an entry here corrects a column;
   a view whose government claims an area Natural Earth does not draw answers its claim under that
   view.
5. A dispute moves from fragile to stable (or back) only through a new entry superseding the
   place's entry, not silently with the data.

Worked examples:

- **Crimea and Sevastopol** (stable): Russia has administered the peninsula since 2014 and the
  front has not reached it. De facto: Russia / Crimea or Sevastopol, flagged. `RU`: the same. `UA`
  and every other view: Ukraine, as Natural Earth's columns say ([0014](0014-crimea.md)).
- **Areas of Donetsk, Luhansk, Zaporizhzhia and Kherson occupied since 2022** (fragile): the
  front still moves. Ukraine's claim is the longer one (the oblasts were Ukraine's before 2022;
  Russia's claim dates from its 2022 annexation, which UNGA ES-11/4 declares invalid, a point the
  rule does not need). De facto: Ukraine / the oblast, flagged, claimant Russia, administered in
  part by Russia. `RU`: Russia. Every other view: Ukraine.

## Rationale

Answering the current holder where control is moving makes placewise's default change with each
week's front line, which no source placewise can licence keeps up with, and turns the default into
a report on a war. Leaning to the longer claim keeps the default where it was before the dispute
until the dispute settles, without judging the merits. Once control is stable, the de facto view
does what its name says, as it always has (Crimea, Northern Cyprus, Kashmir).

The rule changes three outcomes in the G1 batch; the other assignment entries were checked against
it and keep their answers:

| Entry | Branch | Outcome |
|---|---|---|
| [0014](0014-crimea.md) Crimea and occupied Ukraine | Crimea stable; post-2022 areas fragile | **Changed**: post-2022 areas Ukraine de facto, flagged; RU view Russia (was an open question) |
| [0027](0027-abyei.md) Abyei | fragile (interim status, UNISFA, no joint administration) | **Changed**: no country → Sudan, flagged (Sudan's claim since 1956; South Sudan's as a state since 2011) |
| [0032](0032-south-china-sea-islands.md) Scarborough Shoal | stable (China has controlled it since 2012) | **Changed**: no country → China / Hainan, flagged |
| 0032 Spratly Islands | control divided feature by feature; claims not orderable | Unchanged: no country (point 3) |
| 0032 Paracel Islands | stable (China since 1974) | Unchanged: China |
| [0019](0019-west-bank-east-jerusalem-gaza.md) Gaza | fragile since 2023; Palestine the only sovereignty claimant | Unchanged: Palestine |
| [0026](0026-halaib-and-bir-tawil.md) Bir Tawil | no claimant | Unchanged: no country (point 3) |
| 0004, 0007-0013, 0015-0018, 0019 (West Bank, East Jerusalem), 0021-0025, 0026 (Hala'ib), 0028-0031 | stable | Unchanged |

## Per-view answers

Each entry gives its own; for the worked examples:

| View | Country | Admin-1 | Name shown | `disputed` |
|---|---|---|---|---|
| `de_facto` | Crimea: Russia; four oblasts: Ukraine | Crimea / Sevastopol; the oblast | Crimea; Donetsk / Luhansk / Zaporizhzhia / Kherson | set |
| `RU` | Russia | Crimea / Sevastopol; none for the four oblasts | as `de_facto` | set |
| `UA` and every other view | Ukraine | Crimea / Sevastopol; the oblast | as `de_facto` | set |

## Open questions

- Is the line between "stable" and "fragile" drawn where the maintainer wants it? The cases nearest
  it are Scarborough Shoal (stable here: China's control has not changed since 2012, though the
  Philippines contests it at sea) and Western Sahara (stable here: the berm has not moved since the
  1991 ceasefire, though the Polisario Front declared it over in 2020).
