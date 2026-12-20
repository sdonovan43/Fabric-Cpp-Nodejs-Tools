"""Medallion pipeline: raw CSV -> bronze (parquet) -> silver/gold (duckdb).

Mirrors the Microsoft Fabric lakehouse medallion pattern locally so the
logic can be practiced without a Fabric login. The Fabric notebooks under
fabric/notebooks/ implement the same stages in PySpark.

Usage:
    python -m fabric_tools.pipeline --raw data/orders_raw.csv --workdir data
"""
from __future__ import annotations

import argparse
from pathlib import Path

import duckdb

QUALITY_CASE = """
    CASE
        WHEN try_cast(order_date AS DATE) IS NULL   THEN 'bad_date'
        WHEN try_cast(qty AS INT) IS NULL
          OR try_cast(qty AS INT) <= 0              THEN 'bad_qty'
        WHEN try_cast(unit_price AS DOUBLE) IS NULL THEN 'null_price'
        ELSE 'ok'
    END
"""


def land_bronze(con: duckdb.DuckDBPyConnection, raw_csv: Path, bronze_parquet: Path) -> int:
    """Bronze: land the raw extract verbatim plus ingestion metadata."""
    # Single .parquet file, not a directory: duckdb's directory export is
    # unreliable for this on Windows.
    con.execute(
        f"""COPY (
            SELECT *, current_timestamp AS ingested_at
            FROM read_csv_auto('{raw_csv.as_posix()}', all_varchar=true)
        ) TO '{bronze_parquet.as_posix()}' (FORMAT PARQUET)"""
    )
    return con.execute(f"SELECT count(*) FROM '{bronze_parquet.as_posix()}'").fetchone()[0]


def build_silver(con: duckdb.DuckDBPyConnection, bronze_parquet: Path) -> int:
    """Silver: type, quarantine invalid rows, dedupe, normalize."""
    con.execute(f"""
        CREATE OR REPLACE TABLE silver_orders AS
        WITH typed AS (
            SELECT *, {QUALITY_CASE} AS quality
            FROM '{bronze_parquet.as_posix()}'
        ),
        dedup AS (
            SELECT *, row_number() OVER (
                PARTITION BY order_id, try_cast(order_date AS DATE), lower(trim(product))
                ORDER BY ingested_at DESC
            ) AS rn
            FROM typed
            WHERE quality = 'ok'
        )
        SELECT
            order_id,
            try_cast(order_date AS DATE)  AS order_date,
            lower(trim(product))          AS product,
            try_cast(qty AS INT)          AS qty,
            round(try_cast(unit_price AS DOUBLE) * try_cast(qty AS INT), 2) AS line_total
        FROM dedup
        WHERE rn = 1
    """)
    return con.execute("SELECT count(*) FROM silver_orders").fetchone()[0]


def quarantine_report(con: duckdb.DuckDBPyConnection, bronze_parquet: Path) -> dict:
    """Counts of rows rejected at the silver gate, by reason."""
    rows = con.execute(f"""
        SELECT quality, count(*) FROM (
            SELECT {QUALITY_CASE} AS quality FROM '{bronze_parquet.as_posix()}'
        )
        WHERE quality <> 'ok'
        GROUP BY quality ORDER BY 2 DESC
    """).fetchall()
    return {q: n for q, n in rows}


def build_gold(con: duckdb.DuckDBPyConnection) -> None:
    """Gold: business-ready aggregates."""
    con.execute("""
        CREATE OR REPLACE TABLE gold_daily_revenue AS
        SELECT order_date, count(*) AS orders, round(sum(line_total), 2) AS revenue
        FROM silver_orders
        GROUP BY order_date
    """)
    con.execute("""
        CREATE OR REPLACE TABLE gold_top_products AS
        SELECT product, sum(qty) AS units, round(sum(line_total), 2) AS revenue
        FROM silver_orders
        GROUP BY product
        ORDER BY revenue DESC
    """)


def run_pipeline(raw_csv: str | Path, workdir: str | Path) -> dict:
    raw_csv, workdir = Path(raw_csv), Path(workdir)
    if not raw_csv.exists():
        raise FileNotFoundError(
            f"raw extract not found: {raw_csv} "
            f"(generate it: python -m fabric_tools.generate_data --out {raw_csv})"
        )
    workdir.mkdir(parents=True, exist_ok=True)
    bronze = workdir / "bronze_orders.parquet"
    con = duckdb.connect(str(workdir / "lakehouse.duckdb"))
    try:
        summary = {
            "raw": con.execute(f"SELECT count(*) FROM read_csv_auto('{raw_csv.as_posix()}')").fetchone()[0],
            "bronze": land_bronze(con, raw_csv, bronze),
        }
        summary["silver"] = build_silver(con, bronze)
        summary["quarantine"] = quarantine_report(con, bronze)
        build_gold(con)
        summary["gold_days"] = con.execute("SELECT count(*) FROM gold_daily_revenue").fetchone()[0]
        summary["gold_products"] = con.execute("SELECT count(*) FROM gold_top_products").fetchone()[0]
        summary["total_revenue"] = con.execute("SELECT round(sum(line_total), 2) FROM silver_orders").fetchone()[0]
        return summary
    finally:
        con.close()


def main() -> None:
    ap = argparse.ArgumentParser(description="Run the medallion pipeline.")
    ap.add_argument("--raw", default="data/orders_raw.csv")
    ap.add_argument("--workdir", default="data")
    args = ap.parse_args()
    s = run_pipeline(args.raw, args.workdir)
    print(f"RAW:    {s['raw']} rows")
    print(f"BRONZE: {s['bronze']} rows landed")
    print(f"SILVER: {s['silver']} clean rows")
    q = ", ".join(f"{k}={v}" for k, v in s["quarantine"].items())
    print(f"QUARANTINE (rejected at silver gate): {q}")
    print(f"GOLD:   {s['gold_days']} days, {s['gold_products']} products")
    print(f"TOTAL revenue: ${s['total_revenue']:,.2f}")


if __name__ == "__main__":
    main()
