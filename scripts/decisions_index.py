#!/usr/bin/env python3
"""Generate decisions/index.json from the decision register's front matter.

The Sandbox reads index.json to list the decisions and jump to one
(http://127.0.0.1:8771/#decision=<id>). Usage, from anywhere in the repository:

    python3 scripts/decisions_index.py          # rewrite decisions/index.json
    python3 scripts/decisions_index.py --check  # exit 1 if it is stale or a front matter is invalid

Requires PyYAML. The output is deterministic (entries by id, keys in a fixed order), so a rerun on
unchanged entries gives a byte-identical file.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DECISIONS = ROOT / "decisions"
INDEX = DECISIONS / "index.json"
SANDBOX = "http://127.0.0.1:8771/#decision={id}"
SCHEMA_VERSION = 1

STATUSES = {"proposed", "approved", "rejected", "superseded"}
# Natural Earth's 31 points of view (decisions/0002) plus the default.
VIEW_CODES = {
    "de_facto",
    *"US FR RU ES CN TW IN NP PK DE GB BR IL PS SA EG MA PT AR JP KO VN TR ID PL GR IT NL SE BD UA".split(),
}
FILENAME = re.compile(r"^(\d{4})-[a-z0-9-]+\.md$")


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("no front matter")
    head, sep, _ = text[4:].partition("\n---\n")
    if not sep:
        raise ValueError("front matter not closed")
    return yaml.safe_load(head)


def point_list(raw) -> tuple[list[dict], list[str]]:
    """The optional `points` ([{name, lat, lon}]) as index entries, and what is wrong with them."""
    if raw is None:
        return [], []
    if not isinstance(raw, list) or not raw:
        return [], [f"points {raw!r} must be a non-empty list of {{name, lat, lon}}"]
    points, errors, names = [], [], set()
    for p in raw:
        try:
            if not isinstance(p, dict) or set(p) != {"name", "lat", "lon"}:
                raise ValueError
            name, lat, lon = p["name"], float(p["lat"]), float(p["lon"])
            if not (isinstance(name, str) and name.strip() and -90 <= lat <= 90 and -180 <= lon <= 180):
                raise ValueError
        except (TypeError, ValueError):
            errors.append(f"point {p!r} must be {{name, lat, lon}} with a name and in range")
            continue
        if name in names:
            errors.append(f"point name {name!r} is repeated")
        names.add(name)
        points.append({"name": name, "lat": lat, "lon": lon})
    return points, errors


def entry(path: Path) -> dict:
    fm = front_matter(path)
    errors = []
    file_id = FILENAME.match(path.name).group(1)
    if fm.get("id") != file_id:
        errors.append(f"id {fm.get('id')!r} does not match the file name")
    if fm.get("status") not in STATUSES:
        errors.append(f"status {fm.get('status')!r}")
    views = fm.get("views") or []
    if not views or views[0] != "de_facto":
        errors.append("views must start with de_facto")
    if len(set(views)) != len(views):
        errors.append("views has duplicates")
    unknown = [v for v in views if v not in VIEW_CODES]
    if unknown:
        errors.append(f"unknown view codes {unknown}")
    labels = fm.get("labels") or {}
    if list(labels) != list(views):
        errors.append(f"labels keys {list(labels)} must equal views {views}, in order")
    if not all(isinstance(v, str) and v.strip() for v in labels.values()):
        errors.append("every label must be a non-empty string")
    focus = fm.get("focus") or {}
    try:
        lat, lon, zoom = float(focus["lat"]), float(focus["lon"]), focus["zoom"]
        if not (-90 <= lat <= 90 and -180 <= lon <= 180 and isinstance(zoom, int) and 0 <= zoom <= 22):
            raise ValueError
    except (KeyError, TypeError, ValueError):
        errors.append(f"focus {focus!r} must be {{lat, lon, zoom}} in range")
    points, bad = point_list(fm.get("points"))
    errors += bad
    if errors:
        raise ValueError("; ".join(errors))
    return {
        "id": file_id,
        "title": fm["title"],
        "status": fm["status"],
        "file": f"decisions/{path.name}",
        "sandbox": SANDBOX.format(id=file_id),
        "focus": {"lat": lat, "lon": lon, "zoom": zoom},
        "points": points,
        "views": views,
        "label": labels["de_facto"],
        "view_labels": {k: v for k, v in labels.items() if k != "de_facto"},
    }


def build() -> str:
    entries, failures = [], []
    for path in sorted(DECISIONS.glob("*.md")):
        if not FILENAME.match(path.name):
            continue  # README.md, INDEX.md, TEMPLATE.md
        try:
            entries.append(entry(path))
        except Exception as exc:  # report every bad entry, not only the first
            failures.append(f"{path.name}: {exc}")
    if failures:
        sys.exit("invalid front matter:\n  " + "\n  ".join(failures))
    doc = {"schema_version": SCHEMA_VERSION, "decisions": entries}
    return json.dumps(doc, ensure_ascii=False, indent=2) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if index.json is not up to date")
    args = parser.parse_args()
    text = build()
    if args.check:
        current = INDEX.read_text(encoding="utf-8") if INDEX.exists() else ""
        if current != text:
            sys.exit("decisions/index.json is stale: run python3 scripts/decisions_index.py")
        print(f"decisions/index.json is up to date ({len(json.loads(text)['decisions'])} entries)")
        return
    INDEX.write_text(text, encoding="utf-8")
    print(f"wrote {INDEX.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
