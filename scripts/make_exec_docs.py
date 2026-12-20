#!/usr/bin/env python3
"""Refresh the auto-status blocks in the executive docs (docs/executive/*.md).

The exec docs are stable prose (strategy / operations / technology) with one
auto-managed block per file between markers:

    <!-- EXEC-STATUS:BEGIN -->
    ... generated content ...
    <!-- EXEC-STATUS:END -->

The block is derived ONLY from docs/releases/releases.json (the single source
of truth), so the exec layer can never disagree with the release register.
`scripts/make_release.py` calls this automatically at the end of every run;
you can also run it standalone:

    python scripts/make_exec_docs.py
"""
from __future__ import annotations

import datetime as _dt
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REGISTER = REPO / "docs" / "releases" / "releases.json"
EXEC_DIR = REPO / "docs" / "executive"
BEGIN = "<!-- EXEC-STATUS:BEGIN -->"
END = "<!-- EXEC-STATUS:END -->"
TARGETS = ["CEO.md", "COO.md", "CIO.md"]


def build_block(releases: list[dict], today: str) -> str:
    """Auto-status block: current release, compact train table, latest verify."""
    latest = releases[0]
    chrono = list(reversed(releases))  # oldest first for the table
    rows = "\n".join(
        "| {v} | {d} | {t} | {s} |".format(v=r["version"], d=r["date"], t=r["theme"], s=r["status"])
        for r in chrono)
    epics = sorted({r["epic"] for r in releases})
    lines = [
        BEGIN,
        "**Auto-generated from `docs/releases/releases.json` by "
        "`scripts/make_exec_docs.py` on {today} - do not hand-edit this block.**".format(today=today),
        "",
        "- **Current release:** {v} ({d}) - {t} [epic {e}, {s}]".format(
            v=latest["version"], d=latest["date"], t=latest["theme"], e=latest["epic"], s=latest["status"]),
        "- **Delivery record:** {n} releases shipped, {first} through {last}, covering epics {epics}".format(
            n=len(releases), first=chrono[0]["date"], last=latest["date"], epics=", ".join(epics)),
        "- **Latest verification (as recorded in the register):** {verify}".format(verify=latest["verify"]),
        "",
        "| Release | Date | Theme | Status |",
        "|---|---|---|---|",
        rows,
        "",
        "Full detail per release: [docs/releases/](../releases/README.md)",
        END,
    ]
    return "\n".join(lines) + "\n"


def refresh(path: Path, block: str) -> None:
    text = path.read_text(encoding="utf-8")
    if BEGIN not in text or END not in text:
        sys.exit("{p}: missing EXEC-STATUS markers - restore them from the "
                 "template; the block cannot be placed safely.".format(p=path.name))
    head, _, rest = text.partition(BEGIN)
    _, _, tail = rest.partition(END)
    path.write_text(head + block + tail, encoding="utf-8", newline="\n")


def main() -> None:
    releases = json.loads(REGISTER.read_text(encoding="utf-8"))["releases"]
    block = build_block(releases, _dt.date.today().isoformat())
    for name in TARGETS:
        path = EXEC_DIR / name
        if not path.exists():
            sys.exit("{p} not found - exec doc missing.".format(p=path))
        refresh(path, block)
        print("refreshed", path.relative_to(REPO))


if __name__ == "__main__":
    main()
