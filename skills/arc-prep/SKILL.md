---
name: arc-prep
description: Produce an arc's PREP PACK between arcs, before any spec exists — frame the problem area against the project goal and the cycle, trace what exists, establish what each mechanism is FOR, name the seams a change must touch, type the arc BUILD-vs-DESIGN, split the questions into client-judgement vs code-fact. Invoke it yourself when the client asks for an arc prep / prep pack (the client may also type `/team-kit:arc-prep <arc>`); prep never decides requirements. read-only over code; writes only the arc's records folder. Optional — when no pack exists the MANAGER runs the same establishment itself (`/team-kit:manager` §4.2).
argument-hint: "[arc-name]"
arguments: arc
---

# /team-kit:arc-prep — the PREP PACK for arc "$arc"
**AGENT NAMES (the Agent tool):** this plugin's agents are raised by their FULL names — `team-kit:gate-lead` · `team-kit:engineer` · `team-kit:locator` · `team-kit:implementer` · `team-kit:reviewer`; the short names in this text mean those.

**What this is FOR.** The client states a PROBLEM AREA, not a scope. Prep turns it into ESTABLISHED
facts so (a) the client is handed facts instead of being asked for them, (b) the manager freezes the
spec against what exists rather than against a picture, (c) the PL and the gate seats plan against
reachable facts they did not have to excavate. **Prep ESTABLISHES. The MANAGER decides every
requirement** from what prep established plus the client discussion (`/team-kit:manager` §4–§5).
**A pack is EVIDENCE, never a spec** (client-ruled): its rows are POINTERS with a
`<repo>@<sha>` stamp that the manager OPENS and re-verifies at source — a head start on WHERE to look,
never on WHAT is true; the manager's premise audit (`/team-kit:audit-intent` A) treats prep-sourced premises
exactly as its own; a stale stamp ⇒ re-establish. **Optional:** absent a pack, the manager runs this
same procedure inline before freezing (`/team-kit:manager` §4.2; a solo seat: its INTAKE, `/team-kit:solo-arc` §4 step 2) — the
outputs then land directly in the SPEC and `ESTABLISHED.md`, with no separate pack unless the client asks.
**"The manager" below = the INTENT seat: the manager of a four-seat arc, or the solo; "the PL" = the phase
engine: the PL, or the same solo.**

**Why §4 exists.** An establishment that records STATE and never PURPOSE gate-leads a seat to judge each mechanism against the state it has just measured, instead of against what the mechanism is for across configurations and across time. **§4 is the correction.**

## When it runs — BETWEEN ARCS, ONLY
No team is live; the terminals are idle. Not at phase starts, not after a compaction, not mid-arc (a
mid-arc need is the manager's INTAKE or the PL's survey). The client invokes it in a fresh session or
in the manager-to-be's / solo-to-be's; the session runs under the normal session-file discipline (`/team-kit:save-session` ·
`/team-kit:checkpoint`); it is a records-only session.

## The law (CLOSED)
- Prep never designs, plans, builds, or writes a code repo — including `.dev/` (it DRAFTS the delta;
  the docs gate lands it — `/team-kit:phase-lead` §8 step 4 · `/team-kit:solo-arc` §9a step 4). Every agent brief: *"no build, no deletion, no
  wiring; report and hold"*.
- **Existing-mechanism check first, always** — assume it exists and find it: the repo's `.dev/`, the
  project's existing-mechanisms catalogue (if it keeps one under `records/specs/`), `.claude/skills/` for
  procedures.
- **A mechanism with no PURPOSE line may not be called dead, unnecessary, a leak, a gap or a defect** —
  without a purpose statement you hold an ESTABLISHMENT order, not a finding.
- Convergent, not front-loaded: wide and shallow first, narrow across the discussion; re-invoke when
  the discussion surfaces an uncovered mechanism — a candidate that drops out cost one cheap read.
- Three companion disciplines: a number measured in ONE window is not a law (check the design's own
  bounds) · growth is not a fault and stasis is not health — ask WHICH POPULATION · read the primary
  artifact before recommending against it.
- **Every code fact is written TWICE, once each in its home:** in the pack (narrative, with its test)
  AND as an `E-n` row in `records/audits/$arc/ESTABLISHED.md` (the law: `.claude/rules/established-facts.md` +
  the template's HOW TO USE; the pack cites the row; the LIVE zone is the supervisor's to rebuild).
- **Slug:** the client names the arc; `records/audits/$arc/` is created by prep and the manager ADOPTS
  the slug at bootstrap (`/team-kit:manager` §3.1 · `/team-kit:solo-arc` §3 step 2) unless the client renames it.

## Never
- put a code fact in the pack without `file:line` and without having READ the line (a grep LOCATES;
  only reading CONCLUDES);
- carry an agent's finding unverified — spot-verify every pointer; an agent's output never discharges a duty;
- ask the client anything a repo read can answer (§8 is the guard);
- record an OBSERVED VALUE as a structural fact — anchor to the structure that would break;
- propose a mechanism, a plan, a task split, or a fix — the PL's overview and the gate-lead's contract do
  that, after the spec; if you are writing "then we should…", stop;
- write a requirement row — the manager's, after the discussion.

## Read order (stop early when answered)
1. `records/audits/$arc/ESTABLISHED.md` if the folder exists, and prior arcs' `ESTABLISHED.md` for the
   same repos — head starts, re-verified at the current tree.
2. `<repo>/.dev/` — `ARCHITECTURE.md` · `INVARIANTS.md` · `SEAMS.md` for every repo in the area; note
   each `current as of <commit>` stamp: the pack's job is the DELTA from it, not a re-derivation. No
   `.dev/` ⇒ this prep is the excavation that seeds it (step 8).
3. The project's production-wiring trace, if it keeps one — what RUNS (the tree lies).
4. `records/planning/DEPLOY_STATE.md` — what is deployed, per repo, with dates.
5. The registry banner / `ListAgents` — which sessions claim these repos.
6. `records/TODO.md` — every section touching the area.
7. The canon: the project's domain canon (relevant §) · its GOTCHAS, PITFALLS and REJECTED lists + any
   "dangerous re-proposals" list in the root CLAUDE.md.
8. Prior arcs' records: `records/audits/<arc>/GATE_g*` · `AUDIT_p*_phase` · `AUDIT_arc_whole` HEADs
   for findings on THIS code; prior session
   files' §7 for rulings already given.
9. The code, last — by SYMBOL + quoted text, never remembered line numbers.

## The pack — `records/audits/$arc/prep/PREP_<date>_<topic>.md`, appended as you go, never batched
Header: `assembled against <repo>@<sha> on <date>` per repo · sections complete · candidates open ·
agents dispatched (WRITE_TO paths). Eleven sections, each with the test it must pass:
- **§0 FRAME — four lines, written FIRST:** GOAL CHAIN (project goal → what this arc serves → why now;
  state the project's one goal, what is instrumentation toward it, and what the lasting asset is) · CYCLE POSITION (what must be true before the next
  cycle of the project's work starts — the retrofit test: what can be added later cheaply, what only at a cost,
  what not at all) · DOMAIN CONSEQUENCE (what measurement improves and how you would SEE it — or the stated
  absence) · FALSIFIER (what would make this arc wrong). *Test: each line a FACT or a stated absence.*
- **§0b BUG / INCIDENT arcs, additionally:** SYMPTOM with its artifact · what REPRODUCES it, or "not
  reproduced" · FACT vs INFERENCE, every line labelled · the execution path READ END TO END, `file:line`
  in order. *Test: no cause named before the path is read; >2 failed framings ⇒ stop, ask.*
- **§1 PRIOR RULINGS SWEEP** — every client decision on this topic, verbatim, with source. *Test: a
  ruling already given is never re-asked; delete any §8 question this section answers.*
- **§2 CANON POSITION** — what the canon RULES and, separately, what it LEAVES OPEN, quoted.
- **§3 WIRED TODAY** — what exists on the PRODUCTION path, `file:line`, and what does NOT (a grep of
  both repos returning nothing is a finding). *Test: every line opened; each an `E-n` row.*
- **§4 PURPOSE — the section whose absence costs the most.** Per mechanism: what it is FOR · under
  which configuration it BINDS · population (the permanent data / the active working set / bookkeeping
  residue) · owner · what pins it · the ORACLE (what can say NO locally before the slow path runs; the
  production line that proves it worked). *Test: "it never fires today" is not a purpose — what does
  it protect against, under which configuration would it fire.* These rows become the SPEC's
  MECHANISMS-IN-SCOPE class verbatim in shape (`templates/SPEC.md`).
- **§5 SEAMS TO TOUCH** — producer `file:line` · consumer `file:line` · what crosses · the pinning test
  or `NONE`. *Test: both sides named; the `NONE` rows go to the manager as a decision, not prose.*
- **§6 ESTABLISHED FACTS — six rows, each a fact or "not established":** COST AT PRODUCTION SHAPE
  (measure the artifact that SHIPS, not a script written to gather evidence) ·
  ARRIVAL / INPUT REGIME (batch vs trickle) ·
  ENVIRONMENT / VERSIONS (the SERVER's, for anything deploy-adjacent) · DEPLOY STATE (with date) ·
  PRIOR FINDINGS ON THIS CODE (from the audit HEADs) · PARALLEL WORK (who claims these repos).
- **§7 BUILD-vs-DESIGN VERDICT** — BUILD with the precedent it copies and the seams, or
  DESIGN-THEN-BUILD with what is missing (formula · target · weight · selection rule · acceptance).
- **§8 QUESTION SPLIT** — CLIENT-JUDGEMENT (scope · priority · sequencing · weights · risk · what is
  worth a cycle) vs CODE-FACT deferred to the PL's survey / the gate-lead's contract (one-verifier: which
  group, which JSON, placement, reachability). The client list goes as ONE numbered decision sheet in
  chat, each item self-contained with options + a recommendation — never a drip. *Test: nothing in the
  client list a repo read could answer.*
- **§9 TRAPS** — documents whose DATA is citable but whose CONCLUSIONS are superseded; superseded-era
  measurements; data known to be bad. *Test: each trap says what to cite and what to ignore.*
- **§10 NOT CHECKED** — non-empty, always.

## How to run it
1. ORIENT (cheap, yourself): from the problem area name the CANDIDATE mechanisms — a list.
2. DISPATCH (`/team-kit:dispatch-agents`; Haiku locators, LOCATE-and-QUOTE, RETURN ≤ 30 lines, ESTABLISH-ONLY): one
   narrow brief per candidate area, WRITE_TO `records/audits/$arc/agents/prep-<purpose>.md`,
   STOP, no-spawn, from the project root; the conclusions are yours. A locator has no
   Write tool: YOU save each return, verbatim, to its WRITE_TO path before acting on it (`/team-kit:dispatch-agents` §6).
3. VERIFY: read each saved return IN FULL; spot-verify pointers; only then the `E-n` rows.
4. Deep code facts you cannot establish read-only at this depth ⇒ "not established — PL/gate-lead at
   survey" in §6 and the CODE-FACT list of §8; never a guess.
5. VERIFY NUMERICALLY where a claim is mathematical: a toy script PLUS a positive control
   (`/team-kit:check-claim` governs); the script lands in `records/audits/$arc/agents/`.
6. CONVERGE: bring the pack to the client as a normal conversation (`/team-kit:manager` §4.1 · `/team-kit:solo-arc` §4 step 1 — no
   options-form); the discussion narrows scope; re-run 1–5 for anything new.
7. HAND OFF to the intent seat (the manager, or the solo; or become it): the pack + its `E-n` rows + the §8
   client sheet. Say the SCALE GATE out loud with the pack: the three four-seat predicates (≥ 3 phases ·
   more than one repo's design · domain decisions needing a cold intent reader) or SOLO.
   The manager's INTAKE re-opens every pointer, its premise audit re-verifies every prep-sourced
   premise, and the SPEC is written in the discussion — §0's frame → SPEC §0/§1; §4's rows →
   CONTEXT & INTENT MECHANISMS-IN-SCOPE; §5/§6/§7/§9 → `§PHASE<N>` C (seams · NOT CHECKED) and B
   (pointers to the pack and the agent files, never re-typed). No charter, no separate evidence file:
   the SPEC's CONTEXT & INTENT and `§PHASE<N>` B ARE the why-and-what every seat reads (Tier A).
8. DEPOSIT — the ratchet: everything newly established in §3/§4/§5 is drafted as a `.dev/` DELTA
   inside the pack (`ARCHITECTURE` / `INVARIANTS` / `SEAMS` rows in final form, per
   `.claude/rules/dev-docs.md`); the PL lands it at the phase's docs gate; the manager verifies it at
   §7d (solo: `/team-kit:solo-arc` §9a step 4, then the 4-part docs check §9b step 5). Next arc's prep over the same ground is a LOOKUP.

## DONE — prep is finished when all hold (anything unmet is stated in §10, never skipped silently)
§0's four lines written · every §4 row has a purpose AND a binding configuration · every §5 seam names
both sides and its pin or `NONE` · §6 has six rows · §7 names a precedent or a gap · §8's client list
holds nothing a repo read could answer and is one sheet · §10 non-empty · every code fact has its `E-n`
row · the `.dev/` delta exists in the pack · the pack's header stamps are current at hand-off.

## Re-entry
Prep spans sessions: the pack's header (stamps · sections complete · candidates open · agents + WRITE_TO)
is the resume contract; a resuming session reads the pack, re-derives the HEADs, continues — never
restarts. Standard `/team-kit:checkpoint` for the session itself.

## Enforcement honesty
Nothing here is hook-enforced beyond `dispatch_guard` on the briefs (WRITE_TO · STOP · no-spawn · cwd)
and `rules/established-facts.md` on the ledger writes. The read order, the eleven sections, the purpose rule,
the DONE test and the deposit are discipline carried by this file — a pack missing a section is visibly
incomplete, which is the self-enforcement.
