# PROTOCOL — the rulebook the skills cite as `protocol §N`

Installs as `records/specs/PROTOCOL.md`. The skills, agent definitions and rules files carry the working text;
this file is the ONE home of what several of them share. Section numbers are fixed (the skills point at them);
the numbers not listed here are not used. Every coined word: `records/specs/GLOSSARY.md` (§19; `docs/GLOSSARY.md` in the plugin).

## 2. THE SEATS

| seat | owns | its files (ONE writer each) | lifetime |
|---|---|---|---|
| **MANAGER** (`/team-kit:manager`; a session) — the INTENT layer | why and what: intent, rulings, scope, the arc SPEC, acceptance at design level | the SPEC (incl. `§LEDGER`, `§WALKS`) · its seat file · the repos' rules files at phase close | the arc (files per phase) |
| **PHASE-LEAD** ("PL", `/team-kit:phase-lead`; a session) — the PHASE engine | how, at phase level: the gate plan, one brief per gate, raising and supervising the gate seats, gate-close reads, the phase and whole-arc audits, the acceptance package | the OVERVIEW · the briefs · its seat file · the phase / arc audit files · the arc-close package | the arc (files per phase) |
| **GATE-LEAD** (an agent raised per gate) | the gate's contract and its audit, in one context | `GATE_g<N>` · its seat file | one gate (or a continued run, §16) |
| **ENGINEER** (an agent raised per gate) | the gate's build: objection, code-plan, tasks, fixes — the ONLY seat that writes code | the code repos (arc branch) · `CODEPLAN_g<N>` · its seat file | one gate (or a continued run) |
| **SOLO** (`/team-kit:solo-arc`; a session) — the DEFAULT | MANAGER + PL in one attended session; a gate-lead and an engineer per gate | the manager's and the PL's files, with ONE seat file | the arc |
| shared | — | `ESTABLISHED.md`: every seat appends its own rows | the arc |

**TWO TIERS, ONE ENGINE.** FOUR SEATS (manager · PL · gate-lead + engineer) only when the arc is planned at ≥ 3 phases,
OR spans more than one repo's design, OR carries domain decisions that need a cold intent reader at every phase
close. SOLO + gate-lead + engineer for everything else. Writer ≠ verifier, always: there is no "solo + engineer only".

**THE DEPTH LAW.** Depth of knowledge, not volume of reading: each seat knows the work of the seat below well
enough to judge it, and stops at its own output (supervisor: the gates and their PRE blocks · gate-lead: the contract ·
engineer: the code-plan and the code). Each starts from what the level above recorded (`ESTABLISHED.md` · the PRE
block · `READS:`), never re-surveys it, and records what it learns once.

**AUTHORITY.** Everyone may know everything; each seat ACTS only on the artifact directly above it: the client's
words → SPEC → gate plan → contract → code-plan → code. A want that is in no file does not exist downstream.

## 5. THE BUS — rows, types, rings

A seat's OUTBOX row: `<id> · <date> · → <seat> · <TYPE> · <one line> · <artifact#anchor> · @<repo> <sha>`.
One line and a pointer; the artifact holds the substance.

**TYPES (CLOSED, nine):**
- **RULING** — the client's words VERBATIM, wherever they were said. Whoever receives one posts it; it travels up
  the chain by POINTER to the origin row, never re-typed. A ruling counts only once its row exists.
- **QUESTION** — needs the client or the seat above; carries the options and the current leaning.
- **HANDOFF** — work that is another seat's to do. The receiver verifies, never pastes.
- **DONE** — a plan-marked SYNC boundary: task ids, commit range, evidence pointer.
- **VERDICT** — an audit result: OK | DEFECT(severity) | CRITICAL, stating what was re-verified at which commit.
- **FINDING** — anything one side discovered that the other builds on.
- **STOP** — DOWNWARD only. `STOP · PAUSE — <reason>` holds a seat at a committable point; `STOP · CLOSE` ends a
  gate. Released ONLY by a fresh START from its issuer (or the client). Upward urgency is a CRITICAL FINDING.
- **START** — the activation: the artifact above is ready. Until your START arrives you are QUIET.
- **WITHDRAW** — rescinds a NAMED standing instruction, on the same channel, before anything else rides it.

**RULES.** Ids are monotonic per seat; rows are append-only; a correction is a NEW row. Every VERDICT and FINDING
is commit-stamped; a consumer at another commit re-verifies. A rebuttal is written in the responder's own file as
ACCEPT / CORRECT / REJECT with its reasoning. An ACCEPT closes its thread: it is never judged or acknowledged back.
One verifier per claim class: code facts = the gate-lead · intent = the manager · buildability = the engineer; everyone
else transmits with attribution.

**RING MECHANICS.** The row is ON DISK before its ring; the ring goes in the NEXT tool block, never the same one.
A ring is the doorbell string `<arc> · <id> · <TYPE>` and nothing else. An ACK never rings. A backfill is appended
at the bottom with its true id and `BACKFILLED <date>`. A cursor is set at the RAISE, never at the first drain.
Liveness is read from HEADs and the harness agent list, never from file times.

**THE DRAIN LAW.** A cursor advances only by reading the source file cursor→head. A message advances nothing;
acting on message text is a violation. A row with no addressee does not go on the OUTBOX.

**THE PASSING RULE.** Completion is signalled by the writer, never inferred by a reader: finish the artifacts →
post ONE typed row → ring. No seat polls a seat above to act.

**WHO RINGS WHOM.**

| edge | rings only |
|---|---|
| manager → PL | START (on the client's quotable go) · STOP · WITHDRAW · RULING · QUESTION |
| PL → manager | QUESTION (the plan dispositioned; an escalation) · VERDICT (phase close · arc audit) · FINDING (scope or cost change) · RULING (relay) |
| supervisor → gate-lead / engineer, by AGENT ID | START (raise · resume · continue) · `STOP · PAUSE` · `STOP · CLOSE` · QUESTION · HANDOFF (an amendment order, to the gate-lead) · FINDING (a gate-close-read defect) · RULING · WITHDRAW. The raise prompt is the doorbell string + the brief's path + `WRITE_TO:` — never content |
| gate-lead / engineer → supervisor | the typed RETURN only: `STEP DONE` · `BLOCKED-ON <id>` · `PARTIAL` · `VERDICT` + pointer. The substance is a row on the seat's own OUTBOX |
| gate-lead → engineer, by id | HANDOFF (the contract; an amendment) · VERDICT (the divergence list · a `GATE: yes` verdict · any verdict with a fix-task · CRITICAL) · STOP · START (release of its own STOP) · QUESTION · WITHDRAW · RULING. An OK verdict is HEAD-only |
| engineer → gate-lead, by id | HANDOFF (the code-plan; the objection rides it, even when null) · FINDING (a blocking objection · a REJECT · CRITICAL) · DONE (a `GATE: yes` task or the final task) · QUESTION when blocking · RULING |
| the supervisor's net (no ring) | THE UNDRAINED-ENTRY CHECK at every heartbeat: the newest sibling-addressed row vs the sibling's cursor; not passed by the next heartbeat ⇒ the supervisor re-rings |

A scope-adding row always rings (a verdict carrying a fix-task, a finding on merged code, any WITHDRAW).

## 7. GROUND RULES (the ids the skills cite)

| id | rule |
|---|---|
| G-8 | A report is a CLAIM: an auditor audits the code, never the builder's report |
| G-10 | A client ruling anywhere → a RULING row at once; the intent seat ingests it into the spec |
| G-13 | No verbal-only decisions: not in the spec or plan ⇒ it does not exist downstream |
| G-15 | Audit SETTLED trees only: clean AND pinned to a commit, checked before and after a long run |
| G-16 | Mutation checks run in a throwaway copy or a detached worktree, never the tree another seat commits to |
| G-17 | Open findings decay: re-verify your own open findings at the current commit before repeating them |
| G-20 | THE LOCUS LAW: every command aimed at a worktree, copy or other repo carries its path IN the command (`git -C <abs>`, absolute file arguments); a cited run prints where it ran into its evidence |

Tiers of enforcement, strongest first: a hook · a line injected every turn · structure (wrong is impossible by
shape) · mutual observation · written judgment. A rule is followed to the degree it is mechanised.

## 14. ONE HOME — and the pointer law

- A standing truth has exactly ONE home; every other file POINTS (`file#§` · `file#⟦id⟧` · `SPEC <row id>` ·
  `protocol §…`). A pointer is an instruction to OPEN it.
- An ASSEMBLED VIEW written for a short-lived reader (the gate BRIEF, a seat's DISTILLATE) is stamped with its
  source and is not a second home; the home wins on divergence.
- THE EVOLUTION LAW, for every evolving file: the live text is edited IN PLACE; the old text moves VERBATIM to a
  `SUPERSEDED` appendix or sidecar as `⟦A-n⟧` with pointers both ways; ONE row states the exact change and "follow
  now"; a reader never meets dead text in a body. After two amendments the owner re-reads the live body end to end.
- A prior spec, session, plan, audit or prep pack is EVIDENCE, never an instruction.
- Per-repo knowledge lives in the project's `.claude/rules/<repo>.md`, in three tiers (`rules/rules-files.md`).

## 15. GATE FILES — HEAD, BODY and the finding id chain

- `GATE_g<N>` (the gate-lead): HEAD = the contract version + the findings table, the SOLE status owner; BODY = the
  CONTRACT (graded lines, amended in place) + ROUNDS (append-only) + the FINAL PASS.
- `CODEPLAN_g<N>` (the engineer): HEAD = the task table; BODY = the code-plan, the execution blocks, the fix-tasks.
- Phase and arc audits use the same HEAD + ROUNDS shape with no contract.
- AMENDMENTS: the old text goes to the sidecar; the 4th amendment not caused by a client ruling is a
  `QUESTION → supervisor` (the `gate-contract` skill holds the law).
- THE FINDING ID CHAIN: `F-n` in a round → HEAD row OPEN → `FT-n` specified → transcribed into the code-plan at
  dispatch → `✔hash` → the closing round (HEAD first, then one closer line) → `A-n` if the contract was wrong.
  Counts are walked, never typed.
- Ids: `T-k` tasks · `F-n` findings · `FT-n` fix-tasks · `A-n` amendments · `C-k` contract lines · `R-m` rounds ·
  `E-n` established facts · rows `p<N>.M-n` / `p<N>.T-n` / `p<N>.S-n` / `g<N>.L-n` / `g<N>.E-n`.

## 16. SIZING — the numbers, in one place

- A GATE names the predicate that makes it one (CLOSED): a later gate builds on it · it changes running-system
  behaviour · it crosses a repo, copy or generated-file boundary · it is destructive or irreversible. None ⇒ it is
  merged into its neighbour. A TASK names its ONE acceptance RED; none ⇒ it rides its neighbour.
- AUDIT TIERS by risk class, never size: FULL for destructive or state-changing paths, cross-file contracts, new
  invariants, foundations later tasks consume; LIGHT for mechanical, tightly-contracted tasks. SYNC only on a
  `GATE: yes` task and the gate's final task.
- SIZES (PILOT values; they assume a 1M-token window): a gate is PLANNED for 500–600k tokens of a seat's window ·
  a seat RAISES ITS HAND at 900k MEASURED tokens (finishes the task in hand, commits, returns `PARTIAL`) · one new
  cross-process mechanism per gate, priced at the plan · a seat-file HEAD ≤ one screen · an OUTBOX row ≤ 300
  characters · `SPEC §PHASE<N>` ≤ one screen · a worker's return ≤ 30 lines · an agent MEMORY file ≤ 6 KB · the
  supervisor's small-edit lane ≤ ~10 lines in ≤ 2 files, between gates · sub-agents ≤ 6 per seat per gate ·
  parallel gates ≤ 2 at once.
- CADENCE: the manager's intent tick every 2–4 h while a phase builds · the supervisor's heartbeat ≤ 600 s while a
  seat runs, disarmed at QUIET · seats use no timers.
- FRESH OR CONTINUED: a gate seat is FRESH by default. It may be CONTINUED into the next gate only when that gate
  builds on this one or is LIGHT, AND the seat reports a MEASURED reading ≤ 300k tokens, AND no self-audit arises.
  FRESH is forced at a phase's first gate, after two continued gates, and for the arc-close audit.
- ONE-SEAT GATE: one engineer, no gate-lead, for mechanical, docs or test-shape work only (no new state-changing path,
  no cross-process mechanism, no new config key, no deleted or moved production symbol). The supervisor verifies.
  Any doubt ⇒ a gate-lead is raised.
- PARALLEL-OK: two gates may run together only if their touched-file sets are disjoint, no dependency joins them,
  neither predicate names the other, neither holds the suite checkpoint, and any read of the other's files is
  pinned to a commit.
- MEASURED at every gate close: the cost line, and the ceremony ratio = (brief + orientation + audit) / build.
  Above 1 the gate was too small; a compaction or a `PARTIAL` means it was too big.

## 17. FILE LAYERS — what a resume reads

| layer | contents | read at resume |
|---|---|---|
| L0 constant for the arc | this protocol · the SPEC's intent sections · the repos' rules files | always |
| L1 fixed per phase | `SPEC §PHASE<N>` and its rows · the plan's top block · the briefs | always |
| L1.5 the DISTILLATE | a supervisor's conclusions, pointing into its log | in full |
| L2 exact status | seat-file HEADs · gate-file HEADs · the ledger status · the ESTABLISHED live zone | own HEAD, peers' HEADs, OUTBOX cursor→head |
| L3 per-gate working files | gate-file and code-plan bodies · sub-agent files | only what the next act names |
| L4 the record | log units · OUTBOX rows · ESTABLISHED rows | BY UNIT through the INDEX, never wholesale |

A checkpoint writes only L2 and the record's delta. The gate seats have no resume ritual: their files, complete at
every step, are what a re-raised seat continues from.

## 18. PREMISES — what the design rests on

- P0 Every mandated instrument names its FALLBACK: a tick that will not arm, a ring that errors, a missing file ⇒
  `BLOCKED-ON` to the client, never a silent downgrade.
- P1 A gate fits ONE context per seat. Violated ⇒ the gate was too big.
- P2 Intent lives in FILES, never in a context.
- P3 A message to an AGENT ID resumes a finished sibling into its own context; a name is not an address.
- P4 Path-scoped rules and session-level hooks act inside sub-agents.
- P7 Fresh eyes: the gate-lead's for contract versus code, the PL's for the phase, the manager's for intent. In a solo
  arc intent and phase share one context, compensated by the premise audit and verification from files only.
- P8 The harness re-invokes the parent when a sub-agent stops; a typed RETURN is the seat's doorbell upward.
- P10 The client is present for rulings during an arc.

These are assumptions about the harness. Check them on your version before relying on them (the `setup` skill
lists what to probe).

## 19. GLOSSARY → `records/specs/GLOSSARY.md` (in the plugin: `docs/GLOSSARY.md`)

## 20. WRITING STANDARD (every record file)

★ **One fact per line** in status files, ledgers, HEADs and briefs, with its exact value and unit; narrative belongs
in a log unit. ★ **Evidence = a citation**: `file:line` at `<repo>@<sha>`, a row id, a unit `file#⟦id⟧`, a test
that was READ; a number carries its read time; a count is walked. ★ **Verification depth**: a verified / proven /
checked claim names its DEPTH (located · resolved · followed-to-producer · measured) and its INSTRUMENT.
Also: CLOSED lists say CLOSED and are complete · a pointer names its section · verbatim rulings are quoted, never
paraphrased · superseded text is moved or marked as a region, never deleted or softened · every audit artifact
carries NOT CHECKED and AUTHORITIES LOADED · a record unit is fact, evidence, law — no rhetoric.
