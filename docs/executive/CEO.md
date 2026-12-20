# Fabric-Cpp-Nodejs-Tools - Executive Brief (CEO)

> **Audience:** leadership. One page of substance: what this is, why it
> matters, momentum, risks, and the decisions needed. Technical depth lives in
> [CIO.md](CIO.md); delivery operations in [COO.md](COO.md).

## What this is

A **data-engineering practice bench**: one medallion (bronze/silver/gold)
pipeline learned twice - first locally on duckdb where every row is verifiable,
then ported to Microsoft Fabric PySpark once the trial is active - with C++
(zig) and Node.js toolchains bootstrapped alongside. It is a skills and
toolchain asset, not a product: the deliverable is verified competence that
transfers to production Fabric work.

## Why it matters

- **A working reference, not toy code:** deterministic data (seed 42), a
  quarantine gate with pinned counts, and a test suite mean the Fabric port is
  diffed against known-good numbers instead of vibes.
- **Zero-cost learning loop:** everything runs on one machine - no cloud spend
  until the Fabric trial is deliberately activated.
- **PM-grade governance from day one:** release register, generated release
  docs, and executive briefs mean progress is auditable the same way the SnD
  project's is.

## Where we are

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


## Decisions needed from you

1. **Fabric trial activation** (ROADMAP B1) - the critical path for epic E2;
   everything Fabric-side is frozen at compile-verified until then.
2. **GitHub remote creation** (B8) - repo does not exist on GitHub yet; local
   history is release-tagged and push-ready.
