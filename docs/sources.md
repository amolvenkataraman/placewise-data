# Sources and the lockfile

[`sources.lock.json`](../sources.lock.json) lists every raw input of the packs: source and download
name, URL, SHA-256, size, retrieval date, licence, and whether a copy is archived. Each source and
licence also has a written record in [`research/`](../research/README.md). The curated `datasets/`
are not in it: this repository's commits pin them.

- **Raw data is never uploaded**, neither here nor in a release. It stays in the maintainer's local
  archive (`$PACKBUILD_ARCHIVE`). Anyone can fill their own from the lockfile.
- **Builds read only locked bytes.** A build stops on an input with no entry, one with `"archived":
  false`, or bytes with another SHA-256. New bytes get in only by a reviewed change to the lockfile.
- **Some inputs change at the same URL** (Natural Earth, GeoNames, Wikidata's live queries). Their
  hash says which answer was accepted, and builds read the locked copy.
- An entry with `"archived": false` has no copy; its `note` says why. Hosts that refuse scripts,
  such as www12.statcan.gc.ca and data.gov.in, need a browser download.

Run the commands below in a placewise checkout beside this one. The archive's layout and the tools
are described in its
[packbuild/docs/sources.md](https://github.com/amolvenkataraman/placewise/blob/master/packbuild/docs/sources.md).

## Refreshing a source

```
export PACKBUILD_ARCHIVE=~/placewise-raw
uv run python -m packbuild.<builder> --version <v> --refresh      # or: packbuild.sources fetch <source-id>
uv run python -m packbuild.sources lock --refresh <source-id>     # move its entries to the newest copies
uv run python -m packbuild.sources check                          # records and licences agree
```

A download goes beside the older copies; nothing in the archive is overwritten. `lock --refresh`
prints which hashes changed and rewrites the table in `research/sources/<source-id>.md`. Commit both
together, in a commit that says why each hash changed. For a file only a browser can fetch, download
it, then `uv run python -m packbuild.sources add <source-id> <download> <file>` and `lock`.

A change to an input that a decision rests on expires its approval
([decisions/README.md](../decisions/README.md)).

Each source is due for review some months after its newest download, by how often its upstream
publishes; a release with a source past that day is refused until it is refreshed, its review is
recorded, or it is listed as a known gap ([stale data](stale-data.md)).

## Checking a source

1. Read the diff of `sources.lock.json`. Each changed entry's URL and licence should be the
   registry's, and the commit should explain the new hash.
2. Read the source's record in `research/sources/`. The terms quoted should still be what the
   publisher's page says, and its table should list the new hashes.
3. `uv run python -m packbuild.sources fetch <source-id>` downloads the inputs into your own archive
   and reports `ok` or `fetched` when they match, `changed` when upstream serves other bytes, and
   `failed` with the URL to download by hand.
4. `uv run python -m packbuild.sources check` must print no problems.

## Release blocks

An entry may carry a block that keeps it out of every release until the maintainer removes it:

```
"publish": {"status": "blocked", "reason": "<why>", "decision": "<who decides, and where>",
            "parts": ["CHN", "MAR"]}
```

`parts` narrows it to some countries of a file. Local builds may read a blocked input; a release
refuses a pack built from one. Two sources are blocked today:

| Input | Why |
|---|---|
| `lgd-directory`, all six reports | lgdirectory.gov.in's terms are refused. No pack reads it since 2026.12 ([record](../research/sources/lgd-directory.md)) |
| `geoboundaries-chn` | measured only: its public-domain claim doesn't hold ([analysis](../research/china-family.md)) |
