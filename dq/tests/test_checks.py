"""The sample data has five known defects seeded into it. These tests prove each
check finds its defect and nothing else (UAT-05 to UAT-10)."""
import csv
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run_checks import DATA, run  # noqa: E402

PERIOD_END = "2026-09-30"


def failures(results):
    return {r["id"]: r["failures"] for r in results}


def test_stale_price_found():
    f = failures(run(PERIOD_END))["DQ-01"]
    assert sorted((p, i) for p, i, _ in f) == [("P002", "I03"), ("P003", "I03")]


def test_missing_price_found():
    assert failures(run(PERIOD_END))["DQ-02"] == [("P004", "I05")]


def test_missing_ri_rating_only_for_clients_who_want_ri():
    # P002 also holds I03, but client C002 has not asked for the RI section
    assert failures(run(PERIOD_END))["DQ-03"] == [("C003", "P003", "I03")]


def test_negative_quantity_found():
    f = failures(run(PERIOD_END))["DQ-04"]
    assert [(p, i) for p, i, _ in f] == [("P004", "I05")]


def test_portal_client_without_email_is_warning():
    results = {r["id"]: r for r in run(PERIOD_END)}
    assert results["DQ-05"]["failures"] == [("C003",)]
    assert results["DQ-05"]["severity"] == "warning"


def copy_data(tmp_path):
    clean = tmp_path / "data"
    shutil.copytree(DATA, clean)
    return clean


def rewrite(data_dir, name, fix):
    path = data_dir / name
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    rows = fix(rows)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def test_clean_data_passes(tmp_path):
    clean = copy_data(tmp_path)

    rewrite(clean, "prices.csv", lambda rows: [
        {**r, "price_date": PERIOD_END} for r in rows
    ] + [{"instrument_id": "I05", "price_date": PERIOD_END, "price_gbp": "1.31"}])
    rewrite(clean, "holdings.csv", lambda rows: [
        {**r, "quantity": str(abs(int(r["quantity"])))} for r in rows
    ])
    rewrite(clean, "instruments.csv", lambda rows: [
        {**r, "ri_rating": r["ri_rating"] or "B"} for r in rows
    ])
    rewrite(clean, "clients.csv", lambda rows: [
        {**r, "email": r["email"] or "client@example.com"} for r in rows
    ])

    assert all(not r["failures"] for r in run(PERIOD_END, clean))


def _stale_after_dating_i03(tmp_path, price_date):
    data = copy_data(tmp_path)
    rewrite(data, "prices.csv", lambda rows: [
        {**r, "price_date": price_date} if r["instrument_id"] == "I03" else r for r in rows
    ])
    return failures(run(PERIOD_END, data))["DQ-01"]


def test_price_exactly_three_days_old_passes(tmp_path):
    # FR-03 says "no more than 3 days", so 27 Sep for a 30 Sep period end is allowed
    assert _stale_after_dating_i03(tmp_path, "2026-09-27") == []


def test_price_four_days_old_fails(tmp_path):
    f = _stale_after_dating_i03(tmp_path, "2026-09-26")
    assert sorted((p, i) for p, i, _ in f) == [("P002", "I03"), ("P003", "I03")]
