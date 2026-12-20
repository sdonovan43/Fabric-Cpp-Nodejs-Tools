# Fabric-Cpp-Nodejs-Tools

Data-engineering practice bench + Microsoft Fabric scaffold, with sandbox
toolchain notes (C++ via zig, Node.js bootstrap).

## What's inside

- **`fabric_tools/`** - local medallion pipeline (bronze -> silver -> gold) on
  duckdb, with a deterministic messy-data generator. No login, no cloud needed.
- **`fabric/notebooks/`** - the same pipeline as Microsoft Fabric PySpark
  notebooks (lakehouse `Files/` + `Tables/` paths). See [fabric/README.md](fabric/README.md).
- **`docs/`** - project tracking: [ROADMAP.md](docs/ROADMAP.md) (backlog),
  [RELEASE_PROCESS.md](docs/RELEASE_PROCESS.md), `releases/` register + docs,
  `executive/` briefs, [toolchain.md](docs/toolchain.md).
- **`tests/`** - stdlib-unittest smoke test; run from the repo root.
- **`CHANGELOG.md`** - version history of record.

## Quickstart

```bash
# 1. Generate the deterministic messy extract (5,330 rows, seed 42)
python -m fabric_tools.generate_data --out data/orders_raw.csv

# 2. Run the medallion pipeline
#    (writes data/bronze_orders.parquet + data/lakehouse.duckdb)
python -m fabric_tools.pipeline --raw data/orders_raw.csv --workdir data

# 3. Smoke test
python -m unittest discover -s tests -v
```

Expected: 5,000 silver rows, 180 quarantined (81 bad dates, 60 null prices,
39 bad quantities), 331 gold revenue days, ~$1.69M total revenue.
Quarantine reasons classify in order `bad_date -> bad_qty -> null_price`,
matching the Fabric notebook logic so local and Fabric runs agree row-for-row.

## Repo conventions

- `data/` is generated and gitignored - everything in it is reproducible from
  the two CLI commands above. Committed source is the single source of truth.
- `duckdb` is pinned `>=1.5,<2` for compatibility with Unsloth Studio's
  `data-designer-engine` (requires `<2`).
- SHA-256 object format, branch `main`, conventional commits.
- Release ritual (register -> generate docs -> changelog -> tag -> push):
  [docs/RELEASE_PROCESS.md](docs/RELEASE_PROCESS.md).
