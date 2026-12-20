# Fabric-Cpp-Nodejs-Tools - Executive Brief (COO)

> **Audience:** delivery & operations. How the work is run, how quality is
> gated, and what gets monitored. Strategy in [CEO.md](CEO.md); architecture
> in [CIO.md](CIO.md).

## How the work is run

Solo-agile release-train cadence (the SnD pattern): each ship cycle is a
themed batch of commits, registered in `docs/releases/releases.json` before
docs are generated, tagged, and pushed. The plan of record is
[docs/ROADMAP.md](../ROADMAP.md); the ritual is
[docs/RELEASE_PROCESS.md](../RELEASE_PROCESS.md).

## Quality gates

- **Unit suite green before any tag** - the smoke test pins the deterministic
  reference run (5,330 raw / 5,000 silver / 180 quarantined / $1,689,914.49).
- **Notebooks are compile-verified cell-by-cell** before they are called done.
- **Generated data never enters git or release docs** - `data/` is ignored and
  manifests are git-native.
- **Parity gate (pending E2):** Fabric results must diff clean against the
  local run before epic E3 builds on them.

## Operating picture & what we monitor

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


Monitored: backlog burn (ROADMAP section 4), risk register (section 5 -
notably R1 trial dependency and R2 local/Fabric semantic drift), and suite
health on every change to `fabric_tools/`.
