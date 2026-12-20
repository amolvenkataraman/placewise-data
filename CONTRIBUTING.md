# Contributing to placewise-data

Changes are ordinary pull requests. A wrong name or boundary is worth an issue: give the place, what
it says and what it should say, with a source.

| To change | Do |
|---|---|
| a dataset in `datasets/` | edit the JSON and cite a source; the folder's README or `schema.json` gives the format |
| a contested name or boundary | write or amend a record in `decisions/` ([how](decisions/README.md)); only the maintainer approves it |
| a raw source | follow [docs/sources.md](docs/sources.md); a new one also needs a record and a licence analysis in [`research/`](research/README.md) |
| the release being worked on | edit `release.json` and redraw the map ([how](docs/coverage.md#the-map-and-the-targeted-release)) |

Never commit or upload raw data, and never edit generated files: `decisions/INDEX.md`,
`decisions/index.json`, the README's blocks, and everything in `coverage/` but `manual.csv`.

Before you push:

```
python3 scripts/decisions.py build      # after changing a record, or a file one depends on
python3 scripts/decisions.py check
```

and, from a [placewise](https://github.com/amolvenkataraman/placewise) checkout beside this one:

```
uv run python -m packbuild.sources check                        # sources and licences have records
python3 -m packbuild.coverage map --check                       # the map and banner are current
python3 scripts/check_docs.py ../placewise-data --with .        # links and cited headings
```

Data you contribute to `datasets/` is licensed CC BY 4.0, as the folder is.
