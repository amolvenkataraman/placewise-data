"""The known gaps: known-gaps.pkl -> known-gaps.json and docs/known-gaps.md.

    python3 scripts/known_gaps.py build     write them
    python3 scripts/known_gaps.py check     fail if they aren't what known-gaps.pkl gives now
"""

import sys
import tempfile
from pathlib import Path

from decisions import ROOT, pkl_eval

SOURCE = ROOT / "known-gaps.pkl"
OUTPUTS = ("known-gaps.json", "docs/known-gaps.md")


def generate() -> dict[str, str]:
    """{path in the repository: its text}."""
    with tempfile.TemporaryDirectory() as folder:
        pkl_eval(SOURCE, "-m", folder)
        return {name: (Path(folder) / name).read_text(encoding="utf-8").rstrip("\n") + "\n" for name in OUTPUTS}


def main(argv: list[str]) -> int:
    if argv not in (["build"], ["check"]):
        print(__doc__, file=sys.stderr)
        return 2
    texts = generate()
    if argv == ["build"]:
        for name, text in texts.items():
            (ROOT / name).write_text(text, encoding="utf-8")
            print(f"wrote {name}")
        return 0
    stale = [n for n, t in texts.items() if not (ROOT / n).is_file() or (ROOT / n).read_text(encoding="utf-8") != t]
    for name in stale:
        print(f"{name} is not what known-gaps.pkl gives: run python3 scripts/known_gaps.py build")
    if not stale:
        print("known gaps: ok")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
