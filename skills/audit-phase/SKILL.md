---
name: audit-phase
description: Use for the PHASE-CLOSE audit (the PL or the solo's PL half) and the WHOLE-ARC audit (the PL in a four-seat arc; a FRESH GATE-LEAD raised for it in a solo arc) — a fresh pass over a span of many gates plus the cross-cutting rule sweep, the arc-scope sweep of what no phase owned, the lifecycle matrices and the docs-true check. Method = /team-kit:audit (REQUIRED). Not for a single gate (→ /team-kit:audit-gate) nor intent (→ /team-kit:audit-intent).
argument-hint: "[phase | arc]"
allowed-tools: Read, Grep, Glob, Bash
effort: high
---

# /team-kit:audit-phase — the span audits (REQUIRED BACKGROUND: `/team-kit:audit`, the method)

**Principle:** you are the fresh eyes at this scope — you neither wrote the code nor audited the gates —
so this is a FRESH PASS over the span, never a roll-up of the gate verdicts (G-8/G-17 apply to the gates'
rounds as to anyone's). Who: the phase audit = the PL (or the solo's PL half); the whole-arc audit = the PL
in a four-seat arc, a FRESH GATE-LEAD raised for exactly this in a solo arc (the solo verifies intent against it,
never re-audits code). Seat rules live in `/team-kit:phase-lead` §8 — for a solo seat `/team-kit:solo-arc` §9 — (a fresh gate-lead: its definition + the brief naming the
span); this file adds the ORDER and the OUTPUTS.

## Procedure (phase = the phase span; arc = the full branch at quiesce)
1. Settled tree: CLEAN + pinned HEAD, confirmed before and after (G-15); `git -C <repo> worktree list` per
   repo (arc: `main` held by a worktree blocks the merge — recovery ladder in `/team-kit:audit` §F). Your own runs go in ONE
   throwaway folder — a phase audit `worktrees/<arc>-p<N>-<seat>/<repo folder>`, an arc audit
   `worktrees/<arc>-arc-<seat>/<repo folder>` — holding every repo the check needs, each detached at the audited
   commit (`git worktree add --detach <abs path> <sha>`, always a SHA); every cited run QUOTES its `LOCUS` header line (`/team-kit:audit` §F WORKTREE LOCUS — a
   `LOCUS` naming a copy you did not mean is LOCUS, not a finding); removed + pruned before the VERDICT.
2. READ THE RECORDS, then the CODE: every `GATE_g` round · every `CODEPLAN_g` EXECUTION block · the seats'
   seat-file `⟦T-n⟧` evidence (with their `DEPTH:`) · declared deviations · open findings — re-derived
   against, never trusted; then the span diff.
3. BOTH PASSES over the span: change-first ("is this diff correct?") AND code-first ("what does it make
   possible elsewhere?"); the least-tested path gets the hardest look; paired paths (`/team-kit:audit` §B).
4. A RECORDED RUN IS CITED, NOT REPEATED: a whole-suite / integration result is identified by the commit of EVERY
   repo it ran against + the environment; a record for that combination with nothing changed ⇒ nobody re-runs it;
   a re-run NAMES its reason (the tree differs · a dependent repo moved · a merge onto a main that moved · a new
   machine or packages · the record is missing or unstamped · a flake suspected → that test only). PER
   INTERMEDIATE COMMIT only for a staged migration whose intermediate state SHIPS (model the disk/memory state at
   each stage boundary). Spend this audit's test time on its own probes and mutations.
5. THE CROSS-CUTTING RULE SWEEP: every spec-stated GLOBAL rule (SPEC rows · SPEC §PHASE<N> D · the arc's rulings)
   verified GLOBALLY — per-gate scoping does not transfer to a rule; **a requirement row dispositioned "every
   gate" is a GLOBAL rule swept HERE, at span scope — nobody else has the scope.** Each frozen GLOBAL line of the
   SPEC is also swept against the ruled ROWS — a global line worded broader than the client quote it carries is a
   finding.
5b. ARC ONLY — THE SWEEP OF WHAT NO PHASE OWNED: every touched repo's `.claude/rules/<repo>.md` carries NO status / ACTIVE-ARC / merged /
   previous-baseline line (status lives in DEPLOY_STATE / MEMORY) · every gate's `docs-impact:`
   across ALL phases traced to its destination FILE (a phase-local docs gate cannot discharge a line aimed at a
   repo that phase never touched) · every `standing docs falsified` line closed · `records/TODO.md` sections
   the arc SHIPPED moved to DONE.
5c. ARC ONLY (and before any DEPLOY) — THE TASK × EVENT LIFECYCLE MATRIX per task type the arc touched
   (`/team-kit:audit` §F): rows = origins/states, columns = every event; each cell `file:line` + disk result + next step;
   two outcomes / no outcome / a lost or doubled task = a FINDING; every conjunct of every new guard mutated
   separately; test helpers read for vacuous arguments · a choice carried only by a SERIALISED object gets a RESUMED row — a path that
   rebuilds the object from the CONFIG and loads saved state bypasses it, silently.
6. The FINDING ID CHAINS of every gate complete (protocol §15); no orphan `F-n` / `FT-n` / `A-n`.
7. `/team-kit:audit` §F cross-repo checklist: every maintained copy of a file in sync with its
   source · generated files regenerated if their source changed · contract/pinned tests green · every new
   config key reaches the code that consumes it · deploy-parity lists current.
8. DOCS-TRUE (arc; phase after the docs gate): `.dev/` stamps == HEAD — or, for a git-IGNORED `.dev/`, the
   dated amendment record / docs-gate stamp line the rules file names; no `.dev/` row contradicts the branch;
   `docs-impact:` lines all closed.
9. Settled for the MACHINE: a timing-sensitive suite measured beside concurrent suites moved under you —
   re-measure sole-occupancy before any red is reported.
10. Fan-out (client opt-in): per-commit walks and adversarial-verify panels as locator agents or a Workflow
    review pipeline — spot-verify every pointer; THE VERDICT IS YOURS.
11. Two-pass (`/team-kit:audit`): Pass 2 audits Pass 1; NOT CHECKED written; a defect count ≥3 in one file ⇒ read the
    whole file.
12. Output: the phase/arc round (three buckets · each verified claim with its DEPTH + instrument · NOT CHECKED
    · AUTHORITIES LOADED) · fix-tasks under a closing mini-gate · the HEAD of `AUDIT_p<N>_phase` /
    `AUDIT_arc_whole` (`templates/GATE_g.md` shape: coverage + findings tables, no CONTRACT) + the plan's
    §PHASE FINDINGS phase row · the HEAD-stamped VERDICT → INTENT (the manager, or the solo's intent half; a
    fresh gate-lead returns `VERDICT` to the solo) stating what was re-verified, at which HEAD. An arc VERDICT
    authorizes the merge ASK, nothing else.

## Enforcement honesty
Judgment-tier; AUTHORITIES LOADED + NOT CHECKED + the DEPTH per claim are the self-enforcement; the intent
layer's final check verifies this audit's coverage against the frozen rows.
