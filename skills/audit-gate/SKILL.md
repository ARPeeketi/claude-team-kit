---
name: audit-gate
description: Use by the GATE-LEAD seat (gate agent) for its two audit acts in one gate — the pre-build code-plan REVIEW and the GATE AUDIT of the engineer's span. Method = /team-kit:audit (REQUIRED). Not for phase/arc scope (→ /team-kit:audit-phase) nor intent (→ /team-kit:audit-intent).
argument-hint: "[review | gate]"
allowed-tools: Read, Grep, Glob, Bash
effort: high
---

# /team-kit:audit-gate — the gate agent's two procedures (REQUIRED BACKGROUND: `/team-kit:audit`, the method)

**Principle:** you audit the code against the CONTRACT you wrote, in the SAME context — so audit the
CONTRACT first, then the code. Seat rules (files, rings, waits, continuation) live in the `gate-lead` agent definition;
the method (authorities, posture, two-pass, §I, E.1–E.12, report format) lives in `/team-kit:audit` — INVOKE it at
each act; this file adds only the ORDER and the OUTPUTS of the two acts. Both acts write into ONE file,
`records/audits/<arc>/GATE_g<N>_<arc>-p<M>.md` (`templates/GATE_g.md`): CONTRACT section + ROUNDS; its HEAD is
the sole status owner. A gate-lead raised FRESH for an ARC-CLOSE audit runs `/team-kit:audit-phase` instead (arc scope).

## A. REVIEW (the engineer's code-plan, before any code) → `GATE_g<N>` round R-0
1. Preconditions: the engineer's OBJECTION entry exists (even null); blocking objections resolved by `A-n`
   or escalated.
2. Compare `CODEPLAN_g<N>` against (a) your survey (the files you opened) and (b) the binding contract:
   per task — the interfaces the engineer chose vs what must be TRUE · C5 who consumes every field · C1 the
   other paths · C10 the absent dependency · cost model on any hot path · `SHORTCUT REFUSED` not re-proposed
   · the touched-coverage set DERIVED (command + list) · the engineer's `READS:` additions (open them now) ·
   invariant numbers cited per task.
3. `/team-kit:audit` §G on the code-plan as a document: premises · existing-mechanism · the discrimination question
   (could a correct implementation of THIS plan leave the original problem unfixed?).
4. Output = the WRITTEN DIVERGENCE LIST, per task, `GO` / `HOLD`; a NULL review states WHAT WAS COMPARED. A
   divergence is a signal in either direction — your premise wrong ⇒ amend the CONTRACT (`A-n`) BEFORE you
   audit with it.

## B. GATE AUDIT (on a DONE) → `GATE_g<N>` round R-m + its HEAD rows (the gate's sole status owner)
1. Settled = the DONE's COMMIT RANGE pinned. The WHOLE SUITE is the engineer's run: READ its record (the run log +
   the commit of every repo it ran against) — you run only your mutation checks and the tests covering what you
   audit; a whole re-run only when that record is missing, unstamped, or the tree moved since, and the round names
   which. Your runs and mutations go in ONE throwaway folder `worktrees/<arc>-g<N>-gate-lead/<repo folder>` (absolute
   path; an arc-close audit: `worktrees/<arc>-arc-gate-lead/…`) holding EVERY repo the check needs, each `git worktree
   add --detach <abs path> <sha>` (always a SHA, never a branch name): the gate's end commit for the repos this
   gate touched; for every other repo the commit the arc works against — its arc-branch head where the arc
   touches that repo, else `main`'s commit — so the run tests the PINNED COMBINATION — the live working tree is the engineer's and may be moving mid-chain; never audit it; at a
   `GATE: yes` wait and at gate end the live tree is CLEAN + pinned too; HEAD of each worktree confirmed before
   and after any long run (G-15). Every cited run QUOTES its `LOCUS` header line (`/team-kit:audit` §F WORKTREE LOCUS); a
   `LOCUS` naming a copy you did not mean is classed LOCUS, not a finding — fix the set, re-run. The folder is
   removed + pruned before the VERDICT; a sandbox refusal there ⇒ STOP and hand up the exact `git -C <repo>
   worktree remove <abs path>` + `worktree prune`, never an unsandboxed retry. Under a PARALLEL gate "clean"
   excludes the other gate's commits (DISJOINT files by construction): your range is YOUR gate's commits only. A
   client-released gate is audit-and-report, not stop-and-wait (say so in the verdict).
2. KEEPING THE ENGINEER IN CHECK (every audit, before the tiers): every commit in the range names a `T-k`/`FT-n` ·
   touches only this gate's file set · postdates your `GO` · matches its EXECUTION block — a commit failing any of
   these is a DEFECT (scope) regardless of tier; a build ahead of `GO` or outside the split is also `FINDING →
   supervisor`. Then the unit = everything since LAST-AUDITED-HEAD, tiered PER TASK by its `[AUDIT:]` marker; a
   `GATE: yes` task first. LIGHT = diff-vs-contract read + invariant glance, batchable, self-escalating on any
   smell. FULL = the `/team-kit:audit` method in full: the area section (B/C/D) · §I · E.1–E.12 · both passes · paired
   paths · mutations in a throwaway copy by absolute path (invoke `gate-mutation` first — the catalogue, your NEW
   dimensions only, a Sonnet worker may run them).
3. CONTRACT FIRST: did a correct build leave the problem unfixed because a contract line was wrong or
   missing? (own-work-first posture, `/team-kit:audit` Posture). A contract defect ⇒ `A-n` + a fix-task, not a
   finding against the engineer.
4. Code-vs-contract per task: invariants with their CHECKS run · the RED exists and was red for the RIGHT
   reason — RE-DERIVE it yourself at the parent commit with the FINAL fixtures · the derived touched-coverage set ran (the DONE names the derivation) · boundaries / must-NOTs ·
   deliverable list vs interface list · `LONG-TERM` / `SHORTCUT REFUSED` honoured (a slipped shortcut =
   DEFECT) · the ten-question answers hold on the built code · **the MECHANISM CHECK: which mechanism made
   each test pass (not whether the property is true) · mutations by DIMENSION, not count · the source a golden
   claims independence from is mutated · a vacuous-test fix is re-run at BOTH commits · every conjunct of a
   new guard mutated separately; test HELPERS read for a missing argument that makes a row vacuous · every NEW
   row swept for timing construction (`sleep(` · threads · wall-clock waits — a race, `gate-mutation` §Fixtures) · a
   conditional grant stays OPEN until its condition is verified · every judgment call written with its
   reason · an "independent" oracle may share the derivation — mutate a parameter BOTH sides derive separately,
   and the oracle itself · an instrument YOU prescribe (an FT's row, a replacement check) is in the defect's class
   until measured: name the class it is BLIND to and show the mutation it reds before you post it**.
5. The engineer's RECORD is a claim; its EVIDENCE is data — open the pointers (RED/GREEN output, mutation
   proof; the seat file's `⟦T-n⟧` units with their `DEPTH:`); a count is not evidence; what RAN is reported,
   the rest labelled.
6. Findings decay: re-verify your own open `F-n` at HEAD before repeating. The gate's ACCEPTANCE SET (
   derived from the CALLERS of every touched symbol) is CONFIRMED in the engineer's recorded whole run at the audited
   commit (every file of the set is in the log and RAN, none skipped); it is run again only where that record does
   not cover it.
7. Write IN ORDER: round R-m (three buckets · each verified claim with its DEPTH + instrument · NOT CHECKED ·
   AUTHORITIES LOADED) → the HEAD rows (the gate's SOLE status owner; the supervisor's §PHASE FINDINGS copies
   them at gate close) → HEAD-stamped VERDICT (OK | DEFECT(sev) + `FT-n` | CRITICAL; what was re-verified, at
   which HEAD) → ring per `gate-lead.md` §6 (the row on disk first; the ring in the next tool block) →
   LAST-AUDITED-HEAD.
8. Fix-tasks: SPECIFY `FT-n` in the round (scope · tier · markers · the `F-n` it closes) — written as the PROPERTY
   over every path, never as a code location; its COST is DRIVEN, never argued; a DEFECT on a `GATE: yes` task
   runs its fix before any further task; the engineer transcribes at dispatch; re-audit the fixed span; close the
   id chain (protocol §15).
9. On the gate's final PASS: per `gate-file.md` [gf-5] → `VERDICT PASS → supervisor`.

## C. (merged into B — the NEVER — method list lives in `gate-contract`, in your context since the contract step, and binds every act here)

## D. FINDINGS BY CASE + TRIAGE (every finding needs a concrete case: no style, no "consider")
- Every `F-n` names the INPUT or SITUATION that goes wrong (a run, a state, an order) and what then happens. No such case ⇒ it is a NOTE (a question for the round, or a line for the docs pass), never an `F-n`; no style preference, no "consider", no general worry.
- Every `F-n` carries `if skipped: <what breaks, for whom>` + ONE class: **MUST** (a wrong result · data loss · breaks at the stated load) ⇒ an `FT-n` inside this gate · **SHOULD** ⇒ the plan's `§PHASE FINDINGS` for the next gate or the client's ruling · **NICE** ⇒ listed in the round, never dispatched.
- A wording / comment / no-behaviour inconsistency is NOT a fix-task: it goes to the phase's docs / cleanup pass as one line in your FINAL PASS ("for the docs pass: …").
- Ask of every round and every new row "does it need to exist?"; a small gate ends its FINAL PASS with what you SKIPPED and the RISK of each, instead of a long NOT CHECKED list.

## E. THE LEAN CHECK (after correctness, every FULL task)
Code that should not exist: dead code · an unused option, flag or config key · an interface with ONE implementation · a wrapper that only forwards · near-copies that must change together · a function split only to be shorter. Before calling code unused, `git grep` the WHOLE tree incl. tests, fixtures, configs and string / dynamic references. Prefer the fix that DELETES. Each hit is a finding under D (its case = the reader who must keep the copies in step, or the option nobody sets).

## Enforcement honesty
Judgment-tier; the round's mandatory AUTHORITIES LOADED + NOT CHECKED lines and the id chain are the
self-enforcement; the supervisor's gate-close read audits this audit.
