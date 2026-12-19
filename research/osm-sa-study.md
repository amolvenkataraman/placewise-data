# OpenStreetMap `-sa` packs: what OpenStreetMap adds, and a rule for shipping it (data#10)

**Decided by the maintainer on 2026-12-16** (see [Decision](#decision), which records it; the
study below is what it rests on). This study measures what OpenStreetMap (ODbL) would add over
placewise's attribution-only sources in 28 countries, checks its boundaries against six national
references, sets out how a share-alike pack meets the ODbL without touching the attribution-only
packs, and proposes a threshold rule with three candidate settings.

## Decision

The maintainer's decision of 2026-12-16 on this study's questions. It is recorded here rather than
in the decision register (`../decisions/`), whose records are calls about contested places (names,
a view's assignment of an area) pinned to the inputs they decide strings of; this is a sourcing and
licensing policy for whole levels of 13 countries, as COD-AB's provenance sign-off of the same day
was recorded in `sources/ocha-cod-ab.md`. Where a `-sa` pack meets a contested place, the register's
records already govern the answer (below, "Worldviews").

1. **Ship separate `-sa` packs, by the moderate rule** (question 1): OpenStreetMap at admin level L
   in country C when no attribution-only source has or is planned to have L for C; OSM adds at least
   50% of C's people and at least 250,000 people at L; and OSM agrees with a national reference for
   at least 90% of people, or, with none, covers at least 90% of C's people at L itself.
2. **Stand-in levels accepted** (question 2): where a country skips the mapped level, OSM's units of
   the level that stands in count (Russia's federal cities' okrugs; China's municipalities, moot
   while COD-AB's prefectures are China's admin 2).
3. **Opt-in**, by one setting (`data.share_alike = true` in Python, the CLI, the Rust store and npm;
   default off). Nothing is ODbL by default; a policy choice, not a legal requirement
   (`licences/ODbL-1.0.md`, "Is opt-in legally required?").
4. **India** (`ind-new-districts-profile.md`): the attribution-only `ind` pack keeps India Post's
   districts, the 56 newer districts answering their parent (a documented gap); `ind-sa` carries
   OpenStreetMap's whole current set of districts (never only the 56) and its tehsils.
5. **Licence handling** per `licences/ODbL-1.0.md`, "How ODbL applies to placewise": OSM data never
   shares a file with non-OSM data; each `-sa` pack carries the ODbL and "© OpenStreetMap
   contributors" in its manifest, its index entry, `ATTRIBUTION.md` and the release notes; an answer
   from a `-sa` pack names that source and licence in `Result.sources`; placewise's
   docs/share-alike.md tells users their duties.
6. **Worldviews**: answers from `-sa` packs go through the worldview tables like any other.

**Applied** with COD-AB's CHN, CUB, MAR and TJK signed off the same day (the study's `attr+blocked`
baseline), less Taiwan (NLSC's townships and villages, attribution-only, in `twn`; the study did not
measure that pack), plus India's districts (point 4). `python -m packbuild.osm --rules-only`
recomputes it into the JSON's `decision`; placewise's `packbuild/osm/sa.py` builds it. **13
countries** (Cuba drops out: COD-AB answers its admin 2):

| Country | Levels | Units | Pack |
|---|---|---:|---|
| China | admin 3: counties (OSM 6) | 2,820 | `chn-sa`, 10.6 MB |
| India | admin 2: districts (5), admin 3: tehsils (6) | 782 + 6,434 | `ind-sa`, 13.1 MB |
| Russia | admin 2: municipal districts and urban okrugs (6), the federal cities' okrugs (5) standing in | 2,326 | `rus-sa`, 8.3 MB |
| Algeria | admin 2 + 3 | 550 + 1,537 | `dza-sa`, 2.4 MB |
| Iran, Israel, Jordan, Albania | admin 2 + 3 | 478 + 1,131; 15 + 232; 51 + 89; 61 + 371 | `world-country-sa`, 3.4 MB |
| Morocco | admin 3: communes (8) | 1,496 | `world-country-sa` |
| Hong Kong, Macao, Kosovo, Nicaragua | admin 2 | 18, 8, 38, 153 | `world-country-sa` |

37.9 MB in **5 release assets** (zstd schema 3 at 25 m, against the study's 69.5 MB of zlib at 10 m):
the planner pools share-alike units only with each other, so the four large countries stand alone
and the nine small ones share `world-country-sa`. With the 142 names packs and every other planned
pack the release is **202 assets of 800** (197 without them).

**Claims.** A unit OpenStreetMap tags `claimed_by` another country than the one placewise answers
de facto there is left out: Russia's extract holds Crimea's Russian municipal units
(`claimed_by=RU`) and Ukraine's ten raions (`claimed_by=UA`); only the former ship, and decision
0014's tables keep them out of every view that reports Crimea in Ukraine. No other shipped country
has such a unit.

**Coverage** (`packbuild.coverage`, the 2026.12 packs as planned: world, usa, can, ind, the 22
COD-AB and admin 2 packs; then the same with the five `-sa` packs). Of the world's people, an admin 2
unit answers for **94.5% without and 98.5% with** them (land 79.7% and 95.0%); an admin 3 unit
for 0.8% and **37.9%** (land 7.2% and 19.5%). OpenStreetMap's `name` counts as `und`.

**Golden corpus** (1,326,979 queries over the COD-AB golden pack set, placewise's
`tools.golden`). With the `-sa` packs in the folder and the setting off, the corpus is
byte-identical to placewise master's (0 differences). Opted in, 129,141 queries differ, each in
one of these ways and no other:

- `sources.licence = "ODbL-1.0"`: 128,694 (every answer that used a `-sa` pack).
- A new admin 2 where there was none: 58,488. Russia has 82% of them, then Algeria, Iran,
  Nicaragua, Jordan, Israel, Albania, Kosovo, Hong Kong and Macao.
- India's admin 2 from `ind-sa` replacing `ind`'s: 38,352, about 37% of them with another name
  (the newer districts, and OpenStreetMap's own outlines). `ind-sa` units carry no LGD code or
  state code.
- A new admin 3: 79,369 (India 51%, China 32%, then Algeria, Iran, Morocco, Jordan, Israel, Albania).
- Search (`find`, `suggest`): -sa units enter about 1,100 queries' results.

No country, admin 1, label or disputed answer changes.


## Summary

- **OpenStreetMap fills the gaps the attribution-only sources leave, and little else.** Where a
  licensable admin 2 exists (US, CA, JP, DE, FR, KR, BR, MX, PS) OSM adds at most 3.3% of people.
  Where none does, OSM's admin 2 covers 99% or more of the people in Iran, Algeria, Israel, Jordan,
  Albania, Kosovo, Nicaragua, Hong Kong, Macao and Russia (with the federal cities' okrugs standing
  in); 76-77% in Taiwan and Turkmenistan; 71% in Georgia; 64% in the UAE. China's county level,
  which no licensable source has, is 96.5% covered.
- **Where it can be checked, it is good where it answers.** Against national references, OSM's
  units agree for 99.0-99.9% of the people OSM covers at the US county, Japanese municipality,
  German Kreis and Gemeinde and French département and commune levels; 95% for India's districts
  (782 in OSM against LGD's 898); 88% for Canada, where OSM's admin_level 6 mixes counties,
  regional municipalities and census divisions. Where OSM falls short it is mostly whole units
  filed at another level (Berlin and Hamburg only as states, kreisfreie Städte only as Kreise),
  not wrong boundaries.
- **Names come with it**: OSM's `name` is the local-language name, so each level OSM adds is named
  locally wherever it answers. Over sources placewise already has, it adds local names to Korea's
  admin 2 (COD-AB's are English only: 51.6 million people) and to Canada's (5.7 million). Its
  places would name localities in a local language for 2.0 billion people in these countries whom
  the shipped packs' name columns do not, but that belongs to the names packs (#14), which reach
  79.8% of people from attribution-only sources.
- **The licence is workable** with separate `-sa` assets, one source per level and country, no
  references between `-sa` and attribution-only packs, and notices (below).
- **Proposed rule (moderate):** ship OSM at admin level L in country C when no attribution-only
  source exists or is planned for L in C, OSM adds at least 50% of C's people and 250,000 people,
  and OSM agrees with a national reference for at least 90% of people (or, without one, covers at
  least 90% itself). Today that is **14 countries, 80 MB, 6 release assets** (the 195 of the
  2026.11.1 plan become 201 of 800). Once COD-AB's publish-blocked CHN, MAR and CUB files are
  signed off, it shrinks to the levels nothing else has: **13 countries, 69 MB, 6 assets**.

## Method

Everything here is measured by placewise's `python -m packbuild.osm` (placewise
`packbuild/osm/`, README "OpenStreetMap study") on 2026-12-15, against the 2026.11.1 packs. The
numbers are in [`coverage/computed/osm-sa-study.json`](../coverage/computed/osm-sa-study.json)
(summary: [`osm-sa-study.md`](../coverage/computed/osm-sa-study.md)).

**Data, proportionately.** No planet file and no history: 30 country extracts (OpenStreetMap
France's daily cuts, Geofabrik's where OpenStreetMap France has none; the US as its four census
regions), 48.5 GB in the archive, registered as source `openstreetmap` (ODbL 1.0, measured only at the time,
`used_in: []`), locked in `sources.lock.json` and described in
[`sources/openstreetmap.md`](sources/openstreetmap.md). Each extract is cut to its administrative
relations (admin_level 4-9) and `place=*` nodes with what they reference (China: 1.8 GB to 74 MB).

**Countries** (28), chosen as the issue asks:

| Group | Countries | Why |
|---|---|---|
| China family | CN, HK, MO, TW | CN's admin 2 is publish-blocked COD-AB; HK and MO have nothing below admin 1; county level is OSM-only |
| No licensable admin 2 ([`admin2-sources.md`](admin2-sources.md)) | RU, IR, DZ, AE, IL, PS, JO, GE, AL, XK, NI, TM | the gaps and `gap-sa` rows |
| Admin 2 publish-blocked (COD-AB provenance) | MA, CU, TJ (and CN) | what OSM adds if the block stands |
| Large markets | KR, BR, MX | with a licensable admin 2 (COD-AB), to see what OSM adds on top |
| Large markets with a national reference | US, CA, IN, JP, DE, FR | the quality check |

**What is compared.** Three classes of source, each measured alone and in union:

- `attr`: attribution-only data placewise can publish today: the shipped `world`, `world-towns`,
  `usa` and `can` packs, plus study packs of the attribution-only admin 2 and 3 no pack has yet
  (COD-AB admin 2 for PS, KR, BR, MX; MLIT N03 for JP; BKG VG250 for DE; IGN ADMIN EXPRESS for FR);
- `blocked`: attribution-only data `sources.lock.json` blocks from publishing: India's LGD-based
  `ind` pack, and COD-AB admin 2 for CN, MA, CU, TJ (its upstream unattested);
- `osm`: OpenStreetMap, as `<alpha3>-sa` study packs: a layer per admin_level and the
  settlements. [`levels.py`](https://github.com/amolvenkataraman/placewise/blob/master/packbuild/osm/levels.py)
  maps each country's admin_levels to placewise's admin 2 and 3 (after the OpenStreetMap wiki's
  table), checked against every level's measured share (below).

**Definitions** are packbuild coverage's (#23): GHS-POP 2020 on 2 km blocks, a block's people and
land counted where its centre falls; per country (the engine's de facto country) and key (layer,
level, language: `*` any name, `local` a name in a local language from placewise-data's language
policy, `en` English), the population and land share where the packs answer. A **locality** is a
`world/cities` or `world-towns` or national place within its reach, and an OSM city, town, village
or hamlet within 10, 5, 2 or 1 km. OSM's `name` counts as local-language (OSM's rule: the name in
the local language(s)), `name:en` as English.

**Gain** of OSM at a level over a baseline is `P(baseline ∪ osm) − P(baseline)`: the share of the
country's people that only OSM answers. The baseline is `attr`, or `attr+blocked` if the blocked
inputs are signed off.

**Agreement** (where a reference exists): each reference unit is paired with the OSM unit holding
most of its people when that OSM unit's people are likewise mostly in it (a mutual best match).
Agreement is the share of the reference's people (land) whose OSM unit is their reference unit's
partner (packbuild coverage's G). "Where OSM answers" divides by the people OSM covers at that
level only, so it separates wrong boundaries from missing ones. Names: the paired units' names
equal after NFKC casefolding, or one inside the other ("München" / "Landkreis München").

## Results per country

Share of each country's people answered at a level (`attr`: publishable attribution-only; `+
blocked`: with the publish-blocked inputs; `OSM`: OpenStreetMap alone) and the people only OSM
answers; "in a local language" counts a unit or locality named in its place's local-use list
(placewise-data's language policy). Every number is in the JSON (`countries.<code>.shares`, land
shares beside each).

| Country | People (M) | admin 2: attr | + blocked | OSM | OSM adds (M), over attr / attr+blocked | admin 2 in a local language: attr+blocked | + OSM | admin 3: attr+blocked | OSM | OSM adds (M) | localities named in a local language: attr | + OSM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **china family** | | | | | | | | | | | | |
| CN | 1,425.1 | 0.0% | 98.8% | 97.8% | 1,393.2 / 14.6 | 0.0% | 97.8% | 0.0% | 96.5% | 1,374.7 | 0.0% | 82.7% |
| HK | 7.7 | 0.0% | 1.4% | 99.6% | 7.6 / 7.5 | 0.0% | 99.6% | 0.0% | 1.3% | 0.1 | 98.7% | 99.3% |
| MO | 0.7 | 0.0% | 0.0% | 99.1% | 0.7 / 0.7 | 0.0% | 99.1% | 0.0% | 11.0% | 0.1 | 0.0% | 79.7% |
| TW | 23.8 | 0.0% | 0.0% | 76.6% | 18.2 / 18.2 | 0.0% | 76.6% | 0.0% | 98.1% | 23.4 | 0.0% | 92.9% |
| **no licensable admin 2** | | | | | | | | | | | | |
| RU | 148.1 | 0.0% | 0.1% | 99.6% | 147.4 / 147.3 | 0.0% | 99.6% | 0.0% | 35.5% | 52.6 | 0.0% | 73.9% |
| IR | 87.2 | 0.0% | 0.0% | 99.6% | 86.9 / 86.9 | 0.0% | 99.6% | 0.0% | 99.8% | 87.1 | 0.0% | 82.1% |
| DZ | 43.4 | 0.0% | 0.1% | 98.9% | 43.0 / 42.9 | 0.0% | 98.9% | 0.0% | 98.7% | 42.9 | 0.0% | 81.2% |
| AE | 9.2 | 0.0% | 0.0% | 64.4% | 5.9 / 5.9 | 0.0% | 64.2% | 0.0% | 0.0% | 0.0 | 0.0% | 50.3% |
| IL | 9.0 | 3.9% | 3.9% | 99.1% | 8.6 / 8.6 | 0.0% | 99.1% | 0.0% | 97.0% | 8.7 | 0.0% | 91.9% |
| PS | 4.8 | 95.1% | 95.1% | 39.2% | 0.1 / 0.1 | 0.0% | 39.2% | 0.0% | 60.7% | 2.9 | 0.0% | 87.8% |
| JO | 10.9 | 0.0% | 0.0% | 99.8% | 10.9 / 10.9 | 0.0% | 99.8% | 0.0% | 99.5% | 10.9 | 0.0% | 85.3% |
| GE | 3.8 | 0.0% | 0.0% | 70.6% | 2.7 / 2.7 | 0.0% | 70.6% | 0.0% | 9.7% | 0.4 | 0.0% | 83.4% |
| AL | 2.9 | 0.0% | 0.0% | 98.6% | 2.8 / 2.8 | 0.0% | 98.6% | 0.0% | 92.5% | 2.6 | 0.0% | 82.8% |
| XK | 1.6 | 0.0% | 0.0% | 100.0% | 1.6 / 1.6 | 0.0% | 100.0% | 0.0% | 30.2% | 0.5 | 0.0% | 95.4% |
| NI | 6.8 | 0.0% | 0.0% | 99.8% | 6.7 / 6.7 | 0.0% | 99.8% | 0.0% | 0.0% | 0.0 | 0.0% | 71.8% |
| TM | 6.4 | 0.0% | 0.0% | 76.1% | 4.9 / 4.9 | 0.0% | 76.1% | 0.0% | 0.1% | 0.0 | 0.0% | 81.9% |
| **admin 2 publish-blocked (COD-AB provenance)** | | | | | | | | | | | | |
| MA | 37.2 | 0.0% | 97.7% | 98.5% | 36.6 / 0.3 | 0.0% | 98.5% | 0.0% | 99.0% | 36.8 | 0.0% | 73.5% |
| CU | 11.3 | 0.0% | 97.8% | 96.2% | 10.9 / 0.0 | 0.0% | 96.2% | 0.0% | 0.0% | 0.0 | 0.0% | 75.2% |
| TJ | 9.6 | 0.0% | 98.6% | 85.2% | 8.2 / 0.0 | 0.0% | 85.2% | 0.0% | 4.0% | 0.4 | 0.0% | 79.4% |
| **large market** | | | | | | | | | | | | |
| KR | 51.8 | 96.8% | 96.8% | 99.6% | 1.7 / 1.7 | 0.0% | 99.6% | 0.0% | 65.6% | 34.0 | 0.0% | 71.8% |
| BR | 213.5 | 99.2% | 99.2% | 99.2% | 0.1 / 0.1 | 99.2% | 99.3% | 0.0% | 88.6% | 189.1 | 0.0% | 74.1% |
| MX | 125.7 | 99.7% | 99.7% | 99.7% | 0.1 / 0.1 | 99.7% | 99.8% | 0.0% | 0.0% | 0.0 | 0.5% | 75.6% |
| **large market with a national reference** | | | | | | | | | | | | |
| US | 336.2 | 99.4% | 99.4% | 99.0% | 1.7 / 1.7 | 99.4% | 100.0% | 0.0% | 62.5% | 210.3 | 99.8% | 99.9% |
| CA | 37.9 | 97.2% | 97.2% | 94.1% | 0.9 / 0.9 | 80.4% | 95.5% | 97.2% | 71.2% | 0.8 | 78.3% | 93.5% |
| IN | 1,396.4 | 0.0% | 99.6% | 99.5% | 1,390.0 / 0.4 | 99.6% | 99.6% | 0.0% | 96.1% | 1,342.0 | 98.7% | 99.3% |
| JP | 125.2 | 97.7% | 97.7% | 99.7% | 2.9 / 2.9 | 97.7% | 100.0% | 0.0% | 20.9% | 26.2 | 0.0% | 84.3% |
| DE | 83.4 | 99.5% | 99.5% | 93.2% | 0.1 / 0.1 | 99.5% | 99.6% | 99.5% | 66.9% | 0.1 | 0.0% | 81.2% |
| FR | 66.6 | 98.8% | 98.8% | 95.8% | 0.1 / 0.1 | 98.8% | 98.9% | 98.8% | 95.7% | 0.1 | 0.0% | 86.7% |

Notes:

- **China**: admin 2 is the prefecture level (admin_level 5); the four municipalities (Beijing,
  Tianjin, Shanghai, Chongqing) have none, so their county-level districts stand in, as in COD-AB's
  CHN admin 2 (`levels.FILL`). Without that, OSM's admin 2 is 87.3%. The county level is OSM-only.
- **Hong Kong and Macao**: the 18 districts and the 7 parishes plus Cotai, complete. Nothing finer
  is mapped (admin 3: 1% and 11%).
- **Taiwan**: OSM has 169 of the 368 townships and districts (admin_level 7: the special
  municipalities' districts are there, many counties' townships are not, e.g. Yunlin's) and the
  villages (level 9, 98.1%). NLSC's attribution-only boundaries
  (`sources/nlsc-taiwan-boundaries.md`, OGDL-Taiwan) have all 368 and the villages, and were
  downloaded by hand and locked the same day, after this study's measurement, so **Taiwan is not a
  `-sa` candidate** even though the rules below list it (they saw no Taiwanese attribution-only
  pack).
- **Russia**: municipal districts and urban okrugs (level 6) cover 87.0%; the rest is the federal
  cities (Moscow and Saint Petersburg have no level-6 unit, point checks), whose administrative
  okrugs and districts (level 5) stand in, as China's (`levels.FILL`): 99.6%. Settlements (level 8)
  35.5%.
- **UAE, Georgia, Turkmenistan, Palestine**: partial. Dubai has no level-8 units and Tbilisi no
  level-6 municipality (point checks), which is most of the UAE's and Georgia's gap; Palestine's
  level 5 holds Gaza's governorates only (Ramallah falls in none), and COD-AB's 95.1% is better.
- **India**: OSM's districts (level 5, 782 units) cover 99.5% and agree with the 2026.11.1 pack's
  LGD districts (898) for 94.6% of people; sub-districts (tehsils, level 6) 96.1%. The study
  measured that pack, which is publish-blocked (LGD), hence OSM "adds" 1.39 billion people over
  `attr` but only 0.4 million over `attr+blocked`. Since data 2026.12 the `ind` pack's districts
  are India Post's (`ind-districts.md`, GODL), publishable, so India's admin 2 is covered by an
  attribution-only source and only the tehsils, which no publishable source has, remain for OSM.
- **France**: the OpenStreetMap France extract is metropolitan France; the 4.2% missing are the
  overseas departments. **Germany**: admin 3 (Gemeinden, level 8) is 66.9% because the kreisfreie
  Städte are mapped only at level 6, and admin 2 misses Berlin and Hamburg, mapped only as states.

## Levels

[`levels.py`](https://github.com/amolvenkataraman/placewise/blob/master/packbuild/osm/levels.py)
says which admin_level is placewise's admin 2 and 3 in each country. Each was checked against the
population share of every level in the extract (`countries.<code>.osm_levels`, and the table in
[`osm-sa-study.md`](../coverage/computed/osm-sa-study.md)). The checks added the Russian stand-in
and changed three mappings: the UAE's admin 2 is level 8 (communities and sectors; level 6 holds
two units), Kosovo's is level 6 (municipalities; level 5 holds the seven districts) and
Turkmenistan's is level 5 (etraps). The
`sub` column (any unit at level 5 or deeper) tells a level a country skips from a mapping gap: in
China it is 99.4% while level 5 is 87.3%, in Russia 99.6% against level 6's 87.0%.

## Quality: agreement with national references

| Country | Level | Reference | Agreement by population | Where OSM answers | By land | Units ref / OSM / paired | Names equal / one inside the other |
|---|---|---|---|---|---|---|---|
| US | admin 2 | `usa/counties` (Census TIGER) | 99.0% | 99.9% | 82.8% | 3,235 / 3,094 / 3,094 | 97.7% / 99.1% |
| CA | admin 2 | `can/cd` (StatCan census divisions) | 83.3% | 88.3% | 38.1% | 293 / 1,534 / 278 | 26.3% / 62.2% |
| CA | admin 3 | `can/csd` (census subdivisions) | 62.6% | 88.1% | 25.3% | 5,161 / 5,594 / 2,497 | 73.5% / 86.3% |
| IN | admin 2 | `ind/districts` (LGD) | 94.6% | 95.0% | 87.0% | 898 / 782 / 769 | 81.4% / 91.5% |
| JP | admin 2 | MLIT N03 municipalities | 99.6% | 99.9% | 97.9% | 1,754 / 1,729 / 1,726 | 99.9% / 99.9% |
| DE | admin 2 | BKG VG250 Kreise | 93.2% | 99.7% | 99.3% | 401 / 399 / 399 | 46.9% / 97.5% |
| DE | admin 3 | BKG VG250 Gemeinden | 66.5% | 99.0% | 94.3% | 10,939 / 10,845 / 10,289 | 96.5% / 97.7% |
| FR | admin 2 | IGN ADMIN EXPRESS départements | 96.1% | 99.2% | 85.5% | 101 / 97 / 96 | 97.9% / 97.9% |
| FR | admin 3 | IGN ADMIN EXPRESS communes | 96.2% | 99.6% | 85.2% | 34,877 / 34,675 / 33,083 | 99.6% / 99.6% |

Reading it: where OpenStreetMap's level is the country's official one, its boundaries are the
reference's for 99% or more of the people it covers, and its names match ("Landkreis München" holds
"München"). What fails is coverage of a level (units filed at another admin_level), and countries
where OSM's level is not a statistical unit at all (Canada). None of the gap countries has a
reference to check against; for them the rule leans on OSM's own completeness, and the packs would
be marked unverified.

## Licensing mechanics of a `-sa` pack

What the ODbL 1.0 asks of placewise (`licences/ODbL-1.0.md` quotes each clause), and how a `-sa`
pack would be built so that it never reaches the attribution-only packs. None of it is built yet:
what exists today is the registry's share-alike flag, the `-sa` name rule `packbuild.release`
enforces, and the planner's separate share-alike pools; the rest is proposed.

### What the ODbL requires of us

| Clause | Obligation | How a `-sa` pack meets it |
|---|---|---|
| 4.4 share-alike | A Derivative Database that is Publicly Used must be under the ODbL (or a compatible licence); no incompatible contents may be added (4.4(d)) | The `-sa` pack is the Derivative Database and is licensed ODbL 1.0 as a whole. It holds only OpenStreetMap-derived layers plus placewise's own structure (ids, codes it assigns); no attribution-only data is merged in, so nothing needs relicensing |
| 4.2 notices | Ship the licence (or its URI) in the database and in its documentation; keep the copyright and database-right notices | The pack carries `LICENSE-ODbL.txt` (the licence text), and its `ATTRIBUTION.md` names the pack's licence, "© OpenStreetMap contributors" and the OSMF copyright page; the release notes and the index entry name the licence |
| 4.3 produced works | Whoever publicly uses a Produced Work (a geocoding answer, a map) must show a notice that the content comes from OpenStreetMap under the ODbL | placewise names the `-sa` layer in every answer drawn from it (`Result.sources`) and gives its notice; `placewise attribution` lists it whenever a `-sa` pack is installed; the docs tell app developers they must show "Contains information from OpenStreetMap, which is made available here under the Open Database License (ODbL)" with the links (the OSMF Geocoding Guideline puts this duty on the geocoder's provider or the app embedding it) |
| 4.6 offering the database | Recipients of the Derivative Database, or of a Produced Work from it, must be offered the whole Derivative Database or the method of making it, free over the internet | The `-sa` pack is the whole Derivative Database and is a free GitHub release asset; the method is published too (placewise's `packbuild/osm` at the release's code commit, `sources.lock.json` with the extracts' SHA-256, the build manifest). The raw extracts are not re-hosted: they are OpenStreetMap's own, available from OSMF and the extract hosts, and ODbL 4.6 asks for the derivative or the alterations, not the original |
| 4.7 no technical measures | No DRM or extra terms that restrict the ODbL's rights | Packs are plain, unencrypted files; placewise-data's CC BY 4.0 (curated data) and the attribution packs' terms never apply to a `-sa` pack |
| 4.8 no sublicensing | Each recipient takes the licence from the licensor | `ATTRIBUTION.md` says so: anyone who modifies a `-sa` pack and publishes the result inherits 4.4 and 4.6 |

Answers (Produced Works) do not make the user's own data share-alike: the OSMF's Geocoding Guideline
(endorsed 2017-08-24) treats individual geocoding results as insubstantial extracts that "may be
stored and used together with other proprietary or third party data without having a share-alike
impact on such other data, provided the Geocoding Results have not been aggregated to create a new
database that contains the whole or a substantial part" of the database. Running placewise over a
whole grid to rebuild OpenStreetMap's boundaries would be such an aggregation, and the docs say so.

### How a `-sa` pack is kept apart from the attribution-only packs

The ODbL lets independent databases sit side by side in a Collective Database (4.5(a)) without
share-alike reaching the others. The OSMF's Collective Database Guideline (endorsed 2016-06-17)
draws the line: OpenStreetMap and non-OpenStreetMap data are independent "so long as the data used
for a particular data type is either all OSM or all non-OSM within the same regional cut", for
instance when "the non-OSM and OSM datasets do not reference each other". Its Regional Cuts
Guideline (2014-06-06) asks that a cut be "at least a country", with no holes and no other data
inside it. placewise's `-sa` packs follow both:

1. **Separate assets.** A `-sa` pack is its own release asset (`<alpha3>-sa`, or a pooled
   `<region>-sa` of whole countries: the cut stays the country), with its own index entry,
   `ATTRIBUTION.md`, licence file and `about.licence: ODbL-1.0`. `packbuild.release` already
   refuses any share-alike source in a pack not named `-sa`, and the planner pools share-alike
   units only with each other. Proposed: the resolver adds a `-sa` pack only when the user opts in
   (a flag or setting), never as a `fallback` of a core pack.
2. **One source per level and country.** A `-sa` pack carries whole levels (admin 2, admin 3,
   localities) of one country, all from OpenStreetMap. No level of that country mixes OSM and
   attribution-only units (no gap-filling either way), and a level an attribution-only pack already
   answers is not shipped from OSM for the same country.
3. **No references across.** No attribution-only pack stores an id, code, name or geometry derived
   from a `-sa` pack (no `admin3_id` column, no OSM-cleaned borders, no OSM names in a names pack),
   and no `-sa` layer copies attribution-only data. A `-sa` pack `requires` the core packs it sits on
   (the world pack's countries and admin 1) but they never require it. The engine joins them only
   at query time, so an answer is a Produced Work of both.
4. **Names.** Local names from OpenStreetMap (`name`, `name:*`) go only in `-sa` layers or a
   `<alpha3>-names-sa` names pack that requires its `-sa` location pack, never into the core names
   packs (#14), which stay CLDR, GeoNames, Wikidata and the national sources.
5. **Build isolation.** packbuild builds `-sa` packs in a separate step from separate inputs; the
   attribution-only builds never read the `openstreetmap` source (a test can hold this: no pack
   whose name lacks `-sa` lists `openstreetmap` in its inputs record), and the study packs here are
   never released.
6. **Notices in the client.** When an answer uses a `-sa` layer, its `sources` name that layer,
   and `placewise attribution` prints the ODbL notice above (it already marks share-alike sources);
   proposed: the Sandbox shows it on any map that draws a `-sa` layer.

## Candidate thresholds

A rule ships OSM level L of country C when (1) OSM's **gain** over the baseline reaches the
threshold, as a share of C's people and in people, and (2) OSM passes the **quality** gate:
agreement with a national reference where one exists, else OSM's own coverage of L. Gains are
computed over `attr` (what is publishable today) and over `attr+blocked` (if COD-AB's CHN, MAR,
CUB, TJK files and India's LGD are signed off).

| Setting | Gain | People | Agreement / OSM coverage |
|---|---|---|---|
| strict | ≥ 90% | ≥ 1,000,000 | ≥ 90% / ≥ 95% |
| moderate | ≥ 50% | ≥ 250,000 | ≥ 90% / ≥ 90% |
| permissive | ≥ 5% | any | ≥ 80% / ≥ 50% |

| Rule | Baseline | Countries | People added (M) | MB (zlib) | Release assets (planner pooling) |
|---|---|---|---|---|---|
| strict | `attr` | 14 | 3,170 | 91.1 | 7: `twn-sa` (TW), `dza-sa` (DZ), `chn-sa` (CN), `ind-sa` (IN), `irn-sa` (IR), `rus-sa` (RU), `world-sa` (AL+CU+HK+IL+JO+MA+NI+XK) |
| moderate | `attr` | 15 | 3,171 | 91.6 | 7: `twn-sa` (TW), `dza-sa` (DZ), `chn-sa` (CN), `ind-sa` (IN), `irn-sa` (IR), `rus-sa` (RU), `world-sa` (AL+CU+HK+IL+JO+MA+MO+NI+XK) |
| permissive | `attr` | 23 | 3,629 | 142.7 | 10: `twn-sa` (TW), `dza-sa` (DZ), `bra-sa` (BR), `usa-sa` (US), `chn-sa` (CN), `ind-sa` (IN), `irn-sa` (IR), `asia-sa` (AE+GE+HK+IL+JO+KR+MO+PS+TJ+TM), `rus-sa` (RU), `world-sa` (AL+CU+MA+NI+XK) |
| strict | `attr+blocked` | 13 | 3,093 | 71.5 | 7: `twn-sa` (TW), `dza-sa` (DZ), `chn-sa` (CN), `ind-sa` (IN), `irn-sa` (IR), `rus-sa` (RU), `world-sa` (AL+HK+IL+JO+MA+NI+XK) |
| moderate | `attr+blocked` | 14 | 3,093 | 71.9 | 7: `twn-sa` (TW), `dza-sa` (DZ), `chn-sa` (CN), `ind-sa` (IN), `irn-sa` (IR), `rus-sa` (RU), `world-sa` (AL+HK+IL+JO+MA+MO+NI+XK) |
| permissive | `attr+blocked` | 21 | 3,543 | 122.8 | 10: `twn-sa` (TW), `dza-sa` (DZ), `bra-sa` (BR), `usa-sa` (US), `chn-sa` (CN), `ind-sa` (IN), `irn-sa` (IR), `asia-sa` (AE+GE+HK+IL+JO+KR+MO+PS+TM), `rus-sa` (RU), `world-sa` (AL+MA+NI+XK) |

Sizes are the study packs' admin layers at the levels shipped, zlib level 6 (schema 3's zstd will
be similar or smaller), at 10 m outline simplification, with `name`, `name:en`, ISO and Wikidata
columns; settlements are not counted (they belong to the names question). Assets are counted the
way `packbuild.planner` pools location data: a country of 2 MiB or more is a pack of its own, the
rest pool along the M49 tree (`world-sa` here, since the small ones are spread across continents).
Every setting stays far inside the 800-asset budget: the 2026.11.1 plan uses 195.

Per setting, over `attr` (the JSON's `proposals` lists each country's levels, people and bytes):

- **strict** (14): CN admin 2+3, HK, TW admin 3, RU admin 2, IR, DZ, IL, JO, AL admin 2, XK, NI, MA,
  CU admin 2, IN.
- **moderate** (15): strict plus MO (0.7 million people) and AL's admin 3.
- **permissive** (23): moderate plus AE, GE, TM, TJ (admin 2, 64-85%), PS admin 3, and the partial
  admin 3 of KR (65.6%), BR (districts, 88.6%) and the US (incorporated places, 62.5%): 142.7 MB in
  10 assets.

## Proposed rule

**Moderate, over the attribution-only sources as planned**:

> Ship OpenStreetMap at admin level L in country C, in a `-sa` pack, when (1) no attribution-only
> source has or is planned to have L for C (`admin2-sources.md`, `china-family.md`), (2) OSM adds at
> least 50% of C's people and at least 250,000 people at L, and (3) OSM's units agree with a national
> reference for at least 90% of people, or, where no reference exists, OSM covers at least 90% of
> C's people at L itself (the pack is then marked unverified). Re-measure every release with
> `python -m packbuild.osm`; drop a level from `-sa` the release an attribution-only source covers it.

Applied today (Taiwan and India's admin 2 excluded by condition 1):

| Country | Levels | People added (M) | MB | Asset |
|---|---|---|---|---|
| CN | admin 2 (until COD-AB CHN is signed off), admin 3 (counties) | 1,393 | 32.0 | `chn-sa` |
| IN | admin 3 (tehsils; admin 2 is India Post's since data 2026.12) | 1,342 | 17.4 | `ind-sa` |
| RU | admin 2 (the federal cities' okrugs standing in) | 147.4 | 17.9 | `rus-sa` |
| IR | admin 2+3 | 87.1 | 3.2 | `irn-sa` |
| DZ | admin 2+3 | 43.0 | 5.1 | `dza-sa` |
| HK, MO, IL, JO, AL, XK, NI, MA, CU | admin 2 (MA, CU until COD-AB is signed off); IL, JO, AL, MA also admin 3 | 86.9 | 4.8 | `world-sa` (pooled) |
| **Total** | | **3,100** | **80.2** | **6 assets** |

With the blocked inputs signed off, `chn-sa` keeps the county level (22.5 MB), `ind-sa` the tehsils
(17.4 MB), Morocco keeps its communes and Cuba drops out: 13 countries, 69.5 MB, 6 assets.

Why moderate: strict differs only by Macao (0.7 million people, under its floor) and Albania's admin
3 (92.5%, under its 95%), which are judgement calls not worth a separate rule; permissive takes in
levels OSM covers only partly (US incorporated places, Korean dong, Brazilian districts, the UAE),
which an app cannot rely on, and adds 51 MB.

### Questions for the maintainer

1. **The rule** (moderate, strict or permissive), or other numbers.
2. **Stand-in levels.** China's admin 2 (97.8%) and Russia's (99.6%) pass only with the units of a
   deeper or shallower level standing in where the country skips the mapped one (China's
   municipalities, Russia's federal cities), as COD-AB does for China. Without them Russia's is 87.0%
   and fails the moderate gate (147 million people, 17.9 MB). Accept stand-ins?
3. **Hong Kong** depends on keeping the HKSAR terms refused (`china-family.md`): OSM's 18 districts
   are the `-sa` answer the issue anticipated, at 30 KB.
4. **India's tehsils** (96.1% of people, 17.4 MB) are the largest admin 3 OSM offers where no
   publishable source has one; LGD has them but is blocked and no longer read. Ship them as
   `ind-sa`, or wait for an attribution-only source?
5. **Settlements.** OSM's places would add local-language locality names for 2.0 billion people,
   but the names packs (#14) reach that from attribution-only sources; this study does not propose
   OSM places.

## Limitations

- One extract date (2026-12-15); OSM changes daily. The rule is meant to be re-measured per release.
- An administrative relation the extract's polygon cuts through does not assemble and is lost
  (units on the country's edge); for countries split across extracts (the US's four regions) a unit
  crossing a region boundary can be lost, which is part of OSM's 99.0% US county coverage.
- The `-sa` packs would be built per country, so a disputed area appears in whichever country the
  engine answers there (de facto), as the study counts it.
- The study's `sub` and level shares say where OSM has units, not whether those units are right;
  only the six reference countries were checked for that.
- Sizes are schema 2 study packs compressed with zlib, a stand-in for schema 3.

## Reproduce

```
# placewise, on the commit of this study
uv sync --group osm
export PACKBUILD_ARCHIVE=/var/mnt/scratch/dev/placewise-work/raw PACKBUILD_CACHE=<on the archive's file system>
uv run python -m packbuild.sources fetch openstreetmap
uv run --group osm python -m packbuild.osm <packs>/{world,world-towns,usa,can,ind}-2026.11.1 --data <placewise-data>
```

About an hour on one machine: 25 minutes to cut the 30 extracts (once), 15 to build the study
packs, 30 to measure 28.6 million 2 km cells.
