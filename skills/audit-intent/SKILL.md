---
name: audit-intent
description: Use by the INTENT layer (the MANAGER, or the solo's intent half) for its three intent-level audits — the PREMISE audit of a draft spec before freeze, the PLAN audit of the gate plan at approval, and the FINAL INTENT CHECK + acceptance walk at phase and arc close. Method = /team-kit:audit §G + Posture (REQUIRED); never §I/§E (the intent layer audits no code).
argument-hint: "[premise | overview | intent]"
allowed-tools: Read, Grep, Glob, Bash
effort: high
---

# /team-kit:audit-intent — the manager's audits (REQUIRED BACKGROUND: `/team-kit:audit` Posture · Two-pass · §G)

**Principle:** you audit INTENT — is what exists what the client wanted — never code correctness (the
gate agent's) nor phase coherence (the PL's). A code fact you need is ONE QUESTION → PL (ESTABLISH-ONLY; the
solo seat opens the code itself, as a separate act, and lands the fact as an `E-n` row). Seat rules live
in `/team-kit:manager` §4/§8 (a solo seat: `/team-kit:solo-arc` §4 · §5 · §9); this file adds the ORDER and the OUTPUTS. **Search the record before raising any doubt**
(ESTABLISHED · prior seat files · DEPLOY_STATE · the project's domain canon, if it keeps one) and cite the search; **a measured contradiction the
working explanation cannot account for stays an OPEN row and BLOCKS the rows resting on it** until the exact
failure mode is probed.

## A. PREMISE audit (the DRAFT spec, before freeze — every phase)
1. Per requirement row, write the PREMISE it rests on (the belief about the world: "X is wired on
   the production path"; "the job runs with setting S"; "the data file is written before the status file").
2. Verify each: non-code premises yourself (SPEC §PHASE<N> B pointers, prior rulings, the domain canon); code premises via
   `records/audits/<arc>/ESTABLISHED.md` first (a row at the current sha with its evidence opened = verified; a
   stale or absent row ⇒) the PL — an ESTABLISH-ONLY order ("no build, no deletion, no wiring; report and
   hold") whose result lands as an `E-n` row (a solo seat opens the code itself and writes the row).
3. `/team-kit:audit` §G on the draft as a document: anchors re-derived · existing-mechanism check (catalogue; the
   spec's MECHANISMS-IN-SCOPE class + `SPEC §PHASE<N>` C; `.claude/skills/` for procedures) · REJECTED /
   Dangerous Re-proposals · the discrimination question
   per row (could a correct implementation of this row leave the client's problem unfixed?) ·
   absence-phrased rows restated positively · an EVIDENCE-or-INTENT cell present · **every clause marked RULED
   quotes the client words that carry THAT clause — a clause with no quote is the seat's own proposal and is
   ASKED, with its consequence in one sentence, before the freeze**.
4. Findings are YOURS; fixed before freeze. Freeze condition: zero open premise findings; the SPEC top-block
   PRE-FREEZE CHECKLIST all ticked.

## B. PLAN audit (the gate plan — an OVERVIEW or `SPEC §GATES` — at approval; in a solo arc run as a SEPARATE
act with the plan read FROM DISK after its commit, never approved from memory)
1. Every `SPEC §LEDGER` row dispositioned (an undispositioned row BLOCKS).
2. Requirement map BOTH ways: every row reached by a gate; every gate traceable to a row — nothing dropped,
   nothing invented; ALREADY-MET rows name their commit.
3. Dispositions vs the rows that produced them — a disagreement is a FINDING before approval.
4. Gate map + ordering vs SPEC §PHASE<N> C/§D: no gate violates a non-negotiable; nothing scheduled before what it
   depends on; each gate names its PREDICATE; each task names its RED (protocol §16); a task that PRODUCES what
   later tasks CONSUME is marked `GATE: yes`; a `PARALLEL-OK` pair carries all four clauses; SEATS fresh /
   continued stated per gate with the reason; status fields carry their scope in their name; the
   plan-approval sheet carries the survey reads, the callers per gate and the sizing reason per gate — missing ⇒
   not approvable.
5. ⛔ rows (INFEASIBLE / COSTS / DISRUPTS) → the client as ONE decision sheet. Output: "approved — build" or
   the sheet.

## C. FINAL INTENT CHECK + WALK (after the span VERDICT — the PL's, or the fresh gate-lead's arc audit in a solo arc; phase scope at each phase close, arc scope at close; intent verified AGAINST the audit, never a re-audit of code)
1. Per requirement row: (a) the artifact you open is the one that SHIPS (wiring trace / lineage); (b) it
   matches the FROZEN text + its rulings (verbatim); (c) the EVIDENCE-or-INTENT cell is satisfied in the
   artifact; (d) "what could this BREAK, what feels ODD" — against SPEC §PHASE<N> D (locked decisions, invariants,
   client knobs) and §F (the repos' governing rules), and against every OTHER row's mechanism.
2. `/team-kit:audit` Posture: findings consumed by re-reading the ARTIFACT they name, never the ledger row; a prior
   audit is a claim. Two-pass: re-verify each finding's evidence chain; write NOT CHECKED.
3. Every finding → PL as a FINDING (a fix-task may reopen the audit) — never fixed by you (a solo seat: a
   fix-task through the gate-lead, `/team-kit:solo-arc` §9a step 2).
4. THE WALK, row by row, against the frozen text and rulings — run by you by default; the client MAY join or
   intervene at any row; the walk-kit: cited evidence opened at source; a `SPEC §WALKS` block naming every id
   discharges the `§LEDGER` accepted column with an in-table pointer. Requires every row's built + verdict
   cells filled · every gate's findings CLOSED (its `GATE_g` HEAD; the plan's §PHASE FINDINGS) · every
   `CODEPLAN_g` task ticked · the audit's REACH declared and its triage walked (every id in exactly one
   class; the sum falls out) · the lifecycle matrices present for every task type the arc touched. An empty
   ledger cell is a finding about the RECORD until the code is opened. Never extends to merge/push/deploy.
5. Arc close only: the 4-PART DOCS CHECK (DISCHARGED — every gate's `docs-impact:` across ALL phases traced
   to its destination file · FAITHFUL — purpose rows are yours · COMPLETE — your own ruling list swept; every
   touched repo's rules file carries NO status / ACTIVE-ARC / merged / previous-baseline line · STANDING DOCS — every
   `records/specs/` document the arc FALSIFIED corrected, dated after the behaviour change, owner named)
   before the merge ask.

## Enforcement honesty
Judgment-tier; the walk block naming every id and the NOT CHECKED line are the self-enforcement; the client
may intervene at any row.
