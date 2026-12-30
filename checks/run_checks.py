#!/usr/bin/env python3
"""Recalculate every case in cases.csv from the CSV rates and compare it with the amount really billed.
Run from the workspace root after any rate change:  python checks/run_checks.py
A failure means a rate changed or was mistyped. If the rate really changed, replace the case."""
import csv, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sql"))
from build_db import build, queries

db, sql, bad = build(":memory:"), queries(), 0
kinds = {"DEMURRAGE": "demurrage", "STORAGE": "storage", "RELEASE": "release", "LOCAL": "local_charges"}
with open(ROOT / "checks/cases.csv", encoding="utf-8", newline="") as f:
    cases = list(csv.DictReader(f))
for c in cases:
    args = {"line": c["line_or_terminal"], "terminal": c["line_or_terminal"], "equipment": c["equipment"], "size": int(c["size_ft"]),
            "move": "CY_PORT", "free_days": int(c["free_days"] or 0), "days": int(c["days_charged"] or 0), "containers": int(c["containers"])}
    row = db.execute(sql[kinds[c["kind"]]], args).fetchone()
    ok = row[0] is not None and abs(row[0] - float(c["expected"])) < 0.01
    if c["kind"] in ("DEMURRAGE", "STORAGE"):
        ok = ok and row[1] == row[2]
    bad += not ok
    print("pass" if ok else "FAIL", c["case"], c["kind"], c["line_or_terminal"], "expected", c["expected"], "got", row[0])
print(f"{len(cases) - bad} of {len(cases)} pass")
sys.exit(1 if bad else 0)
