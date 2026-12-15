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
| `datasets/names/` | Names people type: city aliases, airport codes, nicknames and former names (YYZ, Philly, Bangalore, Madras ...) in `aliases.json`; India names and renames in `ind.json` |
| `datasets/airports/` | The city each major airport serves (YYZ → Toronto, not Mississauga) |

Beside the datasets, [`research/`](research/) holds the written record of every raw source the
packs are built from (`research/sources/<id>.md`: what it is, its terms quoted with links,
coverage, quirks, the hashes of what was archived) and an analysis of every licence in use
(`research/licences/<id>.md`), which placewise's licence gate relies on. No raw data is kept here.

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
packbuild builds gets a record of its inputs beside it (`<pack>-<version>.inputs.json`), and
`packbuild.release` refuses a pack whose record is missing, names bytes this file does not accept,
or meets a block. Signing off is removing the block in a commit that says why.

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
