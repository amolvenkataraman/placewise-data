# Worldviews

Per worldview, what placewise answers for contested places: the country, admin-1 and admin-2 of
disputed areas, units and subdivisions; the names that differ by view; and disputed islands and
sea areas with the Marine Regions polygons that draw their waters. placewise's worldview 2.0
(amolvenkataraman/placewise#20) reads it; until then the engine still answers from
`placewise.constants.worldviews`. A curated dataset under CC BY 4.0
([`../LICENSE.md`](../LICENSE.md)). Nothing here is an official determination of any territory's
status ([`DISCLAIMER.md`](../../DISCLAIMER.md)).

Every entry names the decision register record that governs it (`"decision": "NNNN"`,
[`decisions/`](../../decisions/)); each such record pins the files whose rows cite it. Nothing
contested ships until its record is approved.

## Files

| File | Keyed by | What |
|---|---|---|
| `areas.json` | `ne:<NE_ID>` | Natural Earth's 99 disputed areas (the world pack's `worldviews` layer): holder, de facto admin-1, claimants, per-view country, admin-1, admin-2 |
| `units.json` | `iso:XX`, `ne:XXX` | Admin-0 units of the world pack's `countries` layer that are not simply themselves in every view: pseudo-units (Siachen, Spratlys, Bir Tawil ...), units a view merges (Hong Kong and Macao under CN), whole-country view claims |
| `subdivisions.json` | admin-1 ids | Admin-1 units a view moves on their own (Kinmen; the four oblasts of 0014; Crimea's admin-1 inside Russia's polygon), and `view_only`: the admin-1 units that exist only under a view (`iso:CN-HK`, `iso:RS-KM`, `iso:NP-P7` ...) |
| `names.json` | pack ids | Names that differ by view, with the default label and search aliases; per view, names in other languages (`languages`: China under TW, 0051) |
| `maritime.json` | slug | Disputed islands and sea areas: holder, claimants, per-view answer, and the Marine Regions EEZ v12 polygons (MRGID) of their waters |
| `../names/overrides.json` | list | The default English label overrides over CLDR `en` (decision 0001), and the aliases never shown or searched (0054) |
| `schema.json` | | The JSON Schema of all six files |

## Ids

- **Disputed areas**: `ne:<NE_ID>`, Natural Earth's stable feature id, as the world pack's
  `worldviews` layer stores it. `ne_name` keeps Natural Earth's `BRK_NAME` (the register's
  provisional `area:<name>` id) for reading. A unit's `ne_name` is one of Natural Earth's English
  name fields for the row (`NAME`, `NAME_LONG`, `ADMIN`, `FORMAL_EN` ...); `NAME_EN` only where it
  shares a word with them (it is wrong for `PGA`, the Spratly Islands: "Wake Island").
- **Countries and units**: the world pack's country ids, written as the answer gives them:
  ISO 3166-1 alpha-2 (`XK` for Kosovo), or `ne:XXX` for a Natural Earth unit without an ISO code.
- **Admin-1**: the world pack's admin-1 ids (`iso:XX-YY`, `ne:...`), or a `view_only` id.
- **Water bodies**: the world-water pack's ids (`wikidata:Q27092` is the Sea of Japan).
- **Sea areas**: Marine Regions' MRGID of each EEZ v12 polygon.
- **Views**: the register's view codes (`decisions/schema/Views.pkl`): Natural Earth's 31 points of
  view. `de_facto` is the entry itself (`holder`, `admin1`), never a key of `views`.

## Answers

An entry gives its de facto answer and, under `views`, every view whose answer differs; views not
listed answer as de facto.

- `holder`: the de facto country, `null` for none (Bir Tawil, the Spratlys).
- `admin1`: an admin-1 id; `null` for none; **absent** for the admin-1 polygon under the point.
  Under a view that gives another country than the polygon's, absent is allowed only where the
  polygon is that country's own (Western Sahara's Moroccan regions); otherwise the view names one
  or `null` (0002).
- `demote: true`: the admin-1 polygon under the point becomes the admin-2 (Hong Kong's districts
  under CN, Kinmen under Fujian).
- `disputed`: `Result.disputed`; every area is flagged (0003), so it is written only where it is
  false (a unit's whole-country claim) or for a subdivision.
- `ne`, `ne_holder`: Natural Earth's code, where the entry departs from Natural Earth's column.
  The check compares each view with Natural Earth and fails on a difference not so marked.
  Natural Earth's indeterminate codes (`B16`, `UUU`, `-99`, ...) and a row's own code fall back to
  de facto (0049).
- A subdivision entry wins over its area's for the admin-1; the two must agree on the country.
- `names.json` `views` holds each view's English name; `languages` the same view's names in other
  languages, by canonical BCP-47 tag (`{"TW": {"zh-Hant": "中華人民共和國", ...}}`), each cited in the
  entry's `sources`. A view in `languages` has its English name in `views`.

## Validation

In a placewise checkout beside this one:

```sh
uv run python -m packbuild.worldviews check                       # structure, ids, decisions, views
uv run python -m packbuild.worldviews check --packs <packs dir>   # also against the built packs
```

The check fails on an unknown view code, a decision id the register does not have, or an id the
packs do not carry, and on any departure from Natural Earth not marked with `ne`. With the raw
archive (`$PACKBUILD_ARCHIVE`) or `--natural-earth COUNTRIES_SHP DISPUTED_SHP`, it also fails on an
`ne_name` that is not Natural Earth's own name of its row.

Admin-1 units Natural Earth does not draw are drawn into the world pack from a country source, and
listed here like any other: `iso:TW-LIE` Lienchiang (Matsu) comes from NLSC's county file through
the `twn` pack (placewise's `packbuild.offshore_islands`).
