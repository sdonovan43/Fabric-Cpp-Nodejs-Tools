# Fabric-Cpp-Nodejs-Tools Roadmap & Tracking

> **Audience:** project owner, plus PM / BA / PMO reviewers. This file is the
> planning artifact; [CHANGELOG.md](../CHANGELOG.md) is the version history of
> record. The release ritual is [docs/RELEASE_PROCESS.md](RELEASE_PROCESS.md);
> toolchain facts live in [docs/toolchain.md](toolchain.md).

**Project:** Fabric-Cpp-Nodejs-Tools - data-engineering practice bench: a
medallion (bronze/silver/gold) pipeline learned locally on duckdb, ported to
Microsoft Fabric PySpark, with C++ (zig) and Node.js toolchains bootstrapped
alongside.
**Repo:** `C:\GitHub\Fabric-Cpp-Nodejs-Tools` (GitHub target:
sdonovan43/Fabric-Cpp-Nodejs-Tools) - branch `main`, SHA-256 object format
**Status snapshot (2026-12-20):** v0.2.0 - **Released** - local medallion
pipeline deterministic and test-pinned (5,330 raw -> 5,000 silver / 180
quarantined / $1,689,914.49 revenue, seed 42); Fabric notebooks compile-verified,
awaiting trial activation; tracking + release machinery live.
**Delivery model:** solo agile, release-train cadence (same pattern as SnD):
each release = a themed batch of commits shipped the same day, tag-aligned.

---

## 1. How to consume this document (PM / BA / PMO)

| Artifact | What it is | Standard equivalent |
|---|---|---|
| This file | Release train, epics, backlog, risks | Release plan / roadmap |
| `CHANGELOG.md` | Versioned history, Keep-a-Changelog format | Release notes register |
| `docs/releases/*.md` | Per-release doc: summary, commits, complete file manifest | Release notes (detailed) |
| `docs/releases/releases.json` | Machine-readable release register (generator input) | Structured release feed |
| `docs/RELEASE_PROCESS.md` | The commit+push release ritual | Release management process |
| `docs/executive/CEO.md`, `COO.md`, `CIO.md` | Executive briefs with auto-status blocks from the register | Executive reporting pack |
| `docs/toolchain.md` | What runs where: versions, gaps, bootstrap paths | Environment / stack baseline |
| Git tags (`v*`) | Point-in-time release anchors | Build snapshots |

Tables here paste cleanly into Jira/Confluence, Azure DevOps Wiki, Notion,
Linear/Asana. Release rows map 1:1 to Jira **Releases** / ADO **Iterations**;
epics in section 3 map to **Epics**; backlog items in section 4 map to the
**Product Backlog**.

## 2. Release train (summary)

| Ver | Date | Theme | Epic | Status | Head commit |
|---|---|---|---|---|---|
| v0.1.0 | 2026-12-20 | Foundation: local medallion pipeline + Fabric scaffold | E1 | Released | `55664ab` (tag) |
| v0.2.0 | 2026-12-20 | Project tracking & release machinery | E6 | Released | tag `v0.2.0` |

## 3. Epics

- [x] **E1 - Local medallion practice bench** (v0.1.0) - deterministic messy-data
  generator, duckdb bronze/silver/gold pipeline, quarantine gate, smoke tests.
  *Done; reference numbers pinned in tests.*
- [ ] **E2 - Microsoft Fabric scaffold & trial** - notebooks ported and
  compile-verified (v0.1.0); remaining: activate Fabric trial, attach a
  lakehouse, run both notebooks end-to-end, diff results against the local
  duckdb run (parity check).
- [ ] **E3 - Pipeline hardening patterns** - incremental loads (watermark on
  `ingested_at`), date partitioning of silver, SCD-type-2 product dimension,
  a small data-quality framework (expectation rules + report table). Each is a
  natural release once E2 proves the Fabric path.
- [ ] **E4 - C++ / zig toolchain** - zig 0.17.1 works via the sandbox wrapper;
  remaining: decide whether to vendor a project-local `zig` shim or require
  the studio sandbox, then a first C++ component (candidate: a native
  quarantine-rule evaluator benchmarked against the SQL gate).
- [ ] **E5 - Node.js toolchain** - bootstrap the official Windows binary when
  needed; first candidate: a small data-validation CLI shared with the
  pipeline's expectations.
- [x] **E6 - Project tracking & release process** (v0.2.0) - ROADMAP,
  CHANGELOG, release register + generators, executive briefs. *Done; ongoing
  per RELEASE_PROCESS.md.*

## 4. Backlog (priority order)

| # | Item | Epic | Status |
|---|---|---|---|
| B1 | Activate Fabric trial; run notebooks against a real lakehouse; parity diff vs local | E2 | Next |
| B2 | Incremental load pattern (watermark + merge) in both duckdb and PySpark | E3 | Open |
| B3 | Silver partitioning by order date; measure query impact | E3 | Open |
| B4 | SCD-2 product dimension (case-folded keys, effective dates) | E3 | Open |
| B5 | Data-quality expectation rules + report table | E3 | Open |
| B6 | First C++ component via zig (native rule evaluator benchmark) | E4 | Open |
| B7 | Node.js bootstrap + shared validation CLI | E5 | Open |
| B8 | GitHub remote: create repo, push, mirror backlog as issues | E6 | Blocked on owner (repo creation) |

## 5. Risks (RAID - active items)

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R1 | Fabric trial not yet active - E2/E3 unverifiable end-to-end | Blocks parity proof | Local duckdb bench keeps E1/E3 design work moving; notebooks are frozen at compile-verified state |
| R2 | Local (SQL) vs Fabric (PySpark) semantic drift - e.g. null ordering, cast behavior, timezone | Silent wrong numbers | B1 parity diff is the gate; quarantine order `bad_date -> bad_qty -> null_price` is documented as canonical in README + notebooks |
| R3 | Toolchain lives in the studio sandbox (zig wrapper, bundled Python) - not system-wide | Reproducibility on other machines | `docs/toolchain.md` records exact versions + bootstrap steps; pin in pyproject when E4 starts |
| R4 | No CI - verification is local `unittest` only | Regressions slip | Smoke test pins deterministic numbers; release ritual requires green suite before tag |

## 6. Conventions

- **Deterministic data:** generator seed 42; reference run numbers are test-pinned. Regenerate with `python -m fabric_tools.generate_data`.
- **`data/` is never committed** - regenerable artifacts (CSV/parquet/duckdb) are git-ignored; release manifests are git-native, so generated data can't leak into docs.
- **Quarantine order is canonical:** `bad_date -> bad_qty -> null_price` (rows with multiple defects count once, under the first matching reason). Local pipeline and Fabric notebooks must keep identical order.
- **Commits:** conventional prefixes (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
- **Releases:** tag-aligned; registry-first per [docs/RELEASE_PROCESS.md](RELEASE_PROCESS.md).
