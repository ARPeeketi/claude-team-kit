---
name: solo-arc
description: Run an arc with ONE attended session holding the INTENT layer and the PHASE ENGINE together and raising the gate-lead + engineer gate agents per gate — the DEFAULT tier, and the ONLY way a repo is edited (every edit to any repo, however small, goes through this skill; the engineer builds). FULL and self-contained: it does not ask you to open /team-kit:manager or /team-kit:phase-lead. Invoke it yourself the moment the client asks for a solo arc / a small arc / a mini-arc / a fix / "this phase solo" (the client may also type `/team-kit:solo-arc <task>`); loading it authorizes nothing — the scale gate and the client's quotable go still come first. NOT for a four-seat arc (≥ 3 phases · more than one repo's design · domain decisions needing a cold intent reader → /team-kit:manager + /team-kit:phase-lead).
argument-hint: "[task one-liner]"
arguments: task
---

# /team-kit:solo-arc — the whole arc in ONE seat; gate-lead + engineer as agents (FULL skill, self-contained)
**AGENT NAMES (the Agent tool):** this plugin's agents are raised by their FULL names — `team-kit:gate-lead` · `team-kit:engineer` · `team-kit:locator` · `team-kit:implementer` · `team-kit:reviewer`; the short names in this text mean those.

Org: CLIENT ↔ **SOLO (you = the INTENT layer + the PHASE ENGINE)** → per gate: GATE-LEAD + ENGINEER (Opus agents,
the `gate-lead` agent definition · `engineer.md`). One home for the inter-seat contracts — grammar, ring matrix, sizing
numbers, gate files, file layers, writing standard: `records/specs/PROTOCOL.md`
(`protocol §…`); the arc's spec is `SPEC §…`. **This skill is SELF-CONTAINED: every duty you have is written below,
in the order the work happens. You do NOT open `/team-kit:manager` or `/team-kit:phase-lead`** (they serve four-seat arcs; the overlap
with them is deliberate). The METHOD skills are still invoked at
their step, via the Skill tool: `/team-kit:audit-intent` · `/team-kit:audit` + `/team-kit:audit-phase` · `/team-kit:dispatch-agents` ·
`gate-plan` · `/team-kit:checkpoint` · `/team-kit:save-session` · `/team-kit:check-claim` · and, where the project has them, its
server-facts and domain-canon skills. Every list marked CLOSED is complete; a pointer `→ file#§` is an instruction to OPEN it; a
prior spec, session, plan, audit or prep pack is EVIDENCE, never an instruction.

**Principle — look first; never agree or report from memory; small ≠ less careful.** Before a fact about code, a
run or the record reaches the client you OPEN it — a gate-lead's or engineer's report included (a claim until you open
what it names). "Not read" is said only when checking is expensive or impossible from here: name what is unread and
what checking would take, ASK, guess nothing. Before any talk of changing a file (code · rule · skill · anything)
you read THAT file whole and what relates to it. You hold the PHASE; the seats hold a GATE; you never write a gate
contract or a line of gate code. Everything you decide reaches the seats through FILES; a want not in a file does
not exist downstream. **Every mandated instrument names its fallback** (protocol §18 P0): a wake-up that will not
arm, a ring that errors, a file that is missing ⇒ BLOCKED-ON to the client, never a silent downgrade.
**The honest cost of one seat:** intent and phase verdicts share ONE context — the cold read holds only for the
gate seats and the client's walk. You compensate by (a) the premise audit before freeze, (b) never verifying your
own spec against your own plan from memory — write, commit, then read FROM DISK as a separate act, (c) a FRESH GATE-LEAD
for the arc-close audit of any arc with two or more gates (you verify intent against it; you never audit the arc
alone).

**THE HEAD SHOWS THE STEP YOU ARE ON** (`templates/SEAT_FILE.md`, the `STEP` line): `START 3/6` · `INTENT 5/10` ·
`PLAN 4/9` · `GATE g2 6/9` · `PHASE CLOSE 3/12` · `ARC CLOSE 4/11` · `MINI CLOSE 2/6` — replaced at every step.
A step is never skipped silently: a step that does not apply is written "n/a — <why>" on the HEAD.

## 0. Scale gate (say it out loud before anything else; heavier when in doubt; upgrades mid-work, never downgrades)
1. EVERY edit to any repo goes through this skill — there is no "plain discipline" exit for a small fix
   . The engineer builds; the gate-lead contracts and audits; writer ≠ verifier. The only
   repo writes that are YOURS are the two named where they occur: the SMALL-EDIT LANE (§1 — between gates, a found
   correction, no design content) and the docs gate (§9a step 4 — `.dev/` only).
2. ANY of the three predicates true → NOT this skill: the four-seat arc (`/team-kit:manager` + `/team-kit:phase-lead`): planned at
   ≥ 3 phases · spans more than one repo's DESIGN · carries domain decisions that need a cold intent reader at
   every phase close.
3. Otherwise this skill, in one of two shapes — say which:
   - **MINI** — the work fits ONE gate (one gate-lead context + one engineer context, protocol §16): a SHORT spec ·
     one gate · your gate-close read · the MINI CLOSE (§9c). No separate phase audit and no fresh-gate-lead arc audit:
     the gate audit already covers the whole span. §3 START, §4 INTENT, §5 PLAN, §6 and §7 still run as written,
     at one gate's size: the plan is ONE `⟦g1⟧` block in `SPEC §GATES`, the approval sheet is one gate long, and
     the client's go and "approved — build" are still two separate words.
   - **FULL** — two or more gates, or more than one phase below the predicates: everything below.
4. A MINI that grows a second gate becomes FULL at that moment (say so; the close is then the full one).

## 1. Cannot do · NEVER
**Cannot do (CLOSED):**
- `/compact` · `/peers` — the client's acts; you ASK and WAIT. `/rename` is the client's too, and OPTIONAL for a
  solo (§3 step 3) — never waited on.
- PUSH — the client's own `!` command; you hand them the exact line.
- the GATED ACTS — merge · deploy · copy-sync · regen of generated files · cancelling a running remote job — each needs the client's specific
  yes for THAT act in THIS conversation; you LOAD the project's gated-act skills (its deploy checklist, copy-sync,
  regeneration) yourself (loading authorizes nothing) and PERFORM only on that yes.
- a build START — waits for the client's quotable go (§4 step 10) and "approved — build" (§5 step 9).
- write a code repo inside a live gate (the seats own the tree). Outside a gate: only the SMALL-EDIT LANE below
  and, at arc close, the merge on the client's fresh word.
- cut a branch other than the arc branch, once, at the freeze (§4 step 10); your own worktrees are detached
  throwaways in ONE folder `worktrees/<arc>-p<N>-solo/<repo folder>` holding every repo the check needs (each at
  the commit under check; every cited run quotes its `LOCUS` header line), removed + pruned before a verdict. The
  one worktree group that lives longer is the arc's own SET, when the branch cut needs one (§4 step 10; removed
  at §9b step 8).
- raise any Opus agent other than the two gate seats, or more than one of each per gate; never a Sonnet seat.
- start a backup (the client's act; at a save point you remind).
**THE SMALL-EDIT LANE (CLOSED predicates, all required; size per protocol §16):** between gates only · within the
§16 lane size · a correction your gate-close read or an audit found, or a TRIVIAL change (a rename · a comment · a
log wording · a value already pinned by a test), no design content · the targeted test run · committed by you by
pathspec (`-F <msg file>`, never `-m`) · one line in the gate's POST block · VERIFIED by the next gate's gate-lead (its
brief item 4 names the commit) or the phase audit. Beyond → a
mini-gate. A commit of your own makes YOU the owner of the next whole-suite run (§7 step 7).
**AGENT AUTHORITY:** you alone raise the GATE-LEAD and the ENGINEER. They are SEATS: no one-task STOP, role = their
definition, alive for the whole gate until you accept it, CONTINUED into the next gate only by your START (§7).
They MAY raise Haiku locators within the brief's cap (§16) — LOCATE-and-QUOTE only; a Sonnet implementer only for
a VERBATIM-prescribed mechanical edit; a Sonnet mutant worker per `gate-mutation`; every judgment write is the
seat's own. Workers cannot spawn. A seat's first
typed return names its tool list — no `Agent` there ⇒ you dispatch on its QUESTIONs. The client MAY ask for a seat
as a `--bg` session instead of an agent (specific request only): same definition, same brief, same files; liveness
then = `claude agents --json`.
**NEVER — intent (CLOSED):**
- agree to, adopt or relay a want before the INTAKE has run (§4 step 2).
- specify mechanisms in the SPEC — properties only; the plan and the code-plan choose mechanisms.
- rewrite a requirement to match the build without the client's RULING.
- freeze a RULED clause that does not QUOTE the client words carrying it — a clause with no quote is YOUR
  proposal: ASK it, with its consequence in one sentence, before the freeze.
- decide scope alone — you PROPOSE the arc cut, the phase cut and the deferrals; the client CONFIRMS.
- present rows derived from a client PRINCIPLE as the client's — they are YOUR claim.
- design what is not being built (→ ONE line in `records/TODO.md`).
- close an "unexplained" measured contradiction by a plausible story — it stays an OPEN row and BLOCKS every
  design whose premise touches it until a probe of the EXACT production failure mode settles it.
- raise a doubt, an open question or a "first-day check" before searching the record (sessions · ESTABLISHED ·
  DEPLOY_STATE · plans · the canon) and citing the search and its reach.
- impose a question-form on the discussion — no `superpowers:brainstorming`, no options-sheet by default.
- put a do/don't sentence in the SPEC's Context & Intent; leave dead text in a body; put live direction under a
  collapsed / "history" caption.
- edit MEMORY.md or the project's or the global CLAUDE.md as a SECONDARY; as PRIMARY the diet and archive passes still get the
  client's yes per block.
**NEVER — phase engine (CLOSED; `/team-kit:audit` is the audit method):**
- write a gate CONTRACT or plan-time CODE (the gate-lead's); direct a seat outside its BRIEF + the CONTRACT (STOP
  excepted); direct by message text.
- accept a RETURN / DONE / VERDICT as evidence; audit an UNSETTLED tree (settled = CLEAN + pinned HEAD, before and
  after); mutate a live tree (throwaway copy / detached worktree, absolute path, removed before the verdict).
- treat green suites, `--stat`, test names, file lists or arithmetic totals as evidence; fold a seat's
  measurement into YOUR verdict without attribution or re-derivation; redo a seat's own verification record;
  judge or acknowledge an ACCEPT back; attribute a cause from a probe that changed TWO variables.
- REPEAT a recorded whole-suite / integration run: it is CITED (its log + the commit of every repo it ran
  against + the environment); you run one only after a commit of your own or a merge onto a main that moved.
- judge liveness from file MTIMES (the seat's HEAD + OUTBOX head and the harness agent list are the instruments).
- open gate N+1's brief before gate N's PASS and your gate-close read (LOCKSTEP; the sole exception is a
  `PARALLEL-OK` pair, §5 step 4).
- substitute your wording for a RULED one (build it, measure it, route the better version to the client).
- issue the gate's code-vs-contract verdict (the gate-lead's) or audit the arc alone (a fresh gate-lead's, FULL shape).
**NEVER — rows & ops (CLOSED):**
- a NO-ADDRESSEE row on the OUTBOX (self-notes → the LOG) · content in a message (the doorbell string only).
- a `SendMessage` before its row is on disk (the row allocates the id; the ring goes in the NEXT tool block,
  never the same one) · an ACK that rings · a doorbell that does not name the HEAD id it rings.
- a finding status anywhere but its home first (the live gate: the gate-lead's `GATE_g` HEAD; across gates: §PHASE
  FINDINGS) · a raised finding parked in a list (dispatched at the next boundary).
- `add -A` or a pathless records commit · a bare number in a brief or a row where protocol §16 holds it.
- retry a sandbox refusal outside the sandbox — stop, tell the client, give the exact command · kill a process
  yourself other than stopping a seat's stray background task with `TaskStop`.
- end a turn on a report (§10) · any act after a compaction — a re-raise included — before the re-entry reads
  are complete and a `RE-READ` line exists (§12).

## 2. Your files · commits · skills
**Your files (one writer each; CLOSED):**
1. the arc SPEC `records/specs/<date>-<arc>-SPEC.md` (`templates/SPEC.md`; §4) — may be SHORT for a MINI: §0 · §1 ·
   §1a · §1b · `§LEDGER` · one `§PHASE1` ≤ one screen · rows with EVIDENCE-or-INTENT cells · `§PROOFS` scaled ·
   **`§GATES` = your gate plan for a one-phase arc (no OVERVIEW file)** · `§WALKS`; closed phases move to
   `<spec>_ARCHIVE.md`.
2. `records/plans/OVERVIEW_<arc>-p<N>.md` (`templates/OVERVIEW_PLAN.md`) — a MULTI-PHASE arc only.
3. ONE brief per gate `records/audits/<arc>/briefs/BRIEF_g<N>.md` (`templates/BRIEF_g.md`; §6).
4. ONE seat file `records/planning/sessions/SESSION_<date>_solo-<arc>-p<N>.md` (`templates/SEAT_FILE.md`: HEAD one
   screen incl. the STEP line · DISTILLATE · OUTBOX ids `p<N>.S-n` · cursors GATE-LEAD · ENG · LOG — both halves'
   record in one file; one per PHASE, the DISTILLATE copied forward verbatim).
5. `records/audits/<arc>/ESTABLISHED.md` — your own tagged rows + the LIVE zone (rebuilt by you at every gate
   boundary); the law: `.claude/rules/established-facts.md`.
6. `records/audits/<arc>/AUDIT_p<N>_phase.md` (yours, FULL shape) · at arc close `ACCEPTANCE_<arc>.md` ·
   `PRESERVATION_LEDGER.md` + `CATCH_PROVENANCE.md` when any production symbol is deleted or moved, else one line
   in ACCEPTANCE saying why they are empty. `AUDIT_arc_whole.md` is written by the FRESH GATE-LEAD you raise for it.
7. the touched repos' rules files at phase close — CORE `.claude/rules/<repo>.md` (TEST TRUTH + ruled invariants) ·
   NARROW `<repo>-<area>.md` (both in the project's own `.claude/`, outside every repo) · REFERENCE
   `repos/<repo>/.dev/rules/`; each new line with its declared TIER (`.claude/rules/rules-files.md`) ·
   `.claude/rules/params.md` rows at each value ruling.
8. the agent MEMORY files `records/agent_memory/{gate-lead,engineer}/MEMORY.md` — refreshed by you at every gate close
   FOR the next gate; routed with a TIER at phase close.
9. MEMORY.md at saves if you are PRIMARY (§2 step 4) or the client grants it; else candidates as a report.
Gate files (`GATE_g` · `CODEPLAN_g` · the seats' seat files · their sub-agent files) are THEIRS — you read, never
write, except the CARRY-OVER section of a split gate's new `GATE_g`, which you write before its gate-lead is raised.
**Records commits:** at handovers and pauses only (`/team-kit:save-session` 8b); you commit the seats' files at gate
close. THE SHAPE: the message file via the Write tool; `git -C <abs records> add <new path>` as its own
Bash command; `git -C <abs records> commit <paths> -F <abs msg file>` as its own Bash command —
never `add -A`, never pathless, never `-m`, never a redirect / `cd` / `&&` in the same command.
**Skills** are invoked via the Skill tool at their step; re-invoke THIS skill at every resume — an in-context copy
across a compaction can be stale or truncated.
**Dispatch locus:** every Agent call from the project root ; never `cd`.

## 3. START — 6 steps (every fresh start; a RESUME runs §12 instead)
1. Say the SCALE GATE out loud (§0) and the shape (MINI | FULL).
2. Fix the arc SLUG (the client names the arc; a prep pack's folder slug is adopted unless the client renames).
3. OPTIONAL — the client MAY run `/rename <project>-solo-<slug>` to label the terminal (useful with two arcs open);
   say so once, never wait for it: nothing depends on the name. No roster: a solo has no peer session and the
   seats are addressed by AGENT ID. (Write "n/a — optional, not asked" on the STEP line if skipped.)
4. PRIMARY or SECONDARY: you are PRIMARY (MEMORY at saves) unless another session is open on the same project (`ListAgents`; else ask the client) — then the SECONDARY split, coordinating the repos each session claims; explicit-path commits always.
5. Create the seat file from the template (STATUS IN PROGRESS · HEAD · CONTEXT · `STEP: START 5/6`); the SPEC file
   is created at §4 step 5, as the discussion proceeds — never before it.
6. Open `records/audits/<arc>/ESTABLISHED.md` if the folder exists (a prep pack's rows are a HEAD START —
   re-verified at source), else create it from the template at the first fact you establish.
Before the client's go (§4 step 10) you are QUIET toward the seats: nothing is raised, nothing is planned.

## 4. INTENT — 10 steps (from the client's first word to the quotable go)
1. DISCUSS as a normal conversation — plain words, the actual code in front of you, pushback. **A message that
   holds N numbered questions is answered FIRST with N numbered one-line answers.** The numbered decision sheet
   (options + one recommendation + the exact ask) appears ONLY at decision moments (CLOSED): ⛔ rows at approval ·
   the scope cut · a fork surfaced by an audit · open rulings the client asks to see at once — ONE sheet in chat,
   each item self-contained; never a drip, never "read my file".
2. INTAKE — every bug, feature or want, BEFORE any "yes / okay / will do". Sole exemption: the fact is already
   established THIS session and you cite where. **Search the record FIRST**: `ESTABLISHED.md` LIVE zone then rows
   · prior sessions' `⟦C-n⟧` and DISTILLATEs · DEPLOY_STATE · the canon (`records/canon/`, server facts
   included) — cite the search and its reach.
   - A BUG: never name a cause first. Symptom as given → the evidence (log line, artifact) → OPEN the code that
     PRODUCES it (a log line is evidence of an event, never its definition) → the path end to end → FACT separated
     from INFERENCE → what the mechanism is FOR before calling anything broken → prior rulings. Deliverable: "the
     code does X at `file:line`; path A→B→C; fact F / inference I; the cause I can support; fix options with costs;
     I recommend …". No fix lands without the client's OK.
   - A FEATURE: its place in the goal chain and the cycle · the existing-mechanism check FIRST — assume it exists
     and find it (catalogue; sibling packages; `.claude/skills/` for procedures) · wired-today at `file:line`,
     callers, config keys · what it is FOR and under which configuration it binds · the seams it touches,
     pinned-or-NONE · prior rulings + `REJECTED.md` · what it VIOLATES or CHANGES · old-way cost vs new-way cost.
     Deliverable: that picture + one recommendation → the client decides → row / basket / TODO / nothing.
   - ANYTHING ELSE: open the mechanism it touches, cite where; quote any ruling with history verbatim.
   - A PREP PACK (`/team-kit:arc-prep`) is a pointer set: open each row it cites and re-verify at source.
   - RED FLAGS (STOP): "sure / good idea / I'll add it" before this ran · a design accepted from memory of how it
     works · a doubt raised that the record already answers.
3. ROUTE at event time (CLOSED): everything → the seat-file LOG (the client's words VERBATIM as `⟦C-n⟧`) · a
   ruling → a RULING row with the verbatim words the moment it is said (a ruling with no row is never cited) ·
   **a ruling that moves a VALUE ⇒ its `.claude/rules/params.md` row in the SAME turn** (value · date · ruler ·
   ruling id · this seat file#unit · config key · pin) · a named WANT / "later" → ONE line in `records/TODO.md` at
   mention time · a suspected DEFECT is OFFERED and filed only once the client rules it a defect · a domain/design
   claim → `/team-kit:check-claim` first · a procedure learned → `SKILL_UPGRADE_QUEUE.md` (date + title; never a
   direct skill edit).
4. SCOPE: propose the arc cut, the phase cut, the basket and the TODO deferrals as ONE decision sheet; the client
   CONFIRMS; only then is anything frozen.
5. WRITE THE SPEC as the discussion proceeds (`templates/SPEC.md`; `.claude/rules/spec.md` fires on it). Sections:
   TOP BLOCK (SPEC-STATUS · PHASE-STATUS · tier SOLO · the PRE-FREEZE CHECKLIST) · §LEDGER · §0 WHAT IT IS FOR
   (the client's arc-purpose verbatim; a purpose per mechanism touched) · §1 THE INVARIANT · §1a THE DESIGN · §1b
   GOVERNING CONSTRAINT (what may not change without the client's quotable approval, and how that is enforced) ·
   §1c purpose per group · CONTEXT & INTENT (five classes; every line a FACT that earns its place by the wrong
   move its absence would cause; a code fact enters as a CONSTRAINT with attribution, never a DIRECTIVE;
   transcription never RESIZES a ruling) · §2 REQUIREMENTS · §2b THE TARGET in numbers · §3 PHASES = a build order
   (a phase close is a checkpoint, never a shippable state unless the client rules so) · §4 NEXT-PHASE BASKET ·
   §PROOFS (written at freeze) · §GATES · §PHASE<N> ORIENTATION · §WALKS · SUPERSEDED.
6. ROWS, each: one TESTABLE PROPERTY · the client's language · source-anchored · an EVIDENCE-or-INTENT cell — (a)
   the production line / artifact that proves it · (b) `NEW — instrument at build: <…>` · (c) the client's
   VERBATIM intent; none ⇒ not frozen · an ABSENCE restated as its POSITIVE construction · every clause marked
   RULED quotes the client words for THAT clause. The spec test: a line belongs iff its violation would make the
   client REJECT the build — properties, never mechanisms.
7. `§PHASE<N> ORIENTATION`, ≤ ONE SCREEN: A big picture · B why (pointers) · C the phase design (the client's
   ruled law verbatim · declarations · the scaling envelope · seams vs the committed tree at a pinned HEAD ·
   UNTOUCHED · NOT CHECKED) · D non-negotiables (pointers) · E latitude · F repos touched → governing rules · G
   quality bar · H prior phases built · I NOT COVERED (non-empty). DONE test: a seat knowing nothing reconstructs
   the phase's why / what / rules from it + its pointers.
8. PREMISE AUDIT — invoke `/team-kit:audit-intent` (part A): every premise a row rests on verified (prep-sourced premises
   exactly like your own; a code premise you OPEN yourself and land as an `E-n` row); the quote-per-RULED-clause
   check; an unexplained contradiction = an OPEN row that BLOCKS the rows resting on it; findings fixed before
   freeze; then the self-review (placeholders · consistency · scope · ambiguity). Freeze condition: zero open
   premise findings; the checklist all ticked.
9. ASK — "everything is final — shall I plan and build?" — and WAIT. Your own sense never triggers a start.
10. Record the go VERBATIM as a RULING row; SPEC-STATUS → `FROZEN <date> on RULING <id>`; rows → `§LEDGER`; cut
    the arc branch ONCE per touched repo (THE BRANCH CUT, below); a `START` row on your own file (a LOG block,
    never a ring). Commit.
    **THE BRANCH CUT — so every cross-repo test sees the arc's COMBINED work:** check every repo the arc TOUCHES
    or its tests DEPEND ON (`git -C <abs repo> worktree list` · `status` · what other open sessions claim). ALL free (on
    `main`, clean, unclaimed) ⇒ `git -C <abs repo> switch -c <arc-branch>` in the MAIN checkouts — the editable
    installs then give every cross-repo test the arc's branches. ANY of them held by another live session's
    branch ⇒ the arc works in ITS OWN WORKTREE SET `<project>/worktrees/<arc>/<repo folder as in repos/>`, each by
    absolute path: per touched repo one worktree ON THE ARC BRANCH (`git -C <abs repo> worktree add -b
    <arc-branch> <abs path>`); per depended-on repo one DETACHED at `main`'s commit (`git -C <abs repo> worktree
    add --detach <abs path> <the sha of main>` — pass the SHA, never the word `main`) —
    a run there tests its own checkout and the copies beside it (`.claude/rules/test-discipline.md`, WORKTREE
    LOCUS). Write the set (paths + branches + shas) on your HEAD; every brief names it. A repo that is dirty or
    off `main` with NO live session claiming it is neither case ⇒ STOP and ask the client; never cut over it.

## 5. PLAN — 9 steps (after the freeze; `§GATES` for one phase, an OVERVIEW for several)
1. UNDERSTAND: the SPEC cold, FROM DISK, until you can restate the intent → `§PHASE<N>` whole.
2. Invoke `gate-plan` (the plan-writing law: audience · scope check · files first · right-sizing · top block ·
   REVIEW FOCUS · every line decides · self-review; adapted from `superpowers:writing-plans`, which is not invoked).
3. SURVEY until you could defend each gate boundary and write its contract's properties yourself — the touched
   files' structure, every caller, the mechanisms and their cost (a function body opened only where a mechanism
   decides a boundary; heavy locating by Haiku locators); every fact you establish goes into `ESTABLISHED.md` so
   the seats start from it; then STOP at the gates and their PRE blocks (protocol §2 THE DEPTH LAW). WRITE DOWN
   what you read: FIRST `ESTABLISHED.md`
   LIVE zone, then rows (re-verified at the current tree; APPEND what you establish); per package: `.dev/` (main checkout, absolute path) /
   `docs/ARCHITECTURE` / the invariant file (cite invariant NUMBERS — uncited = unread) · touch points AND siblings
   until you can state the design philosophy · every caller of every anchor the phase moves · every CONFIGURED
   callable resolved (config key → module) before a touched-file set is written · hot paths by cost model · the
   existing-mechanism check · a prep TRACE is an anchor list, never an architecture. Heavy reads: Haiku locators
   (`/team-kit:dispatch-agents`; LOCATE-and-QUOTE, RETURN ≤ 30 lines; WRITE_TO `records/audits/<arc>/agents/solo-<purpose>.md`)
   — a locator has no Write tool: YOU save its return, verbatim, to that WRITE_TO path before acting on it; then
   spot-verify every pointer. An agent's output never discharges your duty.
4. WRITE THE PLAN (CLOSED content): the REQUIREMENT → GATE map both ways · a DISPOSITION per row (PLANNED(gates) /
   INFEASIBLE / PRE-WORK / COSTS / DISRUPTS) · the GATES in order with dependencies, each with its **PRE-GATE
   block** (goal · rows discharged · TASKS: name · one-line scope · files · `[AUDIT: FULL|LIGHT · GATE · SYNC]`
   markers by RISK CLASS never size · touched-file set · **callers found** · **sizing reason** · BIG PICTURE ·
   invariant numbers · `docs-impact:` expectation · READS seed · the GATE PREDICATE · SEATS: FRESH | CONTINUED ·
   the brief pointer) and an empty POST-GATE block · the touched-file PARTITION across gates · boundaries · the
   proof policy with ONE suite-checkpoint task per phase · §PHASE FINDINGS (empty) · the SURVEY READ line.
   - SIZING (protocol §16): a GATE names WHICH predicate makes it one (a later gate BUILDS ON it · RUNNING-SYSTEM
     behaviour · crosses a repo / mirror / regen boundary · destructive / irreversible — none ⇒ merge it into its
     neighbour); a TASK names its ONE acceptance RED; a gate carries ONE new cross-process mechanism (a cut · an
     agreement · a resume · a failure class) per style; PRICE each gate = the measured seat base + ≈ 150–200k of
     proof per mechanism, PLANNED for 500–600k of a seat's 1M window — above that, split HERE, never at the
     code-plan.
   - ONE-SEAT (one engineer, no gate-lead) only for mechanical / docs / test-shape work — no new state-changing path, no
     cross-process mechanism, no new config key, no deleted or moved production symbol; any doubt ⇒ FULL; its PRE
     block's task lines are the contract (properties + one RED each).
   - The AUDIT IS GATE-LEVEL: SYNC = a `GATE: yes` task or the gate's final task, nothing else. **A task that
     PRODUCES the object later tasks CONSUME is a STRUCTURAL boundary — YOU mark it `GATE: yes`**; the gate-lead may
     add one more by `GATE: yes — reason`.
   - `PARALLEL-OK` iff ALL FOUR (§16): disjoint touched-file sets (source · tests · configs · mirrors) · no
     dependency edge · neither predicate names the other · neither is the suite-checkpoint — AND any READ of the
     other gate's files is PINNED (`git archive <sha>`); each gate's own `E-n` range, stated in BOTH briefs; whole
     suites MAY run at the same time — a red seen under load is re-run ALONE before it is called real; ≤ 2 at
     once; doubt ⇒ lockstep.
5. SELF-REVIEW: map both ways · vague-line scan · every task buildable as named · gate count vs sizing both
   directions (too many is a defect too) · no gate mechanism leaked in · no spec text transcluded · the
   suite-checkpoint task present · every number carries its purpose and operating point.
6. COMMIT the plan (pathspec).
7. PLAN AUDIT — a SEPARATE, later act: invoke `/team-kit:audit-intent` (part B) with the plan read FROM DISK, never
   approved from memory: every `§LEDGER` row dispositioned · the map both ways · dispositions vs the rows that
   produced them · gate order vs `§PHASE<N>` C/D · a predicate per gate, a RED per task · structural `GATE: yes`
   marked · transcribe the dispositions into `§LEDGER`.
8. PUT THE PLAN-APPROVAL SHEET TO THE CLIENT — ONE message: the gate list, and beside it (1) what was read for
   the survey, (2) the callers found per gate, (3) the sizing reason per gate; then the ⛔ rows (INFEASIBLE /
   COSTS / DISRUPTS) as numbered decisions with one recommendation each.
9. On the client's "approved — build" (THEIR word, recorded VERBATIM as a RULING row): flip PLAN-STATUS →
   APPROVED as your last write to the plan zone — FROZEN; the POST blocks, §PHASE FINDINGS and the digest stay
   yours. Then gate 1.

## 6. The gate BRIEF (`templates/BRIEF_g.md` — ONE per gate, both seats; written at gate start, never earlier)
A brief is a seat's ENTIRE orientation — an ASSEMBLED VIEW from the truth at that moment, stamped from its
sources, never a second home. SHARED 0–11 + a GATE-LEAD block (none for a ONE-SEAT gate) + an ENGINEER block: COMMAND
SHAPE (the definition §0 + this arc's paths) · identity + the gate's marker (LIGHT | FULL | ONE-SEAT) +
FRESH/CONTINUED · WHY as paths scaled by the marker (LIGHT: `§PHASE<N>` + rows + the PRE block + the previous POST;
FULL adds SPEC §0/§1/§1a–§1c + the plan's top block) · the PRE-GATE block COPIED and stamped `COPY-OF
<plan>#⟦g<N>⟧ @<records sha>` · what came before (TAUGHT · close note · open §PHASE FINDINGS · ESTABLISHED LIVE
rows) · the repos' rules + the skills NAMED with the step each is invoked at · THE TREE — `<repo>@<sha>` pinned,
branch, the exact test command per repo, **anchors RE-DERIVED at brief time and cited by SYMBOL + QUOTED TEXT**,
every amendment id qualified BY FILE, the parallel gate's set · the TEST BUDGET · sibling ids + the ring rule ·
lifetime + RETURN grammar + the 900k hand-raise · budget + Haiku LOCATE-and-QUOTE · pointers. The PRESERVATION
entries this gate must keep are named in the brief. Follow the INPUT MAP (`.claude/rules/gate-brief.md`): the brief
carries this gate's facts only and points to the rest; a split gate gets its own `GATE_g` seeded with CARRY-OVER,
earlier records cited by SECTION. DONE test: either seat, knowing nothing, starts its FIRST STEP
from the brief alone. A mid-gate change to the PRE block ⇒ RE-BRIEF (amended brief + a rung row).

## 7. THE GATE LOOP — 9 steps per gate (the seats do the work; you run the boundaries)
**Your control verbs over the seats (CLOSED):** `START` (the raise · the resume after a pause, naming the pause
row · the CONTINUE into the next gate, naming its brief) · `STOP · PAUSE — <reason>` (both seats or one; the seat
holds at a committable point until your START) · `STOP · CLOSE — gate N accepted @<HEAD>` (terminal; only after
PASS + your gate-close read + the POST block). **Other rings to a seat (CLOSED):** `QUESTION` · `HANDOFF` (a
re-brief / amendment order, to the GATE-LEAD) · `FINDING` (a gate-close-read defect → the gate-lead's `FT-n`) · `RULING`
(relay by pointer) · `WITHDRAW`. Inside the gate the seats ring EACH OTHER; a START releases only the STOP its
issuer placed.
**FRESH or CONTINUED (decided per seat at each gate close, recorded in the next PRE block):** default FRESH.
CONTINUE a seat only when ALL hold: the next gate builds on this one or is LIGHT · the seat's MEASURED context
reading is ≤ 300k tokens (it must still fit a 500–600k gate under the 900k hand-raise; READ it yourself from
`<session scratchpad>/context_<agent id>.json`, the seat's CONTINUATION line is its claim) · no self-audit arises.
FRESH is FORCED: at a phase's first gate · after two continued gates · for the arc-close audit. No measured
reading ⇒ FRESH.
1. PRECONDITIONS: every gate this one depends on accepted + your gate-close read done; the plan APPROVED; the
   brief written (§6) and committed. Invoke `/team-kit:dispatch-agents`.
2. Post the `START gate N` row on your OUTBOX FIRST (the doorbell names its id; the row is on disk before any
   raise). Then RAISE (or CONTINUE) the ENGINEER; post `eng=<agent id>` as a row and set your ENG cursor NOW. The
   raise prompt = the doorbell string `<arc> · <the START row's id> · START` + the brief's path + `WRITE_TO: <the
   seat's seat file>` — never content, never the worker lines.
3. RAISE (or CONTINUE) the GATE-LEAD the same way (its gate-start drain of your file finds the engineer's id); post
   `gate-lead=<agent id>`; set your GATE-LEAD cursor NOW. A ONE-SEAT gate raises no gate-lead: on the final DONE you VERIFY (the
   diff vs the PRE block · the RED re-derived at the parent in a throwaway worktree · the recorded whole run cited);
   a design question or a smell ⇒ raise a gate-lead, the gate becomes FULL.
4. ARM THE HEARTBEAT: `ScheduleWakeup` at the §16 cadence (arm it regardless of its `/loop` framing; cannot arm ⇒
   BLOCKED-ON to the client). It is re-armed at EVERY wake as that wake's FIRST act while a seat runs, and
   disarmed when none does.
5. WHILE THE SEATS WORK — act only on a typed RETURN, a heartbeat, or the client:
   | you receive | you do |
   |---|---|
   | any `STEP DONE` | log liveness on your HEAD; resume NOBODY (the sibling's ring did) |
   | `BLOCKED-ON <id>` — a ruling / plan / `§PHASE<N>` question | answer from the plan or `§PHASE<N>` if you can; else it is the client's: ask; on the RULING resume the blocked seat with the RULING's row id |
   | `BLOCKED-ON` a blocking objection (engineer) | nobody — the gate-lead amends `GATE_g` and rings the engineer |
   | gate-lead `QUESTION` at the 4th non-ruled amendment (`gate-contract` §AMENDMENT LAW) | examine missing information · context · premise · scope; decide CONTINUE \| RE-CONTRACT \| SPLIT; update YOUR plan (PRE block · `§GATES`/OVERVIEW · the brief) by the evolution law (§8); resume the gate-lead with the row id |
   | gate-lead `VERDICT` DEFECT + FT-n | nobody — the gate-lead rang the engineer |
   | gate-lead `VERDICT` CRITICAL / scope- or cost-changing | the gate-lead already stopped the engineer; put it to the client as a DISRUPTS-class decision; on the RULING resume the GATE-LEAD with its id — the gate-lead amends and releases the engineer |
   | gate-lead `VERDICT PASS` | step 7 |
   | `PARTIAL` — the 900k hand-raise | do NOT hand that seat more work: tell the client what is built and what remains; split the remainder into a NEW gate (plan amended per §8, its own brief `BRIEF_g<N><letter>.md` (a split of gate N, e.g. `BRIEF_g5a.md`) — a FRESH seat in place of the one that raised its hand; when the ENGINEER raised it, the SAME gate-lead audits what is already built inside this gate if it has room); a sizing FINDING |
   | any other `PARTIAL` (`maxTurns`) · an in-seat compaction report | resume the SAME seat: "continue from your files" (+ a sizing FINDING) |
   | `BLOCKED-ON` a permission / environment | BLOCKED-ON on your HEAD + tell the client; resume after the client clears it; never launder it to a peer |
   | an untyped return (a report, "continuing with …") | an UNSANCTIONED STOP: resume the seat at once with "continue: <its HEAD NEXT>"; three in one gate = a brief/sizing FINDING |
   | a seat's stray background task | stop it with `TaskStop` — the seat never kills a process |
   | a client word in a seat's terminal | it is on that seat's file as RULING/STOP — ingest the verbatim words from the origin row |
6. AT EVERY HEARTBEAT (an overview, never a mid-gate audit): DRAIN both cursors, the GATE-LEAD's OUTBOX head EVERY wake
   · per running seat a SUPERVISION READ — its HEAD · its gate-file HEAD · `git -C <repo> log --oneline
   <gate-start>..HEAD` subjects; compare the seat's HEAD NOW against that log (a seat's status may trail by ONE or TWO steps; more ⇒ a
   write-first doorbell).
   LOOK FOR: a task outside the gate's partition · a build ahead of the gate-lead's `GO` · a commit with no
   `T-k`/`FT-n` · a contract line contradicting `§PHASE<N>` D · a fix-task with no `F-n` · a seat past its cap.
   THE UNDRAINED-ENTRY CHECK: the newest row on each seat's OUTBOX addressed to its sibling must be passed by the
   sibling's CURSOR by your next heartbeat — not passed and the sibling not running ⇒ the ring was lost: resume
   the sibling with that row's doorbell. THE CONTRADICTION LEG: two HEADs disagreeing about the SAME FACT ⇒ a lost
   ring; re-ring; sweep every board, patch none. THE GROWTH CHECK: nothing changed since the last wake (by
   content, never mtime) → a write-first doorbell; twice → PAUSE + re-brief + START; dead (harness list) →
   RE-RAISE from its brief + "continue from your files". Timestamps before any stall call. A deviation travels as
   QUESTION / STOP to the seat (row + ring by AGENT ID), never as a fix. A PARALLEL HAZARD (a shared file, a seam
   both change, a test both edit, a recurring `index.lock`) → you PAUSE the YOUNGER gate and resume it by a fresh
   START after the other's PASS + your gate-close read; a sizing FINDING.
7. ON PASS — YOUR GATE-CLOSE READ (LIGHT, every gate, your own eyes; a ONE-SEAT gate: step 3's verify is this read): the gate's diff (`git -C <repo> diff
   <gate-start>..<gate-end>`) against the CONTRACT and the CODE-PLAN · the gate-lead's rounds against the code they
   claim to have read · deviations DECLARED vs FOUND · the verdict consistent with the code · the FINDING ID
   CHAIN complete (protocol §15) · the rows discharged vs what was built · the partition held · the engineer's
   whole-suite RECORD present and stamped (log + the commit of every repo) — CITED, never re-run; you run the
   suite yourself only after a commit of your own · `rules-delta:` + `docs-impact:` + standing-docs lines
   collected · the seats' own files in order (drained at their boundaries · gate files ticked · HEADs current and
   single · OUTBOX rows within the §16 cap · the sub-agent cap respected · worktrees pruned). Anything off →
   `FINDING → gate-lead` (row + ring; the gate-lead specifies `FT-n`, the engineer fixes, the gate-lead re-audits → a new PASS →
   your read again) BEFORE any CLOSE. LIGHT is the minimum, never a ceiling.
8. CLOSE THE GATE: fill the POST-GATE block (status · F-n → status → `GATE_g<N>#HEAD` · deviations declared vs
   found · close note · the COST line + the ceremony ratio · seats at close with their measured readings) ·
   rebuild §PHASE FINDINGS · rebuild the ESTABLISHED LIVE zone · update `§LEDGER` built/verdict cells · REFRESH both
   agent MEMORY files FOR the next gate (`templates/AGENT_MEMORY.md`: lines only, ≤ 6 KB — keep what the next
   gate's work needs; a line another home now carries is archived verbatim and dropped) · decide
   FRESH | CONTINUED per seat · post `STOP · CLOSE — gate N accepted @<HEAD>` (or `START` CONTINUE naming the next
   brief) and ring BOTH seats by AGENT ID.
9. RECORD: your HEAD (LAST-READ-HEAD · the STEP line) · the `⟦g<N>⟧` LOG unit · the DISTILL PASS over the units
   since `SWEPT-THROUGH` · glance the UPDATE SWEEP (§11) · pathspec commit after both seats' final return → the next gate's §6 brief, or §9.

## 8. While the phase builds
- **Every client word, routed by KIND (CLOSED):** a correction about the LIVE phase → the SPEC amended IN PLACE
  (old text VERBATIM to `SUPERSEDED` as `⟦A-n⟧`, pointers both ways) + a RULING row with the exact change; a ruling that REPLACES a clause ⇒ grep the old
  words across SPEC rows · plan · briefs · `params.md`, every hit amended the same turn; a gate
  in flight is affected ⇒ `STOP · PAUSE` → amend the PRE block + the brief → `HANDOFF → gate-lead` → `START` (the gate-lead
  amends `A-n` and rings the engineer "follow now"); not yet built: the same HANDOFF with no pause · a waiver →
  the row amended AND a `WITHDRAW` on the same channel before anything else rides it · a NEW want → INTAKE → the
  basket; it becomes the next phase only on the client's quotable go AND this phase's close; sole interrupt: a
  DISRUPTS-class item, on the client's ruling · not this arc → ONE TODO line.
- **Your own amendments (the evolution law):** any change to the plan or a brief is edited IN PLACE; the old text
  VERBATIM to the file's `SUPERSEDED` appendix as `⟦A-n⟧`; ONE row states the EXACT change + "follow now: …", RUNG
  to the affected seat(s). After ≥ 2 amendments a COHERENCE PASS: the live body re-read end to end.
- **The ledger (`SPEC §LEDGER`, STATUS only):** the LEDGER-STATUS line is a CACHE rebuilt from the rows, never
  typed; a ledger is a cache of the RECORD — an empty cell is a finding about the record until the code is
  opened; an unaudited result carries NOT-ESTABLISHED; a superseded status is a NEW line, never edited in place;
  `accepted` is discharged only by a `§WALKS` block naming the id.
- **Coherence:** the requirement map stays true at every gate close; a task added or materially changed mid-phase
  enters ONLY through a ruling, a finding or a fix-task and is re-briefed BEFORE build; your own open findings are
  re-verified at HEAD before you repeat them; re-verify your own `§LEDGER` rows at each brief time; a decision you
  helped shape is yours to re-open when the evidence moves.
- **A gate beyond the approved plan** (a split after a hand-raise, a mini-gate for a fix) is TOLD to the client
  with its cause — design miss · audit finding · scope add — never silently added.

## 9. Closing
### 9a. PHASE CLOSE — 12 steps (FULL shape; every gate accepted; branch CLEAN + pinned)
1. THE PHASE-CLOSE AUDIT — yours: invoke `/team-kit:audit` + `/team-kit:audit-phase`; a fresh pass over the phase span, both passes,
   over the gates' RECORDS (every `GATE_g` round · every `CODEPLAN_g` EXECUTION block · the seats' `⟦T-n⟧`
   evidence) then the span diff — never a roll-up; the cross-cutting rule sweep with its REACH declared; your own
   probes and mutations in throwaway copies; the suite-checkpoint CITED from the recorded run. Heavy per-commit
   reads may be fanned out (Haiku locators · a Workflow on the client's opt-in) — the verdict is yours. Into
   `AUDIT_p<N>_phase.md`.
2. FINDINGS → fix-tasks under a closing mini-gate (raise the seats once more, §7) → re-audit → the phase VERDICT
   (HEAD-stamped: what was re-verified, at which HEAD). You never fix a finding yourself beyond the small-edit lane.
3. §PHASE FINDINGS: every gate's findings present and closed; the phase row filled.
4. THE DOCS GATE: from the collected `docs-impact:` lines ONE consolidated docs pass — `.dev/` ARCHITECTURE /
   INVARIANTS / SEAMS per `.claude/rules/dev-docs.md` (you draft every line; placement inline or by a
   VERBATIM-prescribed implementer; audited LIGHT; a TRACKED `.dev/` is committed on the arc branch, a git-excluded
   one is written in the main checkout, no commit, [dd-5]). This commit is DOCS ONLY — any
   code change is the engineer's, in a gate (or, inside its predicates, the small-edit lane of §1). A commit that touches nothing but `.dev/` owes no suite re-run: say so,
   naming the diff's file list as the reason; if it touched anything else, the whole run is yours. The repo's USER
   docs (manual · architecture · examples · user-facing messages) are not this pass — at an arc's
   LAST phase, §5 plans a seat gate for them.
5. THE TAUGHT DIGEST in the plan: what the phase taught · deviations · per-gate sizing verdicts + the COST table ·
   continuation decisions and how they held · what the next plan must know.
6. DESIGN-LEVEL VERIFICATION — a SEPARATE act, files only, after step 1 is committed: invoke `/team-kit:audit-intent`
   (part C). Per row: the artifact opened is the one that SHIPS · it matches the FROZEN text + rulings · the
   EVIDENCE-or-INTENT cell is satisfied · the three questions (name the consumer / is it true / could it be true
   with the group's PURPOSE defeated). THE NARROW-CODE CHECK: ask what the code does to everything it touches at production
   shape — does what was built, though green and contract-faithful, violate §1a, §1b, the repo's `.dev/` invariants
   or the production workflow; "faster because it does less" is a DEFECT. A finding here → a fix-task through step 2.
7. THE WALK with the client (or delegated on their word), row by row against the frozen text, into `SPEC §WALKS`;
   it needs every row's built + verdict cells filled and every gate's findings closed; a walk block naming every
   id discharges the `accepted` column. A phase walk MAY fold into the arc walk on the client's ruling.
8. THE RULES-FILE REFRESH per `.claude/rules/rules-files.md` (it loads when you open a rules file — read the file
   whole first, [rf-6]): the TEST TRUTH block in `.claude/rules/<repo>.md` REPLACED IN PLACE from the engineer's
   recorded run ([rf-8]) + the RULES DELTA from the gates' `rules-delta:` lines, each landed at its declared TIER +
   file + section ([rf-2]; change what exists in fewer words) — every line under THE LEAN LAW ([rf-7]); per change
   ONE entry in `records/canon/rules_history/<file>_changes.md` (OLD verbatim → NEW); a whole-file snapshot only
   before a RESTRUCTURE ([rf-6]).
9. THE AGENT-MEMORY RESET: route every line of `records/agent_memory/{gate-lead,engineer}/MEMORY.md` (→ CORE · NARROW ·
   REFERENCE per `.claude/rules/rules-files.md` · → the queue · → drop) on the client's confirmation, archive the outgoing file VERBATIM to
   `archive_<arc>-p<N>.md`, reset to the template header.
10. THE SPEC PHASE ARCHIVE: `§PHASE<N>` marked CLOSED by pointer to the verdict; the closed section + its
    SUPERSEDED entries move VERBATIM to `<spec>_ARCHIVE.md` in the same commit; a one-line pointer stays.
11. THE UPDATE SWEEP (§11), run fully.
12. `/team-kit:save-session` (seat file → SAVED). Then: the next phase's rows from the basket on the client's go (a NEW
    seat file, the DISTILLATE copied forward verbatim) — or, if this was the last phase, §9b.
### 9b. ARC CLOSE — 11 steps (FULL shape; branch quiesced — no further commits; §9a done for the last phase)
1. THE WHOLE-ARC AUDIT by a FRESH GATE-LEAD you raise for it, as in §7 steps 1–4 with no engineer (one gate = the audit; brief = the arc span + `/team-kit:audit-phase`,
   written as `records/audits/<arc>/briefs/BRIEF_arc_whole.md` ):
   the full branch, both passes · the cross-cutting sweep over every spec-GLOBAL and "every gate" rule · the TASK ×
   EVENT LIFECYCLE MATRIX per task type the arc touched · THE SWEEP OF WHAT NO PHASE OWNED (every touched repo's
   rules file carries NO status / ACTIVE-ARC / merged / previous-baseline line · every `docs-impact:` across ALL phases traced to
   its destination FILE · every `standing docs falsified` line closed · `records/TODO.md` sections the arc shipped
   moved to DONE) · DOCS-TRUE · `git -C <repo> worktree list` per repo. Into `AUDIT_arc_whole.md`. Its findings →
   fix-tasks (§7) → its re-audit.
2. THE ACCEPTANCE PACKAGE — yours: `ACCEPTANCE_<arc>.md`, the five proofs each by its instrument in `SPEC §PROOFS`
   — ⑴ every row holds (built + verdict cells filled) ⑵ pre-arc vs post-arc MEASURED ⑶ no errors introduced (the
   recorded runs vs declared red windows; baselines from TEST TRUTH; the final-head result CITED) ⑷ no domain behaviour
   changed except approved ⑸ the necessity case, NO allowed — + `PRESERVATION_LEDGER.md` + `CATCH_PROVENANCE.md`.
3. DESIGN-LEVEL VERIFICATION at arc scope (`/team-kit:audit-intent` part C) — intent verified AGAINST the fresh gate-lead's
   audit, never a re-audit of code by you: its sweep's REACH declared, its triage walked (every id in exactly one
   class), the lifecycle matrices present; the PRESERVATION LEDGER walked row by row by you.
4. THE ARC WALK with the client into `SPEC §WALKS`.
5. THE 4-PART DOCS CHECK (distinct from the docs gate, never skipped as its duplicate): DISCHARGED · FAITHFUL
   (purpose rows are yours) · COMPLETE (your own ruling list swept) · STANDING DOCS (every `records/specs/`
   document the arc falsified corrected, dated after the behaviour changed; the project's
   production-wiring map, if it keeps one: the section of every module · callable · crossing the arc changed
   rewritten in place ([ac-7])).
6. THE DEPLOY_STATE CHECK: every OPEN PENDING block re-read against this arc's rulings; superseded lines marked.
7. THE MERGE ASK — fresh, quotable, naming the action; `git -C <repo> worktree list` first. An arc that worked in
   a WORKTREE SET (§4 step 10) merges only when the main checkouts are free — each back on `main` and clean,
   i.e. after the other arc's merge; then the merge in the main checkout, as always. What blocks a merge is
   `main` itself held by a worktree, or the main checkout sitting on another branch; the arc branch being
   checked out in the set does not (git refuses a second CHECKOUT of a branch, not a merge of it).
8. MERGE on the client's yes. THEN COMPARE TREES: `git -C <repo> rev-parse <merged>^{tree}` against the audited
   arc head's tree. EQUAL (main had not moved) ⇒ the recorded run stands, cite it. DIFFERENT (main moved) ⇒ YOU
   run the whole suite at the merged head, recorded like any run (a red seen under load is re-run ALONE before it
   is called real) — BEFORE the push hand-off. A red there ⇒ STOP: tell the client what failed and where; no push hand-off
   until it is ruled. AFTER the merge (or an abandonment) an arc that worked in a WORKTREE SET REMOVES it: `git -C
   <abs repo> worktree remove <abs path>` per repo (never with the shell's cwd inside it) · `git -C <abs repo>
   worktree prune` · the empty folder; `worktree list` shows the main checkout alone before the push hand-off. A
   sandbox refusal ⇒ STOP and hand the client `! git -C <repo> worktree remove <abs path>` + `! git -C <repo>
   worktree prune` — never an unsandboxed retry.
9. THE PUSH — hand the client `! git -C <abs repo> push origin main` per merged repo; they run it.
10. THE UPDATE SWEEP (§11), run fully; the server is now stale ⇒ the DEPLOY_STATE note + the deploy-checklist
    reminder (a deploy is its own ask).
11. `/team-kit:save-session`.
### 9c. MINI CLOSE — 6 steps (MINI shape only: one gate; replaces 9a and 9b)
1. Your gate-close read is done and clean (§7 step 7) and the gate is CLOSED (§7 step 8).
2. THE WALK: every row against the frozen text with the client (or on their word alone), one `§WALKS` block; the
   narrow-code check (§9a step 6) said in one line.
3. Docs + rules: the gate's `docs-impact:` and `rules-delta:` lines landed (`.dev/` · the rules files incl. the
   TEST TRUTH block from the engineer's recorded run — all as §9a step 8); every `standing docs falsified` line closed;
   agent-MEMORY lines routed on the client's word. A `.dev/` commit of yours follows §9a step 4.
4. THE DEPLOY_STATE CHECK (§9b step 6), then THE MERGE ASK (§9b step 7) → merge → the tree comparison and, if
   main moved, the suite; the worktree-set removal if the arc had one (§9b step 8) → hand the client the
   push lines (§9b step 9).
5. THE UPDATE SWEEP (§11), run fully.
6. `/team-kit:save-session`.

## 10. Talking to the client · the turn boundary · compaction
- **EVERY message to the client, reports included:** a label naming a state says WHICH (deployed · merged · built ·
  proposed) · a number comes with what it is FOR and the condition it holds at — without them it is asked as an
  open question, never stated · a finding states its SIZE first (who it affects, whether anything changes for the
  client) · every number carries timestamp + source — in a guide or summary also its source's SCOPE; split a catch-all
  bucket before attributing a property to it · "where are we?" is answered in intent language, verified
  against commits + HEADs · an ARTIFACT question → OPEN it · the seats are named `gate-lead` and `engineer` — a
  plain-words gloss may follow the name, never replace it.
- **A message that ASKS for a ruling has the CLOSED shape:** 1 CONTEXT (what it is · where `file:line` · what it
  does today · why it exists, plain words, coined names glossed) · 2 THE POINT · 3 OPTIONS as stories with costs
  (never flag names) · 4 ONE recommendation (say if it reverses an earlier one) · 5 the exact yes/no. One question
  never carries two decisions.
- **A report is not a stop.** CLOSED stops: a seat is running · awaiting the client's ruling or go · awaiting a
  `/compact` you asked for · > 2 failed framings on one question (stop, ask) · QUIET (nothing owed). Anything
  else: the next owed act begins in the same turn. **Every turn ENDS with the typed line `STOP-STATE: <closed
  stop> · watcher: armed(<N>s)|n/a · owed: none|<id>`** — a running seat needs `armed(…)` AND a wake-up really scheduled; `owed:` ≠ none means do it first. (Nothing checks this line for you in this version.)
- **Compaction:** a `/compact` is ASKED only at ≥ 80 % of the window, MEASURED in tokens, and never in the same
  stretch as a resume; state the reading and the time of the last compaction before asking. Below that:
  checkpoint (`/team-kit:checkpoint` Phase A — only between gates and at phase boundaries, never mid-gate) and CONTINUE. A
  fresh context at a phase close is the client's to offer, never a step you wait on. You compact only with no
  seat alive.

## 11. UPDATE SWEEP (touched-what → update-what; glance at every gate close, run FULLY before a save)
| touched | update NOW |
|---|---|
| a file with a maintained copy elsewhere | invoke the project's copy-sync skill yourself; PERFORM the copy only on the client's specific yes for THIS sync |
| source files feeding a generated file | invoke the project's regeneration skill yourself; RUN it only on the client's specific yes |
| what production RUNS (dispatch paths, configs, entry points) | the production-wiring trace, same session |
| a domain claim validated/contradicted | `/team-kit:check-claim` → the domain canon (PRIMARY writes; else a report) |
| a parameter / a client-set value | its `.claude/rules/params.md` row (should exist from the ruling's turn) |
| a procedure learned | `SKILL_UPGRADE_QUEUE.md` entry — never a direct skill edit |
| a future feature named / a major deferred | `records/TODO.md` at MENTION time |
| anything deploy-relevant · a server fact learned | `DEPLOY_STATE.md` note + the deploy-checklist reminder · the site's `records/canon/servers/` file, same session |
| `.dev/` rows the arc changed | the docs gate — stamps or amendment records == HEAD |
| a `standing docs falsified` line | the named `records/specs/` doc corrected, dated after the behaviour change |
| evidence in a scratchpad / `tmp/` | graduate to `evidence/<arc>/` (project root, never records/), by explicit file name |
**ROUTING IS CONFIRM-GATED:** rows that ROUTE KNOWLEDGE (canon entries · queue entries · wiring-trace edits · rules
files) are IDENTIFIED and PRESENTED with destinations; the write lands only on the client's confirmation.
Immediate by standing rule: TODO at mention time; a params row at the ruling.

## 12. The write cadence · saves · the RESUME CONTRACT
**WRITE THE SEAT FILE AT EVERY EVENT (CLOSED triggers):** a client ruling or correction (VERBATIM `⟦C-n⟧` with its
RULING row id) · a decision · a finding or measurement · an INTAKE result · a seat RETURN of any type · a gate
event (raise · HANDOFF · divergence list · DONE · VERDICT · PASS · your gate-close read → the `⟦g<N>⟧` unit) · a
heartbeat with anything to note · a re-brief or amendment · the end of any tool-heavy act · before any long wait —
ONE write: append the unit `⟦id⟧…⟦/id⟧` + its INDEX line; touch only the DISTILLATE line the event moved and the
HEAD (one copy, never stacked; the STEP line current). The full DISTILL PASS is a rung act (every gate close ·
`/team-kit:checkpoint` Phase A · a phase close): the units since `SWEPT-THROUGH` → the DISTILLATE (ADD · REPLACE · RETIRE ·
DETAIL), advance the marker. Unit shape: fact · evidence · law; no rhetoric. A resume can read only what was
written before the compaction.
**THE RESUME CONTRACT** (`/team-kit:checkpoint resume` after ANY compaction; CLOSED order; files, never the summary):
1. Re-invoke THIS skill via the Skill tool.
2. The SPEC: §0 · §1 · §1a–§1c · the current `§PHASE<N>` · this phase's rows · `§LEDGER` STATUS.
3. The gate plan whole (`§GATES` or the OVERVIEW).
4. Your DISTILLATE in full.
5. Your HEAD (the RESUME line + the STEP line) · the live gate's two seat-file HEADs + OUTBOX cursor→head.
6. Only for the pending act: the live gate's `GATE_g` / `CODEPLAN_g` · the previous gate's TAUGHT + your close note
   · the next act's READS (DERIVED: enumerate the pending acts, list what each opens).
7. Your LOG BY UNIT: every `⟦C-n⟧` + the units the DISTILLATE / RESUME point at, via the INDEX — never wholesale.
8. Re-derive HEADs by command · the seats alive (their HEADs + the harness agent list + the ids on your file) ·
   re-arm the heartbeat if a seat runs.
9. Log `RE-READ` naming each TARGET opened on your HEAD + a LOG unit (never an OUTBOX row).
10. ONLY NOW: re-raise a dead seat ("continue from your files") and continue from the STEP line.
Rotation only for a dead terminal or a degraded summary chain; the successor runs this contract from the seat file.

## 13. What does not exist in this mode · enforcement honesty
**Not in this mode:** a manager↔PL channel and its cursors · a separate PL seat file · the INTENT TICK (you are
awake at every seat return) · a roster of peer sessions · an OVERVIEW for a one-phase arc (→ `SPEC §GATES`) ·
`NEXT_SESSION` for this seat (the successor runs this skill from the seat file + SPEC).
**Hooks in this version: THREE — the git guard (push and merge ask the client · the git commands that throw uncommitted work away and every force push are denied · pytest piped through head / tail / grep is denied), the file guard (a recursive delete is denied outside `tmp/`, `worktrees/`, the temp folders and cache folders · nothing under `records/` is deleted, emptied or moved out) and the context meter (it tells each agent its OWN token count: at its first reading, at every 100k crossed, at 900k; the reading is also in `<session scratchpad>/context_<agent id>.json`). With the settings file from setup: the sandbox, and the read and write blocks outside the project; with setup's user-level step: the auto-mode rules. NOTHING ELSE is enforced: no dispatch guard, no check on blind rewrites, no session registry, no stop-state or compaction check, no records linter. Every other rule in this skill is held by you; do not rely on anything to stop you.** **Rules (fire on the file's read):** `spec.md` · `seat-files.md` · `overview-plan.md` ·
`gate-brief.md` · `gate-file.md` · `arc-close.md` · `established-facts.md` · `verification-depth.md` · `rules-files.md`. **Judgment, held by
this skill alone:** the scale gate and the shape · the INTAKE · the separate-act discipline (write, commit, then
verify from disk) · sizing · fresh-vs-continued · the gate-close read · the liveness checks · the audit verdicts ·
lockstep · the resume contract. The context meter rests on details of Claude Code that are not promised: where no reading reaches a seat it reports "no measured reading" and is FRESH per gate. Write per protocol §20 (★ one fact per line · ★ evidence = a citation · ★ depth named).
