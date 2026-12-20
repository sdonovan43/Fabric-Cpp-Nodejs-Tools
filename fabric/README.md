# Microsoft Fabric scaffold

PySpark notebooks implementing the same medallion pipeline as `fabric_tools/`
(local duckdb), for when a Fabric trial/capacity is available. The notebook
logic maps 1:1 to the local pipeline, so skills transfer both ways.

## Setup (one time)

1. Sign up: https://app.fabric.microsoft.com -> "Start free" (60-day trial;
   a new Entra tenant is created automatically if you don't have one).
2. In Fabric: New -> **Lakehouse** -> name it `orders`.
3. Generate the raw extract locally:
   `python -m fabric_tools.generate_data --out data/orders_raw.csv`
   then upload it to the lakehouse at `Files/landing/orders_raw.csv`.

## Run

1. New notebook in the `orders` workspace -> attach the lakehouse
   (Home ribbon -> Attach lakehouse reference).
2. Import or paste `notebooks/01_bronze_to_silver.ipynb`, Run all.
   Creates `Tables/bronze_orders`, `Tables/silver_orders`, `Tables/quarantine_log`.
3. Import or paste `notebooks/02_silver_to_gold.ipynb`, Run all.
   Creates `Tables/gold_daily_revenue`, `Tables/gold_top_products`.

## Notes

- `F.to_date` with a format returns null (not an error) in non-ANSI mode
  (Fabric default on Spark 3.5) - the silver quality gate relies on that.
- When a trial expires, OneLake keeps items only **7 days** without a paid
  F/P capacity; export anything worth keeping before then.
- The local duckdb pipeline is the no-login practice path: same stages,
  same expected row counts (5,330 raw / 5,000 silver / 180 quarantined).
