# The language policy: which languages are local, per country, region and disputed area

The method, sources and curation rules behind `datasets/languages/` (placewise-data#1), the dataset
placewise reads to decide which of a place's names is *local* (amolvenkataraman/placewise#14). The
rule the curation applies is decision [0044](../decisions/0044-local-languages-rule.pkl); the
contested calls are [0045](../decisions/0045-indian-states-languages.pkl) (India),
[0046](../decisions/0046-chinese-scripts-and-autonomous-regions.pkl) (Chinese, China's autonomous
regions), [0047](../decisions/0047-order-of-co-official-languages.pkl) (order of co-official
languages) and [0048](../decisions/0048-disputed-areas-languages.pkl) (disputed areas), all
approved.

## What the dataset answers

For any place: *in which languages do the people there, and their administration, write place
names, the most used first?* placewise resolves a name along

1. the caller's `languages=` (per query);
2. the library or server setting (default `local`);
3. the operator's per-region overrides (`IN-TN` → `ta`, `en`);
4. **this dataset's list for the place** (what `local` means, wherever it appears in a list);
5. the stored name.

The list for a place is its disputed area's (under the view asked for, the area's `views` entry
first), else its first-level region's, else its country's. Local names are required, English best
effort: a Latin-script local name (Mizo, Hawaiian, Afaan Oromo) is not English, and English is in a
list only where it is itself in local use. The pack planner (placewise#21) reads the same lists:
location packs carry each place's local names, other languages go in names packs.

## Files

| File | What it holds |
|---|---|
| `datasets/languages/world.json` | `countries`: one entry per ISO 3166-1 alpha-2 code (249) and Natural Earth's Kosovo (`XK`); `areas`: one per Natural Earth disputed area (`area:<name>`, the decision register's ids) and admin-0 unit without an ISO code (`ne:XXX`), 116; `tags`: every BCP-47 tag used, with its English name; `sources` |
| `datasets/languages/<alpha-3>.json` | `subdivisions` of one country, keyed by the world pack's admin-1 ids (`iso:IN-TN`; `ne:...` where Natural Earth has no ISO 3166-2 code), for the regions whose order differs from the country's; `sources` of its own |
| `datasets/languages/schema.json` | JSON Schema (draft 2020-12) of both kinds of file |

An entry is `{"languages": [...], "sources": [...]}` with optional `notes` (why, especially where
it departs from CLDR), `decision` (the register entry for a contested list) and `alternates` (a
listed tag → other forms of the same language some readers prefer: `zh-Hant-HK` → `zh-Hans` for
mainland readers; the resolver may substitute one when asked, the default order is unchanged). An
area also has `holder` (the country the de facto view gives it, null for none) and, where a
claimant names it in a language the people there do not use, `views` (the claimant's own Natural
Earth view → its list).

placewise's `packbuild.languages` loads and checks it:

```
uv run python -m packbuild.languages check                       # structure, tags, sources, every country
uv run python -m packbuild.languages check --world-pack PATH --cldr   # + admin-1 and area ids, views, CLDR's tags
uv run python -m packbuild.languages seed                        # the CLDR seed beside every curated departure
```

The checks: canonical BCP-47 tags (lowercase language, titlecase Script, uppercase REGION or a UN
M.49 area, variants; `local` is never a tag), Chinese always with its script, one language in two
forms only with the script or region that tells them apart, every tag declared in `tags` and every
declared tag used; every ISO 3166-1 country has an entry; sources resolve (a per-country file may
use world.json's and its own) and each has a URL or archived path; subdivision ids are admin-1 ids
the world pack puts in that country; every disputed area and non-ISO unit of the world pack has an
entry and no entry is stale; views are the pack's; holders are countries or `ne:` units with
entries; with `--cldr`, every tag's language and script is in CLDR's likelySubtags. The unit tests
(`tests/packbuild/test_languages.py`) cover the checks; `tests/e2e/test_e2e_languages.py` runs them
on the real dataset against the world pack and pins the cases of placewise#14's acceptance list.

## Method

1. **Seed** from Unicode CLDR 49's `territoryInfo` (source `cldr`, archived
   `cldr/2026-12-15/territory_info/territoryInfo.json`, SHA-256
   `c8aa7654c87de234118f14ada0e1466eb09467bed4048da7eab3e7e63ffe335d`): each territory's languages
   with official status `official` or `de_facto_official`, the most spoken first
   (`_populationPercent`); where a territory has none, its most spoken language. Tags take a script
   where CLDR gives one, where the territory writes the language in another script than its default
   (likelySubtags), where the territory lists it in several scripts, and always for Chinese;
   Traditional Chinese takes its region in Hong Kong, Macao and Taiwan.
2. **Curate** each country against what place names are actually written in, from the country's
   constitution or language law and, for order, its census. A departure from the seed cites its
   source and says why in `notes`. 25 countries depart (below); the other 225 are CLDR's seed
   (some written without a redundant script subtag, `en` for CLDR's `en-Latn`).
3. **Regions**: a per-country file wherever the country's own list would be wrong for a
   first-level region, from the region's language law, statute or census.
4. **Areas**: every Natural Earth disputed area and non-ISO unit, with the list of the people who
   live there and the holder from the decision register.

## Curation rules

1. **Written, not spoken.** Swiss German (`gsw`) and Cantonese (`yue`) are spoken; place names are
   written in Standard German and Chinese. Wolof is Senegal's most spoken language; place names are
   French.
2. **Official status is evidence, not the test.** Morocco's French and the Netherlands' Bonaire
   Papiamento are listed; Sanskrit (official in Himachal Pradesh and Uttarakhand) is not.
3. **English** only where it is itself in local use for place names (rule 3 of 0044).
4. **Order** by use for place names; where the official forms are in one language (Aosta, Galicia,
   Catalonia), that language first (0047).
5. **Scripts and regions** where they decide spelling (`zh-Hans`, `zh-Hant-HK`, `zh-Hant-MO`,
   `zh-Hant-TW`, `fa-AF`, `sr-Cyrl`/`sr-Latn`, `mni-Mtei`, `pa-Guru`, `ms-Latn`/`ms-Arab`,
   `mn-Cyrl`, `kk-Cyrl`); never where the language has one script in practice (`hi`, not `hi-Deva`).
6. **Alternates**, not reordering, for a reader's script preference (mainland readers in Hong Kong,
   Macao and Taiwan; Taiwanese and Hong Kong readers in China; Latin Kazakh; traditional Mongolian;
   Serbian Cyrillic in Montenegro; Manipuri in Bangla script).
7. **Areas** follow the people there; a view changes an area's list only for the claimant's own
   view and only where its government names the place in a language the people do not use (0048).
8. **Explicit, never inherited by accident**: Hong Kong, Macao, Taiwan and every disputed area have
   their own entries; Natural Earth's non-ISO units (Somaliland, Northern Cyprus, Siachen, the
   Spratlys ...) too.

## Coverage of the dataset

- **Countries**: 250 (all 249 ISO 3166-1 codes and `XK`), 196 distinct tags.
- **Subdivisions**: 225 in 23 per-country files:

  | File | Regions | What differs |
  |---|---|---|
  | `ind.json` | all 36 | each state's and union territory's languages (0045) |
  | `che.json` | all 26 cantons | German, French, Italian, bilingual and trilingual cantons |
  | `gbr.json` | 22 Welsh principal areas, Eilean Siar, Highland | Welsh; Gaelic |
  | `rus.json` | 19 republics | their state languages after Russian |
  | `esp.json` | 17 provinces | Catalonia, Balearics, Valencia, Basque Country, Navarre, Galicia, Asturias (Aran noted) |
  | `nga.json` | 28 states | Hausa, Yoruba, Igbo after English |
  | `bel.json` | all 11 | Dutch, French, German regions; Brussels bilingual |
  | `zaf.json` | all 9 provinces | provincial languages |
  | `lka.json` | 9 districts | Tamil-majority districts |
  | `bih.json` | 10 units | Republika Srpska; Croat-majority cantons |
  | `ita.json` | 6 provinces | South Tyrol, Aosta Valley, Friuli Venezia Giulia |
  | `eth.json` | 5 regions | Oromia, Tigray, Somali, Afar, Dire Dawa |
  | `chn.json` | 4 | Tibet, Xinjiang, Inner Mongolia, Guangxi |
  | `nld.json` | 4 | Friesland, Bonaire, Saba, Sint Eustatius |
  | `can.json` | 3 | Quebec, New Brunswick, Nunavut |
  | `rou.json` | 3 | Harghita, Covasna, Mureș |
  | `irq.json` | 3 | the Kurdistan Region |
  | `cmr.json`, `nor.json` | 2 each | English-speaking regions; Sami areas |
  | `fin.json`, `pak.json`, `usa.json`, `mda.json` | 1 each | Ostrobothnia; Sindh; Hawaii; Gagauzia |

- **Canada** (maintainer's direction, 2026-12-17, amolvenkataraman/placewise#33): the local language is
  French in Quebec and English in the other provinces; New Brunswick and the territories keep their
  lists. An official name (Statistics Canada, CGNDB, GeoNames' main name) counts in every language
  that has no form of its own. Where English has one it is the English display name (Montreal,
  Quebec City), and the official name (Montréal, Québec) the local one; both are searchable.

- **Areas**: 116 (every area of the world pack's `worldviews` layer and every `ne:` unit), 56 of
  them under an assignment decision of their own; 39 with `views`.

**Departures from the CLDR seed** (`python -m packbuild.languages seed`): AF (`fa-AF`), AQ and HM
(no CLDR data), AZ (Latin only), BA (no Cyrillic Bosnian), BQ (Papiamento, English), CC (Cocos
Malay), CH and LI (no Swiss German; Romansh added), IQ (Kurdish), KZ (Kazakh first), MA (`zgh` for
CLDR's `tzm`), MK (Albanian since 2019), MN (Cyrillic made explicit, the traditional script an
alternate), MO (no Cantonese), NG (English only nationally), NO and SJ (`no`), SN (French first),
TW (no Hokkien or Hakka for place names), UA (no Russian), UG (English first), ZA (all eleven
spoken official languages); GB and IN only drop CLDR's redundant script.

## Not yet covered (candidates)

Below the first level or not yet sourced, each a candidate for a later pass (the world pack's
admin-1 is often too coarse to say it):

- Kosovo's Serb-majority municipalities (Natural Earth admin-1 `ne:KOS-*`); North Macedonia's
  Albanian-majority municipalities; Serbia's Vojvodina (Hungarian, Slovak, Romanian, Rusyn, in
  districts).
- Minority languages on signs in municipalities: Austria (Burgenland Croatian, Hungarian; Carinthian
  Slovene), Germany (Sorbian, Danish, North Frisian), Slovenia (Italian, Hungarian), Slovakia
  (Hungarian), Poland (Kashubian, German), France (Breton, Basque, Corsican, Alsatian), Italy
  (Sardinian; the other Law 482 minorities), Spain (Aran, the Catalan strip of Aragon), the UK
  (Cornish), Sweden and Finland (Sami, Meänkieli).
- Northwest Territories' nine indigenous official languages and Yukon's; Ontario's French-designated
  areas.
- Kenya's counties (Natural Earth still draws the eight old provinces, none of which differs from
  the country), Pakistan's Punjab, Khyber Pakhtunkhwa and Balochistan (no provincial official
  language), Malaysia's Sabah and Sarawak, Indonesia's provinces (regional scripts on signs: Javanese,
  Balinese, Sundanese), the Philippines' regions.
- China's autonomous prefectures and counties (Yanbian Korean; Tibetan, Yi, Dai ...), at admin-2.
- India below the state: Darjeeling (Nepali), Mahe and Yanam (Malayalam, Telugu), Bodoland (Bodo).

## Coverage metric

placewise's `packbuild coverage` counts a feature's name as local when its tag is in the list of
the feature's admin-1 (where the policy has one) or country, tags matching as
`packbuild.languages.matches` says (same language, no script or region contradicting: `zh-Hans`
does not match `zh-Hant-HK`), or when the field is itself the builder's local-language name. The
report records the dataset's digest in `inputs.languages`. Disputed areas' lists are not used by
coverage yet (features count under their de facto country and admin-1).
