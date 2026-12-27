# GATE_g<N>_<arc>-p<M>.md — the gate CONTRACT and its AUDIT in ONE file (owner: GATE-LEAD; fields: the `gate-contract` skill · `/team-kit:audit-gate` · `.claude/rules/gate-file.md` · protocol §15; location `records/audits/<arc>/`. The same shape at phase/arc scope = `AUDIT_p<N>_phase.md` / `AUDIT_arc_whole.md`, owner: the PL — in a solo arc the solo (phase) and a FRESH GATE-LEAD (arc): HEAD = coverage + findings tables, no CONTRACT section)
<!-- HEAD — rebuilt in place; the SOLE STATUS OWNER of the gate's contract version AND of its findings -->
**CONTRACT STATUS:** v<k> · HANDOFF `<OUTBOX row id>` <date> · intent artifact: `SPEC §PHASE<N>` + rows <ids> · tree at contract: `<repo>@<sha>` · **LAST-AUDITED-HEAD:** `<repo>@<sha>` · rounds R-0…R-m · **open:** <ids | none>
| C-k | current | amended by |
|---|---|---|
| F-n | severity | status (OPEN · FT-n PENDING · CLOSED at R-m') | re-verified@HEAD | FT-n |
|---|---|---|---|---|
<phase/arc only:> **COVERAGE:** <gates/commits swept · reach declared> · **TRIAGE:** <every id in exactly one class; the sum falls out>

## CARRY-OVER (a split gate only — seeded by the supervisor: the binding lines it builds on VERBATIM · as-built facts · open findings · required divergences; a predecessor record is pointed to BY SECTION, never read whole)

## CONTRACT (each line graded VERIFIED | RULED | MY READ; amended IN PLACE — old text VERBATIM to the sidecar `GATE_g<N>_<arc>-p<M>_SUPERSEDED.md` as ⟦A-n⟧, the live line keeps one ⟦A-n⟧ pointer, ONE rung row to the engineer "follow now"; the 4th non-ruled amendment = `QUESTION → supervisor` — `gate-contract` §AMENDMENT LAW)
### GATE LINES
- `C-1` BIG PICTURE: … `[grade]`
- `C-2` READS: `<path#§>` … (seed + extensions; a file over ~300 lines is named WHOLE here or read by UNIT) `[grade]`
- `C-3` LONG-TERM: <what must still hold at `§PHASE<N>` C's envelope; pinned by invariant #n> `[grade]`
- `C-4` SHORTCUT REFUSED: <the cheaper design and why it fails> `[grade]`
- `C-5` docs-impact: none | <clause> · rules-delta: none | <the present-tense rule text → TIER (CORE · NARROW · REFERENCE) + target rules file § section; no status and no provenance stamp (date · arc / gate / ruling id · sha of the change) in it> · standing docs this gate FALSIFIES: none | `records/specs/… §` `[grade]`
- `C-6` task split (from the PRE-GATE block; a re-split = FINDING → supervisor): T-1 … T-k
- `C-7` ACCEPTANCE SET: derived from the CALLERS of every touched symbol (grep/AST, every repo including this gate's own) — the command + the resulting file list, covered WHOLE by the engineer's one whole-suite run at the gate close `[grade]`

### TASK CONTRACTS (one block per task)
### T-k <name> · `[AUDIT: FULL|LIGHT · GATE: yes|no · SYNC: yes|no]` · rows discharged: <ids>   <!-- SYNC from the PRE block (GATE yes | final); a gate-lead-added boundary is `GATE: yes — reason: …` (the engineer waits for GO there) -->
- `C-k.1` goal: … `[grade + citation]`
- `C-k.2` invariants — each names its CHECK and the observation that would FAIL it (two properties ⇒ two checks): … `[grade]`
- `C-k.3` boundaries (in/out): … `[grade]`
- `C-k.4` must-NOTs (specific action/path): … `[grade]`
- `C-k.5` ACCEPTANCE — the exact RED, runnable wording; a no-RED obligation is a WALKABLE property or it is not in the gate; RED WINDOW + blast radius if any: … `[grade]`
- `C-k.6` interfaces named ONLY where OPENED (else "must be TRUE: …"); DRIVEN residue if exactness is the requirement: … `[grade]`
- `C-k.7` ten-question answers where the task type binds (C1…C10): …
- `C-k.8` invariant numbers cited: `<repo> .dev/… #n`
- `C-k.9` test budget: RED + the DERIVED touched-coverage set (command + list, named in the DONE); the full suite ONCE at the gate's final task boundary, by the engineer, vs the rules-file baseline

### SELF-REVIEW (before HANDOFF)
rows ↔ tasks both ways · vague-line scan (banned words) · cross-task interfaces · discrimination test both directions per task · every VERIFIED has commit + location · READS complete · intent artifact named · preservation entries noted at ORIENTATION (not at the close)

## ROUNDS (append-only; never edited; a retraction bounds a REGION and names what survives; evidence by POINTER `evidence/<arc>/…`, never pasted; a gate file past ≈ 100 KB is a sizing FINDING)
### ⟦R-0⟧ CODE-PLAN REVIEW — <date> · `CODEPLAN_g<N>` vs contract v<k> + survey
WHAT WAS COMPARED: … (a NULL review states this)
DIVERGENCE LIST: per task — <interfaces vs must-be-TRUE · C5 · C1 · C10 · cost model · SHORTCUT REFUSED not re-proposed · READS opened> → `GO` | `HOLD`
⟦/R-0⟧
### ⟦R-m⟧ <FULL|LIGHT> · span `<sha>..<sha>` · worktree `<abs path>` — <date>
AUTHORITIES LOADED: …
CORRECT (verified — each claim with DEPTH: located | resolved | followed-to-producer | measured, and its INSTRUMENT): …
QUESTIONABLE (both readings + what would decide): …
WRONG (with evidence): `[SEV] §X — CASE (the input/situation that goes wrong) · claim · file:line · expected (SSOT) · found · if skipped: <what breaks, for whom> · MUST | SHOULD | NICE · fix` → `F-n` (MUST ⇒ FT-n in this gate · SHOULD ⇒ §PHASE FINDINGS · NICE ⇒ listed only; no case ⇒ a NOTE, never an F-n; a wording / no-behaviour item ⇒ "for the docs pass" in the FINAL PASS — `/team-kit:audit-gate` §D)
MECHANISM CHECK: which mechanism made each test pass · mutations by DIMENSION (not count) · a fix for a vacuous test re-run at BOTH commits · a conditional grant stays OPEN until its condition is verified
NOT CHECKED: …
FIX-TASKS SPECIFIED: `FT-n · closes F-n · scope · tier · markers · cost (DRIVEN)`
VERDICT @`<sha>`: OK | DEFECT(sev) + FT-n | CRITICAL · re-verified: …
→ `F-k CLOSED at R-m` (closer lines)
⟦/R-m⟧

## FINAL PASS (the last round carries, in addition)
OPENS with 2–3 plain sentences on what changed for the client, before any id · for the docs pass: <lines | none> · a small gate: what was SKIPPED + the risk of each (instead of a long NOT CHECKED list) · docs-impact · rules-delta · standing-docs-falsified: each corrected, dated AFTER the behaviour change, owner named — or handed to the arc-close docs check (the manager's, or the solo's) · WHAT THIS GATE TAUGHT: <taught · deviations · what the next gate must know> · CONTINUATION ADVICE to the supervisor: <does the next gate build on this one · LIGHT? · own context reading <measured tokens> of <window> — or "no measured reading"> · COST: <turns · tokens · sub-agents · wall>

## SUPERSEDED → the sidecar `GATE_g<N>_<arc>-p<M>_SUPERSEDED.md` (`templates/GATE_g_SUPERSEDED.md`); nothing else here
