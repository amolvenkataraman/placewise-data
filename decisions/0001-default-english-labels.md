---
id: "0001"
title: Default English labels (the rule every naming entry applies)
status: proposed
places:
  - "*"
views: [de_facto]
labels:
  de_facto: "CLDR en, ' & ' → ' and ', 'St.' → 'Saint' (e.g. Saint Lucia, Antigua and Barbuda)"
focus: {lat: 13.909, lon: -60.978, zoom: 2}
points:
  - {name: "Saint Lucia", lat: 13.909, lon: -60.978}
  - {name: "Antigua and Barbuda", lat: 17.07, lon: -61.8}
proposed: 2026-12-15
approved: null
approved_by: null
supersedes: []
superseded_by: null
---

# 0001: Default English labels

## Question

Where do the default English names of countries, territories, subdivisions, disputed areas and
water bodies come from, when may they be overridden, and how does a view change them? Every other
naming entry in this register applies this rule.

## Places affected

- `*`: every country, territory and admin-1 placewise names in English, every Natural Earth
  disputed area, and every named sea, gulf or lake placewise answers.

## Current behaviour

- **Countries** (`packbuild/sources/naturalearth.py`, `src/placewise/engine/_layers.py`): the
  world pack stores Natural Earth's `NAME_EN` (else `NAME`); at lookup, when that name is a name of
  the same ISO code, the engine shows the short name from `src/placewise/constants/countries/countries.py`
  instead (ISO 3166-1 via Debian iso-codes, put in natural order). So today China is "China" (NE
  says "People's Republic of China"), Türkiye is "Türkiye" (NE: "Turkey"), Czechia "Czechia" (NE:
  "Czech Republic"). Units without an ISO code keep NE's `NAME_EN`: "Turkish Republic of Northern
  Cyprus", "Somaliland", and, for the Spratly Islands unit (`ne:PGA`), **"Wake Island"**, an error
  in Natural Earth's `NAME_EN` (see [0032](0032-south-china-sea-islands.md)).
- **Admin-1**: Natural Earth's `name_en`, unless `datasets/names/admin1.json` overrides it.
- **Disputed areas** (`Disputed.name`): Natural Earth's `BRK_NAME` ("W. Sahara", "N. Cyprus",
  "Pinnacle Is."), with `AREA_NAMES` spelling fixes and `VIEW_AREA_NAMES` per view.
- **Water bodies**: Natural Earth's marine and lake names (`packbuild/sources/water/naturalearth.py`);
  one name under every view.

Measured against CLDR 49 `en` (`territories.json`), 28 of the 249 ISO 3166-1 names placewise shows
today differ from CLDR's default value:

| Kind | Codes | placewise today → CLDR `en` |
|---|---|---|
| `&` for "and" | AG BA GS HM SJ ST TC TT WF | "Antigua and Barbuda" → "Antigua & Barbuda" |
| `St.` for "Saint" | BL KN LC MF PM SH VC | "Saint Lucia" → "St. Lucia" |
| Both Congos | CD CG | "Democratic Republic of the Congo" → "Congo - Kinshasa" (variant "Congo (DRC)") |
| Status in the name | HK MO PS | "Hong Kong" → "Hong Kong SAR China" (short "Hong Kong"); "Palestine" → "Palestinian Territories" (short "Palestine") |
| Other name | BQ CV MM PN TF UM | "Cabo Verde" → "Cape Verde"; "Myanmar" → "Myanmar (Burma)"; "Pitcairn" → "Pitcairn Islands" |
| Apostrophe | CI | "Côte d'Ivoire" → "Côte d’Ivoire" (U+2019) |

## Options considered

1. **CLDR `en` verbatim**: the locked policy's source, applied with no change. Gives "St. Lucia",
   "Antigua & Barbuda", "Congo - Kinshasa": CLDR's display-name style for menus, not the names
   map labels and addresses use.
2. **CLDR `en`, normalised, plus a small override file** (chosen at G1): CLDR's default value, with two
   mechanical normalisations (" & " → " and ", a leading "St. " → "Saint "), and a curated override
   only where CLDR's default is a status descriptor or a disambiguator rather than a name, where the
   unit has no CLDR code, or where CLDR is wrong. Every override cites an entry here.
3. **Keep today's ISO-derived names** (`countries.py`): stable, but not the locked policy, and ISO
   3166-1 short names are themselves political in places ("Taiwan, Province of China").
4. **UN M49 / UNTERM names**: formal and member-state centred ("Republic of Korea", "China, Hong
   Kong Special Administrative Region"); no entry for Taiwan or Kosovo.

## Sources

- Unicode CLDR 49, `en` territory names:
  https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-localenames-full/main/en/territories.json
  (retrieved 2026-12-15, SHA-256 `1326fb3bcdf8b8cf63df73ea02ea7f8bf7a8362cbb60bd12bcdb53f3ad22bf04`).
  Default values plus `-alt-short` and `-alt-variant` forms (quoted in each entry).
- Unicode CLDR 49, `en` subdivision names:
  https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-subdivisions-full/subdivisions/en/en.json
  (retrieved 2026-12-15, SHA-256 `5e0245bee8bc8b845ddc6c9f7e03f21ddd9d9c486326a90372fd99a8a76268b2`).
  Has no `cntw`, `cnhk` or `cnmo`: CLDR treats Taiwan, Hong Kong and Macao only as territories.
- Unicode CLDR 49, `en_GB` territory names (same path, `main/en-GB/`, retrieved 2026-12-15,
  SHA-256 `67964e025acffe2106c9315b68365dbf25da72e6a594e43383f0e0cae8623575`): differs from `en`
  only in dropping the full stop of "St." and "U.S." and in "St Vincent & the Grenadines".
- UN Statistics Division, *Standard country or area codes for statistical use (M49)*,
  https://unstats.un.org/unsd/methodology/m49/ (retrieved 2026-12-15).
- Natural Earth 1:10m admin-0 countries and disputed areas, archived
  `naturalearth/2026-12-15/countries/ne_10m_admin_0_countries.zip` (SHA-256
  `ce1ac7036499a0edd641fbc093cd209a98f96a49d2eca8480aaacad35138a7f6`) and
  `naturalearth/2026-12-15/disputed_areas/ne_10m_admin_0_disputed_areas.zip` (SHA-256
  `a250c1cf8ab68898399928a1fa1d5c242eb4de6335cb51a7f7a7f12a9f3c8438`); `VERSION.txt` in both
  zips reads `5.1.1`.
- UNGEGN, *Resolutions adopted at the eleven United Nations Conferences on the Standardization of
  Geographical Names 1967-2017*, resolution III/20 (1977), *Names of features beyond a single
  sovereignty*, p. 109,
  https://unstats.un.org/unsd/ungegn/documents/RES_UN_E_updated_1-11_CONF.pdf (retrieved
  2026-12-15): where countries sharing a feature do not agree on a common name, "it should be a
  general rule of international cartography that the name used by each of the countries concerned
  will be accepted".
- IHO, *Historic Outcomes at 2026 Assembly* (4 May 2026),
  https://iho.int/en/historic-outcomes-at-2026-assembly-new-leadership-new-structures-and-global-standards
  (retrieved 2026-12-15): S-130 gives "a system of unique numerical identifiers for oceans and seas,
  instead of names", which "will enable countries to then use their name of choice in their
  national products and services". The international standard no longer names seas.

## Rule chosen

1. **Countries and territories with an ISO 3166-1 code**: CLDR `en`'s default value for the code
   (from the CLDR release pinned in `sources.lock.json`), normalised mechanically: " & " becomes
   " and ", a leading "St. " becomes "Saint ", and (if [0042](0042-cote-d-ivoire.md) is approved)
   U+2019 becomes an ASCII apostrophe. No other change.
2. **Overrides** (one file in `datasets/names/`, each row citing an entry here) only when:
   a. CLDR's default carries a status descriptor or a disambiguator that is not part of the name
      (HK, MO, PS, MM, CD, CG), in which case CLDR's own `-alt-short` form is preferred when it
      exists;
   b. the unit has no CLDR code (Natural Earth's de facto and pseudo-units: Northern Cyprus,
      Somaliland, the Spratly Islands ...);
   c. CLDR is wrong or out of date (in this batch: subdivision `npp7` "Province 7", now
      Sudurpashchim, [0013](0013-kalapani-lipulekh.md)).
3. **Admin-1**: CLDR `en` subdivision names where CLDR has the code, else today's pipeline (Natural
   Earth `name_en` plus `datasets/names/admin1.json`). A difference between the two goes in
   `admin1.json` with a note (see [0008](0008-gilgit-baltistan.md)).
4. **Disputed areas**: the area's common English name, unless that name is one claimant's state
   name or status term (then a geographic descriptor). Natural Earth's abbreviations ("W. Sahara",
   "Is.") and cartographic descriptors ("Near Om Parvat") are replaced.
5. **Contested islands** take the de facto administrator's name by default ("Dokdo", "Senkaku
   Islands", "Southern Kuril Islands", "Falkland Islands") and each claimant's name under its view
   ([0029](0029-senkaku-diaoyu.md), [0030](0030-dokdo-takeshima.md), [0031](0031-kuril-islands.md),
   [0024](0024-falklands-malvinas.md)); they do not get dual names.
6. **Water bodies whose coastal states have long disagreed on the name** get a dual name:
   `"<A> (<B>)"`, where `<A>` is the name in the most widely used English reference (the name IHO
   S-23 (1953) used, which the UN, the US BGN and most atlases still use) and `<B>` the name of the
   other coastal states: "Sea of Japan (East Sea)" ([0033](0033-sea-of-japan.md)), "Persian Gulf
   (Arabian Gulf)" ([0034](0034-persian-gulf.md)). A view whose government uses one name gets that
   name alone. A water body that one government has **renamed** keeps its established name alone
   by default, and the new name only under that government's view: "Gulf of Mexico" (US: "Gulf of
   America", [0035](0035-gulf-of-mexico.md)), "Lake Ontario" (US: "Lake America",
   [0036](0036-lake-ontario.md)).
7. **View-specific names**: a view may use its government's **official geographic name** for a
   place that government contests or has renamed ("Gulf of America" and "Lake America" under US,
   "Malvinas Islands" under AR, "Zangnan" under CN), only under that view, each recorded in an
   entry here. A view **never** shows a characterising term, a word that qualifies the other
   side's presence or legitimacy rather than naming the place ("occupied", "illegally occupied",
   "so-called"): where a government's term is one, the view shows the default name
   ([0007](0007-jammu-and-kashmir.md), [0009](0009-azad-kashmir.md)). A view never changes a label
   for a place it does not contest.
8. **Search** finds every name: CLDR's `-alt-short` and `-alt-variant` forms, every view's name and
   the previous default label become aliases of the place, whatever view is applied.

Who an area belongs to by default (as distinct from what it is called) is
[0043](0043-default-assignment-of-disputed-areas.md)'s rule.

## Rationale

CLDR is maintained by a standards body with a documented, cross-vendor process, is used by every
major OS and browser, and is neutral by construction (it offers alternative forms rather than
taking sides). Two of its conventions, "&" and "St.", are display-space choices for pickers and
lists; normalising them mechanically keeps the source and the rule (one sentence, no judgement per
country) while giving labels that read like names. The override file stays small (under twenty rows after
this batch, most of them units CLDR has no code for) and each row is argued here.

Dual names for water bodies follow UNGEGN III/20's principle that no one country's name excludes
another's; with S-130 the IHO no longer names seas at all, so no international standard settles
them. Where the disagreement is long-standing between coastal states (Sea of Japan, Persian Gulf),
both names belong in the default; where one government has recently renamed a shared feature
(Gulf of Mexico, Lake Ontario), the established name stays the default and the new one is that
government's view. View names follow the locked policy (the US view gives "Gulf of America"); a
government's official geographic name is a name, a characterising term is a claim, and only names
are labels.

Maintainer's answers at gate G1 (2026-12-15) settled: the two normalisations (answer 1); the
per-view naming rule, with characterising terms excluded (answer 3); islands by administrator's
name and the four water bodies (answer 4).

## Per-view answers

Not applicable: this entry is the rule; each place's entry gives its per-view answers.

## Open questions

- **Normalisation** (rule 1): settled at G1 (accepted); recorded here for the label diff. 15
  labels still differ from today: the six overridden here (HK, MO, PS, MM, CD, CG, which keep
  today's form or CLDR's short form), CI's apostrophe, and eight that would change: BQ "Caribbean Netherlands", CV "Cape Verde",
  GS "South Georgia and South Sandwich Islands", PN "Pitcairn Islands", ST "São Tomé and
  Príncipe", TF "French Southern and Antarctic Lands", UM "U.S. Outlying Islands", VC "Saint
  Vincent and Grenadines" (measured with placewise's `COUNTRIES` against CLDR 49).
- **Both Congos** (rule 2a): CLDR's default ("Congo - Kinshasa") is a disambiguator. Proposed
  override: "Democratic Republic of the Congo" and "Republic of the Congo" (today's labels, the
  countries' own short forms and UN M49's "Democratic Republic of the Congo" / "Congo"); CLDR's
  variants "Congo (DRC)" / "Congo (Republic)" are the alternative. Not a quick-link; to confirm.
- **Cabo Verde**: CLDR `en` says "Cape Verde" (variant "Cabo Verde"); the country asked the UN in
  2013 to use "Cabo Verde", and UN M49 does. Override to "Cabo Verde" under rule 2c? Not proposed
  here (not a Sandbox quick-link), flagged for a later batch.
- **Typography**: CLDR uses U+2019 in "Côte d’Ivoire"; see [0042](0042-cote-d-ivoire.md).
