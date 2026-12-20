from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_CSV = ROOT / "data" / "raw" / "memory-prices.csv"
PROC_DIR = ROOT / "data" / "processed"
SITE_DIR = ROOT / "site"
SITE_DATA_DIR = SITE_DIR / "data"

EXPECTED_COLUMNS = [
    "date",
    "category",
    "series",
    "metric",
    "value",
    "unit",
    "source",
    "n_samples",
    "representative",
    "notes",
]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_schema_and_primary_keys() -> None:
    with RAW_CSV.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == EXPECTED_COLUMNS
        rows = list(reader)

    assert len(rows) >= 714
    seen: set[tuple[str, str, str, str]] = set()
    for row in rows:
        assert float(row["value"]) > 0.0
        key = (row["date"], row["category"], row["series"], row["metric"])
        assert key not in seen
        seen.add(key)


def test_epoch_bom_reconciliation() -> None:
    m = json.loads((PROC_DIR / "metrics_verified.json").read_text(encoding="utf-8"))
    assert m["checks"]["epoch_bom_share_max_abs_err_pct"] < 0.05
    assert m["checks"]["epoch_spend_share_max_recon_err_pct"] < 0.15


def test_metrics_no_wallclock_and_fp() -> None:
    m = json.loads((PROC_DIR / "metrics_verified.json").read_text(encoding="utf-8"))
    assert "generated_at_utc" not in m
    assert m["dataset_version"] == "v2.0.0"
    assert len(m["content_sha256"]) == 64
    int(m["content_sha256"], 16)
    assert (SITE_DATA_DIR / "metrics_verified.json").read_text(encoding="utf-8") == (
        PROC_DIR / "metrics_verified.json"
    ).read_text(encoding="utf-8")


def test_datapackage_contracts() -> None:
    m = json.loads((PROC_DIR / "metrics_verified.json").read_text(encoding="utf-8"))
    for dp_path in (ROOT / "datapackage.json", SITE_DATA_DIR / "datapackage.json"):
        dp = json.loads(dp_path.read_text(encoding="utf-8"))
        assert dp["content_sha256"] == m["content_sha256"]
        names = {res["name"] for res in dp["resources"]}
        assert "memory_prices_parquet" in names
        assert "memory_prices_csv" in names


def test_deterministic_zero_diff_idempotency() -> None:
    tracked = [
        PROC_DIR / "metrics_verified.json",
        ROOT / "AUDIT_REPORT.md",
        ROOT / "datapackage.json",
        SITE_DIR / "data.js",
        SITE_DATA_DIR / "datapackage.json",
        SITE_DATA_DIR / "metrics_verified.json",
    ]
    subprocess.run([sys.executable, str(ROOT / "scripts" / "audit_and_build.py")], check=True)
    h1 = [_sha256(p) for p in tracked]
    subprocess.run([sys.executable, str(ROOT / "scripts" / "audit_and_build.py")], check=True)
    h2 = [_sha256(p) for p in tracked]
    assert h1 == h2


def test_parquet_export_when_pyarrow_present() -> None:
    if importlib.util.find_spec("pyarrow") is None:
        return
    import pyarrow.parquet as pq  # type: ignore

    m = json.loads((PROC_DIR / "metrics_verified.json").read_text(encoding="utf-8"))
    expected_rows = m["checks"]["total_rows"]
    for p in (PROC_DIR / "memory_prices.parquet", SITE_DATA_DIR / "memory_prices.parquet"):
        assert p.exists() and p.stat().st_size > 0
        tbl = pq.read_table(p)
        assert tbl.num_rows == expected_rows


def test_p2_schema_nullability_and_metric_domain_contracts() -> None:
    """P2 Pandera-style lightweight schema, nullability, PK & Fidelity Scorecard contracts."""
    import math

    audit_md = (ROOT / "AUDIT_REPORT.md").read_text(encoding="utf-8")
    assert "## 3. Fidelity Scorecard" in audit_md
    assert "`PASS`" in audit_md

    allowed_metrics = {"usd_per_gb", "usd_per_tbps", "percent_share", "usd_billion"}
    non_null_cols = ("date", "category", "series", "metric", "value", "unit", "source")
    with RAW_CSV.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for col in non_null_cols:
            assert r[col].strip() != "", f"Null/blank required field {col} in {r}"
        v = float(r["value"])
        assert math.isfinite(v) and v > 0.0
        assert r["metric"] in allowed_metrics

    if importlib.util.find_spec("pyarrow") is None:
        return
    import pyarrow as pa  # type: ignore
    import pyarrow.parquet as pq  # type: ignore

    tbl = pq.read_table(SITE_DATA_DIR / "memory_prices.parquet")
    assert tbl.column_names == EXPECTED_COLUMNS
    schema = tbl.schema
    assert pa.types.is_date(schema.field("date").type)
    assert pa.types.is_floating(schema.field("value").type)
    assert pa.types.is_integer(schema.field("n_samples").type)
    for col in non_null_cols:
        assert tbl[col].null_count == 0, f"Unexpected null in Parquet column {col}"
    # Confirm primary-key uniqueness directly inside Parquet payload
    pks = list(
        zip(
            tbl["date"].to_pylist(),
            tbl["category"].to_pylist(),
            tbl["series"].to_pylist(),
            tbl["metric"].to_pylist(),
        )
    )
    assert len(pks) == len(set(pks))
