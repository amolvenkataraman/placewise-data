# Contributing to placewise-data

Changes are ordinary pull requests. Report a wrong answer, a missing place or a contested one with the
[issue forms](https://github.com/amolvenkataraman/placewise-data/issues/new/choose);
[docs/data-bugs.md](docs/data-bugs.md) says what happens to it. What is missing on purpose is in
[docs/known-gaps.md](docs/known-gaps.md).

| To change | Do |
|---|---|
| a dataset in `datasets/` | edit the JSON and cite a source; the folder's README or `schema.json` gives the format |
| a contested name or boundary | write or amend a record in `decisions/` ([how](decisions/README.md)); only the maintainer approves it |
| a raw source | follow [docs/sources.md](docs/sources.md); a new one also needs a record and a licence analysis in [`research/`](research/README.md) |
| a gap we accept | edit `known-gaps.pkl`, then `python3 scripts/known_gaps.py build` |
| the release being worked on | edit `release.json` and redraw the map ([how](docs/coverage.md#the-map-and-the-targeted-release)) |

Never commit or upload raw data, and never edit generated files: `decisions/INDEX.md`,
`decisions/index.json`, `known-gaps.json`, `docs/known-gaps.md`, the README's blocks, and everything in `coverage/` but `manual.csv`.

Before you push:

```
python3 scripts/decisions.py build      # after changing a record, or a file one depends on
python3 scripts/decisions.py check
python3 scripts/known_gaps.py check
python3 scripts/issue_forms.py check    # needs pyyaml
```

and, from a [placewise](https://github.com/amolvenkataraman/placewise) checkout beside this one:

```
uv run python -m packbuild.sources check                        # sources and licences have records
python3 -m packbuild.coverage map --check                       # the map and banner are current
python3 scripts/check_docs.py ../placewise-data --with .        # links and cited headings
```

Data you contribute to `datasets/` is licensed CC BY 4.0, as the folder is.
