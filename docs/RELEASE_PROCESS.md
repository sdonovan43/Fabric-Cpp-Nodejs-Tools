# Release Process (the commit + push ritual)

> **When:** every commit+push cycle that ships something user-visible, and at
> minimum every working day with commits. Solo-agile, release-train style
> (same pattern as the SnD repo): a release is a themed batch of commits, not
> a calendar slot.

## Version levels (pre-1.0 SemVer)

| Bump | Use for | Examples |
|---|---|---|
| **minor** (`v0.N.0`) | Themed feature batch - a new capability tier shipped | v0.1.0 pipeline foundation |
| **patch** (`v0.N.M`) | Fix / hardening / config / process increments within a feature day | - |
| **major** | Reserved until 1.0 policy is agreed | - |

Boundaries are **tag-aligned**: a release's commit range always ends at its
tag, so git history and the docs can never disagree.

## The ritual

1. **Decide the version level** using the table above.
2. **Add a register entry** to `docs/releases/releases.json` (newest first):
   version, date, theme, epic, range, summary (what shipped, why it matters),
   verify (how it was checked). Range syntax: `<base>..<head>`, `ROOT..<sha>`
   for the initial import, or `<base>..WORKTREE` for a release that documents
   itself (pinned in the next release).
3. **Generate the docs:** `python scripts/make_release.py`
   - writes `docs/releases/<version>.md` (summary + commit list + full file
     manifest) and refreshes the `docs/releases/README.md` index
   - refreshes the auto-status blocks in `docs/executive/*.md` via
     `scripts/make_exec_docs.py` - the CEO/COO/CIO docs never go stale
4. **Update the two living docs:** `CHANGELOG.md` (Keep-a-Changelog entry with
   commit range + link to the release doc) and `docs/ROADMAP.md` (release
   train row, epic checkboxes, backlog/RAID changes).
5. **Verify, then commit, tag, push:** unit suite green (`python -m unittest
   discover -s tests`), then
   `git add -A && git commit && git tag -a vX.Y.Z -m "..." && git push origin main --tags`
   (push once the GitHub remote exists - see ROADMAP B8).

## File-manifest policy (what gets logged)

- Manifests come from `git diff --name-status` / untracked-file listing -
  **git-native, so `.gitignore`-excluded content (regenerable `data/`
  artifacts, caches, secrets) can never appear in a release doc.** That is the
  point: release docs are safe to show PMs, BAs, and PMO reviewers.
- Every added / changed / removed file is listed, grouped and counted.

## Verification gates per release

| Release type | Gate |
|---|---|
| Anything touching `fabric_tools/` | `python -m unittest discover -s tests` green; reference numbers unchanged (or register entry explains the change) |
| Anything touching `fabric/notebooks/` | nbformat-valid + every cell compile-verified |
| Data-affecting changes | Regenerate from seed 42 and diff against pinned expectations |
