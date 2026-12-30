#!/usr/bin/env python3
"""Load every CSV into charges.db so sql/queries.sql can run. Standard library only.
Run from the workspace root:  python sql/build_db.py
charges.db is generated: edit the CSV files, never the database."""
import csv, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def value(text):
    if text == "":
        return None
    try:
        number = float(text)
        return int(number) if number.is_integer() else number
    except ValueError:
        return text

def load(db, table, path, extra=None):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    head = rows[0] + (["terminal"] if extra else [])
    db.execute(f"CREATE TABLE IF NOT EXISTS {table} ({', '.join(chr(34) + h + chr(34) for h in head)})")
    text = {"size_ft", "sizes_ft"} if table != "storage_rates" else set()
    data = [[v if h in text else value(v) for h, v in zip(rows[0], r)] + ([extra] if extra else []) for r in rows[1:]]
    db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(head))})", data)

def build(target):
    db = sqlite3.connect(target)
    for folder in ("terminal-costs/data", "line-costs/data"):
        for path in sorted((ROOT / folder).glob("*.csv")):
            load(db, path.stem, path)
    for path in sorted((ROOT / "tariffs").glob("*.csv")):
        load(db, "tariffs", path, path.stem)
    db.commit()
    return db

def queries():
    blocks = (ROOT / "sql/queries.sql").read_text(encoding="utf-8").split("-- name: ")[1:]
    return {b.split("\n", 1)[0].strip(): b.split("\n", 1)[1] for b in blocks}

if __name__ == "__main__":
    out = ROOT / "charges.db"
    if out.exists():
        out.unlink()
    db = build(out)
    for (name,) in db.execute("SELECT name FROM sqlite_master ORDER BY name").fetchall():
        print(name, db.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0])
