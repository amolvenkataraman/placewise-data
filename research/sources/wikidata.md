---
updates: continuous
---

# wikidata: Wikidata

## What it is

Wikidata, the structured knowledge base of the Wikimedia Foundation. packbuild does not read a
Wikidata dump: it runs SPARQL queries against two query services and caches each answer. The data
has no edition; each answer is a snapshot of the service's copy of Wikidata on the day it was
asked, pinned by the lockfile hash of the cached result.

## Where it comes from

- Landing page: https://www.wikidata.org
- Query services:
  - Wikidata Query Service (WDQS), run by the Wikimedia Foundation: `https://query.wikidata.org/sparql?format=json&query=...`
  - QLever's Wikidata endpoint, run by the University of Freiburg's chair of Algorithms and Data
    Structures: `https://qlever.dev/api/wikidata?action=tsv_export&query=...`
- Downloads packbuild uses (registry keys; the full URLs, with the SPARQL text URL-encoded, are in
  the registry files named):
  - WDQS, JSON: `driving_side` (`sources/countries.json`); `parks_national`,
    `parks_tiger_reserves`, `parks_wildlife_refuges`, `parks_india` (`sources/parks.json`, world);
    `water_lakes`, `water_reservoirs` (`sources/water.json`).
  - QLever, TSV: `notable_airport`, `notable_station`, `notable_university`, `notable_campus`,
    `notable_stadium`, `notable_museum`, `notable_religious_site`, `notable_bridge`,
    `notable_park`, `notable_beach`, `notable_landmark`, `notable_viewpoint`, `notable_building`
    (`sources/notable.json`; built by `packbuild/sources/notable/kinds.py`, a test keeps them
    equal); `parks_wdpa` (`sources/parks.json`, eur).

## Terms

Registry licence id: `CC0-1.0`. Registry credit line: "Wikidata (wikidata.org), CC0". The terms
support both for the structured data the queries return (items, properties, labels, aliases,
statements, sitelink counts).

> All structured data (i.e. the main, Property, Lexeme, and EntitySchema namespaces) is released
> into the public domain under Creative Commons Zero. Text in other namespaces is copyrighted and
> available under the Creative Commons Attribution-ShareAlike 4.0 License.

https://www.wikidata.org/wiki/Wikidata:Licensing (retrieved 2026-12-15)

> When any Wikidata user makes a contribution to Wikidata, that user applies a CC0 license to their
> contribution as a term of use of the Wikidata website.

https://www.wikidata.org/wiki/Wikidata:Licensing (retrieved 2026-12-15)

Credit is not required under CC0; the registry's credit line is a courtesy.

### Query services

The query services add no licence of their own to the data; they have usage rules.

WDQS:

> There is a hard query deadline configured which is set to 60 seconds. There are also following
> limits: One client (user agent + IP) is allowed 60 seconds of processing time each 60 seconds One
> client is allowed 30 error queries per minute Clients exceeding the limits above are throttled
> with HTTP code 429. Use Retry-After header to see when the request can be repeated. If the client
> ignores 429 responses and continues to produce requests over the limits, it can be temporarily
> banned from the service. Clients who don’t comply with the User-Agent policy may be blocked
> completely – make sure to send a good User-Agent header.

https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual (retrieved 2026-12-15)

> Scripts should use an informative User-Agent string with contact information, or they may be
> blocked without notice.

https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy (retrieved 2026-12-15)

Use of WDQS is also subject to the Wikimedia Terms of Use (linked from every Wikimedia page). These
are operational rules (rate limits, a descriptive User-Agent), not conditions on the data.

QLever: https://qlever.dev/ and https://qlever.dev/wikidata (retrieved 2026-12-15) show the query
interface and backend information (backend URL `https://qlever.dev/api/wikidata`) but no terms of
use, usage policy or rate limits; the QLever README on GitHub (`ad-freiburg/qlever`) asks
researchers to cite its papers and says nothing about the public endpoint's terms, and the
documentation site (https://docs.qlever.dev/ and its FAQ, retrieved 2026-12-15) has none either.
No usage policy was found. It is an academic service with no service-level agreement, so the registry's
choice to cache every answer and rebuild offline is the right one.

## Coverage

Global. What each query returns:

- Driving side (P1622: Q11920728 left, Q14565199 right) of every item with an ISO 3166-1 alpha-2
  code (P297), deprecated statements and those with an end time (P582) left out.
- Notable places: items of each allowlisted class or its subclasses with a coordinate, an English
  label and at least one sitelink, never dissolved, demolished or closed (P576, P3999), with
  English aliases, country (P17) and kind-specific codes (IATA P238, ICAO P239, station codes,
  IPEDS P1771, AISHE P6392).
- Parks known by a point (national parks, tiger reserves, wildlife refuges, India's protected
  areas) with area (P2046); English labels for WDPA ids (P809).
- English names of lakes, reservoirs and related classes that have coordinates and an English
  Wikipedia article (about 14,000 and 4,000 items, November 2026).

## Quirks and how packbuild uses it

From the registry (`sources/countries.json`, `notable.json`, `parks.json`, `water.json`):

- `world/country_facts`: driving side; a code whose current statements disagree gets none.
  Cached on the first build; `--refresh` asks again.
- `world-notable/notable`: one query per kind on QLever (WDQS times out on classes this big; the
  Wikidata API rate-limits), about 110 MB of TSV, each cached with a sidecar (URL, SHA-256,
  retrieval date); a cached result whose sidecar names another query is not reused. Country (P17)
  is informational only. Ranked with `qrank`.
- `eur-parks/*`: English name of the item whose WDPA id (P809) is the site's natDAId, the oldest
  item when several share one id; on QLever because WDQS cuts the 112k-row answer off at its 60 s
  limit when busy.
- `world-parks/park_points`: radius of a circle of the item's area, capped at 30 km; such parks
  are only ever "near"; P17 only leaves out the US and Canada.
- `world-water/lakes`: an item names a HydroLAKES outline its point falls in when neither Natural
  Earth nor another item already names it (Dal Lake, Wular Lake, Loktak Lake).
- The answers change as Wikidata is edited; the same query on another day gives a different file
  and hash.

## Names (placewise#14)

Download `names_labels` (`sources/names.json`) is QLever's endpoint itself,
`https://qlever.dev/api/wikidata`, asked by POST (`packbuild/localnames/wikidata.py`). Its inputs
are page folders (kind `pages`), one per lookup, each with `ids.txt` (the keys asked) and one
verbatim TSV answer per batch of 2,000 keys, the sidecar's SHA-256 covering the pages in order:

- `names_labels/geonames`: the items whose GeoNames id (P1566) is one of the pack features' ids
  that GeoNames' own `wkdt` rows and Natural Earth do not already link;
- `names_labels/codes`: the items of US county FIPS codes (P882) and India's LGD state, district
  and local-body codes (P12747, P12746, P6425) the packs store;
- `names_labels/labels`: for every linked item (about 242,000), its labels (`rdfs:label`),
  aliases (`skos:altLabel`), official names (P1448), native labels (P1705) and short names
  (P1813) in every language.
- `names_labels/labels-more`: the same, for the items linked after `labels` was archived (2,821
  for the 2026.12 packs: features of packs new in 2026.12, and the ocean halves' own items,
  decision 0067); the build reads it after `labels`.

Each request names its keys one by one (a VALUES list), so the answers hold only the packs' items;
requests go one at a time with a 1 s pause, a descriptive User-Agent and Retry-After honoured. The
recipe in the lockfile entry (`fetch.method` `wikidata-values`) asks again for the keys of the
newest archived `ids.txt`. Labels are kind `local`, official names (often the formal long name:
"People's Republic of China") `official`, aliases and short names `alias`; Wikimedia language codes
are mapped to BCP-47 (`sr-ec` to `sr-Cyrl`, `zh-min-nan` to `nan`, `mul` kept as `mul`).

## Archived inputs

<!-- lock:begin -->
Generated from `sources.lock.json` by `python -m packbuild.sources lock`; do not edit.

| File | Retrieved | Size (bytes) | SHA-256 | Archived |
|---|---|---|---|---|
| `driving_side/sparql` | 2026-12-15 | 49,427 | `4624d777655bd375c5c03829e066099662ce49f7cea11a0130264a5dbd405622` | yes |
| `entity_q148/Q148.json` | 2026-12-16 | 1,076,495 | `314e705b3f2ad5b7f2242c4a7dc141df2e94e9a9a3d524ebd5194862228fa8f9` | yes |
| `names_labels/codes` | 2026-12-15 | 103,455 | `5a3d0f5580d84f0409b95a1774ae8c76868650d2e37769cdf9fa710e563e6bd3` | yes |
| `names_labels/geonames` | 2026-12-15 | 1,693,195 | `76d7baab5ba7099b9b544c00e40fcc861bb95da98ced27e9e7a4678dd9bbf6ec` | yes |
| `names_labels/labels` | 2026-12-15 | 310,560,518 | `f06ecb58a2e28f9f00da9e425684d0147d3e1a4509ddf66c795e34e85f8f9974` | yes |
| `names_labels/labels-more` | 2026-12-18 | 1,136,594 | `c225950eaca1e1386ffd6253c95389a2f8dcf1af46b739a8a8f7f3ea12840332` | yes |
| `notable_airport/wikidata` | 2026-12-15 | 1,115,842 | `eedb0cde2694db955f78e854f5480460af33fc02a83a2f99f8191b831c9a3455` | yes |
| `notable_beach/wikidata` | 2026-12-15 | 1,435,499 | `4047d3fbd37890ddbad201681e589b31aa49ec628bf89f12e5bdbee97f772440` | yes |
| `notable_bridge/wikidata` | 2026-12-15 | 3,783,998 | `c33441544d2dd4ffbca638271c0d5d6116ac8b91a49c98430862b1bbf857eb10` | yes |
| `notable_building/wikidata` | 2026-12-15 | 10,374,911 | `97b7f33fd51120cf0bd963aa48eab677aa606ae93586533cce0d71d6d042f67f` | yes |
| `notable_campus/wikidata` | 2026-12-15 | 132,442 | `4d1384f3af3226cfbd2b9e24050abea55aacf2793422f1958748642d80a3e126` | yes |
| `notable_landmark/wikidata` | 2026-12-15 | 25,071,766 | `e221ad2c1e645190ceeaf64ebe45f3f61196351f9c7e7733288ca07a6f1a0fbd` | yes |
| `notable_museum/wikidata` | 2026-12-15 | 5,301,410 | `dca793be020593117ce2e605b066605e1a29c7e85c808fbf603c394ed3378c37` | yes |
| `notable_park/wikidata` | 2026-12-15 | 10,124,425 | `ab01249294255d966f186cd6337401e6e04578235c688ecdfb1838fe71172c1a` | yes |
| `notable_religious_site/wikidata` | 2026-12-15 | 36,363,698 | `1c35d7406eff16f926ad4fdb4a7e07b4140eff5a239312f6d5f3c7f4a6559ce1` | yes |
| `notable_stadium/wikidata` | 2026-12-15 | 1,589,718 | `eb65a705553cd2e8bde8a1e25dc2b0e476b35e3772d08a04f1f961b86513fea1` | yes |
| `notable_station/wikidata` | 2026-12-15 | 11,209,474 | `aa7e8cfd2bf717cee3a342077f2c677e3e853613c56437e5fdb813c507633d39` | yes |
| `notable_university/wikidata` | 2026-12-15 | 3,425,509 | `c83b7e3e6e28a73fe48a8e1be90193721c931a7280a22ced516f0798d118a38f` | yes |
| `notable_viewpoint/wikidata` | 2026-12-15 | 340,329 | `ee32b1f3b71c864d023c4022675699b8f7d0cc375b0e5174559f3f8ff33d82c8` | yes |
| `parks_india/sparql` | 2026-12-15 | 583,923 | `637a196591918d5d8167f362e25a7c525c927b08e4dcc338e6c6f268a5fc9941` | yes |
| `parks_national/sparql` | 2026-12-15 | 5,606,483 | `53ac8805fe1c3b1d2c89a34712fcda82f8fc9976885b9c3b0e4be056adf3cb4e` | yes |
| `parks_tiger_reserves/sparql` | 2026-12-15 | 9,962 | `7801aa299254889c532b8f1a0059ccc0447ec913336e34410018a256e9e64792` | yes |
| `parks_wdpa/wikidata` | 2026-12-15 | 9,474,974 | `95cbd998e9aff921fefc0da6d914cbdeb0edc75c1d47da7f3f7c7e80ef93bd09` | yes |
| `parks_wildlife_refuges/sparql` | 2026-12-15 | 1,155,714 | `ebd7504f4188091ecf26656b1b478ef8cda5f9b4597749fa2df0c0cc98aafdec` | yes |
| `water_lakes/sparql` | 2026-12-15 | 5,681,098 | `28969eff87c8a1e5d9e360e03aa5685daa855e422e41fbd6b3db21c52b89ce55` | yes |
| `water_reservoirs/sparql` | 2026-12-15 | 1,685,519 | `72338faa88879990f5e5c88a7be294f1f07e141caa7bf9f37a6ad358a2e0171e` | yes |
<!-- lock:end -->
