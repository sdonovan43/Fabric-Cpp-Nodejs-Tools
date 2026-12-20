# Fabric-Cpp-Nodejs-Tools - Executive Brief (CIO)

> **Audience:** technology. Architecture, stack, security posture, and
> engineering health. Strategy in [CEO.md](CEO.md); operations in
> [COO.md](COO.md).

## Architecture

Single medallion contract, implemented twice:

1. **Local (reference):** `fabric_tools/pipeline.py` on duckdb - bronze lands
   verbatim (parquet + `ingested_at`), silver enforces the quality gate
   (quarantine order `bad_date -> bad_qty -> null_price` is canonical) with
   dedupe/normalize, gold serves daily revenue + top products.
2. **Fabric (target):** `fabric/notebooks/` PySpark ports using the
   attached-lakehouse pattern (`Files/`, `Tables/`), so learning maps 1:1 onto
   a real Fabric workspace.

Design rules: deterministic generator (seed 42), pinned reference numbers,
git-native release manifests, no secrets in repo.

## Stack & environment

Python 3.13 + duckdb (native), zig 0.17.1 for C/C++ (studio sandbox wrapper),
Node.js bootstrappable on demand, git 2.53 with SHA-256 object format. Exact
versions, gaps, and bootstrap steps: [docs/toolchain.md](../toolchain.md).

## Security & engineering health

<!-- EXEC-STATUS:BEGIN -->
**Auto-generated from `docs/releases/releases.json` by `scripts/make_exec_docs.py` on 2026-12-20 - do not hand-edit this block.**

- **Current release:** v0.2.0 (2026-12-20) - Project tracking & release machinery (SnD pattern) [epic E6, Released]
- **Delivery record:** 2 releases shipped, 2026-12-20 through 2026-12-20, covering epics E1, E6
- **Latest verification (as recorded in the register):** Unit suite green: 3 passed. Generators run clean against the register; executive status blocks confirmed auto-written between markers. data/ artifacts excluded from git (regenerable from seed 42).

| Release | Date | Theme | Status |
|---|---|---|---|
| v0.1.0 | 2026-12-20 | Foundation: local medallion pipeline (duckdb) + Fabric scaffold | Released |
| v0.2.0 | 2026-12-20 | Project tracking & release machinery (SnD pattern) | Released |

Full detail per release: [docs/releases/](../releases/README.md)
<!-- EXEC-STATUS:END -->


Health notes: synthetic data only (no PII, ever); no cloud credentials in the
repo; verification is local `unittest` until CI exists (risk R4).
