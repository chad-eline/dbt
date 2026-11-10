"""Record what a mock build is built from, so later checks can tell when evidence is out of date.

Usage: python3 mock/hash_inputs.py <out.json>

Writes {"files": {path: sha256}, "data": {path: sha256}} with paths relative to the repo root.
"files" is the project's code; a check is out of date when a file it depends on changes. "data" is
the raw data; every check is out of date when it changes.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CODE = ["models", "tests", "macros", "seeds", "snapshots", "mock/screens", "dbt_project.yml",
        "packages.yml"]
DATA = ["mock/raw"]


def hashes(entries):
    found = {}
    for entry in entries:
        path = ROOT / entry
        files = [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.is_file())
        for file in files:
            found[file.relative_to(ROOT).as_posix()] = hashlib.sha256(file.read_bytes()).hexdigest()
    return found


if __name__ == "__main__":
    pathlib.Path(sys.argv[1]).write_text(
        json.dumps({"files": hashes(CODE), "data": hashes(DATA)}, indent=1) + "\n", encoding="utf-8")
