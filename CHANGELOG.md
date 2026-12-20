# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/);
versions follow pre-1.0 SemVer. Per-release detail (commits + full file
manifests): [docs/releases/](docs/releases/README.md). The canonical plan
lives in [docs/ROADMAP.md](docs/ROADMAP.md).

## [Unreleased]

## [v0.2.0] - 2026-12-20

Range: `55664ab..` (tag `v0.2.0`) - theme: project tracking & release machinery - epic E6

### Added
- `docs/ROADMAP.md` - release train, epics E1-E6, backlog, RAID risks, conventions
- `docs/releases/releases.json` + `scripts/make_release.py` + `scripts/make_exec_docs.py` (ported from SnD)
- `docs/releases/v0.1.0.md`, `docs/releases/v0.2.0.md` + generated index
- `docs/executive/` - CEO/COO/CIO briefs with auto-status blocks from the register
- `docs/RELEASE_PROCESS.md` - the commit+push ritual

## [v0.1.0] - 2026-12-20

Range: `ROOT..55664ab` (tag `v0.1.0`) - theme: foundation - epic E1

### Added
- `fabric_tools/generate_data.py` - deterministic messy-orders generator (seed 42, 5,330 rows)
- `fabric_tools/pipeline.py` - duckdb medallion pipeline (bronze/silver/gold + quarantine gate)
- `fabric/notebooks/` - Fabric PySpark ports (bronze->silver, silver->gold), compile-verified
- `tests/test_pipeline_smoke.py` - end-to-end smoke test pinning reference numbers
- `docs/toolchain.md`, `fabric/README.md`, project README

[Unreleased]: https://github.com/sdonovan43/Fabric-Cpp-Nodejs-Tools/compare/v0.2.0...HEAD
[v0.2.0]: https://github.com/sdonovan43/Fabric-Cpp-Nodejs-Tools/releases/tag/v0.2.0
[v0.1.0]: https://github.com/sdonovan43/Fabric-Cpp-Nodejs-Tools/releases/tag/v0.1.0
