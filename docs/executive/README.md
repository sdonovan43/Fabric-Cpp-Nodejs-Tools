# Executive Documentation Layer

> **What this is:** a three-document executive view of this project, kept
> fresh by the same release machinery that drives the PM/BA docs. Each file is
> stable prose (hand-written, reviewed at ship time) plus one **auto-generated
> status block** derived from the release register - so the numbers executives
> read can never drift from the source of truth.

## The audience map

| Doc | Reader | Question it answers |
|---|---|---|
| [CEO.md](CEO.md) | Leadership | What is it, why does it matter, how fast are we moving, what are the risks, what do you need to decide? |
| [COO.md](COO.md) | Delivery & ops | How is the work run, how is quality gated, what do we monitor? |
| [CIO.md](CIO.md) | Technology | What is the architecture, what is the stack, what is the security posture? |

## How the docs stay current (no manual updates)

1. Every ship cycle edits `docs/releases/releases.json` (the register).
2. `python scripts/make_release.py` regenerates the release docs **and**
   calls `scripts/make_exec_docs.py`, which rewrites the
   `<!-- EXEC-STATUS -->` block in each of CEO/COO/CIO from the register.
3. Hand-written prose is reviewed at ship time; status numbers are never
   typed by hand. If a marker block goes missing, `make_exec_docs.py` fails
   loudly instead of guessing - restore markers from git history.
