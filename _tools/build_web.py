#!/usr/bin/env python3
"""Bundle the calculator and its rate files for the browser page in web/. Standard library only.
Run from the workspace root after any change to a CSV, calculate.py, build_db.py or queries.sql:
    python _tools/build_web.py
It writes web/bundle.js: the files the calculator reads, as one JavaScript object, plus the option
lists the form shows (terminals, lines, yards, extras). web/index.html loads it and runs the
calculator with Pyodide, so the browser gives the same result as `python _tools/calculate.py`."""
import csv, json, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sql"))
sys.dont_write_bytecode = True

FILES = ["_tools/calculate.py", "sql/build_db.py", "sql/queries.sql"]
FILES += sorted(str(p.relative_to(ROOT)) for folder in ("terminal-costs/data", "line-costs/data", "tariffs") for p in (ROOT / folder).glob("*.csv"))


def rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    files = {p: (ROOT / p).read_text(encoding="utf-8") for p in FILES}
    options = {
        "terminals": sorted({r["terminal"] for r in rows("terminal-costs/data/standard_charges.csv")}),
        "ports": {p: sorted({r["terminal"] for r in rows("terminal-costs/data/standard_charges.csv") if r["port"] == p})
                  for p in sorted({r["port"] for r in rows("terminal-costs/data/standard_charges.csv")})},
        "line_terminals": [[r["port"], r["line"], r["terminal"], r["certainty"]] for r in rows("terminal-costs/data/line_terminals.csv")],
        "lcl_terminals": sorted({r["terminal"] for r in rows("terminal-costs/data/lcl_charges.csv")}),
        "lines": sorted({r["line"] for r in rows("line-costs/data/line_rules.csv")} | {r["line"] for r in rows("line-costs/data/local_charges.csv")}),
        "yards": [f"{r['yard']} ({r['port']})" for r in rows("terminal-costs/data/empty_return_by_yard.csv")],
        "yard_names": [r["yard"] for r in rows("terminal-costs/data/empty_return_by_yard.csv")],
        "extras": sorted({(r["terminal"], r["charge"]) for r in rows("terminal-costs/data/extras.csv")}),
        "lcl_extras": sorted({(r["terminal"], r["charge"]) for r in rows("terminal-costs/data/lcl_charges.csv") if r["applies"] in ("IF_INSPECTION", "IF_EVENT")}),
    }
    out = ROOT / "web/bundle.js"
    text = (f"// Generated {date.today()} by _tools/build_web.py. Do not edit: change the CSV files or the calculator and run it again.\n"
            f"window.MX_FILES = {json.dumps(files, ensure_ascii=False, indent=0)};\n"
            f"window.MX_OPTIONS = {json.dumps(options, ensure_ascii=False)};\n"
            f"window.MX_BUILT = {json.dumps(str(date.today()))};\n")
    out.write_text(text, encoding="utf-8")
    print(f"{out.relative_to(ROOT)}: {len(files)} files, {out.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
