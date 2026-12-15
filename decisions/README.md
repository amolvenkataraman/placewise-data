# Decision register

Every call placewise makes about a contested place has one written record here: a name (a
country's, a subdivision's, a disputed area's, a sea's or an island's), a view's assignment of an
area, island or sea to a country or subdivision, and any choice between conflicting sources. The
maintainer approves each record before anything that depends on it ships. Nothing here is an
official determination of any territory's status ([DISCLAIMER.md](../DISCLAIMER.md)).

[INDEX.md](INDEX.md) lists every entry with its default label, the views that differ and the open
questions. [TEMPLATE.md](TEMPLATE.md) is the skeleton of a new entry.

## Files

One entry per place or per naming question: `decisions/NNNN-<slug>.md`.

- `NNNN` is a four-digit id, assigned in order and never reused, also after a rejection.
- `<slug>` is a short lowercase name (`0004-taiwan`, `0033-sea-of-japan`). The slug may change;
  the id may not.
- An entry that only records what placewise already does says so in **Current behaviour**; it is
  still proposed and approved like any other.

## Front matter

Each entry starts with YAML front matter that tools read:

```yaml
---
id: "0004"
title: Taiwan, Kinmen and Matsu
status: proposed            # proposed | approved | rejected | superseded
places:                     # ids the decision covers (see "Place ids")
  - iso:TW
  - iso:TW-KIN
  - area:Taiwan
views: [de_facto, CN, RU]   # view codes worth comparing in the Sandbox, de_facto first
labels:                     # one short answer per code in `views`: "Country / Admin-1: Name"
  de_facto: "Taiwan"
  CN: "China / Taiwan; Kinmen, Matsu: China / Fujian"
  RU: "China / Taiwan; Kinmen, Matsu: China / Fujian"
focus: {lat: 24.15, lon: 120.67, zoom: 6} # a point on the place, and a zoom framing all of it
points:                     # optional: one point per place when the entry covers several
  - {name: Taiwan (Taipei), lat: 25.033, lon: 121.5654}
  - {name: Kinmen, lat: 24.44, lon: 118.35}
  - {name: Matsu (Nangan), lat: 26.1582, lon: 119.9329}
proposed: 2026-12-15
approved: null              # date, set when approved
approved_by: null           # the approver, set when approved
supersedes: []              # ids this entry replaces
superseded_by: null         # id of the entry that replaced this one
---
```

`views`, `labels` and `focus` are navigation: the Sandbox reads them (through `index.json`) to
jump to an entry and compare its views. `views` lists `de_facto` and then the codes whose answer
differs or is otherwise worth a look, as concrete Natural Earth codes (no wildcards); the full
per-view answer stays in the body's table. `labels` summarises each listed view's answer in one
line, and must have exactly the codes in `views`. `focus` is a centre and a web-map zoom level
(0-22).

The Sandbox also looks the focus point up under each listed view and tabulates the answers, so the
point must lie **on** the place: inside the disputed area (the lookup's `disputed` is set, or, for
an area placewise leaves unflagged, inside its Natural Earth polygon), on the named country or
island, or on the water body; never in open sea beside an island group or just outside an area.
The zoom frames the whole of what the entry covers.

`points` is optional: when an entry covers several places (Crimea and four oblasts, an island
group, an area and its buffer zone), it lists one point per place, each a `name` (what the point
stands for, with the town it sits on where that helps) and a `lat`/`lon` on that place, the same
rule as `focus`. The focus place is usually the first. The Sandbox can show one per-view table per
point. `index.json` carries `points` for every entry (`[]` when there are none).

## Machine-readable index

`decisions/index.json` is generated from the front matter by
[`scripts/decisions_index.py`](../scripts/decisions_index.py) and committed with it:

```sh
python3 scripts/decisions_index.py          # rewrite decisions/index.json
python3 scripts/decisions_index.py --check  # fail if index.json is stale or a front matter is invalid
```

Run it in the same commit as any front-matter change. The Sandbox
(`http://127.0.0.1:8771/#decision=<id>`) reads `index.json` and frames `focus`.

## Statuses

| Status | Meaning | Data may cite it in a release build? |
|---|---|---|
| `proposed` | Written and argued, awaiting the maintainer. Proposed in batches at each phase gate | No (development builds warn) |
| `approved` | The maintainer accepted the rule and the per-view answers as written. `approved` and `approved_by` are set in the same commit | Yes |
| `rejected` | Not accepted. Kept, with the reason added under **Rationale**, so the question is not reopened blind | No |
| `superseded` | Was approved, then replaced: `superseded_by` names the successor, whose `supersedes` names it back | No (data must move to the successor) |

Transitions: `proposed → approved | rejected`; `approved → superseded`. An approved entry is not
edited in substance: a change of answer is a new entry that supersedes it. Typos, dead links and
added sources that do not change an answer may be fixed in place, in a commit that says so.

Approval happens in batches: the maintainer reviews the proposed entries listed in INDEX.md and the
approving commit flips `status`, fills `approved` and `approved_by`, and may edit any answer first
(the entry then records the answer that was approved, not the one first proposed).

## Body

Sections, in this order (TEMPLATE.md has them):

1. **Question**: what has to be decided, in one or two sentences.
2. **Places affected**: each id from the front matter with what it is (a country, an admin-1, a
   Natural Earth disputed area, a sea), and the Sandbox quick-link it serves.
3. **Current behaviour**: what placewise answers today, per view where it differs, measured on the
   2026.11 packs, and the code or data that decides it (`src/placewise/constants/worldviews.py`,
   Natural Earth's columns, `datasets/names/`).
4. **Options considered**: each option with the sources that support it and what it would answer.
5. **Sources**: every source cited, with its URL and retrieval date; for archived raw data, the
   archive path and SHA-256 from `sources.lock.json` instead of a URL alone. Primary sources
   (the government, treaty, UN body, standard or dataset itself) come first; secondary sources
   only where no primary one is reachable, marked as such.
6. **Rule chosen**: the general rule the answer follows (so the next case can be decided the
   same way), usually a pointer to [0001](0001-default-english-labels.md).
7. **Rationale**: why this option and not the others.
8. **Per-view answers**: a table with one row per view whose answer differs from `de_facto`, and a
   `de_facto` row: country, admin-1, the name shown (`Place.name` / `Disputed.name` / the water
   body's name), and whether `disputed` is set. Views not listed answer as `de_facto`.
9. **Open questions**: anything the maintainer must settle before approving.

## Place ids

The ids are the world pack's, so data and decisions join on them:

| Prefix | What | Example |
|---|---|---|
| `iso:XX` | A country or territory by ISO 3166-1 alpha-2 (Natural Earth `ISO_A2_EH`, so Kosovo is `iso:XK`) | `iso:TW`, `iso:HK` |
| `ne:XXX` | A Natural Earth admin-0 unit without its own ISO code (`ADM0_A3`) | `ne:CYN` (Northern Cyprus), `ne:SOL` (Somaliland), `ne:PGA` (Spratly Islands) |
| `iso:XX-YY` | An admin-1 by ISO 3166-2 code | `iso:IN-LA`, `iso:UA-43` |
| `area:<name>` | A Natural Earth disputed area, by its name in the world pack's `worldviews` layer (`BRK_NAME`, with `AREA_NAMES` corrections) | `area:Gilgit-Baltistan`, `area:Shaksgam Valley` |
| `water:<name>` | A sea, gulf or lake, by its de facto English name until amolvenkataraman/placewise-data#8 assigns stable ids | `water:Sea of Japan` |

`area:` and `water:` ids are provisional: when #8 gives these features stable ids, the entries are
updated in place (an id change is not a change of substance).

## How data cites an entry

- Every entry in `datasets/worldviews/` (amolvenkataraman/placewise-data#8) and every override in
  the English names override file (`datasets/names/`) carries `"decision": "NNNN"`.
- Every entry of the curated worldview tables in placewise (`DE_FACTO_UNITS`, `UNFLAGGED_HOLDERS`,
  `VIEW_UNITS`, `VIEW_ADMIN1`, `VIEW_AREA_NAMES` in `src/placewise/constants/worldviews.py`) has
  an entry here that records it; when the tables move to data (#8), the rows cite those ids.
- A commit that changes a contested string or assignment names the decision id in its message.

## How builds check it

placewise's `packbuild` (with worldview 2.0, amolvenkataraman/placewise#20) validates the
datasets against this folder:

1. every `decision` an entry cites exists here, and the entry's place id is in that decision's
   `places`;
2. the decision is `approved`: a release build fails on `proposed`, `rejected` or `superseded`
   (a development build warns);
3. every string or assignment that differs from the source's default for a contested place (a
   Natural Earth disputed area, a unit whose views disagree, a water body with a view-specific
   name) is covered by an entry in the dataset, so no contested string reaches a pack without a
   decision;
4. the build manifest records the placewise-data commit, so each pack names the exact text of
   the decisions it was built under.

Until that check lands, reviewers apply the same rules by hand.
