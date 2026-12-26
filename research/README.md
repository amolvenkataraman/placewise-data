# Research: sources and licences

The written record behind every raw input of the packs. Nothing raw is kept in this repository: the
raw files live only in the maintainer's local archive (see [docs/sources.md](../docs/sources.md)),
and this folder holds citations, quoted terms and hashes.

| Folder | One file per | Read by |
|---|---|---|
| `sources/<source-id>.md` | source id of placewise's registry (`src/placewise/sources/*.json`) | reviewers; `packbuild sources check` (every `sources.lock.json` entry needs its source's doc, and the doc lists the entry's SHA-256) |
| `licences/<licence-id>.md` | licence id used in the registry (SPDX, or `LicenseRef-...`) | placewise's licence gate (`packbuild sources check` reads the front matter) |
| `<topic>.md` | question spanning sources: `china-family.md`, `admin2-sources.md` (per-country table and coverage estimate), `maritime-and-official-views.md`, `languages.md` (the language policy dataset's method), `names-coverage.md` (names sources, conflicts, coverage and sizes), `ind-districts.md` (India Post's districts against LGD's: outdated names, spellings, districts it lacks), `osm-sa-study.md` (what OpenStreetMap adds), `ind-new-districts-profile.md` (the 56 districts India Post lacks: people, PIN areas, gazettes, Wikidata, options) | reviewers; the coverage matrix and decisions cite them |
| `english-names-0.3.0.tsv` | feature whose English name (`languages=["en"]`) in placewise 0.3.0's names tables differs from release 2026.11.1's: pack, layer, id, both names, the new name's tag, kind and source, and its class (`python -m packbuild.localnames english-diff`; placewise `docs/deviations.md`, "English names in 0.3.0") | reviewers; decision 0001's audit of 2026-12-17 |

## A licence analysis (`licences/<licence-id>.md`)

Starts with front matter the gate reads, then the analysis:

```
---
id: CC-BY-4.0
family: attribution
verdict: accepted
---
```

- `family` is one of:
  - `public-domain`: no conditions at all (a dedication, a waiver, or a work outside copyright);
  - `attribution`: the only conditions are attribution, notices (keep a licence or copyright
    notice, say that changes were made, link the licence) or non-endorsement;
  - `share-alike`: derivatives must be offered under the same terms (ODbL, CC BY-SA);
  - `non-commercial`, `no-derivatives`: as in the Creative Commons licences;
  - `restricted`: any other condition (no redistribution, registration, field-of-use limits);
  - `none`: no licence found.
- `verdict` is `accepted` or `refused`. placewise's rule: `public-domain` and
  `attribution` are accepted once this analysis exists; `share-alike` is accepted for `-sa` packs
  only; `non-commercial`, `no-derivatives`, `restricted` and `none` are always refused.

Sections: **Text** (the licence's canonical URL and retrieval date), **Conditions** (quoted, with
the clause they come from), **Attribution-only?**, **Share-alike?**, **Other conditions**,
**Required notice** (the text an app or a pack must carry), **Compatibility** (with
attribution-only packs and with `-sa` packs), **Verdict and reasoning**, **Sources using it**.

## A source record (`sources/<source-id>.md`)

Starts with front matter saying how often its upstream publishes, as the record's text supports it,
and, once a maintainer has checked the upstream and found nothing newer to take, the day of that
review:

```
---
updates: annual
reviewed: 2027-11-20
---
```

`updates` is one of `continuous`, `daily`, `weekly`, `monthly`, `quarterly`, `semiannual`, `annual`,
`multiyear`, `irregular`, `unknown` (the record gives no basis) and `curated` (placewise's own data,
and only it); `reviewed` is optional. They set the source's review day
([docs/stale-data.md](../docs/stale-data.md)); `packbuild sources check` checks them.

Sections: **What it is** (publisher, dataset, edition), **Where it comes from** (landing page and
the download URLs packbuild uses), **Terms** (the licence id, and the terms quoted with a link and
retrieval date), **Coverage** (countries, levels, languages, vintage), **Quirks and how packbuild
uses it**, and **Archived inputs**, a table generated from `sources.lock.json` between the
`<!-- lock:begin -->` and `<!-- lock:end -->` markers (`packbuild sources lock` rewrites it).
