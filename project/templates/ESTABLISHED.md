# ESTABLISHED.md — the arc's established-facts ledger (`records/audits/<arc>/ESTABLISHED.md`; APPEND-ONLY; every seat appends its OWN tagged rows; a HEAD START for every later seat — verified before trusted, never an instruction)
**arc:** `<slug>` · **read first by:** the manager's INTAKE · the PL's overview survey · the gate-lead's gate survey · the engineer's code-plan · any locator brief (as CONTEXT, with the re-verify rule) · **graduates to:** the repo's `.dev/` at the docs gate (SEAMS / INVARIANTS rows) when standing.

## LIVE (rebuilt in place at every gate boundary by the PL/solo; ≤ one screen; the rows the LIVE phase's gates rest on, each re-verified at the named sha; a brief's "ESTABLISHED rows for this gate" points HERE; the full table below is never pruned)
| E-n | the fact (one line) | re-verified at `<repo>@<sha>` by <seat> <date> | used by gate(s) |
|---|---|---|---|

## ROWS (append-only; ids `E-n`; a later seat never edits another's row — it appends a re-verification or a supersession row pointing back)
| E-n | date | by (seat) | kind (tracing · wiring · code fact · function/API · repo layout · measurement · seam · absence) | the fact (one line, exact: `file:line`, symbol, value + unit) | true at `<repo>@<sha>` | evidence pointer (seat file `file#⟦id⟧` · agent WRITE_TO · `GATE_g<N>#R-m`) | status (ESTABLISHED · RE-VERIFIED@<sha> by <seat> · SUPERSEDED by E-m) |
|---|---|---|---|---|---|---|---|

## HOW TO USE (the law, one line each)
- A row is a POINTER to where to look + what was true at that sha — open the target and re-verify at the CURRENT tree before a contract line, a code-plan line or a disposition rests on it; a row found wrong ⇒ a SUPERSEDED row + a FINDING to its author's seat, never a silent edit.
- Every establishment act writes here at the moment it happens (the same write cadence as the session file): the manager's intake tracings · the PL's survey · the gate-lead's survey extensions · the engineer's reads · locator results (spot-verified first).
- NOT here: direction, opinions, plans, rulings (those have homes); only facts with a sha and a pointer.
