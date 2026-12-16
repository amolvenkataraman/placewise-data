# Decision register

Every call placewise makes about a contested place has one written record here: a name (a
country's, a subdivision's, a disputed area's, a sea's or an island's), a view's assignment of an
area, island or sea to a country or subdivision, and any choice between conflicting sources. The
maintainer approves each record before anything that depends on it ships. Nothing here is an
official determination of any territory's status ([DISCLAIMER.md](../DISCLAIMER.md)).

Each record is an [Apple Pkl](https://pkl-lang.org) module with a typed shape: prose where the
question needs argument, typed fields for everything a tool reads (places, views, answers, sources,
dependencies, approval). Each record names the exact inputs it rests on, pinned by SHA-256, and an
approval holds only while those inputs are unchanged: when one changes, the approval **expires** by
itself, the record and every record that depends on it need a new audit, and no release may use
them meanwhile.

[INDEX.md](INDEX.md) lists every record with its status, default label, the views that differ and
the open questions. [TEMPLATE.pkl](TEMPLATE.pkl) is the skeleton of a new record.

## Files

| Path | What | Edited by hand? |
|---|---|---|
| `NNNN-<slug>.pkl` | One record per place or naming question | Yes |
| [`schema/Decision.pkl`](schema/Decision.pkl) | The record's shape: every record `amends` it | Yes (a schema change) |
| [`schema/Views.pkl`](schema/Views.pkl) | The view-code registry: each code with its full name | Yes |
| [`schema/Places.pkl`](schema/Places.pkl) | Typed place references (`iso:`, `ne:`, `area:`, `water:`, `*`) | Yes |
| [`schema/Dependencies.pkl`](schema/Dependencies.pkl) | Pinned inputs: lockfile entries and dataset files, with their current hashes | Yes |
| [`register.pkl`](register.pkl) | INDEX.md's own text (introduction, G1 answers, section headings) | Yes |
| [`index.pkl`](index.pkl) | Reads every record, computes statuses and expiry, renders `index.json` | Yes |
| `index.json` | `pkl eval -f json index.pkl`: what the Sandbox and placewise's release gate read | No (generated) |
| `INDEX.md` | Rendered from index.json | No (generated) |

- `NNNN` is a four-digit id, assigned in order and never reused, also after a rejection.
- `<slug>` is a short lowercase name (`0004-taiwan`, `0033-sea-of-japan`). The slug may change;
  the id may not.
- An entry that only records what placewise already does says so in `currentBehaviour`; it is
  still proposed and approved like any other.

## Tooling

Pkl is pinned to **0.33.1** (`mise.toml`; `scripts/decisions.py` checks the version). With
[mise](https://mise.jdx.dev), `mise install` gets it; otherwise download the release binary
(`https://github.com/apple/pkl/releases/download/0.33.1/pkl-linux-amd64`, SHA-256 in
[`.github/workflows/decisions.yml`](../.github/workflows/decisions.yml)) and set `$PKL` to it.
The script needs only Python's standard library besides.

```sh
python3 scripts/decisions.py build             # rewrite index.json and INDEX.md from the records
python3 scripts/decisions.py check             # fail if they are stale or a record is invalid (CI)
python3 scripts/decisions.py check --release   # also fail unless every live record is approved
python3 scripts/decisions.py status            # each record's computed status, and why it expired
python3 scripts/decisions.py show 0014         # a record as markdown
python3 scripts/decisions.py approve 0014 --by <login>
python3 scripts/decisions.py pin [0014 ...]    # move proposed records' pins to the current hashes
pkl eval decisions/0014-crimea.pkl             # a record, validated, as Pkl (or -f json)
```

Run `build` in the same commit as any change to a record, to `sources.lock.json`, or to a dataset
file a record depends on: index.json holds each dependency's current hash, so such a change makes
it stale and the `decisions` workflow fails until it is rebuilt. The rebuilt index shows what the
change did: expired approvals, and proposed records whose pins moved.

## A record

`schema/Decision.pkl` documents every field; in order:

| Field | Type | What |
|---|---|---|
| `id`, `title`, `heading` | strings | The id; the title INDEX.md lists; the question's heading as the text calls it |
| `status` | `"proposed"`, `"approved"`, `"rejected"`, `"superseded"` | As written. `expired` is never written: it is computed (below) |
| `proposed` | date | When it was proposed |
| `approval` | `Approval?` | Who approved, when, and the snapshot of every dependency hash approved (below) |
| `supersedes`, `supersededBy` | decision ids | The replacement chain; each side names the other |
| `dependsOn` | decision ids | The other decisions this one applies (their rules, their answers) |
| `inputs` | `LockedInput`s | `sources.lock.json` entries (`source`, `download`, `file`) with the pinned `sha256` |
| `datasets` | `DatasetFile`s | Files under `datasets/` (`path`) with the pinned `sha256` |
| `group`, `summary`, `closerLook` | | INDEX.md's section, row, and "Needs a closer look" entry |
| `focus`, `points` | `{lat, lon, zoom}`, `[{name, lat, lon}]` | Where the Sandbox looks (below) |
| `question` | prose | What has to be decided, in one or two sentences |
| `places` | `Places.Place`s | Typed references (below), each with its name |
| `placesNote` | prose | What each place is and the Sandbox quick-link it serves |
| `currentBehaviour` | prose | What placewise answers today (2026.11 packs), per view where it differs, and what decides it |
| `options`, `optionsNote` | `Option`s (`number`, `title`, `text`, optional `heading`) | Each option considered, with what it would answer and the sources supporting it |
| `sources` | `Citation`s (`text`, `urls`, `retrieved`, `quotes`, `sha256`) | Every source cited, primary sources first; `archived` names the lockfile entry when the hash is archived |
| `rule` | prose | The general rule the answer follows, so the next case is decided the same way |
| `rationale` | prose | Why this option and not the others |
| `answers` | `Mapping<ViewCode, Answer>` | One answer per view worth comparing, `de_facto` first: `label` ("Country / Admin-1: Name"), and `country`, `admin1`, `name`, `disputed` where the table gives them |
| `perView`, `perViewNote` | `ViewTable`s of `ViewRow`s | The full per-view tables: a `de_facto` row and one per view whose answer differs (views not listed answer as `de_facto`) |
| `openQuestions` | prose list | What the maintainer must settle before approving |

Prose is markdown, with links to other records as relative `.pkl` paths. `markdown` (computed)
renders the whole record in the register's section order; the Sandbox shows it, and
`scripts/decisions.py show` prints it.

### Focus and points

`answers` and `focus` are navigation: the Sandbox reads them (through `index.json`) to jump to a
record and compare its views. `answers` lists `de_facto` and then the codes whose answer differs
or is otherwise worth a look, as concrete Natural Earth codes (no wildcards). `focus` is a centre
and a web-map zoom level (0-22).

The Sandbox also looks the focus point up under each listed view and tabulates the answers, so the
point must lie **on** the place: inside the disputed area (the lookup's `disputed` is set, or, for
an area placewise leaves unflagged, inside its Natural Earth polygon), on the named country or
island, or on the water body; never in open sea beside an island group or just outside an area.
The zoom frames the whole of what the record covers.

`points` is optional: when a record covers several places (Crimea and four oblasts, an island
group, an area and its buffer zone), it lists one point per place, each a `name` (what the point
stands for, with the town it sits on where that helps) and a `lat`/`lon` on that place, the same
rule as `focus`.

### Place ids

The ids are the world pack's, so data and decisions join on them. Each is a typed reference in
`places`, carrying the place's English name (CLDR `en` for ISO codes):

| Prefix | Class | What | Example |
|---|---|---|---|
| `iso:XX` | `Places.Country` | A country or territory by ISO 3166-1 alpha-2 (Natural Earth `ISO_A2_EH`, so Kosovo is `iso:XK`) | `new Places.Country { code = "TW"; name = "Taiwan" }` |
| `ne:XXX` | `Places.NaturalEarthUnit` | A Natural Earth admin-0 unit without its own ISO code (`ADM0_A3`) | `ne:CYN` (Northern Cyprus), `ne:PGA` (Spratly Islands) |
| `iso:XX-YY` | `Places.Subdivision` | An admin-1 by ISO 3166-2 code | `iso:IN-LA`, `iso:UA-43` |
| `area:<name>` | `Places.DisputedArea` | A Natural Earth disputed area, by its name in the world pack's `worldviews` layer (`BRK_NAME`, with `AREA_NAMES` corrections) | `area:Gilgit-Baltistan` |
| `water:<name>` | `Places.WaterBody` | A sea, gulf or lake, by its de facto English name until amolvenkataraman/placewise-data#8 assigns stable ids | `water:Sea of Japan` |
| `*` | `Places.Everywhere` | Every place a rule covers | 0001, 0002, 0044 |

`area:` and `water:` ids are provisional. [`datasets/worldviews/`](../datasets/worldviews/README.md)
(amolvenkataraman/placewise-data#8) keys the same features by stable ids: a disputed area by
Natural Earth's `NE_ID` (`ne:1159321217`, with the `area:` name kept as `ne_name`), a water body by
the world-water pack's id (`wikidata:Q27092`). The records may move to them in place (an id
change is not a change of substance).

### View codes

`schema/Views.pkl` is the registry of view codes: Natural Earth's 31 points of view
([0002](0002-views-and-admin1-under-a-view.pkl)) and `de_facto`, each with its full name (`RU` →
"Russia", `GB` → "United Kingdom", `KO` → "South Korea"), its ISO 3166-1 code and its Natural Earth
column. Every view code in a record (`answers`, a table row's `views`) is checked against it, and
index.json carries it as `view_codes`, so the Sandbox can show each code's name on hover.

## The dependency chain

Every record lists what it rests on, at the finest grain the repository holds:

- **`inputs`**: the `sources.lock.json` entries it relies on, each by `source`, `download` and
  `file`, with the entry's `sha256` pinned. A lockfile entry is what every build reads its raw bytes
  through (placewise's `packbuild.lockfile` refuses any other bytes), so its hash is the input's
  identity. The records were filled from what each one actually relies on: Natural Earth's disputed
  areas wherever a record covers a disputed area, its admin-0 countries for countries and its
  pseudo-units, its admin-1 for subdivisions, its marine and lake polygons (and HydroLAKES) for
  water bodies, the CLDR 49 release (`cldr-common-49.zip`, which holds the `en` territory and
  subdivision names the records quote) where a record cites CLDR names, and CLDR's
  `territoryInfo.json` for the language-policy records.
- **`datasets`**: the files under `datasets/` it relies on, each by `path`, with the file's
  `sha256` pinned: the files a record names (`datasets/names/admin1.json`), and every file whose
  rows cite the record (`"decision": "NNNN"`), since the record approves those rows.
- **`dependsOn`**: the other decisions it applies: the rules its "Rule chosen" names (0001's
  labels, 0043's assignment, 0002's views, 0003's flag, 0044's languages) and any record whose
  answer it reuses. The chain is a DAG (`index.pkl` refuses a cycle); a rule names its worked
  examples in prose, not in `dependsOn`.

`schema/Dependencies.pkl` computes each dependency's **current** hash (the lockfile's, or the
file's bytes) and whether it differs from the pin. A proposed record whose pin no longer matches is
reported by `build` and `check` ("re-audit, then pin"): read the change, then
`scripts/decisions.py pin NNNN` moves the pins.

## Statuses, approval and expiry

| Status | Meaning | May a release use strings it decides? |
|---|---|---|
| `proposed` | Written and argued, awaiting the maintainer | No (local builds may) |
| `approved` | The maintainer accepted the rule and the per-view answers as written, against the pinned inputs | Yes |
| `expired` | **Computed**: was approved, but a dependency changed since | No: needs a new audit and approval |
| `rejected` | Not accepted. Kept, with the reason added to `rationale`, so the question is not reopened blind | No |
| `superseded` | Was approved, then replaced: `supersededBy` names the successor, whose `supersedes` names it back | No (data must move to the successor) |

Transitions: `proposed → approved | rejected`; `approved → superseded`; `approved → expired`
happens by itself and is undone only by approving again. An approved record is not edited in
substance: a change of answer is a new record that supersedes it. Typos, dead links and added
sources that do not change an answer may be fixed in place, in a commit that says so.

### Approving

The maintainer approves with one edit to the record, which `scripts/decisions.py approve 0014 --by
<login>` writes (it refuses while a pin is stale or a `dependsOn` record is not approved):

```pkl
status = "approved"
approval {
  by = "<login>"
  date = "2026-12-20"
  snapshot {
    ["decision 0001"] = "<0001's approval fingerprint>"
    ["decision 0043"] = "<0043's approval fingerprint>"
    ["input cldr/common/cldr-common-49.zip"] = "78403d8d…"
    ["input naturalearth/admin1/ne_10m_admin_1_states_provinces.zip"] = "efc59726…"
    ["input naturalearth/disputed_areas/ne_10m_admin_0_disputed_areas.zip"] = "a250c1cf…"
  }
}
```

replacing `status = "proposed"` and `approval = null`, then `build`, in one commit. The
`snapshot` holds every dependency as approved: each input's and dataset file's pinned hash (they
must equal the pins, so a record cannot be quietly re-pinned after approval), and each decision
depended on by its approval `fingerprint` (the SHA-256 of its own sorted snapshot). The maintainer
may edit any answer first; the record then holds the answer that was approved. Approval happens in
batches, by the maintainer only; decisions stay mostly open until the dataset release freeze.

### Expiry

`index.pkl` computes each record's status. An approved record is **expired** when:

1. an input's lockfile hash or a dataset file's hash differs from its snapshot (the lockfile was
   refreshed, a dataset row changed, a file was removed); or
2. a decision it depends on is no longer approved (expired, superseded, rejected), or was approved
   again since (its fingerprint differs from the snapshot).

Rule 2 carries expiry down the chain: when Natural Earth's disputed areas are refreshed, 0043
expires, and with it every approved record that applies 0043, whether or not it reads Natural
Earth itself. index.json gives each record's `status` (computed), `recorded_status`, `expiry.reasons`
and, per dependency, the hash `pinned`, `current` and `approved`, with `changed` and
`changed_since_approval`; INDEX.md lists expired records with their reasons.

To re-audit an expired record: read what changed; then either approve it again as it is (set it
back to `proposed` with `approval = null`, `pin`, `approve`), or write the new answer (a new record
superseding it, if the answer changes).

## How data cites a record

- Every entry in `datasets/worldviews/` (amolvenkataraman/placewise-data#8) and every override in
  the English names override file (`datasets/names/`) carries `"decision": "NNNN"`; so does every
  contested list of `datasets/languages/`.
- Every entry of the curated worldview tables in placewise (`DE_FACTO_UNITS`, `UNFLAGGED_HOLDERS`,
  `VIEW_UNITS`, `VIEW_ADMIN1`, `VIEW_AREA_NAMES` in `src/placewise/constants/worldviews.py`) has
  a record here; when the tables move to data (#8), the rows cite those ids.
- A commit that changes a contested string or assignment names the decision id in its message.

## How builds and releases check it

- **placewise-data CI** (`.github/workflows/decisions.yml`): every record evaluates against the
  schema, and the committed index.json and INDEX.md match the records, the lockfile and the
  datasets (`scripts/decisions.py check`). `check --release` additionally fails unless every live
  record is approved, the command to run at the release freeze.
- **placewise's release gate** (`python -m packbuild.release`, `packbuild/decisions.py`): before
  anything is written, it reads this folder's index.json and recomputes every record's status from
  the pins and approval snapshots against the same sources.lock.json and `datasets/` the packs
  were built from (it does not trust a stale index). A pack whose inputs record (`.inputs/`) names
  a lockfile entry that a live record depends on carries strings that record decides, so the pack
  is refused unless that record is approved and not expired. A missing or stale index refuses the
  release too. Local builds are not checked.
