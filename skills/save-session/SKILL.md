---
name: save-session
description: Finalize and save the session record (fidelity sweep, units, DISTILLATE, RESUME/HEAD, routing w/ user confirmation, MEMORY, budgets, the backup reminder). Use at session end, milestones, before /clear when the session is ENDING, or on the user's save/wrap/stop. Mid-work /compact, /clear and context warnings route to /team-kit:checkpoint (FULL mode there if a save is also due); CHECKPOINT mode (via /team-kit:checkpoint) = Part I only. The gate agents (gate-lead, engineer) never invoke this — their gate end is a STATUS flip on a file written as they went. - save session, save everything, wrap up, end the session, stop for today, milestone reached, before /clear at session end
---

# /team-kit:save-session — finalize the seat's write-ahead record

**Principle:** the record is the COMPLETE forensic replay of one seat over one lifetime unit (manager/PL/solo:
a phase; any other session: the session). Someone reading ONLY it understands everything that happened: every
decision, its reasoning, its rejected alternatives, the user's own words where they ruled. Saving FINALIZES a
file appended to throughout (write-ahead); it never composes a record from memory. **Two file shapes, one
procedure:** a ROLE SEAT's record is its SEAT FILE (`templates/SEAT_FILE.md`: HEAD · DISTILLATE · OUTBOX ·
CURSORS · INDEX · LOG units); a NON-ROLE session's is `templates/SESSION_FILE.md` (§0 DISTILLATE · §1–§8 ·
RE-ENTRY block). "Unit" below = a bounded `⟦id⟧…⟦/id⟧` block in either. **The record's SIZE does not matter** —
a resume never reads its body WHOLESALE; it reads the DISTILLATE + every `⟦C-n⟧` and then, through the INDEX,
the UNITS the pending act needs; the one-home law does NOT apply to it (completeness is its job); the writing
standard does (protocol §20 — dense, every exact value, verbatim rulings; a unit = fact · evidence · law, no
rhetoric, no restatement of another unit, at most one ⭐; `verification-depth.md` — a verified claim names its
DEPTH + instrument).
**Context-monitor warnings: convert to ABSOLUTE tokens, name the frame, NEVER stop work.** Mid-work at ~80% →
`/team-kit:checkpoint` Phase A (which invokes THIS skill in CHECKPOINT MODE), then keep working.

## THE TWO PARTS (one procedure, two scopes)
A step not named in PART I is END-ONLY by default (rot-proofing: new steps land on the safe side).
- **PART I — CORE SYNC (files match reality; concludes nothing):** **1** fidelity sweep · **2** units + the
  DISTILL PASS · **3** the control block · **4** read-back + continuity simulation · **8b** records commit.
- **PART II — FINALIZATION (END-ONLY):** **3b** NEXT_SESSION handoff (non-role only) · **5** routing w/ user
  confirmation · **6** MEMORY · **7** budgets · **8** the backup REMINDER (a backup is the client's act) · **9** wrap (stale-ref sweeps · the `IN
  PROGRESS` → `SAVED` flip).

## CHECKPOINT MODE (invoked by `/team-kit:checkpoint` Phase A — the session CONTINUES)
= PART I only, plus: step 1 bounded by the `SWEPT-THROUGH` marker (whole at the terminal save) and its output
STATED ("appended ⟦…⟧" or "nothing new") · step 4's simulation EXTENDED over the /team-kit:checkpoint extras (HEAD RESUME
/ RE-ENTRY · dirty-tree descriptions · evidence graduation · reflected todos) · step 4's read-back MAY be
incremental for files THIS seat owns, but co-owned files (`TODO.md`, `SPEC §LEDGER` for the manager, the plan's
POST blocks for the PL) are ALWAYS re-read · discoveries that would route (Part II 5) are RECORDED for the real
save, never executed mid-work. STATUS stays `IN PROGRESS`; MEMORY untouched.

## Lifecycle (BEFORE save time — reference)
- **CREATE when the work takes shape:** role seats `records/planning/sessions/SESSION_<date>_<seat>-<arc>-<unit>.md`
  from `templates/SEAT_FILE.md`; non-role `SESSION_<date>[letter]_<topic>.md` from `templates/SESSION_FILE.md`;
  `IN PROGRESS`. The registry reminds at the 1st/10th/25th edit; writing the file auto-registers it.
- **REGION SEMANTICS (CLOSED):** the HEAD / RE-ENTRY and the DISTILLATE are REBUILT in place (one copy each) ·
  CONTEXT once, amended with `⟂ amended <date>` · the LOG / §2–§5 APPEND at event time as bounded units `###
  ⟦id⟧ <title> — <date> … ⟦/id⟧` (kinds: F finding · D decision with its rejected alternatives · R ruling · C the
  client's words VERBATIM, never altered, each with its ruling id · g<N> gate block (PL/solo, one per gate at
  the gate boundary — contract pointer · objections/amendments · divergence list · DONEs + commits · verdicts +
  findings · close-read note · cost) · X-T-k execution · T test run with `DEPTH:` · Q open question CLOSED in
  place with the closing id · A superseded text VERBATIM) · a later correction is a new dated line pointing back
  · the INDEX rebuilt at every append (anchor · date · title · status) · OUTBOX append-only, rows ≤ 300 chars, a
  BACKFILL at the bottom with its marker.
- **THE DISTILLATE — "what this seat knows now" (manager · PL · solo · non-role §0; gate seats need none —
  TAUGHT + the CONTINUATION line are theirs):** EDITED IN PLACE, on the resume path (read in full) while the LOG
  is not. Content (CLOSED): 1 the MODEL (how the system/feature works as now understood — conclusions) · 2
  DECISIONS, each one-line why + pointer · 3 SETTLED / do-not-reopen with pointers to the verbatims (the HEAD
  carries the one-line SETTLED list; the DISTILLATE the reasoning) · 4 NUMBERS that matter, each with its read
  time · 5 OPEN + current leaning · 6 TRAPS · 7 VOCABULARY. Event time: touch only the line the event moved.
  **THE DISTILL PASS (rungs: `/team-kit:checkpoint` Phase A · gate/phase close · this save; the ONE home of the
  procedure — CLOSED):** (1) INPUTS: the current DISTILLATE read whole + the units after `SWEPT-THROUGH` located
  via the INDEX — nothing else · (2) PER UNIT, in order, exactly ONE verdict: ADD a line (new conclusion) ·
  REPLACE a line (the conclusion moved; the new line carries `⟂ replaced ⟦old-id⟧ <date>` — the LOG keeps the
  old wording) · RETIRE (an OPEN row discharged → SETTLED with its closing id; an outgrown trap dropped with a
  one-token note) · DETAIL (evidence behind an existing line → its id appended to that line's pointers); an
  unfolded unit = the pass failed · (3) LINE SHAPE: `<one conclusion> · <why, one clause> · → ⟦id⟧[, ⟦id⟧…] [· ⟂
  replaced ⟦id⟧ <date>]`; NUMBERS carry a read time; OPEN rows carry a leaning; no quotes (point to `⟦C-n⟧`), no
  narrative · (4) advance `SWEPT-THROUGH` to the last folded unit + one INDEX line `distilled through ⟦id⟧ <date>`
  · (5) READ-BACK: every unit since the marker has a verdict; every DISTILLATE pointer resolves. O(delta), never
  a re-read of the whole file. WHAT to conclude and how to word it is the seat's; the inputs, verdicts, line
  shape and marker are not · conclusions only, size liberal · at phase close copied VERBATIM into the next
  unit's file.
- **APPEND at event time:** decisions when made, findings when found, user corrections/rulings VERBATIM the
  moment they are said. Two unprompted sync points: every task/gate boundary (append the completed unit) · ~50%
  context (self-directed fidelity sweep + commit own files). **Every sync pass is a RECONCILE:** known-wrong
  fixed in place with `⟂ corrected <date>`; superseded marked as a REGION (opener AND closer) naming what
  survives; quotes never altered; a count change ⇒ sweep for the ASSERTION; a reconcile re-reads every file
  whose CONTENT changed.
- **User corrections route IMMEDIATELY:** the verbatim to a `⟦C-n⟧` now; a durable rule's one-liner to its
  tier NOW (area rule → per-repo file / paths-rule · procedure/skill change → `SKILL_UPGRADE_QUEUE.md`, cited by
  date + title, never a direct skill edit · hook/script → the infra list of the queue · only universal ones →
  root CLAUDE.md); a WANT or deferral → `records/TODO.md` at mention time; a suspected DEFECT is offered, filed
  once ruled.
- **Parallel sessions:** a SECONDARY keeps its own file, never touches MEMORY/CLAUDE.md; its candidates become a
  `records/planning/` report for the PRIMARY.
- **Arcs (protocol spec):** at every save the seat file's control regions are current (HEAD · OUTBOX · cursors)
  and the status homes (manager: `SPEC §LEDGER` rows + LEDGER-STATUS · PL: plan POST blocks + §PHASE FINDINGS).
  **SAVE SPLIT (four-seat tier):** the PL runs everything EXCEPT the manager-specific steps — SKIPS 3b (no
  handoffs for role seats; the successor runs the role skill from the seat file), 6 (MEMORY — PRIMARY), 7, 8
  (the backup reminder → manager); DOES run 5 (candidates as a report to the PRIMARY) and 9 (the SAVED flip). The MANAGER's
  (or the solo's) attended terminal runs the full save incl. 8 ONCE per save point, and at phase close the
  agent-MEMORY reset (`/team-kit:manager` §6 2c · `/team-kit:solo-arc` §9a step 9). **The gate seats never invoke this skill:** gate end = STATUS → SAVED +
  INDEX complete + HEAD CONTINUATION line + MEMORY lines, on disk; the supervisor commits them at gate close (8b).
- **Scope note:** this skill owns the record's lifecycle and the SAVE/END protocol; session START lives in root
  CLAUDE.md + the SessionStart injection + the role skills' setup.

## The save procedure
**1. TRANSCRIPT-FIDELITY SWEEP (mandatory first; checkpoint: from `SWEPT-THROUGH`; terminal: whole).** Walk the
conversation phase by phase; anything that shaped it but is not in the file is appended NOW as a bounded unit:
every decision + reasoning + rejected alternatives · every finding with numbers and file:line · every
correction/ruling VERBATIM (unflattering ones first) · every code change (paths, hashes) and test result ·
surprises, dead ends, wrong turns. Then advance `SWEPT-THROUGH` and STATE the output.
**2. Units + the DISTILL PASS** per the template; per-unit QUALITY GATE: could a fresh seat reconstruct this from
the file alone? every number/quote verbatim-correct? nothing only summarized where wording matters? findings
without evidence demoted to `⟦Q-n⟧`; decisions carry their rejected alternatives; inferences never dressed as
facts; every `⟦T-n⟧` carries its `DEPTH:`.
**3. THE CONTROL BLOCK:** role seats = the HEAD rebuilt (one copy; the RESUME line per `/team-kit:checkpoint` Phase A /
rebuilt at every boundary; the CONTINUATION line for a gate seat); non-role = §8 RESUME STATE replaced:
per-repo branch + HEAD re-derived · in-flight tasks with the next PHYSICAL action · BLOCKING vs DEFERRED opens ·
"what I would do next".
**3b. NEXT_SESSION prompt (non-role only; role seats have NONE — the successor runs the role skill from the seat
file + spec):** `records/planning/sessions/NEXT_SESSION_<topic>.md` per `templates/NEXT_SESSION.md`; the test: a
session knowing NOTHING reconstructs the working state from it + the files it points to (READ ORDER tiered,
including every file a PENDING task depends on). A session that closes its arc may skip it.
**4. LINE-BY-LINE READ-BACK** of the whole record (never a skim): every quote verbatim against the conversation ·
every number, file:line, hash, path checked · every command copy-pasteable · anything wrong fixed, anything
missed appended, touched regions re-read. **EXTENDS TO THE STANDING ARTIFACTS BY NAME** (the HEAD · `SPEC
§LEDGER` · the plan's POST blocks · the live gate's `GATE_g` HEAD · briefs) — a checkpoint proves the control
block is current, not that the standing files are, and the standing files are what a successor reads.
**CONTINUITY SIMULATION:** read the record + the control block (+ NEXT_SESSION at a terminal non-role save) AS
the next context — can it reconstruct (a) the goal and why, (b) the exact state, (c) every decision's status
without re-litigating, (d) the next physical action + expected outcome, (e) every coined name, (f) every trap?
Simulate EACH pending act: what would it need to OPEN? ANY gap → fix now, re-simulate the touched parts.
**5. ROUTE discoveries — the routing table; the USER CONFIRMS before any write (the queue's and TODO's own law
— cite by date·title, recurrence count, third recurrence ⇒ mechanisation — is `.claude/rules/improvement-queue.md`):**
| the discovery is… | destination |
|---|---|
| a dangerous/irreversible ACTION pattern | hook (deny/ask) + at most a one-line pointer |
| a wrong claim about code that a test can pin | pinned test in the owning repo |
| area-specific knowledge (a repo's behaviour-changing invariant) | `.claude/rules/<repo>.md` — auto-injected on touch; the manager/PRIMARY writes it, lean; a repo CLAUDE.md is a pointer only; reference material → the repo's `.dev/` |
| a server fact learned or corrected | that server's file under `records/canon/servers/`, same session |
| a multi-step procedure / a seat duty | `SKILL_UPGRADE_QUEUE.md` entry — never a direct skill edit |
| a hook / script / substrate change | the queue's INFRA list (LAND-NOW tag if it blocks a live arc) |
| a FUTURE FEATURE / deferred major (a WANT) | `records/TODO.md` (should be there from MENTION time; save = sweep); a suspected DEFECT only once ruled one |
| a CLIENT-SET VALUE (a knob the client ruled: a config number, a gate, a trigger, a deployment setting) | its row in `.claude/rules/params.md` — written AT THE RULING, same turn, with the SESSION-FILE pointer (`SESSION_….md#⟦id⟧`); at save = a sweep for a ruled value with no row |
| a universal fact / LOCKED decision / rejected approach | root CLAUDE.md one-liner (story → RULES_HISTORY); never a value, never a status |
| a validated deviation from the field's textbook default | a domain-canon entry, same session |
| a domain-reasoning failure shape | the canon / the `/team-kit:check-claim` checklist |
| cross-session state | MEMORY.md per its in-file protocol |
Present candidates + destinations (+ displacements when a budget binds); WAIT for confirmation; doubt = ask;
root CLAUDE.md prose is the LAST resort, never the default. `add -A` is never used while any parallel session is
registered (pathspec always). SECONDARY: a `records/planning/` report for the PRIMARY instead.
**6. MEMORY update (PRIMARY only)** per MEMORY.md's in-file protocol: Current Status + session pointer; outgoing
block VERBATIM to `status_archive_<period>.md`; removal-safety; every save, not only when routed.
**7. BUDGETS:** `wc -l -c` on MEMORY.md and root CLAUDE.md vs their caps — **root CLAUDE.md ≤ 350 lines / ~10k tokens
(its own header comment) · MEMORY.md ≤ 200 lines / 25 KB (its in-file
protocol; overflow is silently dropped at load)**; overage → propose a displacement (the
root-CLAUDE.md diet sheet · the MEMORY archive pass, each block on the client's yes), never trim silently.
**8. BACKUPS — the CLIENT's act: a session NEVER starts a backup; at a save point REMIND the
client that one is due, and name the project's own backup command (its index line is in `records/tools/README.md`).
Before a MAJOR upgrade of the skills, hooks or settings, remind again.**
**8b. COMMIT THE RECORDS REPO** (`records`, LOCAL-ONLY, push hook-denied) — **by PATHSPEC, always; no
branches. WHEN: only at a handover or pause — a seat raise · a ring to the peer session · a gate close (after
both seats' final return) · a phase / arc close · a freeze or plan approval · before re-reading your own spec or
plan from disk · a `/team-kit:checkpoint` checkpoint or the ~50 % sync · this save · before a bulk change. WHO: the session only; agents never
commit records. The message's first line names the moment. Never run output or big binaries (→ `evidence/<arc>/`).
On `index.lock`: retry once after 30 s. THE DETERMINISTIC SHAPE (the auto-mode classifier judges a compound as a whole; the allow rules match single commands):**
1. the commit message is a FILE written with the **Write tool** into the session scratchpad — never a Bash
   redirect, heredoc or `-m` (`-m` shell-substitutes backticks/quotes; a redirect is unmatched by any allow rule);
2. a new file: `git -C <abs records> add <path>` as its OWN Bash command;
3. the commit: `git -C <abs records> commit <explicit paths> -F /abs/scratchpad/msg.txt` as its OWN Bash
   command — absolute `-C`, absolute `-F`, no `cd`, no `&&`, no echo/status chained on; verify with a separate
   `git -C … log --oneline -1` if wanted.
**NEVER `add -A`/`add .`** while any parallel session is registered. The client's backups (step 8)
are the net under this — the SessionStart hook only ASKS the client whether to run one; it starts none. The same one-command rule holds for every git act in every repo (G-20: absolute `-C`,
never the shell's cwd).
**9. WRAP:** re-read every OTHER file edited during routing for stale references · flip `IN PROGRESS` → `SAVED
<date>` · remind about uncommitted sub-repo work (commit/stash proposed; no Co-Authored-By; merge on the user's
explicit yes; push is the user's own `!` command) · verify 3b's prompt exists where a non-role thread continues · on a milestone update
codebase maps SURGICALLY.

## Cross-checks that ride with every save
A future feature named / a major deferred → `records/TODO.md` (mention time; sweep now) · a rule/param/ledger
entry citing scratchpad/tmp evidence → graduate NOW · production wiring changed → the wiring trace, same
session · a domain deviation validated/contradicted → the domain canon, same session · paths/architecture MOVED → audit root
CLAUDE.md + per-repo files + MEMORY for stale references NOW · a touched file that has a maintained copy
elsewhere → the project's copy-sync skill loaded by the session, PERFORMED on the client's
specific yes · a server fact learned → the site's canon file · an arc seat: every code fact / tracing
established this session has its `E-n` row in `records/audits/<arc>/ESTABLISHED.md` (should have landed at
establishment time; save = sweep for misses) and the LIVE zone is current.
