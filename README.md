# placewise-data

Release hosting for the data packs of [placewise](https://github.com/amolvenkataraman/placewise),
an offline geocoder. The packs are built from public open datasets by placewise's `packbuild/`
tooling and published here as **GitHub release assets**: packs are never committed.

The repository's git does hold the small **curated datasets** placewise maintains by hand, in
[`datasets/`](datasets/) under CC BY 4.0 ([`datasets/LICENSE.md`](datasets/LICENSE.md)):

| Folder | What it is |
|---|---|
| `datasets/country_groups/` | Geographic and legal country groups (continents, UN M49, EU, Schengen, NATO ...) with dated memberships and sources |
| `datasets/regions/` | Metro and vernacular regions per country (GTA, GTHA, Bay Area, Delhi NCR ...) with official member units and cited definitions |
| `datasets/names/` | Names people type: city aliases, airport codes, nicknames and former names (YYZ, Philly, Bangalore, Madras ...) in `aliases.json`; India names and renames in `ind.json`; the default English label overrides over CLDR `en` and the excluded aliases in `overrides.json` (decision 0001) |
| `datasets/airports/` | The city each major airport serves (YYZ → Toronto, not Mississauga) |
| `datasets/languages/` | The languages people use for place names, in order of local use, per ISO 3166-1 country (`world.json`), first-level region whose order differs (`<alpha-3>.json`) and disputed area; BCP-47 tags, each entry sourced ([`research/languages.md`](research/languages.md)) |
| `datasets/worldviews/` | Per worldview, what placewise answers for contested places: the country, admin-1 and admin-2 of Natural Earth's disputed areas (by `NE_ID`), units and subdivisions; names that differ by view; disputed islands and sea areas with their Marine Regions EEZ polygons. Every entry cites its decision ([`datasets/worldviews/README.md`](datasets/worldviews/README.md)) |

Beside the datasets, [`research/`](research/) holds the written record of every raw source the
packs are built from (`research/sources/<id>.md`: what it is, its terms quoted with links,
coverage, quirks, the hashes of what was archived) and an analysis of every licence in use
(`research/licences/<id>.md`), which placewise's licence gate relies on. No raw data is kept here.
[`coverage/`](coverage/) holds the coverage reports computed for each release and the by-hand
coverage matrix (see "Coverage" below).

[`decisions/`](decisions/) is the decision register: one written record per contested call (a
disputed area's country or subdivision under each worldview, a contested name, a choice between
sources), proposed in batches and approved by the maintainer before anything citing it ships.
[`decisions/INDEX.md`](decisions/INDEX.md) lists them.

placewise's `packbuild` reads them from a checkout of this repository beside the placewise one
(`../placewise-data/datasets`, or `$PACKBUILD_DATASETS`), validates them, and generates the offline
copies placewise ships and the packs' curated layers. Changes to them are ordinary pull requests.

## What a release contains

Each release is one flat set of files:

| File | What it is |
|---|---|
| `index.json` | The pack index: one entry per pack with its version, schema, archive URL, SHA-256, size and source ids |
| `<name>-<version>.tar.xz` | One archive per pack (e.g. `world-2026.11.tar.xz`, `us-2026.11.tar.xz`) |
| `ATTRIBUTION.md` | The sources, licences and credit lines for the packs in this release |
| `SHA256SUMS` | SHA-256 of every file above, in `sha256sum -c` format |

- **Versions** are CalVer: `YYYY.MM` (the month the data was built), with an optional `.N` for a
  re-release in the same month (`2026.11.1`). The release tag is the data version.
- **Schema.** `index.json` and each pack carry a `schema` number (currently `1`), the format
  version described in placewise's
  [`docs/pack-format.md`](https://github.com/amolvenkataraman/placewise/blob/master/docs/pack-format.md).
  placewise refuses schemas it cannot read; adding layers or fields is not a schema change.
- **URLs in `index.json` are relative** (`"url": "world-2026.11.tar.xz"`), resolved against the
  index's own location.

`index.json` looks like this:

```json
{
  "schema": 1,
  "packs": {
    "world": {"version": "2026.11", "schema": 1, "url": "world-2026.11.tar.xz",
              "sha256": "…", "size_bytes": 10463416, "sources": ["naturalearth", "geonames", "ourairports"]}
  }
}
```

Each archive unpacks to one directory, `<name>-<version>/`, whose `pack.json` lists the SHA-256
of every file in it. placewise checks the archive hash from the index, then every file hash,
before it installs a pack.

## How placewise finds it

placewise's default index URL is the latest release's `index.json`:

```
https://github.com/amolvenkataraman/placewise-data/releases/latest/download/index.json
```

`placewise data install world` reads that index, downloads `world-<version>.tar.xz` from the same
release, verifies it and unpacks it. Because only the latest release's index is read, every
release lists every pack (an unchanged pack is uploaded again under the new release).

## Mirrors

A release is self-contained, so a mirror is just a copy of its files in one directory on any web
server or file system. Point placewise at it with any of:

- `placewise --index-url https://example.org/placewise/index.json data install world`
- the environment variable `PLACEWISE_INDEX_URL`
- `data.index_url` in `placewise.toml`
- `data.mirrors` in `placewise.toml`: a list of further index URLs (or directories, to which
  `index.json` is appended) tried in turn when the main one fails

`file://` URLs work too, for an offline copy. Integrity does not depend on where the files come
from: the hashes in `index.json` and `pack.json` are checked either way.

## Sources lockfile

[`sources.lock.json`](sources.lock.json) lists every raw input of the packs: one entry per file
(or per folder of map-service pages) with its registry source id and download name, URL, SHA-256,
size, retrieval date, licence, and whether a copy is archived. Each source and licence has a
written record in [`research/`](research/) (what it is, its terms quoted with links, coverage,
quirks, and the hashes below). The curated `datasets/` are not in it: this repository's git
commit pins them.

**Raw data is never uploaded.** Not as release assets, not in this repository's history, not to a
mirror. The bytes live only in the maintainer's local archive (placewise's `$PACKBUILD_ARCHIVE`;
the maintainer's is `/var/mnt/scratch/dev/placewise-raw`), laid out as
`<source-id>/<retrieved>/<download>/<file>` with a JSON sidecar per file; the lockfile says which
bytes were accepted. Any maintainer can fill an archive of their own from it and keep it in case an
upstream disappears. Inputs that are live query results (Wikidata) or that change at the same URL
(Natural Earth, GeoNames, CGNDB) are pinned by their hash: the build reads the locked copy.

An entry with `"archived": false` has no copy yet; its `note` says why and what to do (hosts that
refuse scripts, such as www12.statcan.gc.ca and data.gov.in, need a browser download and
`packbuild.sources add`). Notes written by a reviewer are kept when the lockfile is regenerated.

**Builds read only locked bytes.** packbuild checks every input a build reads against its entry
here and stops on anything else: an input with no entry, an entry with no accepted bytes
(`"archived": false`), or bytes whose SHA-256 differs (an upstream that changed, a stale cache, a
file given by hand). The only way in for new bytes is a refresh plus a reviewed change to this file
(below).

**Release blocks.** An entry may carry a `publish` block that keeps it out of every release until
the maintainer signs off:

```
"publish": {"status": "blocked", "reason": "<why>", "decision": "<who decides, and where>",
            "parts": ["CHN", "MAR"]}
```

`parts` (ISO 3166-1 alpha-3) narrows the block to those countries of a multi-country file; without
it the whole input is blocked. Local builds and coverage still read a blocked input. Every pack
packbuild builds gets a record of its inputs in the output folder
(`.inputs/<pack>-<version>.json`), and `packbuild.release` refuses a pack whose record is missing,
names bytes this file does not accept, or meets a block. Signing off is removing the block in a
commit that says why.

| Input | Blocked | Why |
|---|---|---|
| `ocha-cod-ab` `chn/chn_admin_boundaries.shp.zip` | all | FAO GAUL provenance unclear (`research/china-family.md`) |
| `ocha-cod-ab` `global_admin2/global_admin2.gdb.zip` | CHN, CUB, MAR, TJK | the same, for the four FAO-contributed countries (`research/admin2-sources.md`) |
| `lgd-directory`, all six reports | all | lgdirectory.gov.in's own terms are refused; GODL covers the data.gov.in copies, not shown to be these bytes (`research/sources/lgd-directory.md`) |

The commands below run in a placewise checkout beside this one (`../placewise`, with this
repository at `../placewise-data`; otherwise set `$PACKBUILD_LOCKFILE`).

### Refreshing a source (maintainer)

```
export PACKBUILD_ARCHIVE=/var/mnt/scratch/dev/placewise-raw
uv run python -m packbuild.<builder> --version <v> --refresh      # or: python -m packbuild.sources fetch <source-id>
uv run python -m packbuild.sources lock --refresh <source-id>     # move its entries to the newest copies
uv run python -m packbuild.sources check                          # research records and licences agree
```

A download goes into a new `<retrieved>` folder beside the old copies; nothing in the archive is
deleted or overwritten. `lock --refresh` points the source's entries at the newest copies, prints
which hashes changed, and rewrites the generated table in `research/sources/<source-id>.md`.
Commit `sources.lock.json` and the record together, in a commit whose message says why each hash
changed (a new vintage, a corrected upstream file, a new query answer). For a file only a browser
can fetch: download it, then `uv run python -m packbuild.sources add <source-id> <download> <file>`
and `lock`. A new source also needs its `research/sources/<id>.md`, and a new licence its
`research/licences/<id>.md` (see [`research/README.md`](research/README.md)).

### Checking a source (reviewer)

1. Read the diff of `sources.lock.json`: each changed entry's URL should be the registry's, its
   licence the registry's, and the commit message should explain the new hash.
2. Read the source's record in `research/sources/`: the terms quoted there should still be what
   the publisher's page says, and its table should list the new hashes.
3. Fetch and compare: `uv run python -m packbuild.sources fetch <source-id>` downloads every
   input of the source into your own archive and reports `ok`/`fetched` when the bytes match the
   lockfile, `changed` when the upstream now serves other bytes (expected for live queries),
   `failed` with the URL for a browser download. A plain `sha256sum <file>` against the entry works
   too for single files.
4. `uv run python -m packbuild.sources check` must print no problems: every licence in use has an
   accepted analysis whose family the gate agrees with, every source has a record, and every
   locked hash is in its record.

## Coverage

[`coverage/`](coverage/) records how much of the world the packs cover, and how well, two ways:

| File | What it is |
|---|---|
| `coverage/computed/<data version>.json` | Every number placewise's `python -m packbuild.coverage` measures on a release's packs. Written by the tool, never by hand |
| `coverage/computed/<data version>.md` | The same report's generated summary: world shares per key, the largest gaps, feature counts, reference agreement, worldviews |
| `coverage/names/<data version>.json` | The names prototype's numbers (placewise#14, `python -m packbuild.localnames report`): match rates, conflicts, the proposed ranking's agreement, local- and English-name coverage by feature and population, names-pack sizes. Written by the tool |
| `coverage/manual.csv` | The by-hand matrix: one row per ISO 3166-1 country x layer x admin level x language x worldview, with a status, the pack layers that cover it and notes |
| `coverage/computed/osm-sa-study.json` and `.md` | The OpenStreetMap study (data#10): the same shares per country for the attribution-only sources, the publish-blocked ones and OpenStreetMap, apart and together, boundary agreement with national references, and candidate `-sa` rules. Written by placewise's `python -m packbuild.osm`; read with [`research/osm-sa-study.md`](research/osm-sa-study.md) |
| `coverage/computed/ind-new-districts.json` | Per-district totals for India's 56 districts India Post's directory lacks: people and land (GHS-POP, inside OpenStreetMap's outlines, measured only), parents, PIN areas inside, cut and outside, the majority-rule error, gazette and Wikidata status. Written by `scripts/ind_new_districts/`; read with [`research/ind-new-districts-profile.md`](research/ind-new-districts-profile.md) |

**Reading the computed report.** The world is cut into 2 x 2 km cells of the GHSL population grid
(GHS-POP 2020, source `ghsl-pop`); a cell's people and land count where its centre falls. A
*key* is a layer, an admin level and a name language (`admin2:*`: any admin2 feature; `admin1:en`:
one named in English; `locality:local`: one named in a language of the place's local-use list in
[`datasets/languages/`](datasets/languages/), its admin-1's where the policy has one, else its
country's). Per
country (ISO 3166-1 alpha-2; Natural Earth's code for units without one; `-` for cells no country
claims) and key, the report gives:

- `population_share`: the share of the country's people living where the packs answer the key;
- `area_share.land`: the same share of its land area (`area_share.eez` is null until a maritime
  source exists);
- `features`: per pack layer and country, how many features have a name in a language, a
  population, a link to their admin1 or admin2;
- `references`: how often the engine's admin1 and country agree with the country packs' own
  states and provinces (US, Canada, India), by people, land and cells.

The formulas are in placewise's `packbuild/coverage/metrics.py`; none is the headline yet. De facto
is reported in full; every other worldview lists only the countries its figures change (null: the
view gives the country no ground). Shares are null where there is nothing to divide by (Vatican
City holds no 2 km cell centre).

**Reading the manual matrix.** `status` is `none`, `partial`, `good` or `verified`; `source` lists
the pack layers with features there; `notes` say why a level is missing. Rows were seeded from
the 2026.11.1 report (good from 90% of the people) and say `seeded, unreviewed` in `review`; a
reviewer who checks a row sets `review` to their name and date (and may set `verified`), and
re-seeding (`--seed-manual`) keeps every row a reviewer has touched.

**2026.11.1** ([summary](coverage/computed/2026.11.1.md)): of 7.84 billion people,

| Key | People | Land |
|---|---|---|
| country (`admin0:*`) | 100.0% | 99.9% |
| state or province (`admin1:*`) | 100.0% | 99.9% |
| county or district (`admin2:*`, US, Canada and India only) | 22.5% | 16.2% |
| municipality (`admin3:*`, Canada only) | 0.5% | 7.1% |
| locality (`locality:*`) | 95.2% | 41.3% |
| postcode (`postal:*`) | 68.0% | 40.6% |
| state name in a local language (`admin1:local`) | 37.3% | 32.6% |

Names are English today, so `local` counts only where English is in the place's local-use list
(India, the US, Pakistan, Nigeria, the Philippines ...; not Quebec, where only French is). Measured
against GeoNames' country languages, as before the language policy, it was 54.0% and 49.2%. The engine's
admin1 agrees with the Census states on 99.8% of the US's people, StatCan's provinces on 99.9% of
Canada's and the LGD/PIN states on 99.1% of India's.

## Licences

The data in the packs is not placewise's own: each pack carries data under the licences of the
datasets it was built from (public domain, CC BY 4.0, government open licences and others). See
[LICENSE-DATA.md](LICENSE-DATA.md).

- placewise's
  [`ATTRIBUTION.md`](https://github.com/amolvenkataraman/placewise/blob/master/ATTRIBUTION.md)
  lists every source placewise uses, with its licence and the credit line to show.
- **Each release attaches its own `ATTRIBUTION.md`**, covering only the sources of the packs in
  that release. An app that ships or displays placewise data should show those credit lines and
  read each licence for its own obligations.

## Disclaimer

The data packs are provided "as is" and "where is", with no warranty of any kind and no legal
liability for their use. Names, boundaries and other data may be wrong or out of date and are not
an official determination of any territory's status. See [DISCLAIMER.md](DISCLAIMER.md).
