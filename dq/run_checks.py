"""Run the pre-release data-quality checks for the quarterly client report batch.

Loads the CSVs in dq/data into an in-memory SQLite database, runs every check in
dq/checks.sql and prints a summary. Exits with code 1 if any blocking check fails,
so the batch cannot be released until the data is fixed (FR-05).

Usage:
    python dq/run_checks.py --period-end 2026-09-30
"""
import argparse
import csv
import re
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
CHECKS = HERE / "checks.sql"
HEADER = re.compile(r"^-- check: (\S+) \| (\w+) \| ([^|]+) \| (.+)$")


def load(db, data_dir=DATA):
    for path in sorted(data_dir.glob("*.csv")):
        with path.open(newline="") as f:
            rows = list(csv.DictReader(f))
        cols = list(rows[0].keys())
        db.execute(f"CREATE TABLE {path.stem} ({', '.join(cols)})")
        db.executemany(
            f"INSERT INTO {path.stem} VALUES ({', '.join('?' for _ in cols)})",
            [[None if r[c] == "" else r[c] for c in cols] for r in rows],
        )


def parse_checks(text):
    checks, current = [], None
    for line in text.splitlines():
        m = HEADER.match(line.strip())
        if m:
            current = {"id": m[1], "severity": m[2], "reqs": m[3].strip(),
                       "desc": m[4].strip(), "sql": ""}
            checks.append(current)
        elif current and not line.startswith("--"):
            current["sql"] += line + "\n"
    return checks


def run(period_end, data_dir=DATA):
    db = sqlite3.connect(":memory:")
    load(db, data_dir)
    results = []
    for c in parse_checks(CHECKS.read_text()):
        rows = db.execute(c["sql"], {"period_end": period_end}).fetchall()
        results.append({**c, "failures": rows})
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--period-end", required=True)
    args = ap.parse_args()

    results = run(args.period_end)
    blocked = False
    print(f"Client report batch, period end {args.period_end}\n")
    for r in results:
        status = "PASS" if not r["failures"] else "FAIL"
        print(f"{r['id']}  {status:4}  {r['severity']:8}  {r['reqs']:6}  {r['desc']}")
        for row in r["failures"]:
            print(f"      {row}")
        if r["failures"] and r["severity"] == "blocking":
            blocked = True
    print("\nRelease decision:", "BLOCKED, fix data and re-run" if blocked else "OK to release")
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
