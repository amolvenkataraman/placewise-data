# Contributing to placewise-data

Changes are ordinary pull requests. What each part of the repository needs is in the
[README](README.md): curated `datasets/` (CC BY 4.0), the `research/` record of every source and
licence, the `decisions/` register (`python3 scripts/decisions.py build` after a change to a
dataset or the lockfile a decision depends on), and `sources.lock.json` (refreshing and checking a
source). Raw data is never committed or uploaded.

## The targeted release and the README map

[`release.json`](release.json) names the release this repository is being updated for (data
version, the placewise version it is for, and its status: `in progress`, `frozen`, `published`).
The banner at the top of the README and the map under it (`coverage/map.svg`) are generated from it
and the newest `coverage/computed/<data version>.json`. Never edit them by hand; after changing
`release.json` or adding a coverage report, run from a placewise checkout beside this one:

```
uv run python -m packbuild.coverage map            # or plain python3: it needs no dependency
uv run python -m packbuild.coverage map --check    # what CI runs: exit 1 if stale
```

and commit `coverage/map.svg` and `README.md` with the change. A new coverage report comes from
`python -m packbuild.coverage PACK_DIR ...` (placewise's `packbuild/README.md`, "Coverage"). The
grades are explained in the README under the map.
