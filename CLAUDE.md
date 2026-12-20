# placewise-data

Read [CONTRIBUTING.md](CONTRIBUTING.md) first.

- **Data bugs are filed here**, whoever finds them, and follow [docs/data-bugs.md](docs/data-bugs.md).
- **A defect found by hand gets a check that catches it first**, in placewise's `packbuild/quality.py`.
  Run it over the whole release, not only the place reported, then fix everything it finds or list it in
  [known-gaps.pkl](known-gaps.pkl) with the reason.
- Only the maintainer approves a decision record: never run `scripts/decisions.py approve` without being
  told to.
- `raw/` archives beside this checkout are never deleted or rewritten. Published release files are never
  replaced.
