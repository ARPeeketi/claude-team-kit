---
name: checkpoint
description: Perfect continuity across compaction and /clear for SESSION seats (manager, phase-lead, solo, any non-role session) — Phase A prepares the files before a compaction, Phase B (`resume`) rebuilds context from files after one. Use at the 80/90/95 context rungs, before any /compact or /clear, and as `/team-kit:checkpoint resume` after one. NOT for the gate agents (gate-lead, engineer): they have no continuity ritual — their files are their continuity. Session END → /team-kit:save-session.
---

# /team-kit:checkpoint — files survive; conversation does not

**Principle:** compaction destroys the conversation; files survive. Before compacting, everything load-bearing
exists ON DISK and is PROVEN sufficient (the gap-check); after compacting, the auto-summary is an INDEX, never a
source of facts — context is rebuilt from the files. `/clear` is the harsher case (NO summary afterwards): Phase
A is mandatory before it, Phase B runs from files alone. **Auto-compaction can fire WITHOUT warning** — this
skill is the LAST-CHANCE sweep, never a licence to batch: the standing write-ahead discipline (append at EVENT
time) is the primary defence. **The purpose is that information gained in the previous run is NOT LOST** — a
resumed context reads what was learned instead of re-spending tokens on the surveys that produced it; the
INDEX + bounded `⟦id⟧` units exist exactly so the record can be opened at the unit (client-ruled).
**Files are LAYERED by rate of change** (protocol §17): L0 constant for the arc · L1 fixed per phase · L1.5 the
seat's DISTILLATE · L2 exact status (the seat-file HEAD · gate-file HEADs · `SPEC §LEDGER` STATUS) · L3 per-gate
working files · L4 the growing LOG — read BY UNIT through its INDEX, never wholesale. Phase A writes ONLY L2 (+
the LOG's delta); Phase B reads L0 → L1 → L1.5 → L2 → L3 for the pending act → the L4 UNITS the DISTILLATE and
the HEAD's RESUME line point at.
**Who runs this (CLOSED):** the MANAGER · the PL · a `/team-kit:solo-arc` seat · any non-role session. **The gate seats
(gate-lead, engineer) NEVER do** — Opus 1M for one gate (or a continued run of gates), no compaction ritual; their
INCREMENTAL FILES law is their continuity and the supervisor re-raises a dead one with "continue from your
files".
**Relationship to /team-kit:save-session (they differ by the EXTRAS):** session ENDING → `/team-kit:save-session` (full).
Compacting MID-WORK → this skill (extras + Part I). Both due at once → step 3 in FULL mode. A full save alone
leaves no HEAD RESUME line refreshed and captures no dirty-tree state.
**A skill cannot run /compact.** When a compaction is due (step 4), Phase A ends by telling the client to type it; Phase B starts when they invoke
`/team-kit:checkpoint resume`. **Every mandated instrument names its fallback:** a tick that will not re-arm, a file
that is missing ⇒ BLOCKED-ON to the client, never a silent downgrade.

## Phase A — PREPARE (default; ORDER binds: the extras 1–2e first, so step 3 can verify AND commit them)
1. **Role seats: refresh the SEAT FILE's control regions** (`templates/SEAT_FILE.md`): the HEAD REPLACED as ONE
   copy (NOW · NEXT · BLOCKED ON · LAST COMMIT · LAST-READ/AUDITED-HEAD · WATCHER · in-flight sub-agents ·
   RE-READ) — a second NOW block is a defect · OUTBOX rows posted for anything another seat must learn (row on
   disk, ring in the next tool block) · CURSORS accurate · the manager's `SPEC §LEDGER` rows current / the PL's
   plan POST blocks + §PHASE FINDINGS current. The HEAD must not lag the truth at the compaction.
2. **Rebuild the CONTROL block:**
   - **role seats → the HEAD's RESUME line** (REBUILT in place, never stacked): STATE · NEXT ACT + its READS
     (Tier B, DERIVED: enumerate the pending acts FIRST, list every artifact each opens or cites — the union is
     the list; a closed list written from what the CURRENT act used drops what the PENDING act needs) ·
     HEADs/dirty RE-DERIVED by command · in-flight sub-agents (WRITE_TO + expected return) · WATCHPOINTS /
     DO-NOT-REOPEN as pointers into the LOG · SKILLS TO RE-INVOKE (the role skill first) · the TICK/HEARTBEAT to
     re-arm (manager: `CronCreate`; PL/solo: `ScheduleWakeup` if a seat runs). The seat's resume contract
     (which files, in which order) lives in its ROLE SKILL — the RESUME line names only the act-specific part.
   - **non-role sessions → the RE-ENTRY block** at the session file's top (`templates/RE_ENTRY_BLOCK.md`): same
     content, READ ORDER tiered (A always · B derived · C compaction only · DELIBERATELY NOT LISTED with reason)
     + the COMPLETENESS CHECK (the task folder diffed against the tiers — every file lands somewhere).
   - **The simulation that finds holes:** for EACH pending task /
     proof / act ask "what would it need to OPEN?" — a hole shows as a needed artifact the list never named, not
     as a missing file. File existence is not the check.
2b. **DIRTY TREES:** `git -C <repo> status --short` for EVERY touched repo (a dirty production CONFIG with no matching
   `rules/params.md` row = a finding: the value was changed without its home); each dirty file is either COMMITTED
   now (green boundary, within standing authorization — never a new merge/push) or DESCRIBED (path · what ·
   why · what remains). An unexplained dirty tree is the precondition of the `checkout-index` class of
   destruction.
2c. **EVIDENCE GRADUATION (G3):** anything load-bearing in a scratchpad/tmp graduates to `evidence/<arc>/…`
   (project root; never records/ — records keeps the summary + one pointer line) or the owning repo NOW.
2d. **HARNESS TASK LISTS are ephemeral** — in-flight todos reflected into the HEAD / §8.
2d'. **RUN THE SWEEP SCRIPT:** `python3 records/tools/phase_a_sweep.py <abs path of this
   file>` — one control block · marker present · INDEX ids open AND close · unfolded units since the marker · every
   path the control block names exists · cursors set · row cap. Exit 1 ⇒ fix each line before step 3 (a `name
   without its path` finding means the RE-ENTRY names a file a successor cannot open — write the path).
2e. **THE LOG'S DELTA SWEEP + DISTILL PASS** since `SWEPT-THROUGH`: append what event-time discipline missed,
   then fold ONLY the units since the marker into the DISTILLATE (the four verdicts of `/team-kit:save-session`: ADD ·
   REPLACE · RETIRE · DETAIL) and advance the marker — O(delta), never a re-read of the whole file. The handoff
   STATES what was appended/folded or "sweep run, nothing new"; a checkpoint whose only diffs are control
   regions is a skipped sweep.
3. **INVOKE `/team-kit:save-session` (Skill tool) in CHECKPOINT MODE — never reimplement it.** Part I only (the fidelity
   sweep bounded by `SWEPT-THROUGH` · section/unit completion · the HEAD · the read-back + continuity simulation
   EXTENDED over steps 1–2e · the pathspec records commit — explicit paths only, never `add -A`). Milestone save
   due as well → FULL mode instead.
4. **Hand off — ONLY when a compaction is due** (the reading is ≥ 80 % of the window, MEASURED in tokens, and this
   stretch did not start from a resume) **or the client asked for one; otherwise say "checkpoint done" and
   CONTINUE.** Before any ask, state the absolute reading and the time of the last compaction. When due: "Continuity files ready and gap-checked. Type `/compact` now (or `/clear` if that was the
   intent); then invoke `/team-kit:checkpoint resume`. Seat file: <full path>" (non-role: "Session file: <path>; handoff:
   <NEXT_SESSION path> if one exists") — NAMING the file is part of the contract. Say nothing else; the next
   context should be the compacted one.

## Phase B — RESUME (`/team-kit:checkpoint resume`)
0. **Identify YOUR file (never assume):** (1) the SessionStart banner's `your session file:` line · (2) role
   seats are deterministic — the arc slug + seat name the file (`SESSION_<date>_<seat>-<arc>-<unit>.md`) · (3) a
   summary NAMING a file is legitimate index use — VERIFY by reading its header as yours · (4) else `ls -t
   records/planning/sessions/SESSION_*` — under PARALLEL sessions the newest may be another's: confirm against
   the registry banner; still ambiguous → ask which seat this terminal is. After `/clear` there is no summary —
   routes 1/2/4 only.
0b. **Was Phase A run?** The control block (HEAD RESUME / RE-ENTRY) fresher than the last activity? If ABSENT or
   stale (auto-compaction unprepared; `/clear` without prep): the recovery ladder — the DISTILLATE + INDEX + the
   LOG's TAIL units (the last event-time appends + git timestamps; never the body wholesale) → registry banner →
   MEMORY Current Status (PRIMARY only) → `git -C <repo> status` + log per repo → the role skill's resume
   contract.
0c. **WRITE the LOSS INVENTORY** into the file: what the conversation likely held that no file does (decisions
   since the last append, un-posted rows, unrecorded rulings) — REPORT it before any task. Unrecorded rulings
   are PROPOSED back to the client for confirmation, never reconstructed from the summary as fact.
1. **Trust order: files > summary.** Where they contradict, the file wins and the contradiction is noted in the
   file (a Phase A gap or a summary error — both worth a line).
2. **Read per the SEAT's RESUME CONTRACT** — the role skill owns it (`/team-kit:manager` §8 · `/team-kit:phase-lead` §9 · `/team-kit:solo-arc`
   §12): re-invoke the role skill FIRST via the Skill tool (an in-context copy across a compaction can be STALE or TRUNCATED, and a truncated copy cannot self-correct) → L0/L1 (the spec's intent sections
   · `§PHASE<N>` · rows · `§LEDGER` STATUS) → the DISTILLATE in full → L2 (own HEAD; peers' HEADs + cursor→head by
   id/TYPE/line) → L3 = only what the RESUME line's NEXT names → the LOG BY UNIT: every `⟦C-n⟧` always; then via
   the INDEX every unit the DISTILLATE / RESUME point at for the pending act — opened at the anchor, read
   opener→closer; never the body wholesale. Non-role: the RE-ENTRY block's tiers. A file you find you need that
   no list named = a Phase A gap: read it, record the gap (step 4).
3. **Re-derive volatile state:** `git -C <repo> rev-parse --short HEAD` per repo (they may have MOVED — parallel
   seats keep working) · the registry banner · `ListAgents` (peers; the PL/solo also the seats alive via their
   HEADs + the harness agent list + the ids on its file) · re-read every source cursor→head for rows posted while
   compacting · RE-ARM the tick/heartbeat the role owns (manager `CronCreate` — session-only, dies at exit; PL/
   solo `ScheduleWakeup` if a seat runs; cannot arm ⇒ BLOCKED-ON, say it) · re-invoke every skill the block
   lists.
4. **Report the reconstructed state** — goal · state · next action · what changed under you — AND per TARGET
   opened (the pointer law: targets, never pointers) and per skill: opened/invoked yes or no + one line; role
   seats ALSO log `RE-READ` naming each target on their HEAD + a LOG unit (never an OUTBOX row — no addressee;
   readiness is DRIVEN, never declared). **Take NO task — a re-raise of a gate seat is a task — until this
   matches the client's expectation or a standing "proceed" covers it** (an APPROVED plan, a ruled go for the
   pending act, or the client's word in this conversation naming it — then report and continue in the same turn;
   a NEW gated act — merge · deploy · a ruling not yet given — is always asked). "Fresh context at a phase close"
   means context FRESHNESS: a post-compaction resume that passed this step satisfies it (client-ruled) —
   rotation is never required for it; a fresh context at a phase close is the client's to offer, never a step
   the session waits on. A Phase A gap found here: fix the file AND record the gap (a finding
   against the sweep).

## Thresholds (anchored always-loaded in root CLAUDE.md)
Convert the monitor's % to ABSOLUTE tokens first (80% of 1M leaves ~200k — a trigger, never a panic); the
monitor can MISREPORT and its FRAME (200k vs 1M) is named before any action; the response is unchanged at any
reading: checkpoint-then-KEEP-WORKING, never stop. **Below 80%:** nags are NOISE (the unprompted sync points
still apply: boundary appends; the ~50% self-directed sweep — record reconciled, own files committed; no Phase
A ceremony). **Every rung is a RECONCILE:** known-wrong fixed in place · superseded marked as a REGION (opener +
closer) with its replacement · quotes never altered · OUTBOX append-only (corrections = new rows) · a count
change ⇒ sweep for the ASSERTION · a reconcile re-reads every file whose CONTENT the round changed. **~80%:**
warn + Phase A, then CONTINUE. **~90%:** strict warn + Phase A if not fresh — NEVER stop; "proceed" = proceed.
**~95%:** Phase A FORCED without asking (a checkpoint is non-destructive); only the continuation is the
client's call. Role-seat timing: the PL/solo checkpoints ONLY between gates and at phase boundaries — never
mid-gate (its seats keep running; their files are theirs); the manager after every ruling-producing block, at
phase boundaries, before any long wait. Mechanization gap, stated honestly: no hook event carries context %;
the rule binds through the monitor + self-accounting; the PreCompact freshness hook (C9,
`precompact_check.py`, warn-only) is BUILT.

## Cross-checks
- SECONDARY session: write only your OWN files; MEMORY/CLAUDE.md candidates go in the file for the PRIMARY.
- A sub-agent mid-flight at compaction: its WRITE_TO + expected return in the control block — the notification
  may land in the compacted context.
- The supervisor's gate seats are NOT sub-agents in this sense: their own context is untouched by the
  supervisor's compaction (seat survival across a parent compaction is UNPROBED — the supervisor compacts only
  with no seat alive); it re-reads their HEADs and the ids on its file at resume, RE-RAISES any seat
  the harness no longer lists ("continue from your files") — after step 4, never before — and resumes nothing
  that is not waiting on it.
- Enforcement state: BUILT — the SessionStart banner prints `your session file:` and, on compact/resume, the
  order to run `/team-kit:checkpoint resume` first; flags a file with no control block. Also BUILT: the PreCompact
  freshness hook (`precompact_check.py`, warn-only) which ALSO leaves a compaction marker; the RE-ENTRY GATE in
  `dispatch_guard.py` (a seat raise/resume or any `SendMessage` is DENIED after a compaction until this file carries a
  `RE-READ` line written after it — Phase B step 4 mechanized); the Phase-A sweep script (C12,
  `records/tools/phase_a_sweep.py`, step 2d'). Still judgment: count-vs-content, the DISTILLATE's truth.
