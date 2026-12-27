# OVERVIEW_<arc>-p<N>.md — the phase plan of a MULTI-PHASE arc (owner: PL, or the solo running a multi-phase arc; a ONE-PHASE arc has no overview — its gates live in `SPEC §GATES` using this file's per-gate block shape; no gate mechanism; fields: `/team-kit:phase-lead` §4/§6 · `/team-kit:solo-arc` §5/§7 + `.claude/rules/overview-plan.md`)
<!-- TOP BLOCK — rebuilt in place; every status field carries its SCOPE in its name; flips to APPROVED as the last write to the plan zone -->
**PLAN-STATUS:** DRAFT | REPORTED-UP <date> | APPROVED <date> on `<the row id of "approved — build": the manager's START row, or the solo's RULING row>` · **EXECUTING-GATE:** <n>[, <m>]/<N> · **GATES:** g1 <name> · g2 <name> · … · **GATE SCHEDULE (waves from the dependency DAG; ‖ = PARALLEL-OK pair, ≤ 2 at once, only where the supervisor is confident):** `g1 ‖ g2 → g3 → g4 → g5 ‖ g6` · **intent artifact:** `SPEC §PHASE<N>` (+ rows <ids>) · **HEAD at plan:** `<repo>@<sha>` · **SURVEY READ:** <files · `.dev/` docs · ESTABLISHED rows opened for this plan>

## REQUIREMENT → GATE MAP (both ways)
| spec id | gate(s) | disposition (PLANNED · INFEASIBLE · PRE-WORK · COSTS · DISRUPTS · ALREADY-MET@<sha> · RULED-AWAY <id>) | ⛔? |
|---|---|---|---|
<every row reached; every gate traceable — the reverse table or a column>

## PARTITION · BOUNDARIES · PROOF POLICY
- touched-file partition per gate: g1 {…} · g2 {…}
- phase boundaries / out-of-scope: …
- local proof policy: … · SUITE-CHECKPOINT task: <gate · task · settled point>

## GATES (in order, with dependencies)
### ⟦g<N>⟧ <name> — depends on: <g<M> | none> · PREDICATE: <builds-on | running-system | crosses repo/mirror/regen | destructive> · PARALLEL-OK with: <g<M> | none> (all four: disjoint touched files · no edge · no shared predicate · any READ of the other gate's files PINNED by `git archive <sha>`, instrument stated; a red seen under load is re-run ALONE before it is called real — in both briefs) · SEATS: FRESH | CONTINUED from g<M> (reason)
**PRE-GATE (written before the gate; frozen at approval; amendments per the evolution law)**
- goal: …
- rows discharged: <ids>
- tasks: `T-k <name> · <one-line scope> · <files> · [AUDIT: FULL|LIGHT · GATE: yes|no · SYNC: yes|no] · RED: <one line>` (SYNC yes ONLY where GATE yes or the final task — the audit is gate-level; a task that PRODUCES the object later tasks CONSUME is a STRUCTURAL boundary — mark it `GATE: yes` here, not in the contract)
- touched-file set: …
- callers found: <the callers of every anchor this gate moves — the command + the list>
- sizing reason: <the predicate + why this fits one gate-lead and one engineer context (500–600k tokens, protocol §16)>
- BIG PICTURE: <one line>
- invariant numbers: `<repo> .dev/… #n` …
- docs-impact expectation: none | <one clause>
- READS seed: `<path#§>` …
- brief pointer: `briefs/BRIEF_g<N>.md` (ONE brief, both seats)
**POST-GATE (filled at the gate-close read)**
- status: PASS <date> | … · findings: `F-n → <status> → GATE_g<N>#HEAD` … · seats at close: CLOSED | CONTINUED into g<M> (each seat's CONTINUATION line cited: its MEASURED context reading in tokens, or "no measured reading" ⇒ fresh)
- deviations declared vs found: …
- close note (taught · deviations · sizing verdict): …
- COST: orientation <turns/tokens> · gate-lead <…> · engineer <…> · wall <…> · file sizes <…> · ceremony ratio <…>
- TAUGHT (copied from `GATE_g<N>` final PASS): …

## §PHASE FINDINGS (rebuilt at every gate close; the cross-gate status home)
| F-id | gate | severity | status | pointer |
|---|---|---|---|---|

## TAUGHT DIGEST (phase close)
<what the phase taught · deviations · per-gate sizing verdicts + COST table + file sizes · what the next overview must know>

## SUPERSEDED (append-only; old text VERBATIM; pointers both ways)
### ⟦A-n⟧ <date> · replaced by: <live anchor> · ruling/finding: <id>
⟦/A-n⟧
