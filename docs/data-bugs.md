# Data bugs

A wrong answer is filed in this repository. A fault in the software (a crash, a wrong type, slow or
missing behaviour) is filed in [placewise](https://github.com/amolvenkataraman/placewise/issues). If you
can't tell, file it here: a maintainer moves it if the code turns out to be the cause.

Issues are public. Give a public place near the point, never a home or another private address.

## Stages

An issue moves on when the second column is true.

| Stage | Done when |
|---|---|
| 1. Report | the issue has the point or search text, the answer, the expected answer, a source and the data version |
| 2. Reproduce | it happens on the latest release, and the pack, layer and source that answered are noted |
| 3. Classify | it has one cause, below |
| 4. Catch | a check flags it on the release that has it, and has run over every pack for the same fault elsewhere |
| 5. Fix or accept | the dataset or the build is corrected, or the gap is in [known-gaps.pkl](../known-gaps.pkl) with its reason |
| 6. Release | a published `YYYY.MM.N` answers correctly; the issue closes naming that version |

## Causes

| Label | Cause | Fixed in |
|---|---|---|
| `data:source` | the source is wrong, old, or no longer there | another source or a newer file ([sources.md](sources.md)), or a report to the source |
| `data:names` | a name is wrong or missing, or linked to another place | `datasets/names/`, or placewise's `packbuild/localnames` |
| `data:curated` | a file in `datasets/` is wrong | that file, with a source |
| `data:contested` | who holds a place, or what it is called, is disputed | a record in [`decisions/`](../decisions/README.md), approved by the maintainer |
| `data:coverage` | the place or layer isn't there | a new source, or [known-gaps.pkl](../known-gaps.pkl) |
| none | the packs are right and the engine answers wrongly | placewise: the issue is moved there |

`needs-check` stays on an issue until stage 4 is done.

## The check comes before the fix

placewise's `packbuild/quality.py` opens a finished release and asks it questions; a finding that is
neither fixed nor listed refuses the release. For a new kind of fault:

1. Write the check, and see it flag the release that has the fault.
2. Read everything else it finds in that release. One report is often one of many.
3. Fix those too, or list them in `known-gaps.pkl`, then run `python3 scripts/known_gaps.py build`.

Use a test instead where the fault was in the code.

## Releases

Published files are never replaced: their hashes are in every client's lockfile. A correction is a new
version, `2026.12` then `2026.12.1`, published first as a pre-release.
