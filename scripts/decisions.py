#!/usr/bin/env python3
"""The decision register's tool: evaluate the Pkl records, write index.json and INDEX.md, check
them, and approve or re-pin a record. Usage, from anywhere in the repository:

    python3 scripts/decisions.py build             # rewrite decisions/index.json and INDEX.md
    python3 scripts/decisions.py check             # exit 1 if either is stale or a record is invalid
    python3 scripts/decisions.py check --release   # also exit 1 unless every live record is approved
    python3 scripts/decisions.py show 0014         # the record as markdown
    python3 scripts/decisions.py status            # every record's computed status and why
    python3 scripts/decisions.py approve 0014 --by <login> [--date YYYY-MM-DD]
    python3 scripts/decisions.py pin [0014 ...]    # move proposed records' pins to the current hashes

The records are `decisions/NNNN-<slug>.pkl` (schema: decisions/schema/Decision.pkl); index.pkl
computes every record's status, expiry included, and `pkl eval -f json` of it is index.json. Pkl is
pinned (PKL_VERSION): the script runs $PKL, else `pkl` on PATH when it is that version, else
`mise x pkl@<version> -- pkl`. Only the standard library is needed besides Pkl.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DECISIONS = ROOT / "decisions"
INDEX_PKL = DECISIONS / "index.pkl"
INDEX_JSON = DECISIONS / "index.json"
INDEX_MD = DECISIONS / "INDEX.md"
PKL_VERSION = "0.33.1"  # also in mise.toml and .github/workflows/decisions.yml
SCHEMA_VERSION = 2
LIVE = {"proposed", "approved", "expired"}  # statuses a release cares about (not rejected, superseded)


# ----- Pkl -----


def pkl_command() -> list[str]:
    """The command that runs the pinned Pkl."""
    if os.environ.get("PKL"):
        return [os.environ["PKL"]]
    found = shutil.which("pkl")
    if found:
        out = subprocess.run([found, "--version"], capture_output=True, text=True).stdout
        if f"Pkl {PKL_VERSION} " in out:
            return [found]
    if shutil.which("mise"):
        return ["mise", "x", f"pkl@{PKL_VERSION}", "--", "pkl"]
    sys.exit(f"Pkl {PKL_VERSION} not found: install it (mise install, or the release binary) or set $PKL")


def pkl_eval(path: Path, *args: str) -> str:
    proc = subprocess.run(
        [*pkl_command(), "eval", *args, str(path)], capture_output=True, text=True, cwd=ROOT
    )
    if proc.returncode:
        sys.exit(f"pkl eval {path.relative_to(ROOT)} failed:\n{proc.stderr}")
    return proc.stdout


def evaluate() -> dict:
    """index.pkl, evaluated."""
    return json.loads(pkl_eval(INDEX_PKL, "-f", "json"))


def index_json(doc: dict) -> str:
    return json.dumps(doc, ensure_ascii=False, indent=2) + "\n"


# ----- INDEX.md -----


def _link(entry: dict) -> str:
    return f"[{entry['id']}]({Path(entry['file']).name})"


def _sandbox(entry: dict) -> str:
    return f"[Sandbox]({entry['sandbox']})"


def _status(entry: dict) -> str:
    return f"**{entry['status']}**" if entry["status"] != "proposed" else "proposed"


def index_md(doc: dict) -> str:
    """INDEX.md, from index.json: the register's text around one table per group."""
    reg, entries = doc["register"], doc["decisions"]
    out = [f"# {reg['title']}", "", reg["intro"], "", "## Settled by the G1 answers", "", reg["settled"], ""]
    closer = sorted((e for e in entries if e["closer_look"]), key=lambda e: e["closer_look"]["order"])
    if closer:  # approved records are settled: index.pkl leaves their closer look out
        out += ["## Needs a closer look", "", reg["closer_look"], ""]
        out += ["| Id | Title | Status | Why | Sandbox |", "|---|---|---|---|---|"]
        for e in closer:
            c = e["closer_look"]
            out.append(f"| {_link(e)} | {c['title']} | {_status(e)} | {c['why']} | {_sandbox(e)} |")
        out.append("")
    head = [
        "| Id | Title | Status | Default | Notable per-view differences | Questions | Sandbox |",
        "|---|---|---|---|---|---|---|",
    ]
    for group in reg["groups"]:
        members = [e for e in entries if e["group"] == group["id"]]
        if not members:
            continue
        out += [f"## {group['heading']}", ""]
        if group["intro"]:
            out += [group["intro"], ""]
        out += head
        for e in members:
            s = e["summary"]
            out.append(
                f"| {_link(e)} | {s['title']} | {_status(e)} | {s['default']} | {s['differences']} "
                f"| {'settled' if e['status'] == 'approved' else s['questions']} | {_sandbox(e)} |"
            )
        out.append("")
    expired = [e for e in entries if e["status"] == "expired"]
    if expired:
        out += ["## Expired", "", "Approved, then an input changed: each needs a new audit and approval.", ""]
        for e in expired:
            out.append(f"- {_link(e)} {e['title']}: " + "; ".join(e["expiry"]["reasons"]))
        out.append("")
    out += [f"## {reg['changes_heading']}", "", reg["changes"], ""]
    out.insert(1, "")
    out.insert(2, "<!-- Generated by scripts/decisions.py build from the records (decisions/*.pkl); do not edit. -->")
    return "\n".join(out)


# ----- commands -----


def build(_args) -> int:
    doc = evaluate()
    INDEX_JSON.write_text(index_json(doc), encoding="utf-8")
    INDEX_MD.write_text(index_md(doc), encoding="utf-8")
    print(f"wrote {INDEX_JSON.relative_to(ROOT)} and {INDEX_MD.relative_to(ROOT)} ({len(doc['decisions'])} records)")
    report(doc)
    return 0


def report(doc: dict) -> list[str]:
    """Print what needs attention: expired records, and pins that no longer match (proposed records
    written against inputs that have since changed). Returns the lines printed."""
    lines = []
    for e in doc["decisions"]:
        if e["status"] == "expired":
            lines.append(f"{e['id']} expired: " + "; ".join(e["expiry"]["reasons"]))
        elif e["status"] == "proposed":
            for d in e["dependencies"]:
                if d["kind"] != "decision" and d["changed"]:
                    now = d["current"] or "missing"
                    lines.append(f"{e['id']} pinned {d['key']} at {d['pinned'][:12]}, now {now[:12]}: re-audit, then pin")
    for line in lines:
        print(line, file=sys.stderr)
    return lines


def check(args) -> int:
    doc = evaluate()
    failures = []
    if doc.get("schema_version") != SCHEMA_VERSION:
        failures.append(f"index.pkl gives schema_version {doc.get('schema_version')}, expected {SCHEMA_VERSION}")
    current = INDEX_JSON.read_text(encoding="utf-8") if INDEX_JSON.exists() else ""
    if current != index_json(doc):
        failures.append("decisions/index.json is stale: run python3 scripts/decisions.py build")
    current = INDEX_MD.read_text(encoding="utf-8") if INDEX_MD.exists() else ""
    if current != index_md(doc):
        failures.append("decisions/INDEX.md is stale: run python3 scripts/decisions.py build")
    for e in doc["decisions"]:
        for d in e["dependencies"]:
            if d["kind"] != "decision" and d["current"] is None:
                failures.append(f"{e['id']}: dependency {d['key']} is not in the repository (or the lockfile)")
    report(doc)
    if args.release:
        live = [e for e in doc["decisions"] if e["status"] in LIVE and e["status"] != "approved"]
        failures += [f"{e['id']} is {e['status']}: a release needs it approved" for e in live]
    for f in failures:
        print(f, file=sys.stderr)
    if not failures:
        counts = {}
        for e in doc["decisions"]:
            counts[e["status"]] = counts.get(e["status"], 0) + 1
        print(f"decision register is up to date: {len(doc['decisions'])} records, " + ", ".join(
            f"{n} {s}" for s, n in sorted(counts.items())))
    return 1 if failures else 0


def show(args) -> int:
    print(pkl_eval(record_path(args.id), "-x", "markdown"), end="")
    return 0


def status(_args) -> int:
    for e in evaluate()["decisions"]:
        why = "; ".join(e["expiry"]["reasons"])
        print(f"{e['id']}  {e['status']:<10} {e['title']}" + (f"\n      {why}" if why else ""))
    return 0


def record_path(id_: str) -> Path:
    found = sorted(DECISIONS.glob(f"{id_}-*.pkl"))
    if len(found) != 1:
        sys.exit(f"no record {id_} (decisions/{id_}-*.pkl)")
    return found[0]


def approve(args) -> int:
    """Set a proposed record to approved, with the snapshot of every dependency's hash as it is now."""
    doc = evaluate()
    entries = {e["id"]: e for e in doc["decisions"]}
    e = entries.get(args.id) or sys.exit(f"no record {args.id}")
    if e["recorded_status"] != "proposed":
        sys.exit(f"{args.id} is {e['recorded_status']}: only a proposed record is approved")
    snapshot, problems = {}, []
    for d in e["dependencies"]:
        if d["kind"] == "decision":
            dep = entries[d["ref"]]
            if dep["status"] != "approved":
                problems.append(f"it depends on {d['ref']}, which is {dep['status']}: approve that first")
            else:
                snapshot[d["key"]] = dep["approval"]["fingerprint"]
        elif d["changed"] or d["current"] is None:
            problems.append(f"{d['key']} changed since it was pinned: re-audit, pin, then approve")
        else:
            snapshot[d["key"]] = d["pinned"]
    if problems:
        sys.exit(f"cannot approve {args.id}:\n  " + "\n  ".join(problems))
    path = record_path(args.id)
    text = path.read_text(encoding="utf-8")
    block = [f'approval {{', f'  by = "{args.by}"', f'  date = "{args.date}"', "  snapshot {"]
    block += [f'    ["{k}"] = "{v}"' for k, v in sorted(snapshot.items())]
    block += ["  }", "}"]
    text, n1 = re.subn(r'^status = "proposed"$', 'status = "approved"', text, count=1, flags=re.M)
    text, n2 = re.subn(r"^approval = null$", "\n".join(block), text, count=1, flags=re.M)
    if n1 != 1 or n2 != 1:
        sys.exit(f"{path.name}: expected the lines `status = \"proposed\"` and `approval = null`")
    path.write_text(text, encoding="utf-8")
    print(f"approved {args.id} in {path.relative_to(ROOT)} ({len(snapshot)} dependencies in the snapshot)")
    return build(args)


def pin(args) -> int:
    """Move the pins of proposed records to the hashes the repository holds now."""
    doc = evaluate()
    ids = set(args.ids) or {e["id"] for e in doc["decisions"]}
    moved = 0
    for e in doc["decisions"]:
        if e["id"] not in ids:
            continue
        changes = [d for d in e["dependencies"] if d["kind"] != "decision" and d["changed"]]
        if not changes:
            continue
        if e["recorded_status"] != "proposed":
            print(f"{e['id']} is {e['recorded_status']}: not re-pinned (set it back to proposed after the re-audit)",
                  file=sys.stderr)
            continue
        if any(d["current"] is None for d in changes):
            sys.exit(f"{e['id']}: a dependency is gone; edit the record")
        path = record_path(e["id"])
        text = path.read_text(encoding="utf-8")
        for d in changes:
            text, n = re.subn(re.escape(d["pinned"]), d["current"], text)
            if n == 0:
                sys.exit(f"{path.name}: pin {d['pinned']} not found")
            moved += 1
        path.write_text(text, encoding="utf-8")
        print(f"{e['id']}: re-pinned " + ", ".join(d["key"] for d in changes))
    print(f"{moved} pin(s) moved")
    return build(args) if moved else 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build", help="rewrite decisions/index.json and INDEX.md").set_defaults(func=build)
    p = sub.add_parser("check", help="fail if index.json or INDEX.md is stale or a record invalid")
    p.add_argument("--release", action="store_true", help="also fail unless every live record is approved")
    p.set_defaults(func=check)
    p = sub.add_parser("show", help="print a record as markdown")
    p.add_argument("id")
    p.set_defaults(func=show)
    sub.add_parser("status", help="every record's computed status").set_defaults(func=status)
    p = sub.add_parser("approve", help="approve a proposed record (the maintainer)")
    p.add_argument("id")
    p.add_argument("--by", required=True, help="the approver's GitHub login")
    p.add_argument("--date", default=datetime.date.today().isoformat(), help="default: today")
    p.set_defaults(func=approve)
    p = sub.add_parser("pin", help="move proposed records' pins to the current hashes")
    p.add_argument("ids", nargs="*")
    p.set_defaults(func=pin)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
